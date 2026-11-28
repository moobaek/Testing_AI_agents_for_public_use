---
id: M119-webgpt-critic
question_id: M119
domain: manufacturing-processes
source: webgpt-critic
title: 갠트리 동시축 이동과 정착 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_GANTRY 행의 공정 모델·실측 연결 한계
---
# M119 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M119 비판적 연구 보고서 — 갠트리 목표 위치 정착시간 모델이 실패하는 조건

조사일: 2026-11-29. 대상: 배터리, 금속가공, 코팅, 조립 및 핸들링 공정의 직교 갠트리. 시각: 반대 증거, 실패 사례, 숨은 가정, 반대 결론이 성립하는 조건. 딥리서치 미사용.

선행 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M119/webgpt.md (master, GitHub 플러그인으로 읽음). 선행 원문은 이미 운동학+모달 ODE+공차 유지 판정, ISO 9283, Ruckig, Park의 기판 로봇, Han의 HIL, Li의 추종 시험, RoboLoc-G, 독립 시험 H1을 다룬다. 여기서는 이를 재서술하지 않고 그 권고가 틀릴 조건을 시험한다. 아래 신규 증거는 가급적 기존 출처 목록에 없던 자료로 선정했다. 표준 정의를 대비하는 데 필요한 경우만 기존 출처를 다시 사용한다.

## 0. 판정 요약

**채택은 조건부.** 단일 2차 구조진동 모델을 구현하는 것에는 반대하지 않지만, 그 모델로 장비가 언제 실제 부품을 다음 공정으로 넘길 수 있는지 보편적으로 판정하는 것에는 반대한다. 물리적으로 타당한 국소 모델과 검증된 공정 완료 예측은 다른 수준이다.

- [직접 갠트리 실험] Gorniak(2010)의 T형 정밀 스테이지에서 횡방향 위치를 바꾸면 하나의 공진은 318–364 Hz로 이동했고, 저주파 모델은 100 Hz 밖의 모드를 설명하지 못했다. 설계 정강성 목표도 달성하지 못했다. 따라서 선행 보고서의 약 5–15 Hz 사례를 일반 갠트리 범위로 읽어서는 안 된다. https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content
- [직접 Cartesian 기계 실험] Bearee, Barre & Hautier(2005)는 특정 1 m 이동에서 세 가지 저크 제어 궤적이 사실상 같은 잔류진동을 보였고, 모두 이동 명령 종료가 느려졌다. 주파수 추정이 틀렸을 때의 취약성도 비교했다. 가장 부드러운 명령, 가장 빠른 축, 가장 낮은 최대 가속도라는 단일 기준은 정착시간 최적화와 동의어가 아니다. https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf
- [인접 장비의 직접 반례] Tanaka, Oiwa & Syamsul(2018)의 구름 가이드 위치결정 실험에서는 연속 마찰 저감이 오히려 정지 정착시간을 악화시켰다. Reinhard 등(2022)의 139 kg 검출기 이송에서는 모터를 끄고 브레이크를 걸어도 위치가 순간적으로 변했고, 진동 잡음이 뚜렷하게 감소하지 않았다. https://doi.org/10.1016/j.precisioneng.2017.09.007 ; https://journals.iucr.org/s/issues/2022/04/00/tv5029/
- [지표의 증거 불일치] Liu 등(2026)의 XY 갠트리 비교는 진동 가속도 개선을 보고하지만, 그 결과가 목표 기준 변위 공차 및 방출 시간까지 개선했다는 독립 검증은 아니다. https://journals.sagepub.com/doi/10.1177/17298806261431130
- [공백] 공작물 실좌표, 알려진 하중/스팬/CG, 실제 동기축 입력 이력, 독립 식별 계수, 교정 불확도와 여러 조건의 반복 시험 원시 시간열을 동시에 공개한 정밀 갠트리 데이터셋: **not found**. 특정 공개 실험을 다른 공장에서 독립 재현한 연구 또는 출판된 재현 실패율: **not found**. 반례가 있다는 사실을 전체 모델의 보편적 실패율로 해석하지 않는다.

판정 수준: 확립(수학·정의), 실험에서 확인(특정 장비), 인접 장비의 간접 반례, 공학 관행/제안, 미확립을 분리한다. 대상은 기본적으로 파지된 고체 부품의 점대점 직교 이송이다. 매달린 크레인, 회전 관절 로봇, 미세 위치결정기는 비교군이지 동일 장비가 아니다. 시뮬레이터의 물리 검증은 실제 PLC 안전 승인을 대체하지 않는다.

## 1. (a) 공정 경계: 실제 관측하지 않은 것을 완료라고 부르는 오류

### 1.1 위치·시간의 서로 다른 정의

공정 경계를 파지 확인 시각 t0부터 다음 공정에 부품을 넘길 수 있는 시각 tr까지로 설정하되 다음 시각을 별개로 기록한다(본 보고서의 모델 계약).

| 사건 | 의미 | 그 사건만으로 완료 처리할 때 놓치는 현상 |
|---|---|---|
| tm | 마지막 축의 실제 실행 참조 궤적 종료 | 진동, 서보 오차, 성형 지연 |
| ti | 제어기 in-position 신호 | 모터 좌표와 부품 좌표 불일치, 대역 설정 차이 |
| tb | 그리퍼/브레이크/서보 상태 전환 | 새로운 충격, 변위 점프, 접촉 상태 변화 |
| ts | 공정 목표에 대한 실제 기준점의 지속 정착 | 계측 노이즈, 늦은 재이탈 |
| tr | 공정별 유지시간 및 별도 인터록을 만족한 방출 | 해제 후 자세 이동이 있는 경우 다음 공정 경계 재정의 필요 |

근거: Bearee 등(2005) Fig.2–3의 구동 전후 유연성 구분 및 Reinhard 등(2022) Fig.9–10의 상태 전환 실측. https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf ; https://journals.iucr.org/s/issues/2022/04/00/tv5029/

[확립된 기하학에서 유도] 부품의 기준점 위치 p, 목표 p*, 캐리지 위치 q, 회전행렬 R, 캐리지로부터 기준점까지의 벡터 r, 구조 변위 d, 미끄럼 u라 두면

$$
\mathbf p=\mathbf q+R\mathbf r+\mathbf d+\mathbf u,\qquad
\mathbf e=\mathbf p-\mathbf p^*.
$$

p,q,r,d,u,e는 [m], R은 무차원 3×3 회전행렬이다. 작은 회전 변화 δθ [rad]에 대해 δp≈δq+δθ×r_world+δd+δu. 따라서 캐리지 엔코더 오차가 0이어도 끝단 오차가 0일 필요가 없다. 예시(계산값): 기준점이 회전 중심에서 0.4 m 떨어져 있고 해당 방향 회전이 0.5 mrad면 변위는 약 0.2 mm다. 두 값은 장비 사양이 아니라 가상의 반례 입력이다. 외부 좌표 관측과 Abbe 오차의 실험적 맥락: Gorniak(2010), Ch.5, §5.3; Reinhard 등(2022), §4.3. https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content ; https://journals.iucr.org/s/issues/2022/04/00/tv5029/

ISO 9283:1998 §7.4는 도달 위치 주위의 위치 안정화 지표를 정의한다. 이를 공정 도면이 지정한 절대 목표 공차로 대체하지 않는다. 개별 NC 축의 직접 위치 정확도 시험인 ISO 230-2:2014 역시 공작물 전체의 동적 자세 시험을 대신하지 않는다. 공식 표준: https://www.iso.org/standard/22244.html ; https://www.iso.org/standard/55295.html ; 조항 열람본(기존 원문 참조): https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf

### 1.2 측정 입력 중 특히 빠지기 쉬운 것

| 필드 | 단위와 정의 | 독립 측정·반례 차단 방법 |
|---|---|---|
| mp, mg, mmove, rCG, ICG | kg, m, kg·m²; 부품, 그리퍼, 움직이는 구조 질량, 무게중심, 관성 텐서 | 영점 교정 저울로 분리 측정, CG를 지그/질량특성으로 교차 확인. 질량만 동일한 긴 부품/짧은 부품을 다른 조건으로 분류 |
| L, xh, lz, r | m; 레일 중심거리, 보 위 하중 좌표, Z 돌출, 부품 기준점 오프셋 | CAD와 실제 치수 비교. 작업영역 너비를 레일 스팬으로 치환 금지; 중앙과 양단을 별도 FRF 시험 |
| qi, vi, ai, ji | m, m/s, m/s², m/s³; 실제 축별 이력 | 명령과 양쪽 엔코더, 실제 가속도, 속도/전류 제한 신호, 제어기 버전을 동시 기록. 명령 가속도와 실측 가속도를 다른 열에 보존 |
| εp,i, εθ, H, W | m, rad, s, s; 공정 목표 기준 반폭 공차, 유지시간, 관측시간 | 도면과 후속 공정의 기능 요구에서 먼저 정함. 외부 센서와 시간축 교정. 시험 결과를 보고 공차를 넓히지 않음 |
| Fhold, μs, contactState | N, 무차원, 상태; 파지력 및 정지 마찰 | 흡착압/그립력과 파지 상태를 직접 계측하고 독립 접촉 시험. 재료/표면·오염·그립 방향 별도 |
| Tenv, base motion, controller mode | °C, m 또는 m/s², 상태 | 주변 온도 및 바닥 기준 센서, 서보/브레이크 전환 이벤트. 구조의 느린 드리프트와 외부 가진 분리 |
| Pel(t), F_i(t) | W, N; 공급전력과 실제 축 추진력 | 전력계, 전류-추력 보정, 드라이브 제한/회생 로그. 정착 여부를 전력값 하나로 추정하지 않음 |

표는 설계 제안이다. 위치별 모드·가이드 예압과 강성 변화의 근거: https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content ; 파지 접촉 반례: https://www.mdpi.com/2075-1702/10/10/951 ; 브레이크/환경 반례: https://journals.iucr.org/s/issues/2022/04/00/tv5029/ ; 불확도/공차 판정의 원칙: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

전력 적분 Eel=∫Pel dt [J]는 유틸리티 장부다. 이상 병진에서 F=ma, Pmech=Fv이지만 같은 Eel을 갖는 두 입력이 같은 진동 응답을 만든다는 결론은 나오지 않는다. 아래 §2.2의 가진 위상 식이 이를 보여준다. 제어기의 힘 제한, 포화, 회생, 마찰, 정지 유지전력은 별도 입력/계측이다. 보편적 W→정착시간 변환계수: **not found**.

## 2. (b) 축 동기화·진동 방정식의 실패 경계

### 2.1 이동시간 하한을 정착시간으로 오인

기존 원문의 대칭 사다리꼴 정지-정지 운동에서 축 이동거리 Di [m], 속도 한계 Vi [m/s], 가속도 한계 Ai [m/s²]이면 Ti=2√(Di/Ai) (Di≤Vi²/Ai), 또는 Ti=Di/Vi+Vi/Ai (그 밖). 독립적으로 동시에 움직일 수 있으면 Tkin=max_i Ti는 이상적 최소 운동학 시간이다. 이것은 무한 저크, 무포화, 정지 초기/목표 조건, 제약 독립의 결과다. 기존 원문의 참고 궤적 알고리즘: https://www.roboticsproceedings.org/rss17/p015.html

직선 동기 경로 qref=q0+Δq s(t)에서 s는 무차원이고 축별 |Δqi s̈|≤Ai. 동시에 끝난다고 실제 기계 양단이 물리적으로 동기된 것은 아니다. 가용 추력의 장비 의존 제한을 제안하면

$$
\mathbf F=M(\mathbf q)\ddot{\mathbf q}+\mathbf h(\mathbf q,\dot{\mathbf q})+\mathbf F_{\mathrm{fric}}+\mathbf F_g,\qquad
|F_i|\le F_{i,\max}(v_i,T_{\mathrm{motor}}).
$$

모든 일반화 좌표를 병진으로 둘 때 M [kg], F, h, Ffric, Fg [N], q [m], v [m/s], 가속도 [m/s²]. 회전 좌표에는 대응하는 토크와 관성 단위를 사용한다. h는 속도/자세 의존 관성 결합 등을 포함한다. 이 식은 힘 균형의 공학적 일반화이며 제어기의 실제 추력 한계 지도는 별도 측정해야 한다. 기계 축 결합이 관성력 및 접합 강성을 통해 나타나는 사례: https://doi.org/10.1016/j.ijmachtools.2014.09.003 ; 독립 위치제어의 취약성: https://doi.org/10.1016/j.conengprac.2012.10.010

상한 A만 저장하면 제어기가 적용하는 저크 제한, 가감속 전환 시각, 타축 동작에 의한 포화가 누락된다. 명령-실제 입력 예측은 별도 검증 과제로 취급한다. 동역학이 없는 궤적 생성기만으로 성능 인증하지 않는다.

### 2.2 반례 1: 가속도를 낮추거나 프로파일을 부드럽게 하면 반드시 정착이 빨라지는가?

[확립: 선형 시스템의 직접 유도] 기초 가진 단일 모드에서

$$
\ddot z+2\zeta\omega_n\dot z+\omega_n^2z=-\gamma a(t)
$$

z [m], a [m/s²], ωn=2πfn [rad/s], fn [Hz], ζ 및 γ 무차원. 초기 상태 0, 0≤ζ<1, ωd=ωn√(1−ζ²), α=ζωn이라면 이동 종료 T에서 이후 자유응답의 초기 포락선은

$$
R(T)=\frac{|\gamma|}{\omega_d}
\left|\int_0^T a(\tau)\exp[(-\alpha+i\omega_d)(T-\tau)]\,d\tau\right|.
$$

분자 적분의 단위 m/s, R [m]. i는 허수단위. 초기 진동이 있으면 복소 상태에 그 기여를 더해야 한다. 이 식은 위 ODE의 Green 함수에서 직접 유도하며 특정 논문 수치가 아니다. 관련 원저: Bearee 등(2005)의 Eq.6과 Fig.5–9는 저크 구간 시간 및 주파수에 따라 진동이 달라지는 현상을 분석했다. https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf ; Eloundou 등의 임의 입력 분석 맥락: https://www.sciencedirect.com/science/article/pii/S0005109808001076

반례 계산(가상 장비): ζ=0, γ=1, 가속도 +A를 Ta초, −A를 Ta초 적용하는 정지-정지 삼각형 속도 궤적. D=A Ta², T=2Ta. 위 적분을 닫힌 형태로 계산하면

$$
R=\frac{4A}{\omega_n^2}\sin^2\left(\frac{\omega_n T_a}{2}\right).
$$

| 가정: fn=5 Hz, D=0.04 m | Ta [s] | A [m/s²] | 이동시간 [s] | R [mm], 계산값 |
|---|---:|---:|---:|---:|
| 빠름 | 0.10 | 4.00 | 0.20 | 16.21 |
| 공진 상쇄점 | 0.20 | 1.00 | 0.40 | 0 |
| 더 느림 | 0.25 | 0.64 | 0.50 | 1.30 |

이는 문헌 계수 또는 실제 제어 명령이 아닌 무감쇠·무한저크 반례다. 중간 조건보다 더 느리고 가속도도 낮은 마지막 조건이 오히려 잔류진동을 남긴다. 무감쇠에서 R이 공차보다 크면 지속 정착은 일어나지 않는다. 작은 양의 감쇠 및 유한저크에서는 정확한 영점이 이동/소멸할 수 있지만 모드 위상에 따른 최적점 문제는 남는다. 이 계산을 현장 운전 파라미터로 사용하지 않는다.

[직접 실험] Bearee, Richard; Barre, Pierre-Jean; Hautier, Jean-Paul (2005), IFAC World Congress, Vibration Reduction Abilities of Some Jerk-Controlled Movement Laws for Industrial Machines, Fig.7–9 및 Table 1. 1 m Cartesian 로봇 이동의 논문 보고값:

| 프로파일 | 이동시간 [s] | 잔류진동 [mm], 논문 정의 |
|---|---:|---:|
| 가속도 제한 | 1.100 | 5.30 |
| 일정 저크 | 1.215 | 0.46 |
| 조화 저크 | 1.226 | 0.45 |
| 최소 저크 | 1.236 | 0.45 |

출처: https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf . 최적 튜닝된 세 방법의 잔류 차이는 작다. 동등성의 통계 검정을 한 것은 아니므로 공식적인 통계적 영가설 채택으로 부르지 않는다. Fig.8(b)는 자연 주파수 추정 오류 25% 조건의 민감도 차이를 보여준다. 가장 작은 저크가 항상 최적인 것은 아니라는 추가 사례: Ha, Chang-Wan; Rew, Keun-Ho; Kim, Kyung-Soo (2008), ICCAS, pp.2845–2849, 실험 Fig.6–8 및 Table 4. 가속도 잔류 기준을 사용했고 저크 비율의 단조 개선을 보장하지 않았다. https://www.dbpia.co.kr/journal/articleDetail?nodeId=NODE02016809 ; https://www.researchgate.net/publication/224354676_A_complete_solution_to_asymmetric_S-curve_motion_profile_Theory_experiments

### 2.3 반례 2: 입력 성형의 이득이 실제 takt 손실이 되는 조건

[수학적 반례/직접 유도] 양의 가중치 ZV 성형기의 이상 무감쇠 근사에서 설계 주파수 f0의 반주기 Δ=1/(2f0) [s]에 가중치 1/2씩을 두면 실제 주파수 f의 상대 잔류 배율은

$$
V_{\mathrm{ZV}}(r)=|\cos(\pi r/2)|,\qquad
V_{\mathrm{ZVD}}(r)=\cos^2(\pi r/2),\quad r=f/f_0.
$$

V는 동일 선형계에서 무성형 명령의 잔류 진폭(0이 아닌 경우)에 대한 비율, r 무차원. ZVD는 동일 ZV를 두 번 합성한 경우다. 분모가 0인 무성형 잔류 진폭에 대한 실제 비율은 정의하지 않는다. 근사 계산:

| 실제 f의 설계값 대비 오차 | ZV 잔류 비율 | ZVD 잔류 비율 |
|---|---:|---:|
| 0% | 0% | 0% |
| ±10% | 15.64% | 2.45% |
| ±25% | 38.27% | 14.64% |

위 표는 무감쇠 단일 모드 수학값이다. 장비 감쇠, 다중 모드, 비선형/시변 효과 및 샘플 반올림을 포함한 실측 범위가 아니다. 강건성-성형 길이의 원저 비교: Vaughan, Joshua; Yano, Aika; Singhose, William (2008), Journal of Sound and Vibration 315(4–5), 797–815, Comparison of robust input shapers. https://doi.org/10.1016/j.jsv.2008.02.032

원 명령과 성형 명령의 전체 시간 차이는

$$
\Delta T_{\rm ready}
=\Delta T_{\rm move}+\Delta T_{\rm post}+\Delta T_{\rm interlock}.
$$

각 항은 성형−무성형 [s]; ΔTready<0일 때만 생산 시간 개선이다. f0=5 Hz라면 무감쇠 ZVD 길이 0.2 s(계산값). 동일 궤적을 단순 성형하여 추가되는 0.2 s보다 사후 정착시간 절약이 작으면 전체는 늦어진다. 공차가 넓어 기존에 정착 지연이 0이었다면 더 느려질 수밖에 없다. 성형을 궤적과 공동 최적화하면 추가 길이가 달라지므로 이 비교는 단순 직렬 합성에 한정한다. 같은 원저 및 Bearee 등의 짧은 이동시간 논의: https://doi.org/10.1016/j.jsv.2008.02.032 ; https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf

[평균값 최적화의 역전] Shan 등(2022), Chinese Journal of Mechanical Engineering 35, 16, Residual Vibration Reduction of High-Speed Pick-and-Place Parallel Robot Using Input Shaping, Fig.3. 0–1 kg 하중과 무작위 경로 1000개에 대한 **수치 실험**에서 평균 잔류 에너지 비율을 최소화한 성형기는 평균 4%, 최대값을 줄이는 설계는 평균 4.9%였다. 그러나 잔류 에너지 비율 10% 이하인 비중은 각각 89.8%, 96.3%였다. 출처: https://link.springer.com/article/10.1186/s10033-022-00679-3 . 에너지 비율의 분모는 각 경로의 성형 전 잔류 진동 에너지(논문 Eq.10); 비중의 분모는 시뮬레이션 1000건이다. 이를 실제 갠트리의 출하 불량률이나 정착시간 개선 확률로 이전하지 않는다. 연구의 실제 로봇 실험은 별도이며 Fig.7은 가속도 자료다. 이 사례는 평균 최적화가 꼬리 위험 최소화와 다른 목표라는 반례다.

### 2.4 반례 3: 단일 주파수의 정적 보간이 전체 공정 운동을 보증하지 않는다

[확립: 국소 선형화의 구조] 한 자세에서 M,C,K를 일정하게 놓으면

$$
M\ddot{\mathbf z}+C\dot{\mathbf z}+K\mathbf z=-B\mathbf a+\mathbf f_d,
\qquad (K-\omega^2 M)\phi=0.
$$

모든 z가 병진이면 M,B [kg], C [N·s/m], K [N/m], z [m], a [m/s²], fd [N], ω [rad/s], φ는 선택한 정규화에 따른 모드 형상. 위치에 의존하는 계수를 단순 대입한 식은 동결된 자세에서의 근사다. 자세 ρ(t) [m, kg 등 정의된 스케줄 변수]가 바뀌고 물리 변위 x=Φ(ρ)z라면

$$
\ddot x=\Phi\ddot z+2\dot\Phi\dot z+\ddot\Phi z.
$$

따라서 물리계에서 좌표를 변환하는 경우 모드 형상 변화 항을 무시하는 것이 별도 근사다. 단순 Φ 보간이나 주파수 보간만으로 에너지·상태 연속성이 자동 보장되지 않는다. 전역 고정 기저의 LPV 모델 또는 질량·강성·출력 사상을 함께 확인한 구간별 모델이 대안이다. 위 식은 곱의 미분법 유도. 직접 위치 의존 구조 실험과 신규 축소 모델 논문: https://doi.org/10.1016/j.ijmachtools.2014.09.003 ; https://doi.org/10.3390/act15060341

직접적인 물리 반례: Gorniak(2010) Fig.4-4–4-7. 68 Hz 모드는 X 위치의 영향을 상대적으로 작게 받았지만 고차 공진은 이동했다. 이는 모든 모드를 한 질량비 √(m1/m2)로 같은 비율 스케일링하면 틀릴 수 있다는 관측이다. https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content

[공학적 진단] f 변화의 상대량 Δf/f_ref와 FRF 크기·위상 오차를 각각 비교한다. 가속도의 주요 주파수 대역과 공진 대역 중첩이 큰 구간은 별도 검증한다. 공차에 영향을 주는 모드의 주파수가 1% 또는 10% 이상 변하면 언제나 실패한다는 보편적 문턱: **not found**. 오차 예산 및 검증된 제어 조건에 따라 결정한다.

### 2.5 반례 4: 평균 동기 오차와 단일 감쇠 포락선의 맹점

H형 갠트리에서 eL,eR [m]가 양단 위치오차, L [m]이 구동선 간 거리라면 ecm=(eL+eR)/2, eΔ=eL−eR, 소각도 θ≈eΔ/L. 예시 eL=+0.1 mm, eR=−0.1 mm, L=1 m이면 평균오차 0, 차동오차 0.2 mm, 회전 0.2 mrad다(가상 수치). 중앙에서는 오류가 상쇄되어 보일 수 있고 오프셋 부품은 다르다. 실제 저자가 이 위험을 지적한 사례: Gorniak(2010), §4.4.3, Eq.4.9 전후. https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content

단일 포락선 R exp(−ζωnt)에 근거한 정착시간은 초기 잔류 진폭, 점성 선형 감쇠, 시간불변 계수, 외란 없음, 충분한 절대 공차 여유가 있을 때의 상계다. 다음 두 개의 근접 주파수는 위상 상쇄 때문에 위험하다(직접 항등식 유도):

$$
z(t)=A\cos(2\pi f_1t)-A\cos(2\pi f_2t)
=-2A\sin[\pi(f_1+f_2)t]\sin[\pi(f_1-f_2)t].
$$

A [m], f1,f2 [Hz], t [s]. 초기에는 0에 가까워 보여도 나중에 최대 2A까지 가능한 포락선을 가진다. 가상 f1=10, f2=10.2 Hz의 경우 첫 포락선 최대 시각은 1/(2|f1−f2|)=2.5 s. 이는 무감쇠 근사 단위시험이며 실장비 값이 아니다. 양의 작은 감쇠를 넣더라도 충분한 진폭이면 재이탈이 가능하다. Liu 등(2026) §Vibration model of the end effector의 여러 진동 성분 중첩 논의: https://journals.sagepub.com/doi/10.1177/17298806261431130

또한 같은 fn,ζ만 알아서는 기초 가진 참여율과 부품 관측점 응답 크기가 정해지지 않는다. 예컨대 m,k,c를 동시에 λ배(λ>0, 무차원) 하면 fn=√(k/m)/(2π), ζ=c/(2√km)는 불변이다. 독립 힘·변위 정강성 실험, 실제 외부 부품 응답, 다축 FRF를 사용해야 한다. 비례 스케일의 식별불가능성은 직접 유도다. 모델이 맞아 보여도 계수 각각이 검증된 것은 아니다.

## 3. (c) 계수 범위와 실제 실패 사례 — 범위를 확대하는 대신 가정을 좁히기

### 3.1 새로 확인한 계수와 조건

| 원저·장비 | 출판값/범위 | 무엇을 어떻게 얻었는가 | 전이 금지 사항 |
|---|---|---|---|
| Jeffrey Michael Gorniak (2010), University of Waterloo MASc thesis, Design and Metrology of a Precision XY Planar Stage, Ch.4, Fig.4-4–4-7 | Y축 68 Hz, 고차 공진 318–364 Hz, 추가 472 Hz; X축 약 220 Hz; 측정 X/Y 정강성 22.2/23.9 N/µm | T형 갠트리, 공기 베어링·직접구동. X 위치 0–300 mm, 중앙 150 mm. 엔코더 직접/교차 FRF와 정강성 시험 | 정강성은 목표 50 N/µm보다 낮음. 고차 모드의 해석적 설명이 불완전. 2–100 Hz MIMO 적합 결과를 고주파나 외부 부품에 이전 금지. 하중 교체별 감쇠 불확도: not found. https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content |
| Bearee, Barre, Hautier (2005), IFAC World Congress, Fig.1,5–9 | 시험기 표기 최대 가속도 Cartesian 4 m/s², 고속 공작기계 20 m/s²; Table 1은 §2.2 참조 | 엔코더와 부하 끝단 레이저를 갖춘 Cartesian 장비 및 공작기계. 이상적인 내부 제어 루프와 지배 단일 모드 근사 | 4/20은 두 시험기의 명목 최대값이지 실제 안정화 유효 범위 아님. 이동부하 질량, 정확한 스팬, 동적 확대불확도: not found. https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf |
| Wang, Hui; Cui, Jiwen; Wu, Jianwei; Tan, Jiubin (2022), Machines 10(10),951, Table 3–7 | 진공도 0.6–20 kPa 조건의 접촉 모델 계산 접선 강성 1.4878×10⁷–1.3173×10⁸ N/m; 계산 최대 정지마찰 0.4868–5.7685 N; 최고 설정 0.5 m/s, 1 m/s² | 6인치 레티클-척, 접촉 이론과 표면 측정으로 계수 산정, 동적 미끄럼 별도 실험 | 모델 계산값이지 독립 측정 강성 범위가 아님. 흡착 방식·재료 의존. https://www.mdpi.com/2075-1702/10/10/951 |
| Liu, Zhengyong; Li, Weiming; Yang, Ziping; Chen, Youdong (2026), International Journal of Advanced Robotic Systems, Fig.13–14, Table 5 | 50 mm 왕복 이동, 종합 피크 가속도 30.6047→18.5316 m/s², Y방향 5.3295→3.9777 m/s² | 카메라가 장착된 XY 플랫폼의 S-curve 비교 | 가속도 지표. 탑재 카메라 질량/스팬/실부품 절대오차 불확도/정착 공차: not found. https://journals.sagepub.com/doi/10.1177/17298806261431130 |
| Reinhard 등(2022), Journal of Synchrotron Radiation 29,1004–1013, §4.3,5.3 | 139 kg 전체 부하(검출기·마운트·케이블), 센서 원 수집 1.04 kHz, 다운샘플 260 Hz | 산업 관절 로봇의 정전용량 센서 기반 실제 부하 위치·각도 관측 | 갠트리 아님. 브레이크/서보 상태 전환의 반례에 한정. 해당 모달 ζ, 스팬: not found. https://journals.iucr.org/s/issues/2022/04/00/tv5029/ |

정밀 스테이지의 공진값이 다른 장비의 저주파 유연 부품 값과 다르다는 것은 모드 종류와 구조 규모가 다르기 때문이다. 선행 원문의 5–15.34 Hz, ζ=0.01–0.035 사례와 합쳐서 5–472 Hz를 새로운 보편 범위로 선언하는 것도 잘못이다. 독립 감쇠비, 참여율, 조인트 비선형 강성, 실효 질량 및 동적 불확도의 산업 모집단 범위: **not found**. 직접 근거는 위 각 원저에 한정한다.

### 3.2 반대 결론이 실제 성립한 사례: 마찰, 흡착, 브레이크, 느린 드리프트

**마찰 감소가 항상 좋은가 — 아니다(인접 직선축 실험).** Tanaka, Toshiharu; Oiwa, Takaaki; Syamsul, Hashim (2018), Precision Engineering 51, 362–372, DOI 10.1016/j.precisioneng.2017.09.007. 구름 볼 가이드에 연속 초음파를 가해 마찰을 낮추면 정착시간이 악화됐다. 반면 제한된 시각의 가진 패턴은 목표 접근과 지연을 개선했다. 초록의 평균 위치이동 1.0097→1.0030 mm, 운동 지연 14.975→14.65 ms는 정착시간 자체가 아니다. 정착시간의 악화량 및 원시 그림 번호는 접근 제한으로 **not found**. https://doi.org/10.1016/j.precisioneng.2017.09.007

기초적인 비선형 모델 확장 제안(직접 힘 균형): 이동 중 마찰력 Ffric=bv+Fc sign(v), 정지 중 |Ffric|≤Fs에서 접촉력을 만족시키며 붙어 있을 수 있다고 둔다. b [N·s/m], Fc,Fs [N], v [m/s]. 이것은 단순 stick/slip 상태 법칙이며 실제 베어링의 미끄럼전 변형·Stribeck·백래시까지 설명하지는 않는다. 동일 ζ로 두 접근 방향을 맞추지 못하거나 정지 오차의 다봉 분포/잔류 한계 주기가 나타나면 모델 승격 조건으로 삼는다. 선형 모터 구름 가이드의 저속 마찰 연구: https://www.sciencedirect.com/science/article/pii/S0890695503000841

**파지가 완전히 고정됐는가 — 아니다(레티클 실험).** Wang 등(2022), Machines, §5, Fig.9–10, Tables 4–7은 척 접촉의 미세 변위를 보고한다. 정지→가속 단계의 상대 오차 2.93–27.72%, 감속→정지 12.21–51.46%. 등속 전환 중 20 kPa 사례에서는 0.47 nm의 관측 변화에 대해 404.26% 상대 오차가 발생했다. 저자들은 계측 광섬유 변형 등을 원인으로 지목했고 저진공 조건의 접촉 상대변위도 논의했다. 이는 일반 갠트리의 실패율이 아니라 매우 작은 분모와 측정계 교란의 사례다. https://www.mdpi.com/2075-1702/10/10/951 ; https://www.mdpi.com/2075-1702/10/10/951/xml

공학적 파지 상태 경계의 단순 검사: 필요한 접선 힘 Ft [N]에 대해 |Ft|≤μs Nnormal (Nnormal [N], μs 무차원)이 강체 쿨롱 정지 접촉의 조건이다. 중력, 편심 모멘트, 다른 축의 관성 및 파지 형상을 반영해야 하며 이 부등식을 만족해도 미끄럼 전 탄성 변형이 0이라는 뜻은 아니다. 흡착 부품에는 별도 상대변위 상태 u 및 gripLost/slip 플래그를 둔다. 마찰계수 실측, 파지 허용 변위, 보편 임계 진공압: **not found**. 위 접촉 연구가 특정 표면에 대한 근거이며 수식은 이상화의 제안이다.

**브레이크가 진동을 줄여 안정화를 보증하는가 — 아니다(무거운 부하 실험).** Reinhard, Christina; Drakopoulos, Michael; Charlesworth, Christopher M.; James, Andrew; Patel, Hiten; Tutthill, Paul; Crivelli, Davide; Deyhle, Hans; Ahmed, Sharif I. (2022), J. Synchrotron Radiation 29,1004–1013, Fig.9–10,12. 검출기 이송 후 서보 OFF/브레이크 ON에서 위치 점프가 발생했고 단기 진동 잡음은 ON 0.18 µm RMS, OFF 0.2 µm RMS로 비슷했다. 브레이크 후 약 30 s에 안정으로 판정됐지만 회절 계측 시작은 약 105 s 후였다. 이후 150 s 동안 수직 방향 약 4 µm 변화의 원인을 단정하지 못했다. https://journals.iucr.org/s/issues/2022/04/00/tv5029/ . 저자가 해당 용도에서 적합하다고 판단한 장비다. 반례는 장비 자체의 실패가 아니라 '제어상 정지=물리상 정착'이라는 가정의 실패다.

이를 공장 모델에 적용할 때 서보/브레이크/그리퍼 상태 r_ctrl(t)를 기록하고 상태 전환에서 힘, 평형 위치 b, 외란을 변경할 수 있게 한다. 단일 ODE를 정지 명령 시각에서 초기화하여 모든 저장 상태를 0으로 만드는 것은 반례를 삭제한다.

### 3.3 유효 영역과 승격 기준

모델 유효 영역 Ω를 장비·제어기 버전, payload/CG/inertia, span/support, 시작·끝·경로 위치, 가속도/저크 이력, 온도, 파지 상태, 과거 운동 상태의 교정 및 보류 실험이 덮은 집합으로 선언한다(설계 제안). 단순히 각 변수별 최솟값/최댓값의 직육면체를 만들면 측정하지 않은 조합을 포함할 수 있다. 단일 변수 보간만으로 승인하지 않는다.

| 모델 실패 징후 | 판정/대체 |
|---|---|
| 주파수는 잘 맞으나 FRF 크기·위상, 외부 기준점 오차가 예산 초과 | 출력 참여율, 지지 구조, 교차 FRF 추가 |
| 모드가 자세와 하중에 따라 이동하고 고차 피크가 남음 | 자세 의존 다모드 또는 고정 물리좌표 M,C,K |
| 정상 상태 오차가 공차 밖 또는 한계 주기 | 단일 감쇠시간 공식 대신 마찰·제어·편향 식별 |
| 미끄럼/그립 해제/브레이크 전환 | 별도 상태와 사건, 파지 상대변위 |
| 기록된 실제 가속도와 명령이 다름 | 실제 입력 replay와 명령 기반 예측 성능 분리 |
| 센서/동기화/표본화의 불확도가 예산보다 큼 | 판정 미확정; 계측 개선 |
| 검증 영역 Ω 밖 | unknown/out_of_envelope; 유사 장비 상수로 자동 채움 금지 |

근거(위 표는 해당 실험에 기초한 권고이지 표준 합격 요건이 아님): https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content ; https://doi.org/10.1016/j.precisioneng.2017.09.007 ; https://www.mdpi.com/2075-1702/10/10/951 ; https://journals.iucr.org/s/issues/2022/04/00/tv5029/ ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

## 4. (d) 공개 실측 곡선 감사: 무엇이 실제 원시자료인가

이번 조사는 기존 Park Fig.14, Han HIL, RoboLoc-G 목록을 다시 나열하기보다 추가 데이터 후보를 판정한다. 그림을 읽을 수 있다는 사실, 원시 시간열의 다운로드, 외부 기준점 계측의 독립성, 확대불확도 U를 모두 구별한다.

| 자료 및 원문 위치 | 실제 관측량/조건 | 계측 및 불확도 | 독립 정착 검증 자격 |
|---|---|---|---|
| Bearee 등(2005), IFAC, Fig.7–8, Table 1, Fig.5 | Cartesian 부하의 이동 후 변위 그림 [mm] 및 1 m 이동 요약, 주파수 오식별 비교 | 레이저 부하 위치와 액추에이터 엔코더. 레이저 모델·교정 U·하중 질량·스팬·원시 CSV: not found | 직접적으로 가까운 변위 반례. 공개 그림의 축/시각을 확인 후 digitization 가능하나 아직 실행하지 않음. https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf |
| Gorniak(2010), Ch.4, Fig.4-9,4-10,4-14–16, pp.59,63–64; Ch.5 | 정밀 T형 XY의 추종 및 정지 유지 오차, 별도 레이저 기하오차 시험 | 구동 엔코더의 동적 성능 로그; 외부 절대 부품 좌표와 동일하지 않음. 해당 동적 시험의 원시 시간열·적재 교체 이력·U: not found | FRF 및 제어 모델 검증 후보, 적재 부품의 목표 기준 정착시험은 아님. https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content |
| Reinhard 등(2022), Fig.9–10; Fig.12 | 실제 139 kg 부하의 접근-브레이크 후 변위, 회절 기반 늦은 시간대 드리프트 | Micro-Epsilon CSE1/ NCDT6500. 관측된 RMS 잡음과 계측 불확도를 동일시하지 않음. 회절 개별 패턴 교정의 위치 불확도 추정 x/y ±3 µm, z ±3.6 µm (§5.4). 정전용량 센서의 완전한 동적 U: not found | 공개 실제 부하 trace 그림이지만 관절형. 가속도 전 이력·원시 CSV·갠트리 스팬: not found. https://journals.iucr.org/s/issues/2022/04/00/tv5029/ |
| Wang 등(2022), Fig.9–10, Tables 4–7 | 레티클과 척 사이 상대변위, 가감속 단계별 nm 요약 | 레이저 간섭계 광섬유 변형이 일부 결과의 오차 원인으로 지적됨. 전체 교정 U, 원시 trace 파일: not found | 접촉 모델의 반례용. 절대 목표 위치 정착 검증에는 부적합. https://www.mdpi.com/2075-1702/10/10/951 |
| Liu 등(2026), Fig.14/Table 5 | 실제 XY 플랫폼 진동 가속도 [m/s²] | 동적 절대 위치 오차의 교정 불확도 및 원시 파일: not found | 가속도 모델의 비교 후보; 논문이 위치 안정성을 언급하더라도 이 표는 변위와 Tready를 검증하지 않는다. https://journals.sagepub.com/doi/10.1177/17298806261431130 |
| Gudichsen, Jens Kristian Mikkelsen; Avendaño-Valencia, Luis David (2025), Zenodo v1, Input-output vibration-response data of a linear guide considering local and global experimental setups | 유연한 평행 레일의 카트에 대한 가진 및 진동 응답. 공개 메타데이터에 Dynamic experiments.zip, LPV_Paper_Public.pdf 명시 | 원시 ZIP 내부 채널/파일 스키마, 힘-응답 동기화 및 교정 U: 이번 조사에서 not found | 신규 공개 입력-출력 식별 후보. 정지 목표 절대 위치 오차가 있는지 미확인. 데이터 크기·공개 여부는 저장소 설명에 근거하고 실제 다운로드 미실행. https://zenodo.org/records/17475143 |

[중요] 그림 자료를 눈으로 읽어 모델을 맞추고 같은 그림에 재비교하면 검증이 아니라 적합 확인이다. 그림 디지타이즈 시 축의 눈금과 변환, 그림 해상도, 선의 두께, 색상 분리, 시간 원점, 데이터 출처를 추가로 등록한다. 논문의 정착시간 정의, 진동 진폭 정의, 입력 종료 시각이 불명확하면 숫자를 임의로 읽지 않는다. 위 표의 그림 위치는 원문 텍스트/캡션/표에서 확인했다. PDF 페이지 이미지 재열람은 실패했으며 디지타이즈 수치나 독립 RMSE를 주장하지 않는다.

### 4.1 가속도, 진폭, 절대 위치, 시간의 서로 다른 단위

단일 정현파에서 x=A cos(ωt)일 때 가속도 크기 a_peak=ω²A, 따라서 A=a_peak/ω². 이는 같은 방향, 한 모드, 정확한 주파수, 적절한 관측점일 때만 해당한다. A [m], a_peak [m/s²], ω [rad/s]. 일반 신호에서는 가속도에 상수 위치 편향과 일정 속도 성분이 보이지 않는다. 가속도 오프셋 b_a [m/s²]를 잘못 보정하면 이중 적분 위치 오차는 0.5 b_a t² [m](직접 적분). 따라서 작은 가속도 RMS는 목표 절대 위치 공차 만족의 증거가 아니다. 실제로 가속도 기반 XY 결과와 외부 변위 기반 부하 실험이 서로 다른 지표를 사용하는 사례: https://journals.sagepub.com/doi/10.1177/17298806261431130 ; https://journals.iucr.org/s/issues/2022/04/00/tv5029/

보고서에는 다음을 함께 저장한다(제안): peak-to-peak [mm] = max(e)−min(e), peak absolute [mm] = max|e|, RMS [mm] = √(Σe_j²/N), static bias [mm] = 사전 선언한 정지 구간 평균, 시간 후속 출력 Tready [s]. N은 유효 비교 샘플 수이며 동일 창/같은 축을 사용한다. 평균을 빼고 얻은 진동 RMS는 편향을 없애므로 절대 목표 오차 RMS라고 부르지 않는다.

### 4.2 디지털 표본화가 만드는 거짓 정착

[직접 유도] 진폭 A, 주파수 f의 sin(2πft)를 h=1/f 간격, 시작 위상 0으로 표본화하면 모든 표본이 0이다. 사이의 실제 진폭은 A다. 이론적으로 Nyquist 한계보다 충분한 수집률·안티앨리어싱이 필요하고 최대값/공차 교차 보장은 단순 대역조건보다 더 까다롭다. Gorniak의 관측 472 Hz를 포함하는 예시에서 1 kHz가 그 성분의 한 주기에 약 2.12개 표본만 제공한다(계산값). 이것만으로 피크·위상·안정화 판정이 충분하다는 증거는 없다. 주파수 근거: https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content

공장 tick으로 모달 상태를 갱신해도 정확 이산화가 내부 교차를 자동 검출하지는 않는다. 물리 서브스텝/사건 탐색/해석 포락선으로 연속 대역을 확인한다. 적분 간격 h와 h/2의 결과 수렴, 센서 대역과 타임스탬프를 따로 검사한다. 1 kHz, 20 samples/period 같은 숫자는 초기 실험 설계값일 수 있을 뿐 전 장비의 보증 조건이 아니다.

## 5. (e) 독립 보류 검증 — 성공하기보다 실패를 발견하도록 설계

### 5.1 시험 전에 동결할 계약

선행 보고서의 H1은 하나의 기준 이동을 제안했다. 이번 H-CRIT는 하중, 접근 방향, 선행 동작, 축 동시 가감속, 제어 모드가 달라져도 모델이 충분한지 반증하기 위한 시험이다. 실제 장비 수치가 제공되지 않았으므로 아래는 안전 범위에 맞춰 대체할 **사전 등록 예시**이며 문헌 장비 사양이나 측정 결과가 아니다. 명시한 하중이 장비 정격 안에 있는지 운영자가 확인해야 한다. 실물 장비 시험은 수행하지 않았다.

| 계약 요소 | H-CRIT1 보류 사례(가상 시험 설정) |
|---|---|
| 장비와 형상 | 레일 중심거리 L=1.00 m, X 작업범위 안에서 동일 그리퍼, Z 일정. payload 6.0 kg, CG/관성 실측 입력. 해당 장비 안전 한계 내로 설정 |
| 초기/목표 기준 좌표 | p0=(0.20,0.10,0) m, p*=(0.70,0.30,0) m; Z=0은 시험 좌표의 상대 원점. 시작 전 2 s의 외부 위치와 속도 기록 |
| 참조 입력 이력 | T=1.50 s, τ=t/T, s=10τ³−15τ⁴+6τ⁵, qref=p0+(0.50,0.20,0)s; 이후 10 s 목표 유지. 입력 성형 미사용 기준 |
| 참조 가속도 | aref=Δq(60τ−180τ²+120τ³)/T² [m/s²]; 구간 밖 0. 각 축 속도·가속도·저크 및 실제 제한 확인 |
| 참조 피크(계산값) | X/Y 최대 속도 0.625/0.25 m/s, 가속도 약 1.283/0.513 m/s², 저크 8.889/3.556 m/s³. 실제 입력과 동일하다고 가정하지 않음 |
| 실제 입력 | 양단 qL,qR 및 X,Z 엔코더, actual a(t), drive current/force limit, gripper force, servo state, 온도 및 시간 동기 보정. 독립 외부 센서 위치는 보류 출력 |
| 대조 조건 H-CRIT2 | 같은 시작·목표/하중, T=1.80 s; 비슷한 이동에 대해 더 느린 프로파일이 항상 좋은지 시험. 추가로 역방향·다른 횡위치·빠른 연속 이전 이동을 전체 hold-out 블록으로 구성 |
| 관측량 | 목표 기준 외부 부품 X/Y/Z 오차 [mm], 회전 [mrad], 양단 차동 [mm], tm 이후 재이탈, Tpost 및 Tready [s], 관측 종료 미정착/검열 |
| 공정 기준(예시) | X/Y 반폭 0.10 mm, 회전 및 Z 공차는 실제 도면에서 결정, 유지 0.20 s. 시험 후 변경 금지 |
| 계측 | 예시 동기 10 kHz 수집을 시작점으로 제안; 센서 대역/필터/불확도와 식별한 모드에 따라 결과 개봉 전 변경 가능. 실제 목표 좌표 교정 필수 |
| 반복과 차단 | 예시 각 조건 20회, 날짜/온도 블록 무작위화. 하나의 trace에서 무작위 행을 분할하지 않고 전체 move 또는 제품군을 보류 |
| 독립 계수 | 같은 장비 별도의 정강성·FRF·링다운 시험 및 다른 운동의 학습 데이터로 식별. H-CRIT 응답으로 ζ,γ,편향, 시간 이동을 맞추지 않음 |

수치 입력은 자체 제안이고 피크값은 5차 다항식 미분으로 계산했다. 설계 근거: 위치/주파수 의존성 https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content ; 프로파일 민감도 https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf ; 목표 공차 시험 https://www.iso.org/standard/22244.html .

두 가지 보류 평가를 분리한다. (A) known-input replay: 외부 부품 출력은 비공개로 두고 실제 기초 가속도를 입력하여 구조 모델만 비교한다. (B) command-only: 명령과 교정 계수만으로 실제 축 추종 및 부품 위치까지 예측한다. A 통과 후 B 실패면 원인은 제어/입력 모델일 수 있으며, A 실패면 구조/출력/경계조건 자체를 재검토한다. 장비·제어기 버전·모드 계수·관측 창·초기상태·코드/입력 해시 및 판정 계약을 저장한다.

추가 반증 조건(설계 제안): 같은 질량이지만 다른 CG, 동일 Δq의 서로 다른 초기 자세, 이전 이동 직후 잔류진동이 있는 연속 운전, X/Y 동시와 순차 이동, 동일 참조의 서보 모드 변경, 외부 바닥 가진, 공정 공차에 근접한 편향을 분리한다. 학습 위치 사이 보간과 실제로 측정하지 않은 하중 외삽은 다른 시험이다. 외삽 실패 시 전체 모델을 무조건 폐기하지 않고 해당 Ω 밖을 사용불가로 기록한다.

### 5.2 허용오차를 결과를 보기 전에 선택하는 방법

JCGM 106:2012, The role of measurement uncertainty in conformity assessment, §8.3.2 Fig.9는 허용 한계 안쪽에 acceptance limit을 놓는 가드 밴드 방법을 정의한다. 표준 문서: https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25 . GUM: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

공정 위치 공차 εproc [mm]에서 최악 방향의 상류/지그/다운스트림 오차 할당 εother를 뺀 εtransfer를 먼저 정하고, 모델 잔차 예산 δx, 계측 확대불확도 Ux, 수치 예산을 따로 배정한다. 모델 예측이 작은 값이라고 해서 측정 불확도를 0으로 놓지 않는다. 본 시험 제안(예시 δx=0.025 mm, δT=0.05 s; 기준은 실제 도면과 takt slack으로 대체):

$$
r_{ij}=e_{{\rm pred},ij}-e_{{\rm obs},ij},\quad
E_{\max}=\max_{i,j}|r_{ij}|,\quad
RMSE_i=\sqrt{\frac{1}{N_i}\sum_{j=1}^{N_i}r_{ij}^2}.
$$

r, Emax, RMSE [mm], Ni는 i축의 유효 공통 타임스탬프 개수. 회전은 별도 mrad. 시간 차이 ΔT=Tready,pred−Tready,obs [s] (음수는 조기 방출, 양수는 과도한 대기). 예측과 측정의 시각 정렬은 교정값만 사용한다.

시간에 대한 보수적 관측 구간: 위치 측정 확대불확도 U_i(t) [mm]에 대해 확실한 band-in 조건 |eobs,i(t)|+U_i(t)≤εi, 확실한 band-out 조건 |eobs,i(t)|−U_i(t)>εi. 두 조건 사이의 샘플은 불확정. 동일 유지시간 H와 관측창 W로 band-out을 마지막으로 확인한 시각 및 확실한 band-in이 지속되기 시작한 시각을 이용해 정착시각 구간을 기록한다. 예측을 그 구간에 대해 비교한다. 불확정이나 기록 종료를 0초 또는 W초로 억지 대입하지 않는다. 이것은 JCGM의 가드 밴드를 시간열에 적용한 설계 제안이며 모든 시각의 결합 포함확률은 센서 오차의 시간 상관과 다중 비교를 고려해 별도 정한다. 각 샘플의 95% 구간을 전체 시간열의 95% 보증이라고 해석하지 않는다.

모델 정확도와 공정 방출의 두 합격 조건(예시, 시험 전 동결):

1. 보류 반복 각각 Emax 및 |ΔT|가 사전 설정 모델 오차 예산 이내이고, 불확도가 있으면 경계에서 미확정으로 처리. 초기값, 입력, 보정값을 사후 변경하지 않는다.
2. 실제 부품이 공차/유지시간을 충족하기 전 예측이 ready라고 선언하는 오류는 별도 실패. 실제 공정의 안전 인터록은 그대로 둔다.

조기 방출 위험률 r_early=K_early/N_moves. 분모는 판정된 독립 move 횟수이며 검열·판정불가 횟수 및 전체 시험 수도 별도 기록한다. 독립·동일 위험의 Bernoulli 시험에서 0회 실패의 95% 단측 상한은 직접 이항식 유도에 따라 p_U=1−0.05^(1/n). n=20이면 약 13.91%, n=100이면 약 2.95%다. 예시 20회 무실패는 위험률 0의 입증이 아니다. 서로 다른 환경/반복으로 상관된 시험은 이 식의 독립 가정을 충족하지 않을 수 있다. 요구 위험률은 운영자가 정하며 이 예시는 인증 계획이 아니다. 정확도 검정에 관해서는 별도로 JCGM 106의 오판 위험 관리와 연결한다.

### 5.3 공개 자료에 대한 정직한 검증 상태

- P-CRIT1: Bearee Fig.7–8 및 Table 1의 실제 부하 변위 곡선에서 주파수 오추정 반례를 재생할 후보. 단 전체 입력 명령 이력, 하중/스팬, 독립 계수, 동적 U를 확보하지 못했으므로 실제 모델 예측·실측 오차 비교는 **not found / 미실행**. https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf
- P-CRIT2: Gudichsen & Avendaño-Valencia 데이터는 선형가이드 위치변화 모델 식별 및 별도의 동적 실험을 보류할 후보. ZIP 내부 미확인이라 실제 파일별 채널/정착시험 포함 여부 **not found**. 데이터셋의 정식 실험 분할은 다운로드/내용 검사 후에만 확정한다. https://zenodo.org/records/17475143
- P-CRIT3: Reinhard Fig.9–10은 제어기 전환을 포함하는 이벤트 감지기의 공개 변위 반례. 해당 그림을 이미 읽었으므로 blind 시험이라고 주장하지 않으며 정밀 갠트리 모형 계수 검증도 아니다. https://journals.iucr.org/s/issues/2022/04/00/tv5029/

공개 보류 데이터의 실제 예측 RMSE, 최대 변위 오차, Tready 오차, early-release 오류율: **not found**. 이 공백을 합성 계산 또는 시뮬레이션 자체에 대한 단위시험으로 채우지 않는다.

## 6. 공통 물리 엔진 적용: 실패를 상태로 남긴다

권고 API(본 보고서 설계 제안):

~~~text
GantryTransferModel
  modelClass: kinematics_only | local_modal | coupled_modal | nonlinear
  parameterVersion, controllerVersion, coordinateFrame, evidenceId
  envelopeId, calibrationConditions, observableDefinition, units
State
  physicalTime, commandPhase, basePosition, baseVelocity
  modalState, differentialState, contactState, staticBiasState
  servoBrakeState, previousMotionState, lastBandViolationTime
  uncertaintyState, nextEventTime, shaperQueue
Output
  moveTimeSec, postSettleTimeSec, readyTimeSec
  absolutePartErrorMm, differentialErrorMm, angleErrorMrad
  traceQuality, observedUntilSec, censored
  status: predicted_in_domain | out_of_envelope | indeterminate | nonsettled
  physicalReleaseEstimate, evidenceLevel
~~~

핵심 변경은 모든 계산에서 readyTime이 유한한 수로 나와야 한다는 가정을 없애는 것이다. 예측을 못 하는 조건을 unknown 또는 검열 상태로 남기고, 보수적 일정 계획값을 사용해야 하면 물리 검증값과 별도 필드로 둔다. 모드 계수의 공간 보간은 상태 변환이나 고정 기저에서 검증한 경우에만 사용하고 구간을 바꿀 때 잔류진동 상태를 0으로 재설정하지 않는다.

단위시험에 양의 사례만 넣지 않는다(자체 설계 및 위 유도식 기반).

| 실패 주입 | 기대 동작 |
|---|---|
| 양단 오차 +d/−d | 평균 0이어도 차동 및 기준점 회전 평가 |
| f와 성형 설계 f0가 다른 경우 | 실제 입력의 잔류 재계산, 0으로 강제하지 않음 |
| 진동이 공차 안이고 절대 편향이 밖 | 미정착 또는 불확정 |
| 두 근접 모드의 늦은 재이탈 | 첫 통과를 최종 방출로 처리하지 않음 |
| 정지 중 계속되는 외력, 파지 미끄럼, 브레이크 전환 | 별도 상태/경계 및 유효성 평가 |
| 초저주기 샘플링의 위상 고정 | 내부 대역 교차 탐색 또는 해상도 실패 |
| 중간 상태 저장/복원 | 남은 성형 입력, 모드 위상, 타이머·상태 일치 |
| 관찰 종료 후에도 공차를 벗어남 | right-censored, 0 s 금지 |
| 보류한 질량/CG/위치의 미검증 조합 | out_of_envelope; 자동 보편 계수 부여 금지 |

근거: 물리/축 결합 https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content ; 성형의 강건성 https://doi.org/10.1016/j.jsv.2008.02.032 ; 접촉 https://www.mdpi.com/2075-1702/10/10/951 ; 상태 전환 https://journals.iucr.org/s/issues/2022/04/00/tv5029/ ; 계측 판정 https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25 .

모델 사용 목적별 등급도 분리한다. 이동거리와 제한만 알면 물류 자원 점유의 운동학 하한 또는 검증된 경험적 서비스시간을 계획값으로 사용 가능하지만 절대 위치 준비는 unknown. 외부 부품 응답을 독립 검증한 Ω에서는 물리 정착의 조건부 추정값을 사용. 실제 제어·안전의 승인은 시뮬레이터의 역할 밖이다. 단일 모드가 적절한 특정 장비에서는 복잡한 구조 모델이 꼭 필요하지 않다. 추가 모드가 보류 데이터에 개선을 주는지, 계산 비용과 오차 예산을 함께 비교한다.

## 7. 반대 근거의 수준과 조사 한계

| 구분 | 결론 |
|---|---|
| 확립 | 선형 모델의 모드/위상 응답, 양단 오차 상쇄, 샘플링·적분의 수학적 반례, 공차 판정과 불확도의 구별. 위 식의 직접 유도 및 JCGM 106. https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25 |
| 직접 기계 실험 | T형 갠트리에서 자세별 공진 변화 및 저차 모델의 대역 한계, Cartesian 로봇에서 세 저크 프로파일의 유사 잔류 결과와 이동시간 증가. https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content ; https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf |
| 인접 실험 | 마찰 저감이 정착 악화, 접촉 미끄럼/계측 교란, 브레이크 정지 후 점프와 드리프트. https://doi.org/10.1016/j.precisioneng.2017.09.007 ; https://www.mdpi.com/2075-1702/10/10/951 ; https://journals.iucr.org/s/issues/2022/04/00/tv5029/ |
| 수치 실험 | 평균 최적화와 꼬리 위험의 역전. 병렬 로봇의 사례이며 갠트리 실측 모집단 통계 아님. https://link.springer.com/article/10.1186/s10033-022-00679-3 |
| 관행/설계 제안 | 명령/실제 입력 분리, 다축 외부 계측, 자세별 식별, 명시적 unknown, 검열, 보류 시험 및 가드 밴드. 위 근거를 적용한 설계안이지 문헌의 보편 규정 아님 |
| 논쟁/미확립 | S-curve, 입력 성형, 강건 제어, 모델 차수 중 모든 장비에 최적인 방법: not found. 정확한 보편 계수/실패율/재현 실패 빈도: not found. |

조사 방법과 한계: GitHub에서 선행 문서 본문과 URL 목록을 확인했다. 일반 웹 검색으로 Cartesian 기계, 양단 갠트리, 프로파일 민감도, 마찰과 척 접촉, 외부 변위 계측, 공개 자료를 조사했다. Waterloo 논문 및 IFAC 논문 PDF의 텍스트, SAGE Liu, Springer Shan, IUCr Reinhard의 본문을 열었다. PDF 페이지 스크린샷은 시도했으나 cache miss로 실패했다. MDPI Wang은 검색 색인에 노출된 본문과 표/XML을 확인했으나 원문 재열람은 HTTP 429, Tanaka는 출판사 초록을 확인했으나 직접 열기는 403, Zenodo 데이터 상세 재열람은 429였다. Ha 등은 학회 색인과 저자 원문 발췌를 확인했다. ASME/ISO 전문 조항은 선행 원문과 공식 표준 페이지를 대비하는 데만 사용했다. 완전한 원시 데이터, 정식 독립 재현 연구, 전체 계측기 교정 성적서를 확보하지 못했으며 논문 그림의 수치열 추출 및 모델 피팅/검증을 실행하지 않았다. 따라서 not found는 이번 검색 범위에서의 미확보를 뜻하며 자료의 부존재 증명이 아니다. 예시 시험의 수치, 모형 승격 및 보류 판정 규칙은 연구자의 설계 선택이다. 사용자 장비의 실제 제원으로 대체해야 한다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| ID | 변경 사항 | 근거 URL |
|---|---|---|
| C1 | 이동 종료·엔코더 정상·실제 부품 정착·브레이크/그립 상태를 별도 사건으로 | https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf ; https://journals.iucr.org/s/issues/2022/04/00/tv5029/ |
| C2 | 5–15 Hz 등 타 장비 값을 보편 기본값으로 금지, 위치별 고차·교차 FRF 검증 | https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content ; https://doi.org/10.1016/j.ijmachtools.2014.09.003 |
| C3 | 가속도나 저크 단조 개선 가정 제거, 전체 Tready와 공차에 따라 프로파일 선택 | https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf ; https://www.researchgate.net/publication/224354676_A_complete_solution_to_asymmetric_S-curve_motion_profile_Theory_experiments |
| C4 | 성형기 지연과 모델 오식별 위험, 평균과 꼬리 위험을 별개 평가 | https://doi.org/10.1016/j.jsv.2008.02.032 ; https://link.springer.com/article/10.1186/s10033-022-00679-3 |
| C5 | 접촉/마찰/브레이크 상태 및 영점 밖 정지 실패 보존 | https://doi.org/10.1016/j.precisioneng.2017.09.007 ; https://www.mdpi.com/2075-1702/10/10/951 ; https://journals.iucr.org/s/issues/2022/04/00/tv5029/ |
| C6 | 가속도 개선을 위치 정착 개선으로 환산 금지, 외부 부품 위치 및 교정 불확도 독립 측정 | https://journals.sagepub.com/doi/10.1177/17298806261431130 ; https://journals.iucr.org/s/issues/2022/04/00/tv5029/ ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
| C7 | 원시 자료 후보와 공개 그림을 구별, 완전한 데이터 없으면 독립 실측 검증 미완료 | https://zenodo.org/records/17475143 ; https://skoge.folk.ntnu.no/prost/proceedings/ifac2005/Fullpapers/02259.pdf |
| C8 | 하중·CG·위치·연속 이동을 블록 보류, 사전 허용오차 및 early-release/검열 별도 판정 | https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content ; https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25 |
| C9 | 검증 영역 밖은 unknown, 물리 서브스텝/교차 검출, 모드 위상과 재이탈 보존 | https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/c1cff2bc-5e48-4839-8d4c-0e771f2a3723/content ; https://journals.sagepub.com/doi/10.1177/17298806261431130 |
