---
id: M108-webgpt
question_id: M108
domain: manufacturing-processes
source: webgpt
title: 전극 코팅의 건조 부하와 잔류 용매
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ELECTRODE_COATING 행의 공정 모델·실측 연결 한계
---
# M108 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M108 연구 보고서 — 연속 전극 코팅의 단위 길이당 용매 제거량 모델

- 조사일: 2026-11-28
- 대상: 리튬이온 배터리의 습식 전극 코팅 직후부터 연속 열풍 건조기 출구까지. 물/흑연계 음극과 NMP/PVDF계 양극을 구분한다.
- 목적: 공장 이산시간 시뮬레이터가 웹 속도, 도포량, 건조 온도, 풍량, 배기 상태 및 공급 열량으로부터 각 전극 조각의 남은 용매 질량과 제거량을 계산하도록 하는 최소 물리 모델과 검증 계약.
- 조사 방법: 일반 웹 검색으로 논문 DOI, 공개 기관 저장소 원문, 공개 학술지, 계측 표준의 공개 범위 및 분석기 제조사의 실험 자료를 교차 확인했다. 논문 표와 그림의 측정값, 저자의 시뮬레이션값, 본 보고서의 계산·설계 제안을 서로 구분한다. 일부 출판사 페이지는 접근 제한이 있어 저자 소속 기관의 공개 PDF와 검색 가능한 원문을 사용했다. PDF 페이지 이미지 호출은 캐시 오류로 실패해 추출된 원문 텍스트·표·그림 설명을 이용했다. 그림을 수치로 디지털화하거나 원시 ZIP 내부 파일을 직접 검사하지 않았다. 독립 검증 시뮬레이션도 아직 실행하지 않았다.
- 증거 표기: **확립** = 물질/에너지 보존과 명시 조건에서 확인된 물리 관계 또는 직접 실험 결과; **통상 실무** = 계측/공정 관행과 제한적인 적용 사례; **조건부/논쟁** = 조성·장비·모델 가정에 종속되어 일반화가 어려운 결과; **제안** = 본 보고서가 도출한 구현 및 판정 규칙(문헌의 검증 완료를 의미하지 않음). **not found** = 이번 조사에서 해당 수준의 공개 근거를 확인하지 못함(존재하지 않는다는 뜻 아님).

## 0. 결론: 무엇을 채택할 것인가

**제안: 기본 모델은 용매 면적질량과 필름 온도를 상태로 두고, 외부 기상 물질전달에 의한 항률 건조(constant-rate period, CRP)와 내부 이동 저항에 의한 감률 건조(falling-rate period, FRP)를 결합하는 2구간 축약 모델이다.** 우선 한 개의 임계 용매부하와 감률 속도계수를 갖는 연속적인 선형 감률식으로 구현한다. 두꺼운 전극 또는 건조 조건을 다른 장비로 이전할 경우에는 이동 건조전선(moving drying front, MDF) 형태의 직렬 저항 모델로 교체한다. 두 모델 모두 물질수지를 공유하고, 열수지와 배기 용매 농도를 연결할 수 있도록 한다. 근거는 Kumberg 등의 실험(2021)과 von Horstig 등의 파일럿 연구(2026)이다.
https://doi.org/10.1002/ente.202100013
https://publikationen.bibliothek.kit.edu/1000192767/180046163

**직접적인 계측 단위는 kg 용매/m² 코팅면이고, 공장 장부의 출력은 g 용매/m 웹이다.** 슬러리 내 고형분, 필름 온도, 공기 중 해당 용매 분압 및 건조기별 전달계수 없이는 온도와 팬 RPM만으로 실제 잔류량을 식별할 수 없다. 특히 건조기에 설정한 온도와 필름의 온도는 분리해야 한다. 근거: Kumberg 등(2021)의 중량-온도 동시 측정과 von Horstig 등(2026)의 장비간 비교.
https://publikationen.bibliothek.kit.edu/1000127917/104586046
https://doi.org/10.1002/batt.202500845

**도입 판정:** 식과 수치 구현은 채택 권고. 특정 제품의 감률계수·최종 잔류량 정확도는 아직 미검증. 논문에서 실제로 측정한 건조곡선은 확보했지만, 동일한 실제 이동 웹의 다수 건조기 위치에서 직접 정량한 잔류 NMP/수분, 해당 시점별 입력 로그와 완전한 측정불확도를 함께 제공하는 공개 자료는 **not found**. 이 결손을 온도곡선이나 계산된 용매곡선으로 대체하여 검증 통과라고 해서는 안 된다.

## 1. (a) 공정 경계 및 계측

### 1.1 물질과 시간의 경계

[제안] 공정 입구는 코터/도포기 뒤의 습윤 코팅 기준 위치, 출구는 마지막 1차 건조 구역 직후로 정의한다. 코터에서 건조기까지의 비가열 구간도 증발이 관측되면 별도 환경 구간으로 포함한다. 집전체(Al/Cu), 고형물(활물질, 도전재, 비휘발성 바인더), 용매(물 또는 NMP)를 분리한다. 정상 구간에는 고형분이 유실되지 않고, 한 개의 주요 용매만 증발하며, 웹 폭 방향으로 대표 평균을 정의할 수 있다고 가정한다. 캘린더링, 조립 직전 진공 재건조, 고형분 반응, 드라이 전극 제조, 복수 용매의 선택적 증발, 균열/접착력/전기화학 성능은 별도 공정 모델이다. 경계 설정의 실험적 참조: 아래 두 논문의 장비 구성 및 공정 정의.
https://doi.org/10.1016/j.dib.2021.107720
https://doi.org/10.1140/epjs/s11734-025-01649-1

[확립/정의] 길이 1 m의 웹 조각이 하나 또는 여러 코팅면을 가진다고 하자. 각 면의 실제 코팅 폭을 $b_i$ [m], 합을 $B=\sum_i b_i$ [m]로 정의한다. 폭이 같더라도 단면과 양면은 구별한다. 미도포 여백, 간헐 코팅 공백을 면적에 포함하지 않는다. 한 코팅면 기준 기호:

| 기호 | 의미 | 단위/분모 |
|---|---|---|
| $m_{A,w}$ | 집전체를 제외한 입구 습윤 도포량 | kg wet coating/m² coated face |
| $m_{A,d}$ | 집전체와 잔류용매를 제외한 고형분 도포량 | kg dry solids/m² coated face |
| $s$ | 남은 용매 면적질량 | kg solvent/m² coated face |
| $f_s$ | 초기 슬러리 고형분 질량분율 | kg dry solids/kg wet slurry |
| $X=s/m_{A,d}$ | 건량 기준 용매 부하 | kg solvent/kg dry solids |
| $w=s/(m_{A,d}+s)$ | 습량 기준 용매분율 | kg solvent/kg wet coating |
| $X_0,X_c,X_e$ | 초기, 항률 종료 임계, 평형 건량 용매부하 | kg/kg dry solids |
| $v_w$ | 웹 이동 속도 | m/s |
| $x$ | 건조기 입구로부터 웹 이동거리 | m |
| $J$ | 코팅면에서 기체로 순이동하는 용매 질량유속, 양수는 제거 | kg/(m² s) |
| $T_f,T_a,T_b$ | 필름, 공기, 아래쪽 열경계의 실제 온도 | K (차이는 K 또는 °C) |
| $u_a,Q_a$ | 국소 공기 속력과 체적유량 | m/s, m³/s (실제 온도·압력) |
| $p_s,p$ | 기체 속 용매 분압과 전체 압력 | Pa |

초기조건:
$$m_{A,d}=f_s m_{A,w},\qquad s_0=(1-f_s)m_{A,w},\qquad X_0=\frac{1-f_s}{f_s}.$$
$$w=\frac{X}{1+X},\qquad X=\frac{w}{1-w}.$$

길이당 질량(각 면을 별도로 계산하는 일반식):
$$r(x)=1000\sum_i b_i s_i(x)\quad [\mathrm{g/m}].$$
$$R_{\mathrm{removed}}=1000\sum_i b_i[s_{i,0}-s_{i,\mathrm{out}}]\quad [\mathrm{g/m}].$$

모든 코팅면의 용매부하가 같으면 $r=1000 B s$. 정상 연속 생산 중 전체 증발량은 $\dot M_{\mathrm{evap}}=v_w\sum_i b_i(s_{i,0}-s_{i,\mathrm{out}})$ [kg/s]. 제거율 $\eta=(s_0-s_{\mathrm{out}})/s_0$의 분모는 초기 용매량이며 $s_0=0$이면 해당 제거율을 NA로 둔다. 이는 건조 후의 잔류 ppm과 다른 지표다. 물질수지 정의는 Bryntesen 등의 Eq. (1), von Horstig 등의 Eq. (1), (15)–(16)에서 도출.
https://doi.org/10.3390/batteries9020096
https://publikationen.bibliothek.kit.edu/1000192767/180046163

예시(본 보고서의 산술, 실제 공장 실측 결과가 아님): 단면 0.12 m, 습윤 도포량 0.210 kg/m², 고형분 50%이면 $s_0=0.105$ kg/m²이고 초기 1 m당 용매는 12.6 g이다. 출구 잔류량이 0.001 kg/m²이면 0.12 g/m가 남고 12.48 g/m가 제거된다. 입력 폭과 명목 고형분·건조 도포량은 von Horstig 등의 Mathis 파일럿 Table 1–2에서 참조하였고, 출구 잔류값은 가상 예시이다.
https://doi.org/10.1002/batt.202500845

### 1.2 어떻게 계측하는가

| 계측 항목 | 통상 계측 및 시뮬레이터 입력 계약 | 직접 근거 / 범위 |
|---|---|---|
| 습윤 도포량 | 알려진 면적 $A$ [m²]의 쿠폰에서 $m_{A,w}=(M_{wet+foil}-M_{foil})/A$; 또는 교정된 인라인 면적질량 센서. 습윤 샘플은 채취 즉시 밀봉·계량. 웹 폭방향 위치와 타임스탬프를 기록. | Román-Ramírez 등, Data in Brief 40 (2022), https://doi.org/10.1016/j.dib.2021.107720 ; Mohacsi 등(2025) §2.3, https://doi.org/10.1140/epjs/s11734-025-01649-1 |
| 고형분 및 건조 도포량 | 동일 조성의 대표 슬러리에서 독립적인 고형분 측정. 충분히 건조한 쿠폰의 집전체 차감 질량/면적으로 계산. 항량 도달이 용매 0이라는 가정은 별도 분석으로 확인. | ASTM D2369-24 일반 코팅 휘발분 방법: https://store.astm.org/standards/d2369 ; 전극 실험: https://publikationen.bibliothek.kit.edu/1000127917/104586046 |
| 웹 속도·구간 | 엔코더/롤 표면속도 등을 실제 웹 거리 기준으로 검교정, 미끄럼/정지/재시작 기록. 입구 기준 $x(t)=\int v_w(t)dt$, 일정 속도에서 $t=x/v_w$. 코터와 출구 센서는 같은 웹 소재 좌표로 시간 이동하여 대응. | von Horstig 등 파일럿의 위치-속도 변환, Energy Technology (2025), §2.4 Eq. (6), https://doi.org/10.1002/ente.202402182 ; https://doi.org/10.1016/j.dib.2021.107720 |
| 공기/필름 온도 | 구역별 실제 공급·배기 열전대와 웹의 IR pyrometer 또는 이동 열전대; IR은 젖음/건조 상태의 방사율 변화, 관측창, 공간분해능, 시간응답을 교정한다. 설정온도와 실측을 별도 열로 기록. | Kumberg 등(2021), https://doi.org/10.1002/ente.202000889 ; von Horstig 등(2026) §2.1.2, https://doi.org/10.1002/batt.202500845 |
| 풍량과 풍속 | 구역별 유입·재순환·배기를 각각 계측한다. 노즐 출구 유속과 덕트 평균 유속은 다르므로 측정 위치·면적·노즐 간격을 기록. $Q_a=\int_{A_{\rm duct}}u_n dA$; 팬 RPM/출력은 검교정한 함수로 변환. | ISO 3966:2025의 폐쇄 덕트 Pitot 속도-면적법 공개 범위: https://www.iso.org/standard/86000.html ; 파일럿 풍량 추정과 Table 3: https://publikationen.bibliothek.kit.edu/1000192767/180046163 |
| 기상 용매량 | 물은 노점/습도+압력으로 분압 환산, NMP는 해당 성분에 대해 교정된 배기 농도 측정(예: GC). ppmv라면 몰분율로 환산하되 ppmw와 섞지 않는다. 재순환 때문에 입구가 건조해도 구역 내부 농도는 달라질 수 있다. | von Horstig 등(2026) Eq. (9)–(17), https://doi.org/10.1002/batt.202500845 ; NMP 성분별 GC 분석의 예: https://www.agilent.com/cs/library/applications/an-residual-nmp-lithium-ion-battery-electrodes-5994-7677en-agilent.pdf |
| 잔류 용매 | 중량차는 전체 휘발분에 대한 참조. 물은 Karl Fischer(KF), NMP는 매트릭스 검증한 추출/헤드스페이스 GC-FID 또는 GC-MS로 확인. | ASTM E203-24 https://store.astm.org/e0203-24.html ; Zhang & Shang (2024), Agilent application note https://www.agilent.com/cs/library/applications/an-residual-nmp-lithium-ion-battery-electrodes-5994-7677en-agilent.pdf |
| 유틸리티 | 실제 히터 전력/연료열량, 팬 전력, 배기 및 공급 유량과 온도, 회수설비 사용량을 시간에 맞춰 기록. 코팅에 전달된 열과 공장 계량기 에너지를 분리한다. | Susarla, Ahmed, Dees (2018), Journal of Power Sources, https://doi.org/10.1016/j.jpowsour.2018.01.007 ; 건조/용매 회수 에너지: Ahmed, Nelson, Gallagher, Dees (2016), Journal of Power Sources 322, 169–178, DOI 직접 확인: not found (해당 서지정보는 https://doi.org/10.3390/batteries9020096 의 참고문헌에서 확인). |

ASTM D2369-24의 공개 범위는 110±5°C에서 60분의 일반 코팅 휘발분 시험이다. 이 조건을 NMP 전극의 완전 제거, 특히 ppm 규격의 시험법으로 직접 채택하면 안 된다. 전극 매트릭스별 회수율·열분해 및 항량의 적정성을 확인해야 한다. ASTM E203은 물에 관한 방법이며 NMP 자체 정량법이 아니다. E203 공개 설명은 물이 통상 500 mg/kg 이하이면 coulometric KF(E1064)를 고려하도록 한다. 특정 배터리 전극 전용 공통 잔류 NMP 규격 및 건조 모델 표준 번호: **not found**.
https://store.astm.org/standards/d2369
https://store.astm.org/e0203-24.html

[제안] 잔류 ppm의 질량 기준을 계약에 저장한다. 예를 들어 건량 기준 분석값 $c_d$ [µg/g dry coating]이면 $s=m_{A,d}c_d10^{-6}$. 습량 기준 $c_w$ [µg/g wet coating]이면 $s=m_{A,d}(c_w10^{-6})/(1-c_w10^{-6})$. 집전체 포함 기준이면 집전체 질량을 포함한 별도 분모를 사용하여 재환산한다. 센서 출력 스펙만으로 전극 전체 불확도를 대신하지 않는다. 출처: 질량비의 정의에서 도출; 분석법의 매트릭스 차이는 Zhang & Shang의 Table 3–5.
https://www.agilent.com/cs/library/applications/an-residual-nmp-lithium-ion-battery-electrodes-5994-7677en-agilent.pdf

## 2. (b) 지배방정식과 표준적 물리 참조

### 2.1 보존식과 항률 구간

[확립] 고형분 보존, 순증발 유속을 양수로 정의하면
$$\frac{ds}{dt}=-J,\qquad \frac{dX}{dt}=-\frac{J}{m_{A,d}}.$$
정상 웹 이동, $v_w>0$이면
$$\frac{ds}{dx}=-\frac{J}{v_w}.$$
항률에서 외부 조건과 표면 상태가 일정하면 $J=J_c$이고 $s(t)=s_0-J_ct$. 건조 초기에 가열 과도구간이 있을 수 있다. 참조: Bryntesen 등 (2023) Eq. (1), Kumberg 등 (2021), Mujumdar 편집 Handbook of Industrial Drying 4판 (2014) 및 건조 원리 자료.
https://doi.org/10.3390/batteries9020096
https://doi.org/10.1002/ente.202000889
https://api.pageplace.de/preview/DT0400.9781466596665_A24035542/preview-9781466596665_A24035542.pdf
https://arunmujumdar.com/wp-content/uploads/2020/03/Industrial-drying-Principle-and-Practice-.pdf

[확립된 전달 원리 / 제안하는 단순 경계식] 희석 기상과 국소 평형 표면을 가정하여, 증기농도 구동력을 다음과 같이 둔다.
$$C^*(T_f,X)=\frac{M_s a_s(X,T_f)p_{\rm sat}(T_f)}{R T_f},\quad C_\infty=\frac{M_s p_s}{R T_a}.$$
$$J_c=k_g[C^*-C_\infty]_+.$$
여기서 $C^*,C_\infty$는 kg solvent/m³ gas, $M_s$는 용매 몰질량 [kg/mol], $R$은 기체상수 [J/(mol K)], $a_s$는 용매 활동도(무차원), $p_{\rm sat}$는 순수 용매 포화 증기압 [Pa], $k_g$는 기상 물질전달계수 [m/s], $[z]_+=\max(0,z)$. CRP의 젖은 표면에서는 $a_s\simeq1$을 시작 가정으로 할 수 있으나 실제 조성에 대해 검증한다. 온도 차이가 큰 경우는 동일 대표 경계층 온도에서 몰농도 $c_g=p/(RT_m)$ [mol/m³]를 평가하여 $J_c=M_s k_g c_g(y^*-y_\infty)$ 형태를 사용하는 것이 더 일관된다. $T_m$은 경계층 대표 온도 [K], $y^*=a_sp_{\rm sat}/p$ 및 $y_\infty=p_s/p$는 무차원 몰분율. 두 표현을 동시에 적용하지 않는다.

비희석 증기/정지 비확산 공기층에서는 Stefan 보정의 한 형태 $J=M_s k_g c_g\ln[(1-y_\infty)/(1-y^*)]$를 사용할 수 있다(등온·이성분·해당 경계층 가정). 임의 유동에 그대로 외삽하지 않는다. $y^*\ge 1$ 또는 응축 조건에서는 희석/단방향 증발 모델이 아니라 별도 기상/상변화 모델로 전환한다. Kumberg 등 (2021) §3.3은 Stefan 보정을 포함하는 열-물질전달 모델을 제시하고 Susarla 등 (2018)은 대류 경계 전달계수를 사용한다.
https://publikationen.bibliothek.kit.edu/1000127917/104586046
https://www.sciencedirect.com/science/article/am/pii/S0378775318300077

포화 증기압은 물질별 검증 데이터에서 평가한다. Antoine 식 $\log_{10}p_{\rm sat}=A-B/(T+C)$에서 $A,B,C$는 해당 온도 범위·압력 단위에만 유효한 계수. NIST의 물 및 NMP 물성 항목을 참고하되, NMP의 전 건조 온도 영역에 적용 가능한 Antoine 계수 세트를 이번 조사에서 직접 확인하지 못했으므로 **not found**; NIST의 NMP 항목이 있다고 해서 계수 존재를 추정하지 않는다.
https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Plot=&Type=ANTOINE
https://webbook.nist.gov/cgi/cbook.cgi?ID=872-50-4

### 2.2 풍속·열전달과 필름 열수지

[통상 공학 근사] 열-물질전달 유사성(Chilton–Colburn/Lewis analogy)의 한 형태:
$$Le=\frac{\alpha_g}{D_g}=\frac{\lambda_g}{\rho_g c_{p,g}D_g},\qquad
k_g=\frac{h}{\rho_g c_{p,g}}Le^{-2/3}.$$
$Le$ 무차원, $\alpha_g$ 기체 열확산계수 [m²/s], $D_g$ 해당 용매-공기 기상 분자확산계수 [m²/s], $\lambda_g$ 기체 열전도도 [W/(m K)], $\rho_g$ 기체 질량밀도 [kg/m³], $c_{p,g}$ 기체 정압비열 [J/(kg K)], $h$ 대류 열전달계수 [W/(m² K)]. 이 지수는 특정 전달 유사성의 선택이지 모든 유동의 법칙이 아니다. Kumberg 등의 Eq. (19) 부근과 Susarla 등의 기상 전달식 참조.
https://doi.org/10.1002/ente.201900722
https://publikationen.bibliothek.kit.edu/1000127917/104586046
https://www.sciencedirect.com/science/article/am/pii/S0378775318300077

[제안] 풍속에서 직접 $k_g$를 결정해야 한다면 장비의 상관식을 $Sh=k_g L/D_g=F(Re,Sc,H/d,\ldots)$로 둔다. $Re=\rho_g u_a L/\mu_g$, $Sc=\mu_g/(\rho_gD_g)$, $Sh$는 무차원, $L$은 정의한 특성길이 [m], $\mu_g$는 기체 점도 [Pa s], $H$는 노즐-웹 거리 [m], $d$는 노즐 직경 [m]. $Nu=hL/\lambda_g$ 역시 무차원. 평판 평행류의 식을 충돌제트 노즐 어레이에 무조건 사용하지 말고, 같은 장비에서 풍량과 열유속을 독립 측정해 계수를 정한다. 실제 장비별 상관식 예시는 §3.2 참조.
https://doi.org/10.1002/ente.202000889
https://doi.org/10.1002/batt.202500845

[확립된 에너지 보존 / 제안하는 집중용량 식] 필름 및 해당 면적의 집전체 온도가 하나로 표현 가능할 때:
$$C_A\frac{dT_f}{dt}=h_t(T_a-T_f)+h_b(T_b-T_f)+q''_{\rm rad}+q''_{\rm other}-J\Delta h_{\rm vap}.$$
$$C_A=m_{A,d}c_{p,d}+s c_{p,s}+m_{A,foil}c_{p,foil}.$$
$C_A$ [J/(m² K)], $h_t,h_b$ [W/(m² K)], $q''_{\rm rad},q''_{\rm other}$ [W/m²], $c_{p,d},c_{p,s},c_{p,foil}$ [J/(kg K)], $m_{A,foil}$ [kg/m²], $\Delta h_{\rm vap}$ [J/kg]. 상변화 잠열을 한 번만 차감한다. 양면 동시 코팅의 경우 공유 집전체의 열용량과 하부 열교환을 중복 계상하지 않고 두 코팅면을 공통 열노드 또는 별도 연결 열노드로 처리한다. 복사, 유도가열, 전도열원은 열유속 항으로 구분한다. 근거: Kumberg 등의 양측 열입력/일측 증발 모델, Susarla 등의 연성 열·물질전달 모델.
https://publikationen.bibliothek.kit.edu/1000127917/104586046
https://doi.org/10.1016/j.jpowsour.2018.01.007

정상 온도 근사에서는 $\dot T_f=0$을 함께 풀어 증발에 필요한 열을 충족시키며, 필요한 잠열보다 공급량이 작으면 필름이 냉각되거나 증발량이 줄어든다. 온도를 고정하고 공급열 상한만 별도 사용하는 간편 모델의 경우 $J\le [q''_{\rm available}]_+/\Delta h_{\rm vap}$로 제한할 수 있지만, 이 상한식과 동적 열수지를 중복 적용하여 저장열 사용을 금지하지 않도록 한다. 두께 방향 열구배가 중요하면 $Bi_h=hL_f/\lambda_f$ (무차원; $L_f$는 열전달 특성길이, $\lambda_f$는 필름 유효 열전도도)와 온도 실측으로 집중용량 가정을 점검한다. 전극 전용 보편적인 Biot 임계 및 정확도 보장: **not found**. 
https://doi.org/10.1002/ente.202100013

### 2.3 권고 모델 A: 항률-선형 감률(최소 상태)

[제안] 정해진 한 종류의 전극, 일정하거나 구역마다 변하는 외부 건조 조건에서 다음의 특성 건조곡선을 먼저 구현한다.
$$J(X,T_f,u_a,p_s)=J_c(T_f,u_a,p_s)\ f(X),$$
$$f(X)=\begin{cases}
1,&X\ge X_c\\
(X-X_e)/(X_c-X_e),&X_e<X<X_c\\
0,&X\le X_e.
\end{cases}$$

$X_c>X_e\ge0$. 항률에서 감률로 바뀌는 기준은 $X_c$이며 $X_e$는 해당 공기 분압과 온도에서의 평형 용매부하. 반드시 실험에서 분리하여 추정한다. 감률에서
$$\frac{d(X-X_e)}{dt}=-k_{\rm FR}(X-X_e),\quad
k_{\rm FR}=\frac{J_c}{m_{A,d}(X_c-X_e)}\ [s^{-1}].$$
즉 CRP와 FRP를 연속 연결하는 1차 속도식이다. 독립적인 $k_{\rm FR}$를 적합하는 다른 변형도 가능하나 경계에서 속도가 불연속하지 않도록 제약하거나 별도 전이 구간을 둔다. 이 모델은 전극별 적합이 필요한 경험적 축약식이며, 내부 확산계수를 직접 측정했다는 뜻이 아니다. 일반 건조의 선형 감률 모델과 전극 실험의 항률·감률 관찰에 근거한 제안.
https://arunmujumdar.com/wp-content/uploads/2020/03/Industrial-drying-Principle-and-Practice-.pdf
https://doi.org/10.3390/batteries9020096
https://doi.org/10.1002/ente.202100013

상수 경계의 해(검증용): $s_c=m_{A,d}X_c$, $s_e=m_{A,d}X_e$. 초기 $s>s_c$에서 전이시간 $\tau_c=(s-s_c)/J_c$. 한 틱 $\Delta t$가 이 시간을 넘지 않으면 $s'=s-J_c\Delta t$. 넘으면 남은 시간 $\Delta t-\tau_c$에 대해
$$s'=s_e+(s_c-s_e)e^{-k_{\rm FR}(\Delta t-\tau_c)}.$$
이미 FRP이면 $s'=s_e+(s-s_e)e^{-k_{\rm FR}\Delta t}$. $J_c=0$ 또는 $s\le s_e$인 단방향 제거 모델에서는 해당 경계에서 증발량 0. 경계가 바뀌면 그 순간까지 적분 후 새 상태의 $J_c,X_e,X_c$를 적용하며, 물질 자체의 이력 의존성이 드러나면 단일 상태 감률식의 범위를 벗어난 것으로 표시한다. 이 해는 상수계수 선형 미분방정식의 직접 적분 결과이며 새로운 실측값이 아니다. 근거 모델: 위 특성 건조곡선 자료.

### 2.4 권고 모델 B: 이동 건조전선과 내부 저항

[조건부 물리 모델] Kumberg 등 (2021), Energy Technology 9, 2100013, §3 Eq. (1)–(5)의 핵심은 외부 경계층과 내부 건조층의 물질전달 저항을 직렬로 더하는 것이다. 여기서 그 구조를 질량농도 구동력으로 표현하면
$$J=\frac{[C^*-C_\infty]_+}{1/k_g+\ell_d/D_{\rm eff}}.$$
$\ell_d$는 등가 건조층 두께 [m], $D_{\rm eff}$는 내부 기상 유효 확산계수 [m²/s]. 분모 두 항은 모두 s/m. 내부 확산의 비중을 나타내는 $Bi_m=k_g\ell_d/D_{\rm eff}$ (무차원)로 $J/J_c=1/(1+Bi_m)$를 얻는다. 따라서 이 모형에서만 $Bi_m=1$은 외부·내부 저항이 같아 유속이 외부 한계의 절반이라는 의미이며, 보편적인 실험 임계값은 아니다.

한쪽에서 마르는 필름에서 EOF(end of film shrinkage)를 지나 두께 $L_d$와 공극률 $\epsilon$이 일정하고 액체로 채워진 부분이 이동한다고 가정:
$$s_{\rm EOF}=\rho_l\epsilon L_d,\quad X_{\rm EOF}=s_{\rm EOF}/m_{A,d},$$
$$\ell_d=L_d\,\mathrm{clip}\left(1-\frac{s-s_e}{s_c-s_e},0,1\right).$$
$\rho_l$ 용매 액체밀도 [kg/m³], $L_d$ 최종 건조 코팅 두께 [m], $\epsilon$은 공극체적/전체 코팅체적, $s_c$는 내부 저항이 의미 있게 나타나는 전이 용매량 [kg/m²]. 마지막 식은 논문 MDF를 단순화한 **제안**으로, $s_c=s_{\rm EOF}$ 및 $s_e\approx0$일 때 포화 습윤층의 질량수지와 일치한다. 정확한 원문 식과 동일하다고 주장하지 않는다. 논문에서 사용한 graphite/air 계열 유효 기상 확산근사:
$$D_{\rm eff}=D_g(1-\sqrt{1-\epsilon}).$$
건조층 열저항도 $1/h+\ell_d/\lambda_{\rm eff}$ 형태로 결합할 수 있다. 흡착·탈착 잔류량의 꼬리에서는 활동도/수착 등온선 또는 별도 속도식을 사용해야 하며, 상기 저항식 자체는 $s=s_e$에서 반드시 0으로 가는 것이 아니므로 모델 A의 평형 구동력 또는 별도 꼬리식을 연결하고 검증한다. Kumberg 논문은 평형 수착을 포함한다. 
https://publikationen.bibliothek.kit.edu/1000131339/109150617

[조건부 다른 확산 극한] 액상·고상 내부 Fick 확산으로 표현하는 경우 지배식은 $\partial c/\partial t=\partial_z(D_{\rm int}\partial_z c)$, $j=-D_{\rm int}\partial_z c$. $z$는 두께 좌표 [m], $c$는 단위 필름 체적당 용매 질량 [kg/m³], $D_{\rm int}$ [m²/s]. 일정 두께 $L_d$, 상수 $D_{\rm int}$, 집전체쪽 무유속, 반대쪽 완전 흡수 경계라는 이상적인 문제를 분리변수법으로 풀면 평균 잔여비는
$$MR=\frac{\bar c-c_e}{\bar c_0-c_e}=\frac{8}{\pi^2}\sum_{n=0}^{\infty}\frac{\exp[-(2n+1)^2\pi^2D_{\rm int}t/(4L_d^2)]}{(2n+1)^2}.$$
장시간 제1항의 속도상수는 $k_D=\pi^2 D_{\rm int}/(4L_d^2)$ [s⁻¹]. 이는 해당 경계조건에서의 수학적 유도이지 배터리 슬러리의 입증된 계수식은 아니다. 양쪽에서 같은 두께로 마르는 상황에서는 반두께를 써야 한다. $k_D$와 모델 A의 $k_{\rm FR}$가 반드시 같지는 않으며 MDF의 기상 $D_{\rm eff}$와도 구별한다. 내부확산계수 식별 연구: Renganathan, Khan, Srinivasan(2022); 건조 확산/박층식 참고 Mujumdar 편저.
https://doi.org/10.1080/07373937.2021.1929292
https://api.pageplace.de/preview/DT0400.9781466596665_A24035542/preview-9781466596665_A24035542.pdf

### 2.5 배기·재순환과 실제 유틸리티 연결

[제안] 구역 $j$에 마른 공기 질량 $M_{da,j}$ [kg dry air], 용매 혼합비 $Y_j$ [kg solvent/kg dry air]를 두면, 건공기 질량이 고정인 구역의 혼합조 수지는
$$M_{da,j}\frac{dY_j}{dt}=\dot m_{da,in}Y_{in}-\dot m_{da,out}Y_j+\sum_{q\in j} A_qJ_q-\dot M_{{capture},j}.$$
$\dot m_{da,in/out}$ [kg dry air/s], $A_q$는 구역 내 코팅 조각의 노출면적 [m²], $\dot M_{{capture},j}$는 해당 경계 내부 회수 제거량 [kg/s]. 유입·유출 건공기 질량이 달라지면 $d(M_{da,j}Y_j)/dt$로 일반화한다. 내부 재순환은 구역 외부와의 순교환량이 아닌 경우 위 수지에서 상쇄하되 노즐의 $h,k_g$에는 영향을 미친다. $Y$에서 몰분율은 $y=(Y/M_s)/(1/M_{air}+Y/M_s)$, $M_{air}$는 건공기 몰질량 [kg/mol], $p_s=py$. 물과 NMP가 공존하면 단일 용매 환산식 대신 각 성분 수지를 사용한다. 정체/과포화·재흡착은 별도 모델로 분기한다. 근거: von Horstig 등 (2026) §2.2.2 Eq. (9)–(17).
https://publikationen.bibliothek.kit.edu/1000192767/180046163

제품 잠열 요구량은 조각에 대한 $\Delta E_{\rm lat}=\Delta M_s\Delta h_{\rm vap}$ [J]. 장비의 실측 전력 $P_{\rm total}(t)$ [W]을 기록해 일정 속도에서 생산 1 m당 에너지 $E_m=P_{\rm total}/v_w$ [J/m], 일반 구간은 $\int P_{\rm total}dt/\int v_wdt$ [J/m], 전체 용매 제거당 에너지는 $\int P_{\rm total}dt/\sum\Delta M_s$ [J/kg solvent]로 정의한다. 정지시에는 길이당 나눗셈을 하지 않고 대기 에너지 장부에 합산한다. 팬·히터·회수 설비·열손실을 경계에 포함하는지 명시하고 잠열을 실측 전력에 다시 더하지 않는다. 물과 NMP의 에너지 수치 일반화는 Susarla 등의 계산 조건을 벗어난 경우 금지한다.
https://doi.org/10.1016/j.jpowsour.2018.01.007

## 3. (c) 공개된 계수, 측정 조건, 적용 한계

### 3.1 NMP 양극의 직접 건조속도 및 임계값

[확립: 해당 실험] Silje Nornes Bryntesen, Armin Kahrom, Jacob Joseph Lamb, Ignat Tolstorebrov, Odne Stokke Burheim (2023), *Experimental Analysis of Drying Kinetics and Quality Aspects of Convection-Dried Cathodes at Laboratory Scale*, Batteries 9(2), 96, Table 3 및 Table 5. NMC111/PVDF계 전극, 실험실 열풍 챔버, 건조 압축공기 공급, Mettler PM1200 저울, T형 열전대, Alicat 유량계. 시험한 NMP 항률 유속과 임계 부하:

| 조건 | 건조 공기 °C | 공기 m/s | $J_c$ [g NMP/(m² s)] | $X_c$ [kg NMP/kg dry electrode] |
|---|---:|---:|---:|---:|
| V05T50 | 50 | 0.5 | 0.039 ± 0.007 | 0.27 ± 0.02 |
| V05T100 | 100 | 0.5 | 0.155 ± 0.018 | 0.37 ± 0.02 |
| V1T50 | 50 | 1.0 | 0.070 ± 0.027 | 0.27 ± 0.02 |
| V1T100 | 100 | 1.0 | 0.293 ± 0.076 | 0.51 ± 0.04 |

위 속도는 원문의 kg/(m² s) ×10⁴ 표기에서 g/(m² s)로 변환. ±는 논문 보고 분산(평균값의 SD로 설명)이지 교정된 절대 계측 불확도나 95% 신뢰구간이 아니다. 대류건조 전극의 건조 도포량 평균은 4.7–5.7 mg/cm² (47–57 g/m²), 캘린더 전 두께 평균 54–57 µm. 저자들은 감률 구간이 건조시간의 60% 이상을 차지한다고 기술하고, 높은 유속에서 저울 변동을 지적했다. 따라서 낮은 압력/풍속의 진공 조건이나 산업용 제트에 이 표를 외삽하지 않는다.
https://doi.org/10.3390/batteries9020096
https://mdpi-res.com/d_attachment/batteries/batteries-09-00096/article_deploy/batteries-09-00096.pdf?version=1675078542

이 논문은 Jaiser 등(2017)을 인용해 산업 라인 항률 유속을 0.50–1.19 g/(m² s)로 소개한다. 그러나 인용된 원 연구의 전문에서 이 수치의 장비·조성·측정 방법을 직접 확인하지 못했다. 따라서 이는 **2차 인용**이며 산업 전역의 검증된 기본값으로 채택하지 않는다. 원자료 세부 조건: **not found**.
https://doi.org/10.3390/batteries9020096
https://doi.org/10.1080/07373937.2016.1248975

### 3.2 수계 음극: 열전달계수, 면적질량과 두께

Kumberg, Baunach, Eser, Altvater, Scharfer, Schabel(2021), *Investigation of Drying Curves ... New Gravimetrical Double-Side Batch Dryer ...*, Energy Technology 9, 2000889. 장비는 노즐형 고정 건조기와 하부 열판. §2.2/Table 2: 공급공기 80°C, 하부 열판 50°C, 노즐 거리 20 mm, 열판 거리 36 mm, 명목 $h=35$ W/(m² K), 샘플 90×90 mm, 구리박. §3.6/Fig. 4–5: 노즐 배열 열전달계수의 분포를 장비 특성화했고 중앙값 30–55 W/(m² K) 구간에서 상관식을 제시. 이는 해당 건조기 측정에 기반한 구간이지 물질 고유 상수가 아니다.
https://publikationen.bibliothek.kit.edu/1000127917/104586046

Kumberg 등(2021), *Influence of Layer Thickness ... Simulation and Experimental Validation*, Energy Technology 9(5), 2100013. Table 2–3, 5–6을 참조하여 평균값과 보고된 결과를 다음에 묶었다. 물계 graphite 음극; 건조기 공기 80°C, 하부 열판 50°C, 중량 측정. $h$는 각 시료의 초기 중량 감소를 선형 회귀해 얻은 추정치이며 전혀 독립적인 측정으로 간주하면 안 된다.

| 건조 도포량 g/m² | 건조 두께 µm | 공극률 | $X_{\rm EOF}$ kg/kg | 초기 유속 g/(m² s) | $h$ W/(m² K) |
|---:|---:|---:|---:|---:|---:|
| 72±5 | 83±5 | 0.584 | 0.658 | 0.89 | 39.3 |
| 160±12 | 176±13 | 0.575 | 0.632 | 1.04 | 46.1 |
| 201±1 | 220±1 | 0.570 | 0.621 | 1.12 | 52.2 |
| 278±10 | 299±16 | 0.562 | 0.600 | 1.14 | 51.1 |

Table 3은 반복 실험 오차와 단일 필름 내부 두께 SD를 구분하며 두께 방향 불균일성은 평균의 약 6–8%. 논문 Table 6의 건조종료 정의는 평형 잔량을 기준으로 제거 가능한 용매의 99% 제거 시점이다.
https://publikationen.bibliothek.kit.edu/1000131339/109150617

| 도포량 g/m² | 실측 시간 s | MDF: 열전달계수 분포 s | MDF: 중앙값 s | 항률 선형 s |
|---:|---:|---:|---:|---:|
| 72 | 94 | 108 | 102 | 94 |
| 160 | 203 | 210 | 198 | 168 |
| 201 | 257 | 275 | 260 | 214 |
| 278 | 389 | 400 | 378 | 302 |

[확립: 이 실험에서의 모델 비교] 가장 얇은 시료에서 단순 선형 모델이 종료시간을 잘 맞췄으나 278 g/m²에서 87 s(389 s 분모 약 22.4%) 과소예측했다. MDF 중앙값은 해당 시료에서 11 s 과소, 분포 모델은 11 s 과대. 논문에는 두꺼운 전극에서 내부 저항 필요성이 나타나지만, 최초 공극 배출 시점과 전체 증발속도 감소 시점은 같지 않을 수 있다고 설명한다. 위 표의 모델 시간은 원 저자들의 모형 출력이며 본 연구가 재현한 값이나 외부 독립 검증 결과가 아니다.
https://doi.org/10.1002/ente.202100013

von Horstig, Borho, Mohacsi, Scharfer, Michalowski, Schabel, Kwade (2026), *Scaling up Battery-Electrode Drying from Lab to Pilot Scale: Match the Drivers, Not the Set Points*, Batteries & Supercaps 9(5), DOI 10.1002/batt.202500845. Table 3의 기기별 회귀식을 다음에 적는다. $n$은 fan RPM 수치, $P$는 % 숫자(예 60이지 0.6이 아님). $Q$ 단위 m³/h, $h$ 단위 W/(m² K). 
   
| 장비 | $Q$ 상관식 | $h$ 상관식 | 보고된 적합 범위 |
|---|---|---|---|
| Mathis | $0.33n-96.92$ | $0.03n+30$ | 1500–2500 rpm, 실제 공기 38–51°C |
| Kroenert | $8.47P-258.34$ | $0.55P+17.2$ | 60–100%, 실제 공기 40–58°C |

이로부터 계산한 $h$ 범위는 각각 75–105 및 50.2–72.2 W/(m² K)이다. 풍량은 노즐 유속·면적으로 추정한 값이며 건조 중 직접 유량센서가 설치된 것은 아니다. $h$는 필름 온도·건조시간을 맞춘 회귀계수다. 논문은 더 넓은 팬 속도 범위에 단순 선형식을 외삽하지 말아야 함을 설명한다. Table 2의 구역 배기량은 Mathis 220 m³/h, Kroenert 210 m³/h이며 Mathis에 대해 본문 중 200 m³/h라는 상이한 기재도 있다. 이를 숨기지 않고 실측으로 해소할 항목으로 둔다. 실험실 건조기의 조절 가능 범위는 $h$ 약 20–120 W/(m² K), 공기 온도 20–150°C로 보고되나 전 구간의 제품 잔류량 정확도가 검증된 것은 아니다.
https://publikationen.bibliothek.kit.edu/1000192767/180046163

### 3.3 확산 및 물성 계수의 출처와 위험한 혼용

| 계수 | 공개 수치/범위 | 증거·사용 한계 |
|---|---|---|
| 물의 기상 분자확산 $D_g$ | $D_0=2.178\times10^{-5}$ m²/s, 지수 1.81; $D_g=D_0(T/273.15)^{1.81}(101325/p)$ | Massman (1998), Atmospheric Environment 32(6), 1111–1127, 측정문헌 종합; SKB P-12-07 §2.2가 인용하는 −20~100°C 범위. 순수한 기체 이성분 근사이며 전극 내부 확산계수 아님. https://doi.org/10.1016/S1352-2310(97)00391-9 ; https://skb.se/upload/publications/pdf/P-12-07.pdf |
| 물계 전극의 내부 기상 유효 $D_{\rm eff}$ | 위 Kumberg 공극률 0.562–0.584에서 $D_{\rm eff}/D_g$ 약 0.338–0.355 (Eq. 3으로 계산) | 직접 독립 측정 아님. 해당 MDF의 구조근사이며 실제 포화도와 토르투오시티가 다를 수 있음. https://publikationen.bibliothek.kit.edu/1000131339/109150617 |
| NMP 모델 $k_g,D$ | $k_g=0.01$ m/s, 논문 Table 1의 diffusivity $1.00\times10^{-5}$ m²/s; $h=100$ W/(m² K) | Naresh Susarla, Shabbir Ahmed, Dennis W. Dees (2018), Journal of Power Sources, 660–670. NMC532, 158 µm, NMP 기준 95°C의 **모델 입력값**. 독립 실험으로 정한 유효 내부 확산계수 범위로 채택하지 않는다. Table 1 수치 정의와 상(phase)을 원문 식과 대조할 것. https://www.sciencedirect.com/science/article/am/pii/S0378775318300077 |
| NMP 액상/모세관 유효 확산계수와 외부 물질전달계수 | 수치 범위 **not found** | Sindhuja Renganathan, Nizay Ahamed Khan, Ramanuja Srinivasan (2022), Drying Technology 40(10), 2188–2198, 온라인 2021. 대기압 실험실 tray dryer 70, 80, 90°C, NMP 음극, 수축을 반영한 반경험적 식별 연구 존재. 접근 가능한 초록에서 수치 표를 확인 못함. https://doi.org/10.1080/07373937.2021.1929292 |
| 실제 전극별 감률 $k_{\rm FR}$의 독립 계측 범위 및 $X_e$ 등온선 | **not found** | 건조곡선에서 피팅하는 방법은 제안 가능하나 재료·습도·온도별 독립 수치 확인 못함. Kumberg(2021) MDF 및 수착을 고려한 선행 모델: https://doi.org/10.1002/ente.202100013 |
| NMP 몰질량 | 99.1311 g/mol | NIST Chemistry WebBook SRD 69, CAS 872-50-4. https://webbook.nist.gov/cgi/cbook.cgi?ID=872-50-4 |
| NMP 증발잠열 | 513 kJ/kg | Susarla 등 Table 1의 95°C 시뮬레이션 조건에서 사용한 값. 직접 측정 계수의 온도별 범위는 not found. https://www.sciencedirect.com/science/article/am/pii/S0378775318300077 |
| 바인더 확산계수 | 용매 제거계수로 채택하지 않음 | Font, Protas, Richardson, Foster (2018), Journal of Power Sources 393, 177–185는 바인더 분포 모델. https://doi.org/10.1016/j.jpowsour.2018.04.097 |

물계와 NMP계, 기상과 액상, 바인더와 용매, $D_g$와 $D_{\rm eff}$와 $k_{\rm FR}$는 전혀 다른 의미와 단위를 가질 수 있다. 예를 들어 위 $D_{\rm eff}/D_g$ 비를 NMP의 고분자 바인더 탈착 또는 액상 확산에 대입하지 않는다. 근거는 각각의 정의와 연구 대상이 다른 위 원문이다.

### 3.4 적용 중단 조건과 논쟁적인 내용

| 구분 | 문제 | 본 보고서의 중단/확장 기준 |
|---|---|---|
| 확립/조건부 | 얇은 막에서는 항률이 오래 지속할 수 있지만 두꺼운 막의 내부 저항을 무시하면 종료 예측이 악화됨. Kumberg 표의 72와 278 g/m² 결과가 한 사례. https://doi.org/10.1002/ente.202100013 | 해당 레시피의 교정된 두께·도포량 밖은 extrapolated 상태. 일반적인 두께 컷오프 not found. |
| 조건부 | 첫 공극 배출, 수축 종료, 전체 감률 시작은 동일한 사건이 아님. Mohacsi 등(2025) Fig. 6과 Kumberg(2021). https://doi.org/10.1140/epjs/s11734-025-01649-1 ; https://doi.org/10.1002/ente.202100013 | $X_c=X_{\rm EOF}$를 검증하기 전 고정하지 않음; 필요하면 3단계/이력상태로 확장. |
| 조건부 | 온도·풍속·조성·수착·재순환이 달라지면 건조율이 달라짐. 실제 온도와 팬 설정의 불일치도 관측됨. https://doi.org/10.1002/batt.202500845 | 해당 장비의 측정 구간 밖에서 상관식 외삽 금지; 공급 및 배기 용매 농도 미상 시 unvalidated. |
| 논쟁/조건부 | 높은 건조속도가 바인더 불균일·접착력 저하를 유발할 수 있으나, 임계속도 및 전기화학적 영향은 조성·막 구조에 의존. Bryntesen 등의 균열 분석과 Font 등의 바인더 모델은 서로 다른 관측량을 다룸. https://doi.org/10.3390/batteries9020096 ; https://doi.org/10.1016/j.jpowsour.2018.04.097 | 잔류량 통과만으로 접착/균열/수명 통과 금지. 독립 품질 모델과 관측량 필요. |
| 조건부 | 강한 기상 포화·다성분 용매, 용매 재흡착 및 정지 중 응축은 단일 순증발식이 포착하지 못함. https://doi.org/10.1002/batt.202500845 ; https://doi.org/10.1002/ente.202100013 | 성분별 역방향 수지/상평형 필요. 응축을 0으로 잘라내는 기본 모델은 적용불가를 기록. |
| 조건부 | 진공, IR/유도가열 혼합 방식, 비정상적인 폭방향 편차. https://doi.org/10.1002/ente.202402182 ; https://doi.org/10.1002/ente.202000889 | 별도 열경계·구역별 모델과 재검증. 폭 평균만으로 국소 최악치 보증 금지. |

**안전상의 범위**: NMP 설비의 환기·배기·회수 및 작업자 노출/점화 위험은 독립 안전공학 사양과 해당 관할 규정의 영역이다. 본 공정 모델의 잔류량 예측은 안전 제어기나 승인된 운전 범위를 대신하지 않는다. EPA의 2020 NMP 위험 평가 원문: https://www.epa.gov/sites/default/files/2020-12/documents/1_risk_evaluation_for_n-methylpyrrolidone_nmp_casrn_872-50-4.pdf

## 4. (d) 공개 실측 건조곡선, 원자료 위치 및 불확도

여기서 요구한 데이터는 축방향 $x$별 잔류 용매 질량 또는 건량비의 **직접 측정값**이다. 시간에 따른 정지 샘플 중량곡선, 웹 입·출구 센서 쌍, 건조온도 분포, 센서 지표 및 모델로 계산한 용매 분포를 동일 증거로 분류하지 않는다.

| 자료(저자·연도·매체) | 공개 원표/그림 위치 및 계측 | 증거 적합성 및 결손 |
|---|---|---|
| Mohacsi, Ly, Hohlweck, Scharfer, Schabel (2025), European Physical Journal Special Topics 234, 3099–3108 | §2.1/2.3, Eq. (4), Fig. 6. Coatema Basecoater 2구역 실제 롤투롤; 출구에서 두께센서 및 쿠폰 질량을 측정하고 추가 완전 건조 전후 차이로 용매량 추정. Fig. 6의 면적질량·두께·공극률, 초기 면적질량 141 g/m², 점당 3회 반복. 슬러리 고형분 43 wt%, 물 57 wt%. https://link.springer.com/article/10.1140/epjs/s11734-025-01649-1 | 가장 가까운 직접 중량 기반 준프로파일. 여러 실제 축위치에 센서를 놓은 것이 아니라 건조 조건을 달리해 출구에서 단계 상태를 재현. 좌표별 동일 웹 조각의 원시 질량표/완전한 시간-온도-유량 로그/저울 확장불확도 not found. Fig. 6을 고정 운전의 실제 축방향 프로파일이라고 부르지 않는다. |
| Kumberg 등 (2021), Energy Technology 9, 2100013 | Fig. 4, 9, Table 2, 3, 5, 6; 정지 샘플의 시간별 면적질량·용매량·온도 측정. 4개 두께, 반복 3회 이상; 그림은 가시성을 위해 일부 점 생략. https://publikationen.bibliothek.kit.edu/1000131339/109150617 | 수계 전극의 감률 검증에 유용. 실제 웹의 축방향 측정은 아님. 원시 시계열 CSV 및 잔류량에 대한 전체 계측불확도 not found. |
| Bryntesen 등 (2023), Batteries 9, 96 | Fig. 2 장비, Fig. 4 대표 중량 기반 NMP 건조곡선, Table 5 항률·임계값과 SD, Table 3 전극 도포량/두께. https://doi.org/10.3390/batteries9020096 | NMP의 직접 정지 시료 데이터. 모든 조건의 원시 감률 시계열, 건조기 내 x별 측정, 교정성적서 not found. |
| Román-Ramírez, Apachitei, Faraji-Niri, Lain, Widanage, Marco (2022; 온라인 2021), Data in Brief 40, 107720 | Supplementary material mmc1.zip → Operating variables and responses.xlsx → Factors and levels, Design matrix and Responses, Standard deviations; Megtech and Mesys recordings 폴더. 12 DoE+3 validation runs. 실제 Megtec 파일럿 코터·건조기 설정/입·출구 질량. https://pmc.ncbi.nlm.nih.gov/articles/PMC8703052/ ; 공개 논문 https://wrap.warwick.ac.uk/id/eprint/161305/1/WRAP-Experimental-data-cathodes-convective-dryer-pilot-plant-charge-discharge-capacities-half-coin-cells-2021.pdf | 공개 보충파일 위치 확인, ZIP 내부 직접 열람 not found. 실제 웹의 젖은/마른 센서 기록이 있으나 자료의 센서 위치 좌표는 폭 방향 기록/시간을 포함하므로 건조기 중간 x별 잔류 NMP 곡선으로 사용 불가. 5–12번 wet 원시기록은 오류로 화면값 대체. 기기 불확도와 잔류 성분별 직접 검증 not found. |
| von Horstig 등 (2026), Batteries & Supercaps 9(5) | Table 1–3, Fig. 3–4 필름 온도 실측과 계산, Fig. 5 배기 노점·평균 건조율, supporting information S1–S4 참조. Mathis와 Kroenert 각 6 m, 2 m/min. https://publikationen.bibliothek.kit.edu/1000192767/180046163 | 실제 축을 따라 온도 측정. 용매량은 온도에 의한 건조완료 추정 및 모델 계산. 잔류용매 직접 다점 정량 프로파일 not found. 보충파일 별도 원시 시계열 확인 not found. |
| von Horstig 등(2025), Energy Technology, DOI 10.1002/ente.202402182 | §2.4 및 Fig. 3, 6 m Mathis 파일럿, IR pyrometer 18개, 1 Hz 기록에서 60회 평균·SD, 위치-시간 환산, 로지스틱 inflection 기반 건조종료. https://doi.org/10.1002/ente.202402182 | 평균 증발속도의 대리 지표. 위치별 NMP 직접 질량, 전체 온도 교정불확도 not found. |
| Shimadzu (2024), application note 01-00738-EN | Fig. 7–8 서로 다른 건조 공정의 5개 NCM 양극 GC 비교. https://www.shimadzu.com/an/sites/shimadzu.com.an/files/pim/pim_document_file/applications/application_note/24537/an_01-00738-en.pdf | 건조 공정별 잔류 성분 비교이지 웹 축방향 프로파일은 아니다. 대응 온도·풍량 이력 및 원시표 not found. |

Román-Ramírez 자료의 운전 범위: 웹 0.5–1.5 m/min, 공기 온도 85–110°C, 풍속 5–15 m/s, comma bar gap 80–140 µm, coating ratio 110–150%. 이는 DoE의 입력 범위이지 모델 검증 완료 범위가 아니다. 보충 데이터 설명에서 집전체 차감 단위에 물리적으로 의심스러운 표기가 있어 원시 파일과 장비 기준 면적을 확인하기 전 그 수치를 사용하지 않는다. 데이터 처리에는 결측 및 이상치 대체가 포함되어 있으므로 원시값을 재검사하고 교정 플래그가 없는 대체 관측값을 독립 정답으로 사용하지 않는다.
https://doi.org/10.1016/j.dib.2021.107720
https://pmc.ncbi.nlm.nih.gov/articles/PMC8703052/

### 4.1 불확도: 수치가 확인된 것과 확인되지 않은 것

- von Horstig 등(2026) §2.1.2: 이동 type-K 열전대 tolerance class 1 및 1 Hz 기록, Mathis 18개 IR 측정점과 180 s 체류에서 공간 기준 평균 0.1 Hz 상당. 구간 온도 요동·배기 노점 측정의 수분 단위 응답시간 문제를 보고한다. 각 온도센서 및 잔류 질량의 합성 불확도, 모든 원시 채널의 교정기록은 **not found**. https://doi.org/10.1002/batt.202500845
- Kumberg 등(2021) Table 3의 반복/위치 SD, Bryntesen 등(2023) Table 5의 건조율 SD는 관측된 산포이며 저울의 절대불확도는 아니다. https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.3390/batteries9020096
- Zhang & Shang (2024), Agilent 5994-7677EN, Table 3: 4 µg/g spike, 6반복에서 피크면적 RSD가 음극 type 1에서 2.16%, 양극 type 1에서 3.81%; 20 및 200 µg/g에서 1.5% 미만. Table 4의 음극 평균 MDL 0.025 µg/g 및 LOQ 0.081 µg/g. 양극 별도 MDL/LOQ는 저자가 측정하지 않았다. Table 5에서는 양극 두 종류의 헤드스페이스 결과가 액상 추출 결과의 각각 77%, 65%였다. 이 제조사 실험은 분석 반복성과 회수 편향의 구별에 유용하지만 실제 생산라인 측정불확도의 증거가 아니다. https://www.agilent.com/cs/library/applications/an-residual-nmp-lithium-ion-battery-electrodes-5994-7677en-agilent.pdf

[제안/계측 계약] 독립적인 표준불확도 $u_w,u_d$ [kg]로 wet, dry 쿠폰 질량을 얻고 면적불확도 $u_A$ [m²]를 별도 측정한다. 질량차 $s=(M_w-M_d)/A$에서, 면적이 질량과 독립이라 가정하면
$$u_s^2=\frac{u_w^2+u_d^2-2\operatorname{cov}(M_w,M_d)}{A^2}+\left(\frac{s u_A}{A}\right)^2.$$
같은 저울의 tare/교정 상관성, 운반 중 증발/흡수 편향, 완전 건조 가정의 오차, NMP 추출 회수율 및 blank를 추가한다. $r=1000bs$이면 폭과 부하가 독립일 때
$$u_r=1000\sqrt{b^2u_s^2+s^2u_b^2}$$
[g/m]. 상관성이 있으면 공분산 항을 더한다. expanded uncertainty $U=k_{\rm cov}u_r$에서 coverage factor $k_{\rm cov}$와 선택한 coverage probability를 기록한다. 측정불확도 원칙과 적합판정: JCGM 100:2008(GUM), JCGM 106:2012.
https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf
https://www.bipm.org/en/doi/10.59161/JCGM106-2012

## 5. (e) 홀드아웃 검증 설계 — 정답을 본 뒤 허용오차를 고치지 않는다

### 5.1 문헌 재현 후보와 독립 검증의 구별

[제안] 공개 수계 음극 건조곡선의 두께 외삽 시험은 Kumberg 등(2021) Fig. 4/9의 m1–m3으로 교정하고 m4를 검증용으로 분리한다. m4의 조건은 278±10 g/m² 고형분, 두께 299±16 µm, 공극률 0.562, 80°C 공기 및 50°C 하부 열판, 90×90 mm 코팅. $t=0$의 실제 용매량, 시간별 공기 노점, 독립적인 m4의 열전달계수 및 모든 원시 시계열은 완전히 확인되지 않았으므로 **not found**. 초기 슬러리 고형분 및 입력 경계는 원문 실험 기록과 별도 확인하고 없으면 데이터 부족 상태로 둔다. 특히 Table 5의 m4 $h$는 초기 건조곡선으로부터 역산한 값이므로 독립 입력으로 쓰면 검증 목표를 누설한다. 명목 장비 특성치와 직접 측정 $h$를 우선하고, 출력 기반 추정치를 사용했다면 조건부 재현시험으로만 분류한다. 예측량: $s(t)$ [g/m²], $T_f(t)$ [K], 평형 기준 99% 제거시간 [s]. Table 6의 실측 종료시간이 이미 본 보고서에 공개되었으므로 이 후보는 새로운 실행기의 고정 회귀시험에는 유용하나 연구자 자신이 정답을 전혀 보지 않은 독립 블라인드 검증이라고 주장할 수 없다.
https://publikationen.bibliothek.kit.edu/1000131339/109150617

NMP 파일럿 데이터의 추가 출구검증 후보: Román-Ramírez 등(2022) 보충자료에서 원저자들이 구분한 3개 validation runs 전부를 holdout으로 잠그고 12 DoE runs만 사용한다. 코팅 폭, 각 구역 길이, 설정 및 실측 유량·온도, 슬러리 고형분과 wet loading, 입·출구 위치 정합 자료가 있어야 한다. 응답 sheet의 validation 행의 정확한 입력값/잔류 성분 분석값, 원시 ZIP의 직접 확인은 **not found**. 따라서 본 조사에서는 데이터를 실행하지 않았다. 출구 dry loading 차이는 제거량을 확인하는 데 유용하지만 독립적으로 정한 dry-solid loading 없이는 최종 잔류 NMP를 입증하지 못한다.
https://doi.org/10.1016/j.dib.2021.107720

### 5.2 신규 실제 라인 홀드아웃: M108-H1 사전 등록안

다음은 **실험 설계 제안**이지 문헌의 특정 성능값 또는 시험 결과가 아니다. 입력의 실현 가능성을 보여주는 장비 조건은 von Horstig 등(2026) Table 1–3, 중량 기반 단계측정은 Mohacsi 등(2025), 분석법은 ASTM E203 및 GUM을 참조한다. 물계 한 레시피를 먼저 검증하고 NMP 양극은 별도 레시피의 M108-H2로 분리한다.
https://doi.org/10.1002/batt.202500845
https://doi.org/10.1140/epjs/s11734-025-01649-1
https://store.astm.org/e0203-24.html
https://www.bipm.org/en/doi/10.59161/JCGM106-2012

| 사전 등록 항목 | M108-H1 수계 음극의 구체적 계약 |
|---|---|
| 검증 시료 | Mathis와 같은 6 m, 6개 1 m 구역, 단면 graphite/CMC/SBR계, 폭 0.12 m, 50 wt% 고형분, 목표 dry solids 105 g/m²(따라서 목표 wet 210 g/m²). 실제 입구 실측값과 불확도로 대체한다. 위 숫자는 논문 Table 1–2의 조건을 참조한 실험 목표, 실제 시험값 아님. |
| 독립성 | 별도 슬러리 배치 및 생산일을 선택. 교정 실험은 다른 배치와 구역 조건으로 수행. 동일 센서의 인접 타임스탬프를 랜덤 행 분할하지 않는다. 홀드아웃 온도/잔류 정답은 검증 담당자가 보관. |
| 입력 이력 | 웹 2 m/min 일정(30 s/1 m 구역, 총 180 s). 구역 1–2 목표 40°C/1500 rpm; 구역 3–4 목표 60°C/2500 rpm; 구역 5–6 목표 40°C/1500 rpm. 각 실제 건조공기 온도·유속/풍량·압력·유입 및 구역/배기 노점·웹 속도·하부 경계를 1 s 간격 이상으로 기록할 계획. 이 조합은 본 보고서가 새로 정한 이력이며 문헌에서 이 조합으로 검증했다는 뜻 아님. |
| 추가 입력 | 입구 필름 온도 목표 25°C, 공급 노점 목표 7.7°C, 명목 배기 220 m³/h/구역, 구리박 명목 10 µm. 모든 목표는 실제 계측 이력으로 바꿔 입력하고 경계·운전범위 승인 후 실행. 논문 내 Mathis 200/220 불일치는 사전에 직접 유량 측정으로 해결. |
| 독립 계수 | 유속별 dry dummy 열유속/표면 온도 또는 알려진 참조 증발체로 $h,k_g$ 특성화. 교정 배치의 용매곡선으로 $X_c,X_e$ 및 감률계수 추정. 홀드아웃의 중량·출구 잔류량·필름온도를 계수 적합에 사용하지 않음. |
| 측정 위치 | $x=0,1,2,3,4,5,6$ m(웹 일정 속도 기준 0–180 s). 가능한 경우 각 구역에 샘플 취출부/검증된 in-line 용매센서 설치. 불가능하면 동등한 운전조건에서 동일 코팅 레시피의 독립 반복을 구간별 중단·밀봉하여 채취하고 중단 영향 기록. 위치/시간·폭좌표 정합. |
| 정답 | 각 x에서 질량차에 의한 $s(x)$ [g/m²]와 KF로 정량한 물질별 잔류량. 출구 물의 ppm dry-coating 기준과 g/m. 비교를 위해 위치별 온도도 기록. 초기/출구 모두 고형분과 집전체 차감 명시. |
| 측정 반복 | 예시 사전 설계로 독립 코팅 실행 3회 이상 및 각 지점 폭방향 반복 쿠폰을 취한다. 실제 표본수는 사전 정밀도/검정력 계획으로 정하고 결과를 본 뒤 변경하지 않는다. |
| 예측 제출 | 전체 입력 로그와 교정 계수의 버전/hash를 고정하고, $r(x),s(x),T_f(x),R_{\rm removed}$와 예측구간을 정답 공개 전에 파일로 저장. 시간 스텝/보간/결측/LOQ 처리도 고정. |
| 현재 상태 | 새로운 현장 홀드아웃의 관측값, 실제 입력 이력, 예측오차, 제품 합격 기준: not found. 실험 미실행. |

만약 모델이 실제 구역 변화에 대응하지 못해 $h,k_g$를 각 구간별로 홀드아웃 결과에서 다시 조정해야 한다면 해당 시험은 실패 또는 교정 시험으로 재분류한다. 센서와 장비를 바꿀 때마다 별도 홀드아웃을 잠근다.

### 5.3 오차와 판정 기준

[정의/제안] 정답 $r_i$와 고정 예측 $\hat r_i$의 단위는 g/m이고, $e_i=\hat r_i-r_i$ [g/m] (양수는 잔류량 과대예측). N개 사전 지정 관측 지점에 대해
$$\mathrm{MAE}=\frac1N\sum_i |e_i|,\quad
\mathrm{RMSE}=\sqrt{\frac1N\sum_i e_i^2},\quad
\mathrm{Bias}=\frac1N\sum_i e_i.$$
$$e_{\rm exit}=\hat r(L)-r(L),\quad e_R=\hat R_{\rm removed}-R_{\rm removed}.$$
가변 입력에서 불확도가 다른 점은 필요하면 가중 RMSE $\sqrt{\sum_i w_i e_i^2/\sum_i w_i}$를 보조로 사용한다. $w_i=1/u_i^2$ [m²/g²]를 쓸 경우 0에 대한 하한과 계산 규칙을 사전 고정. 정답에 가까운 0 때문에 상대오차가 무한대로 발산하는 문제를 피하려고 주요 지표를 절대 질량 단위로 정의한다. 구간 프로파일과 출구 품질을 따로 본다. 종료시간을 비교할 경우 $X(t)-X_e\le0.01(X_0-X_e)$의 최초 교차 시각으로 정의하면 Kumberg의 99% 평형 기준과 비교 가능하다. 관측 마지막까지 교차하지 않으면 시간 검열로 보고하고 종료값을 억지 대입하지 않는다.
https://doi.org/10.1002/ente.202100013
https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf

[제안] 허용오차는 데이터 정답을 보기 전에 다음 절차로 결정한다. (i) 생산용 출구 잔류 상한 $r_{\rm spec}$ [g/m]과 레시피 목표/경보점의 차이 $G$ [g/m]를 공정·품질 책임자가 정한다. (ii) 모델의 의사결정에 허용 가능한 오차 $\delta_{\rm app}$를 그 차이의 일부로 할당하고 프로파일 허용오차 $\delta_{\rm prof}$는 제어/회수 용도에 요구되는 분해능을 별도로 반영한다. (iii) 교정 단계에서 얻은 측정 및 입력 예측 불확도로 시험이 그 차이를 구별할 수 있는지 확인한다. (iv) 원시 정답 공개 전에 서명·버전 고정한다.

예시(연구용 가상 수치, 합격규격 아님): 공정 책임자가 출구 목표와 한계 사이 0.20 g/m의 관리 여유를 제공하는 경우, 절반을 모델 오차 예산에 배정하여 $\delta_{\rm app}=0.10$ g/m로 잠글 수 있다. 측정과 입력 불확도의 합성 확장불확도 $U_{\rm cmp}$가 0.04 g/m로 사전에 결정되었다면 보수적인 절대오차 판정은 $|e_{\rm exit}|+U_{\rm cmp}\le0.10$ g/m이다. $U_{\rm cmp}$가 지나치게 커지면 허용오차를 사후 확대하지 말고 판정불능/계측 개선으로 처리한다. 위 0.20/0.10/0.04는 실제 논문이나 배터리 제품 규격에서 확인한 숫자가 아니라 절차 설명용 가정. 적합성 판정과 불확도 원칙은 JCGM 106:2012.
https://www.bipm.org/en/doi/10.59161/JCGM106-2012

측정한 정답이 LOQ 미만이면 0으로 바꾸어 RMSE를 과도하게 낮추지 않는다. 예측값이 허용되는 검열 구간 내인지 판정하고, 별도로 검열 점 개수와 LOQ를 기록한다. 반복별 부호 있는 출구 오차/최악값과 독립 배치 단위의 불확도, 질량수지 잔차를 함께 보고한다. 실제 M108의 허용오차 수치, held-out 결과 및 validation PASS: **not found**.

## 6. 이산시간 시뮬레이터 구현 계약

### 6.1 상태, 입력, 출력

[제안] 공장 부품/웹 조각의 최소 상태는 {material_id, solvent_id, coated_width, dry_mass_per_area, solvent_mass_per_area, film_temperature, material_position, regime, cumulative_evaporated_mass, boundary_history_id}다. MDF 사용시 dry_layer_depth, dry_thickness, porosity, equilibrium_loading, coefficient_version을 추가. 별도의 구역 상태에는 air_temperature, gas_solvent_fraction, dry_air_mass, recirculation, exhaust, utility_meter를 둔다. 각 입력마다 SI 단위, 계측 위치, 유효 범위, 품질 플래그, 교정 시각, 출처 URL을 저장한다. 물질수지 및 전달 구성의 근거:
https://doi.org/10.1002/ente.202100013
https://doi.org/10.1002/batt.202500845

| 출력 | 단위 | 용도 |
|---|---|---|
| solvent_removed_per_m, solvent_remaining_per_m | g/m web | 공정 변환/원가·배기 장부 |
| remaining_solvent_areal | g/m² coated face | 실험·인라인 계측 비교 |
| residual_solvent_dry_basis | mg/kg dry coating | 최종 성분 규격(시험방법 포함) |
| drying_energy_to_web, metered_energy | J/m 또는 kWh/m | 부품열·설비유틸리티 분리 |
| evaporation_rate | kg/(m² s) | 건조구간 관리 및 배기 질량수지 |
| regime, evidence_status | enum | CRP/FRP/OUT_OF_DOMAIN/UNVALIDATED |
| t_dry, x_dry | s, m | 명시한 건조종료 정의의 교차값 |

### 6.2 틱 내 적분

아래는 구현 의사코드(모델 A에 한함). 시간 경계에서 멈추지 않고 구역을 한 번에 넘어가거나, 감률을 임계점 이전부터 적용하거나, 웹 정지 시 건조도 정지시키는 오류를 방지한다.

    for web_piece in pieces:
        remaining_time = tick_duration
        while remaining_time > 0:
            dt = min(remaining_time, time_to_next_zone_or_input_change,
                     internal_integrator_step)
            bc = measured_or_declared_boundary(piece.position, time)
            check_recipe_and_boundary_domain(bc, piece)
            old_s = piece.solvent_mass_per_area
            # coupled temperature/evaporation calculation:
            # either solve dynamic energy balance with conservative substeps
            # or use calibrated quasi-steady surface temperature
            Jc, Xe, Xc = rates_and_equilibrium(bc, piece)
            new_s = exact_piecewise_crp_frp(old_s, Jc, Xe, Xc, dt)
            # clamp only removal model's numerical overshoot;
            # actual condensation is a distinct regime, not silent zero
            removed = coated_area(piece) * (old_s - new_s)
            piece.solvent_mass_per_area = new_s
            piece.cumulative_evaporated_mass += removed
            zone.solvent_vapor_source += removed
            piece.position += integrate_web_speed(dt)
            remaining_time -= dt

열경계와 기상 용매농도는 실제 동시 변화하므로 위의 exact_piecewise 함수는 해당 substep에서 고정된 계수의 해일 뿐이다. 동적 $T_f,Y$ 결합의 수렴 여부는 별도로 확인한다. 웹 속도 0일 때 구역 통과시간은 무한대로 처리하고 해당 장소에서 계속 열·물질전달을 계산한다. 유입/배출되는 조각의 면적과 용매질량이 장부에 한 번만 반영되어야 한다. 모델 B는 동일한 수지에 직렬저항 유속을 넣고 보존형 수치적분으로 대체한다. 스텝 크기를 줄여 예측이 사전 정한 수치오차 예산에 수렴하는지 평가한다. 근거 물리식 및 직접 수치 유도: §2; https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1002/batt.202500845

### 6.3 최소 시험 항목(채택 조건)

| 시험 | 사전 기대/판정 |
|---|---|
| 단면/양면/미도포 | $b$와 코팅면 수에 정확히 비례하는 질량, 미도포 면은 용매 0 |
| 항률/감률 analytic test | §2.3의 해와 비교; 틱이 임계점을 가로질러도 질량과 시간이 보존 |
| zero input/정지 | 초기 용매 0에서 제거량 0; 웹 정지해도 구역 내 열전달 진행 |
| 질량 보존 | 입구 용매 = 출구 잔류 + 배기/회수 순증가 + 구역/재고 상태 증가. 시스템 경계에 따라 유입 기상 용매도 포함 |
| 변동 유틸리티 | 온도·팬·습도 이력을 바꾸면 구역 상태와 제품 상태 양쪽에 반영; 미지 경계는 검증값을 만들지 않음 |
| 시간 수렴 | 내부 스텝 반감으로 출구 잔류 및 제거량 변화가 수치오차 예산 이내 |
| 저장/복원 | 웹 위치, 열/용매 상태, 구역 공기 상태, 누적 장부 및 외부 입력 시간 인덱스가 동일하게 복원 |
| 물리 영역 이탈 | 응축, 미지원 복수 용매, 고형분 손실, 비정상 두께에 명시적 플래그; 모델이 조용히 그럴듯한 값 반환 금지 |
| 교정/독립 검증 | 교정과 홀드아웃 분리, 결과 및 사전 허용오차 공개. 현재 시험 결과는 not found |

위 시험은 구현 및 검증 제안이다. 보존 근거는 Kumberg와 von Horstig, 불확도 기준은 JCGM 문서에 있다.
https://publikationen.bibliothek.kit.edu/1000127917/104586046
https://publikationen.bibliothek.kit.edu/1000192767/180046163
https://www.bipm.org/en/doi/10.59161/JCGM106-2012

## 7. 문헌 증거의 품질과 최종 판정

| 근거 항목 | 현 시점 |
|---|---|
| 일반 CRP/FRP 및 보존식 | 채택 가능 |
| 수계 graphite 전극, 두께별 실측과 MDF 비교 | 논문 표/그림 확인. 동일 조성·경계에서 재현시험 가능 |
| NMP 양극 항률 속도와 임계 부하 | 4개 조건의 직접 실험 표 확인. 감률계수 범위는 not found |
| 파일럿 장비별 풍량-열전달 관계 | 회귀식 확인. 독립 제품 잔류 검증 아님 |
| 물계 롤투롤 준프로파일 | 직접 중량 기반, 출구 조건 변경 실험. 동일 축방향 이력 아님 |
| 실제 이동 웹의 위치별 잔류용매 직접 실측 원시표·동시 입력·전체 불확도 | not found |
| NMP 전극 전용 보편적 잔류 상한·독립 내부계수 범위 | not found |
| 홀드아웃 실험 데이터의 독립 판정 | not found, 미실행 |

범용 공정 라이브러리에는 모델의 상태와 수식을 먼저 등록하되 조성/장비별 계수 레지스트리와 관측값 계약을 분리한다. 모델을 운영 가능한 형태로 구현하는 것과 물리 정확도를 독립 입증하는 것을 서로 다른 상태로 관리해야 한다.

## 8. 권고사항 → 근거 URL 대응표(최종)

| ID | 권고 | 증거·출처 URL |
|---|---|---|
| R1 | 건량/습량 분모 구별, 용매 g/m²→g/m의 실제 코팅폭 환산 | Bryntesen 등(2023) Eq. 1: https://doi.org/10.3390/batteries9020096 ; von Horstig 등(2026) Eq. 1, 15–16: https://publikationen.bibliothek.kit.edu/1000192767/180046163 |
| R2 | 입구/출구 실측 wet/dry loading, 소재 위치·웹 속도 정합 | Román-Ramírez 등(2022): https://doi.org/10.1016/j.dib.2021.107720 ; von Horstig 등(2025): https://doi.org/10.1002/ente.202402182 |
| R3 | 항률-선형 감률을 첫 모델로, 평형 잔량/임계량 별도 식별 | Mujumdar 건조 원리: https://arunmujumdar.com/wp-content/uploads/2020/03/Industrial-drying-Principle-and-Practice-.pdf ; Bryntesen 등: https://doi.org/10.3390/batteries9020096 |
| R4 | 두꺼운 전극에서 직렬저항 MDF로 승격; 선형식 적용범위 제한 | Kumberg 등(2021), Fig. 4, 9, Table 3, 5, 6: https://publikationen.bibliothek.kit.edu/1000131339/109150617 |
| R5 | 필름 온도와 증발잠열을 실제 공급열에 연성 | Kumberg 등(2021): https://publikationen.bibliothek.kit.edu/1000127917/104586046 ; Susarla 등(2018): https://doi.org/10.1016/j.jpowsour.2018.01.007 |
| R6 | 장비마다 풍량/풍속/$h,k_g$ 특성화, 실제 온도와 노점 사용 | ISO 3966:2025: https://www.iso.org/standard/86000.html ; von Horstig 등(2026), Table 3: https://doi.org/10.1002/batt.202500845 |
| R7 | 기체 확산·액상 확산·바인더 확산 계수 분리; 수계와 NMP 독립 레지스트리 | Massman(1998): https://doi.org/10.1016/S1352-2310(97)00391-9 ; Renganathan 등(2022): https://doi.org/10.1080/07373937.2021.1929292 ; Font 등(2018): https://doi.org/10.1016/j.jpowsour.2018.04.097 |
| R8 | 고형분/휘발분, 수분 KF, NMP 성분 GC 및 회수율 검증 | ASTM D2369-24: https://store.astm.org/standards/d2369 ; ASTM E203-24: https://store.astm.org/e0203-24.html ; Zhang & Shang(2024): https://www.agilent.com/cs/library/applications/an-residual-nmp-lithium-ion-battery-electrodes-5994-7677en-agilent.pdf |
| R9 | 공개 직접 중량 곡선을 사용하되 대리 온도·계산 용매량을 실측 잔류 프로파일로 취급하지 않음 | Mohacsi 등(2025), Fig. 6: https://doi.org/10.1140/epjs/s11734-025-01649-1 ; von Horstig 등(2026), Fig. 3–5: https://publikationen.bibliothek.kit.edu/1000192767/180046163 ; Kumberg 등 Fig. 4: https://doi.org/10.1002/ente.202100013 |
| R10 | 실제 파일럿 입·출구 데이터와 원자료 결측 플래그 보존 | Román-Ramírez 등 공개 보충파일: https://pmc.ncbi.nlm.nih.gov/articles/PMC8703052/ ; https://doi.org/10.1016/j.dib.2021.107720 |
| R11 | 사전 허용오차, 측정 불확도, 별도 배치 홀드아웃; 근거 미충족 시 판정불능 | JCGM 100:2008: https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf ; JCGM 106:2012: https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| R12 | 잔류량·접착력·균열·안전 별도 판정; 장비 범위 밖 외삽 금지 | Font 등(2018): https://doi.org/10.1016/j.jpowsour.2018.04.097 ; Bryntesen 등(2023): https://doi.org/10.3390/batteries9020096 ; EPA NMP risk evaluation(2020): https://www.epa.gov/sites/default/files/2020-12/documents/1_risk_evaluation_for_n-methylpyrrolidone_nmp_casrn_872-50-4.pdf |
