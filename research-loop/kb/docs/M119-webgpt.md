---
id: M119-webgpt
question_id: M119
domain: manufacturing-processes
source: webgpt
title: 갠트리 동시축 이동과 정착 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_GANTRY 행의 공정 모델·실측 연결 한계
---
# M119 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M119 연구 보고서 — 갠트리 이송의 목표 위치 안정화 시간: 동기 운동 + 축소 구조진동 모델

조사일: 2026-11-28. 일반 웹 검색 및 원문 열람. 적용 대상: 배터리·금속가공·코팅·조립·핸들링 공정의 직교 갠트리 이송. 연구 질문: 입력 물리량과 설정값으로부터 공작물의 최종 위치 오차 및 다음 공정에 넘겨도 되는 시간을 계산할 수 있는 최소 모델은 무엇인가?

## 0. 결론 및 근거 수준

**권고: 축별 속도·가속도·저크 제한을 갖는 동기 궤적 생성기 + 공작물 측 위치 오차에 대한 1~수 개의 감쇠 2차 모드 + 절대 목표 위치 허용대역·유지시간 판정기를 결합한다.** H형 양단 구동에서는 두 모터의 차동 변위/회전 모드를 별도로 모델링한다. 이는 공개 연구를 바탕으로 한 본 보고서의 공학적 설계 제안이며, 아직 TAKT의 실제 장비에서 검증된 모델은 아니다.

- [확립] 궤적 계획의 운동학과 폐루프 장비의 실제 응답은 다르다. 저크 제한 다축 시간 동기화는 Berscheid & Kröger(2021)의 Ruckig 논문에, 하중 이동에 따른 양단 구동 결합은 García-Herreros 등(2013)과 Xie & Wang(2022)에 근거한다. https://www.roboticsproceedings.org/rss17/p015.html ; https://doi.org/10.1016/j.conengprac.2012.10.010 ; https://doi.org/10.3390/e24081153
- [확립: 특정 실험] Park, Park & Park(2013)의 실제 기판 이송 로봇에서는 15.2 kg 하중 부착 전후 지배 진동수가 11.4 Hz에서 5 Hz로 바뀌었으며, 적재 상태 잔류 변위의 peak-to-peak가 입력 성형 전 13.5 mm, 후 0.8 mm였다. 이것은 단순 가속도 제한 이동시간만으로 충분하지 않음을 보여주는 사례다. 다만 이 장비는 5축 포크형 기판 로봇이지 H형 갠트리 자체는 아니다. https://journals.sagepub.com/doi/10.5772/56752
- [관행] 공장 차원에서는 이동 명령 완료, 서보 in-position, 실제 부품 안정화, 그립 해제를 별도 사건으로 기록할 것을 권고한다. ISO 9283:1998 §7.4의 안정화 측정 정의와 Park 등의 포크 끝단 실측에서 그 필요성이 뒷받침된다. https://www.iso.org/standard/22244.html ; https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf ; https://journals.sagepub.com/doi/10.5772/56752
- [미확립/장비 의존] 범용 갠트리 고유진동수·감쇠·유효강성·허용오차의 산업 전체 범위, 임의 하중/스팬에 대한 예측 정확도, 단일 모드의 보편적인 유효 한계: **not found**. 아래 사례의 계수는 해당 장비/조건에서만 사용한다. 기존 연구가 보여주는 하중 및 제어기 의존성: https://doi.org/10.1016/j.conengprac.2012.10.010 ; https://journals.sagepub.com/doi/10.5772/56752
- [현재 판정] 수식 구현/수치 검증 후보로 채택 가능. 외부 실측 독립 검증 및 실제 설비 방출 판정은 보류. 완전한 공개 원시 자료(측정된 가속도 전체, 알려진 하중·스팬, 부품 위치 오차 시간열, 교정 불확도, 독립 식별 파라미터)가 모두 갖춰진 단일 검증 데이터셋은 **not found**. 공개 그림 및 부분 데이터셋은 §5에 기재한다.

가정: 고정된 그리퍼 또는 캐리지에 부품이 미끄럼 없이 결합하고, 위치/속도/가속도 명령과 측정 좌표계가 주어진다. 정상적인 점대점 이동, 정지 목표, 안전한 작동 조건을 우선한다. 로프에 매달린 자유 진자 하중, 액체 슬로싱, 흡착 손실, 충돌, 지그 접촉 후 힘 제어는 별도 모형이다. 실제 PLC 인터록을 대체하지 않는다. 특별한 수치가 없는 경우 본문에서 제안값·계산값·논문값을 구분한다.

## 1. (a) 공정 경계, 측정량, 입출력 계약

### 1.1 공정 경계

권고 공정 이벤트 경계는 다음과 같다. t0는 부품을 확실히 파지하고 이송을 개시한 시점, tm은 마지막 축의 실제 참조 궤적 종료 시점(입력 성형을 쓰면 지연 포함), ts는 목표 허용대역에 들어가 다시 이탈하지 않는 것으로 판정된 시점, tr은 안정화 확인 및 공정 간 인터록이 충족되어 이송 자원을 넘겨주는 시점이다. 그리퍼 접근/폐쇄와 물리적 해제에 걸린 시간은 별도 측정한다. 모델 범위는 t0~tr이며 주 산출량은 위치 변화, 목표 잔차, 이동시간, 안정화 지연과 점유시간이다. 정상 핸들링에서는 재질·질량 자체의 변화는 가정하지 않는다. 이러한 경계 설정은 본 보고서의 제안이며 ISO의 안정화 개념 및 실제 기판 로봇 실험과 연결된다. https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf ; https://journals.sagepub.com/doi/10.5772/56752

좌표 정의: 기계 베이스 고정 좌표계의 X,Y,Z [m]; 양단 구동 YL,YR [m]; 실제 부품의 공정 기준점 또는 TCP(tool center point) 위치 p(t) [m]; 목표 p* [m]. 공정에서 실제로 중요한 점(부품 끝단·조립핀·검사 표면)을 계측점으로 삼고 엔코더 좌표와 별도로 등록한다. 실제 갠트리에서 양단 축과 도구점이 구분됨: García-Herreros 등(2013), Control Engineering Practice 21(3), 298–307. https://www.sciencedirect.com/science/article/pii/S0967066112002328

### 1.2 입력 및 측정

| 입력/출력 | 기호·단위 | 측정·기록 방법(권고) | 주의 및 근거 URL |
|---|---|---|---|
| 부품 순질량 | mp [kg] | 교정 저울로 부품/캐리어를 구분하여 측정 | ISO 9283 §6.6 하중 조건에 질량 포함. https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf |
| 공구 포함 이동 질량, 무게중심, 관성 | mh [kg], rCG [m], J [kg·m²] | 그리퍼·센서·케이블의 이동 부분 포함, CAD 질량 특성 또는 무게중심 지그/관성 시험. 고정 구조와 운동부 별도 | ISO 9283 §6.6; 편하중 변화 모델. https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf ; https://doi.org/10.3390/e24081153 |
| 스팬, 하중 위치, 돌출 길이 | L [m], xh [m], lz [m] | 양쪽 레일/구동선 중심거리와 실제 지지 조건을 CAD/실측으로 확보. 가로보 전체 길이, 작업공간, 자유 돌출 길이는 별개 필드 | H형 좌표 변환 및 가로보 하중. https://jkspe.or.kr/journal/view.php?number=7297 ; https://doi.org/10.1016/j.conengprac.2012.10.010 |
| 이동 목표/거리 | p0,p* [m], Di=abs(p*i−p0i) [m] | PLC/모션 컨트롤러 명령 및 좌표계 버전 저장 | 다축 궤적의 초기·목표 상태. https://www.roboticsproceedings.org/rss17/p015.html |
| 속도, 축 가속도, 저크 | vi [m/s], ai [m/s²], ji [m/s³] | 명령·엔코더 피드백 동시 기록, 축 실제 가속도는 미분이나 교정 가속도계로 교차 확인. 필터/지연/부호 기록. 가속도계는 중력 성분 및 자세 보정 | Ruckig의 운동학적 제약, 실제 포크의 별도 계측. https://www.roboticsproceedings.org/rss17/p015.pdf ; https://journals.sagepub.com/doi/10.5772/56752 |
| 위치 오차·공정 허용대역 | e=p−p* [m], εi [m], εθ [rad] | 공정 도면/조립 공차에서 허용대역을 사전 정의. 외부 레이저 변위/간섭계 등으로 부품 측 기준점 기록. 측정축과 타임스탬프 명시 | ISO 9283 §6.4–6.5, §7.4; ISO 230-2의 개별 축 계측. https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf ; https://www.iso.org/standard/55295.html |
| 유연 모드 | fn [Hz], ζ [1], γ [1] | 적재 상태의 독립 가진/FRF 또는 자유 감쇠 기록으로 식별. 레일 위치/그리퍼별 매핑 | Park 등(2013), §5.2 FRF. https://journals.sagepub.com/doi/10.5772/56752 |
| 실제 전력·에너지 (선택) | Pel [W], Eel [J 또는 kWh] | 드라이브 또는 전원 경계 전력계에서 동기 측정, 회생전력 부호 포함, 대기부하와 이동부하 구분 | 본 보고서의 에너지 장부 제안; 모델의 운동/힘 입력과 연결. https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.UsersGuide.Overview.html |

측정 권고: 정격 하중과 실제 제품군의 하중을 분리하여 반복 실험한다. ISO 9283:1998 §6.6은 정격 하중 조건(질량·무게중심·관성)에 대해 시험하고 추가로 감소 하중 시험을 허용하며, 계측기 자체의 장착 질량도 고려한다. §6.5는 동특성을 충분히 표현할 계측 대역과 불확도 보고를 요구한다. §6.7은 정격 조건 및 선택적 속도 수준을 기술한다. 표준을 준용하는 것이 본 시뮬레이터에 대한 인증을 뜻하지는 않는다. 출처: https://www.iso.org/standard/22244.html ; https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf

### 1.3 전력과 부품의 변화

설계식(유도): 이상적인 병진 운동에서 F=m a, Pmech=F v, ΔK=0.5 m(vf²−vi²), W=∫F v dt. F [N], m [kg], a [m/s²], v [m/s], P [W], K,W [J]. 실제 축의 부하력은 마찰, 중력의 축방향 성분, 유연 결합 등을 추가한다. 전력 장부는 Eel=∫Pel(t)dt, Eel[kWh]=Eel[J]/3.6×10^6 (분모 3.6×10^6 J/kWh, 즉 앞 식의 J 값을 이 수로 나눈다). 운동에너지 변화만으로 총 소비전력을 예측하지 않는다. 회생, 드라이브 효율, 정지 유지전력은 계측값 또는 별도 보정 모형을 사용한다. 관련 물리 부품: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.UsersGuide.Overview.html ; https://jkspe.or.kr/journal/view.php?number=7297 . 갠트리 전력과 실제 부품 안정화 시간의 보편적 보정계수: not found.

## 2. (b) 표준과 지배 방정식

### 2.1 표준 및 기술 참조

| 문헌 | 활용과 한계 |
|---|---|
| ISO 9283:1998, Manipulating industrial robots — Performance criteria and related test methods | §6.5 계측 불확도, §6.6 하중, §7.2 위치 정확도/반복성, §7.4 위치 안정화 시간, §7.5 오버슈트, §9 minimum posing time. 공식: https://www.iso.org/standard/22244.html ; 조항 열람본: https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf |
| ISO 230-2:2014, Test code for machine tools — Part 2 | 직접 측정에 의한 수치제어 개별 축 위치 정확도/반복성. 다축 동특성 또는 부품 안정화의 대용은 아님. https://www.iso.org/standard/55295.html |
| Berscheid, L., Kröger, T. (2021), Robotics: Science and Systems XVII, Jerk-limited Real-time Trajectory Generation with Arbitrary Target States | 저크 제한, 축별 제약, 다축 시간 동기화. 제어 입력 생성기이지 구조응답이나 공차 달성 보증은 아님. https://www.roboticsproceedings.org/rss17/p015.html ; https://www.roboticsproceedings.org/rss17/p015.pdf ; https://doi.org/10.15607/RSS.2021.XVII.015 |
| Singer, N. C., Seering, W. P. (1990), ASME Journal of Dynamic Systems, Measurement, and Control 112(1), 76–82 | 입력 성형 기초, 원저의 MIT 보고서(1988)도 공개. https://doi.org/10.1115/1.2894142 ; https://dspace.mit.edu/entities/publication/a4b1d339-171a-4641-80c4-85d8c48f166b |
| García-Herreros, I., Kestelyn, X., Gomand, J., Coleman, R., Barre, P.-J. (2013), Control Engineering Practice 21(3), 298–307 | 양단 구동과 가로보의 병진/회전 결합, 모델 식별 및 제어 비교. https://doi.org/10.1016/j.conengprac.2012.10.010 ; https://sam.ensam.eu/handle/10985/7016 |
| JCGM 100:2008(E), Guide to the Expression of Uncertainty in Measurement (GUM) | 불확도 예산, 결합 및 표현. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
| Modelica Standard Library 4.0.0, Translational.Components.SpringDamper | 병진 질량-스프링-댐퍼 구현 재사용. https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Components.SpringDamper.html |

### 2.2 운동학: 정지점 간 사다리꼴/삼각형 속도

[확립된 운동학에서 직접 유도; 아래 식 자체의 적용은 본 모델 제안.] 각 축의 대칭 가속·감속 한계 A_i>0 [m/s²], 속도 V_i>0 [m/s], 거리 D_i≥0 [m], 양끝 속도=0, 저크 무한 허용, 장애물 없음. 가속 구간 거리 A_i t_a²/2, 감속도 동일하고 등속 거리 V_i t_c. 따라서 임계 거리 Dcrit=V_i²/A_i.

$$
T_i=\begin{cases}
0,&D_i=0\\
2\sqrt{D_i/A_i},&0<D_i\le V_i^2/A_i\\
D_i/V_i+V_i/A_i,&D_i>V_i^2/A_i.
\end{cases}
$$

삼각형: t_a=√(D_i/A_i), t_c=0, Vpeak=A_i t_a. 사다리꼴: t_a=V_i/A_i, t_c=D_i/V_i−V_i/A_i, Vpeak=V_i. 총 T_i=2t_a+t_c [s]. 부호는 σ_i=sign(p*i−p0i). 가속 구간은 ai=σ_i A_i, 등속 0, 감속 −σ_i A_i. 시간의 원점은 각 이동 시작. 이 식은 최소 **운동학적 이동시간**이며 실제 안정화 시간은 포함하지 않는다. 관련 제약 기반 궤적 원저: https://www.roboticsproceedings.org/rss17/p015.pdf ; 사다리꼴 프로파일 유연 시스템 사례: Xining Cui, Yi Fang, Chaochen Gu (2025), Applied Sciences 15(4), 1791, https://www.mdpi.com/2076-3417/15/4/1791 .

독립 축이 동시 이동할 수 있고 단순 시간 동기화만 필요하다면 T0=max_i Ti. 기본 프로파일 q_i(t)를 T0/Ti배 시간 확장하여 q_i,sync(t)=q_i(t Ti/T0), 정지 축은 상수로 유지한다. 속도는 Ti/T0배, 가속도는 그 제곱배로 감소한다. 이 결과는 정지-정지, 축별 독립 제약일 때 성립하는 직접 유도식이다. 서로 다른 축 프로파일을 이렇게 늘리면 동시에 도착해도 직선 경로가 보장되지 않는다.

직선 동기 경로를 원한다면 p_ref(t)=p0+Δp s(t), s(0)=0,s(T)=1, Δp=p*−p0. s는 무차원, ṡ [1/s], s̈ [1/s²], s⃛ [1/s³]. 비영 이동 축에 대해서

$$
V_s=\min_i \frac{V_i}{|\Delta p_i|},\quad
A_s=\min_i \frac{A_i}{|\Delta p_i|},\quad
J_s=\min_i \frac{J_i}{|\Delta p_i|}.
$$

경로 매개변수의 거리 1에 대해 동일한 제약식 또는 저크 제한 궤적을 계산한다. 수식은 체인룰로 유도한 직선 경로 특수형이며 장애물 회피나 실제 경로 추종 오차는 별도 평가한다. 운동학적 동기화의 근거: https://www.roboticsproceedings.org/rss17/p015.html .

### 2.3 저크 제한 및 실제 축 응답

저크 제한에서는 각 상수 저크 구간에 다음의 정확한 운동학 갱신식을 사용할 수 있다(직접 적분):

$$
a_{k+1}=a_k+j_k h,\quad
v_{k+1}=v_k+a_k h+\tfrac12 j_k h^2,\quad
q_{k+1}=q_k+v_k h+\tfrac12 a_k h^2+\tfrac16 j_k h^3.
$$

h [s]는 내부 물리 적분 시간 간격, j [m/s³]는 구간 내 저크. 경계에서 구간을 분할한다. 축의 양방향 속도·가속도·저크 제약과 최종 상태를 만족시켜야 한다. 임의 초기 속도/가속도 및 비대칭 제약, 다축 동기화는 Ruckig 같은 공개 구현을 재사용하는 것이 권고된다. 논문 원본 및 당시 공개 코드: https://www.roboticsproceedings.org/rss17/p015.pdf ; https://github.com/pantor/ruckig . 실제 장비가 동일한 저크 프로파일을 실행하는지는 로그로 확인할 사항이다.

간단한 S-curve의 대안인 5차 정규화 궤적(본 보고서 유도)은 s(τ)=10τ³−15τ⁴+6τ⁵, τ=t/T, 0≤τ≤1. 끝점에서 속도와 가속도 0이다. 최대 |ṡ|=1.875/T, |s̈|=10√3/(3T²), |s⃛|=60/T³. 따라서 각 축의 D_i에 대해 T≥max(1.875D_i/V_i, √[(10√3/3)D_i/A_i], (60D_i/J_i)^(1/3))를 만족하면 이 궤적의 세 한계가 충족된다. 이는 시간 최적이라고 주장하지 않는다. Park 등(2013) §3.2의 5차 궤적 사용을 근거로 제안한 수식이다. https://journals.sagepub.com/doi/10.5772/56752

실제 축 엔코더 측 위치 q_b가 명령 q_r를 즉시 따라간다는 가정은 검증이 필요하다. 초기 버전에서는 **측정 q_b(t), a_b(t)를 직접 입력**으로 사용한다. 제어기까지 포함해야 한다면 별도 식별된 저차 폐루프 G_i(s) 또는 제어기 FMU를 사용한다. 예를 들어 G_i(s)=ω_si²/(s²+2ζ_siω_si s+ω_si²) 같은 근사는 실제 데이터로 확인된 경우에만 허용한다. s는 라플라스 변수 [1/s], ω_si [rad/s], ζ_si [1]. 구조진동과 같은 모드를 중복 계산하지 않도록 출력 위치를 구분한다. 근거: 실제 서보 및 유연모드 계측 https://journals.sagepub.com/doi/10.5772/56752 ; 제어기 의존성 https://jkspe.or.kr/journal/view.php?number=7297 . 범용 서보 계수: not found.

### 2.4 구조진동: 기초 가진 감쇠 진동자

핵심 모델. 움직이는 기초의 위치를 qb(t), 그 위에 매달리지 않고 탄성으로 결합된 부품점의 위치를 p(t)=qb(t)+x(t)+b라고 하자. x는 정적 평형에서 벗어난 동적 상대변위 [m], b [m]는 일정한 중력 처짐/좌표 오프셋 등 정적 편향이다. m_eff [kg], k [N/m], c [N·s/m], γ [무차원]에 대해

$$
m_{\rm eff}\ddot x+c\dot x+kx=-m_{\rm eff}\gamma\,a_b(t)+F_d(t).
$$

$$
\ddot x+2\zeta\omega_n\dot x+\omega_n^2x
=-\gamma a_b(t)+F_d(t)/m_{\rm eff},\quad
\omega_n=\sqrt{k/m_{\rm eff}},\quad f_n=\omega_n/(2\pi),\quad
\zeta=\frac{c}{2\sqrt{k m_{\rm eff}}}.
$$

a_b [m/s²], F_d [N]는 외력의 해당 좌표 성분. 강체 기초+단일 질점이면 γ=1이다. 일반 모드에서는 γ가 기초 운동과 모드 형상의 참여계수이며 방향/부호와 정규화 정의를 기록해야 한다. ω_n [rad/s], f_n [Hz], ζ 무차원. 위 식은 선형 질량-스프링-댐퍼 뉴턴 방정식의 직접 유도이다. γ=1,Fd=0,b=0인 경우 P(s)=p(s)/qb(s)=(2ζω_n s+ω_n²)/(s²+2ζω_n s+ω_n²)이며 Park 등(2013) Eq.(1)의 포크 끝단 모델과 같다. https://journals.sagepub.com/doi/10.5772/56752 ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Components.SpringDamper.html

다축 확장(권고): z_j [m]를 j번째 모드의 정규화된 변위, Γ_ji [1]를 i축 가진 참여율, H_j [1]를 부품점 벡터 변위 기여라고 할 때

$$
\ddot z_j+2\zeta_j\omega_j\dot z_j+\omega_j^2 z_j
=-\sum_i\Gamma_{ji}a_{b,i},\qquad
\mathbf p=\mathbf q_b+\mathbf b+\sum_j\mathbf H_j z_j .
$$

하중 위치에 따른 모드 변화가 크면 질량·강성·감쇠 행렬 M,C,K와 기초 입력 B를 사용하는 M z̈+C ż+Kz=−B a_b+F로 확장한다. 일반화 좌표 단위가 회전이면 각 행/열에 대응하는 관성·강성 단위도 달라지므로 위의 병진 단위를 일괄 적용하지 않는다. 이 확장은 직접 제안한 선형 모달 근사이며 H형 장비의 결합 연구와 포크 모드 FRF가 근거다. https://doi.org/10.1016/j.conengprac.2012.10.010 ; https://doi.org/10.3390/e24081153 ; https://journals.sagepub.com/doi/10.5772/56752

### 2.5 하중·스팬과 강성 연결

[직접 유도, 제한된 이상 형상에서만] 끝에 집중 질량이 있는 질량 무시 Euler–Bernoulli 외팔보의 선형 끝단 강성은 k_tip=3EI/l³, 정적 처짐은 δ=F/k_tip, 고유진동수 f_n=(1/2π)√(3EI/(m_eff l³)). E [Pa], I [m⁴], l [m], EI [N·m²]. 동일 강성에서 질량만 증가한다면 f_n(m2)/f_n(m1)=√(m_eff,1/m_eff,2). 하중 증가가 강성·제어·경계조건까지 바꾸는 경우 이 식을 일반화하지 않는다. 외팔보 근사 및 위치 변화 사례: Demian Escurra, Luis M. Prieto, Luis E. Vázquez, Shu-Hao Liang, Marnel Altius (2026), Engineering Proceedings 159(1), 53 (ICEIB 2026), https://www.mdpi.com/2673-4591/159/1/53 .

이상적인 단순지지 보 중앙 집중하중의 경우 선형 보 이론에서 k=48EI/L³이지만, 실제 갠트리의 베어링·가이드·볼트·보 단면·볼스크루·벨트·서보를 포함한 강성으로 치환하면 안 된다. 본 계산은 형상별 강성의 차이를 설명하기 위한 이론적 유도(경계조건이 다른 외팔보 근거 위 문헌)이다. 실제 적용은 정적 하중-변위 시험(ΔF/Δx, N/m) 또는 FRF로 독립 교정한다. 실제 구조·연결부의 모델링 필요성: https://doi.org/10.1016/j.conengprac.2012.10.010 ; https://doi.org/10.3390/e24081153 . 갠트리 전반의 k(L,m) 표준 계수: not found.

### 2.6 H형 양단 구동의 차동 모드

양쪽 평행 축 YL,YR의 간격 L, 중앙 위치 y=(YL+YR)/2, 차동 오차 esync=YL−YR, 회전각 θ=arcsin(esync/L)≈esync/L(작은 각도)로 둔다. y,esync [m], θ [rad], L [m]. 부품점이 중앙에서 가로보 방향 h_x [m] 떨어졌다면 부호 규약을 이에 맞춰 y_tool≈y+h_xθ+z_flex+b_y로 계산한다. 좌표 부호는 실제 설치와 일치시킨다. Han 등(2026)의 H형 등가 좌표와 García-Herreros 등(2013)의 병진/회전 모델에 근거한 소각도 축소식이다. https://jkspe.or.kr/journal/view.php?number=7297 ; https://doi.org/10.1016/j.conengprac.2012.10.010

최소 회전 방정식(본 보고서의 평형점 주변 선형화):

$$
J_\theta\ddot\theta+c_\theta\dot\theta+k_\theta\theta
=(L/2)(F_L-F_R)+\tau_{\rm off}(t)+\tau_d(t).
$$

Jθ [kg·m²], cθ [N·m·s/rad], kθ [N·m/rad], FL,FR [N], τoff,τd [N·m]. 오프셋 질량이 가속할 때 관성 모멘트의 크기는 단순 고정 레버에서 m_h a h_x에 비례한다. 하중 중심이 이동하는 경우 Jθ(xh), 동적 결합과 제어기의 추력 배분이 변하므로 상수 계수 방정식은 국소 근사다. 측정된 차동 응답을 그대로 입력하는 단계부터 시작하고, 직접 추력 또는 식별 전달함수가 확보된 때만 회전 ODE를 예측에 사용한다. Xie, H., Wang, Q. (2022), Entropy 24(8), 1153은 위치 의존 관성을 실제 FRF 식별과 연결했다. https://www.mdpi.com/1099-4300/24/8/1153 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9407488/

중요: X/Y/Z의 도착 동기화와 YL/YR의 실제 물리 동기화는 다른 문제다. 두 축이 같은 시간에 목표 명령을 끝내도 내부 오차가 남을 수 있다. 이 차이를 실제 갠트리 실험에서 분석한 문헌: https://www.researchgate.net/publication/268196614_Adaptive_robust_synchronous_control_with_dynamic_thrust_allocation_of_dual_drive_gantry_stage ; https://doi.org/10.1016/j.conengprac.2012.10.010 .

### 2.7 잔류 진동으로부터 안정화 시간 계산

tm 이후 기초가 정지하고 외란이 없으며 0<ζ<1이라면 Δ=t−tm≥0, 초기 x0=x(tm), v0=ẋ(tm), α=ζω_n [1/s], ω_d=ω_n√(1−ζ²) [rad/s]에 대해 직접 풀면

$$
x(\Delta)=e^{-\alpha\Delta}\left[x_0\cos(\omega_d\Delta)+
\frac{v_0+\alpha x_0}{\omega_d}\sin(\omega_d\Delta)\right],
$$

$$
R_0=\sqrt{x_0^2+\left(\frac{v_0+\alpha x_0}{\omega_d}\right)^2},\qquad
|x(\Delta)|\le R_0e^{-\alpha\Delta}.
$$

R0 [m]는 종료 순간 모드의 포락선 초기 진폭이며, 이동거리 D나 전체 peak-to-peak와 동일하지 않다. 잔류 정적 오차가 b_eff [m]이고 허용대역 반폭 ε [m]이라면 ε_eff=ε−|b_eff|. ε_eff>0, R0>0, α>0이면 충분조건으로서

$$
T_{\rm env}=\max\left(0,\frac{1}{\zeta\omega_n}
\ln\frac{R_0}{\epsilon_{\rm eff}}\right).
$$

로그의 분자/분모는 같은 변위 단위. R0=0이면 포락선 지연 0. ε_eff≤0이면 일반적인 감쇠만으로 목표 공차 충족을 보장할 수 없어 안정화 불확정(또는 정상상태 실패) 처리한다. ζ=0에서 지속진동은 일반적으로 감쇠하지 않으며, ζ≥1은 별도 실근 해 또는 수치 적분으로 판정한다. 이 식은 2차 모델에서 유도한 **보수적 상계**, 실제 마지막 대역 진입 시각과 같다고 주장하지 않는다. 여러 모드에서는 Σ|H_j|R_j exp(−α_j Δ)+|b|≤ε인 최초 시각을 탐색하거나 직접 궤적 판정한다. 근거 모델: https://journals.sagepub.com/doi/10.5772/56752 . 다축 임의 조건에서 이 상계의 실측 오차 범위: not found.

흔히 쓰는 4/(ζω_n) 형태는 단일 감쇠 지수의 약 2% 진폭 대역에 해당하는 근사(−ln(0.02)=3.912)이며, 실제 부품의 절대 µm 공차나 tm 기준 잔류 진폭을 무시하는 방식은 권고하지 않는다. 본 문단의 값은 위 유도식에서 계산한 값이다. https://journals.sagepub.com/doi/10.5772/56752

### 2.8 안정화의 두 정의: ISO와 제조 공정 판정

[표준] ISO 9283:1998 §7.4, Figures 15–16, Table 11은 도달한 위치 주위의 대역에 최초 들어온 때부터 그 대역에 머무는 때까지의 시간을 재고 반복한 세 시험의 평균을 보고한다. 대역은 반복성 또는 제조자 규정으로 설정된다. 이는 목표 명령에 대한 절대 위치 오차가 0이라는 뜻이 아니다. 공식 및 조항: https://www.iso.org/standard/22244.html ; https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf

[권고: TAKT 공정 지표] 제조 공정에서는 목표 기준 p*를 사용해야 한다. 축별 공차 ε_i>0에 대해 무차원 지표

$$
g(t)=\max_i \frac{|p_i(t)-p_i^*|}{\epsilon_i}.
$$

각 축 분모는 해당 축의 반폭 공차 [m]. 필요 시 각도 항 |θ−θ*|/εθ 추가. 원형 위치 허용대역이면 g=||p−p*||_2/ε로 정의하고 두 정의를 혼용하지 않는다. 유지시간 H [s], 기록 종료 tend를 정하고

$$
t_s=\inf\{t\ge t_m:g(u)\le 1\ \forall u\in[t,t+H]\}.
$$

추가 검증으로 일정 관찰기간 끝까지 재이탈하는지 기록하고, 가능하면 포락선 상계 또는 독립 인터록을 적용한다. tr≥ts+H로 하고 gripper/PLC 조건도 별도 확인한다. Tmove=tm−t0, Tpost=ts−tm, Tready=tr−t0 [s]. 첫 진입 시각만으로 완료하지 않는다. 측정 종료까지 H 확보가 안 되었거나 대역을 재이탈하면 검열(censored) 또는 실패로 표시한다. ISO 정의와 공정 목표 정의의 차이는 보고서에 함께 보존한다. 근거: https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf

### 2.9 입력 성형은 선택 가능한 레버

ZVD(zero vibration and derivative) 성형기의 원래 명령 r(t)에 대한 합성은 r_sh(t)=Σ_{i=1}^3 A_i r(t−T_i). 0≤ζ<1의 단일 모드, K=exp(−πζ/√(1−ζ²)), ω_d=ω_n√(1−ζ²):

$$
(A_1,A_2,A_3)=\frac{(1,2K,K^2)}{(1+K)^2},\quad
(T_1,T_2,T_3)=(0,\pi/\omega_d,2\pi/\omega_d).
$$

A_i는 무차원, 합 1; T_i [s]. 종료시간에 T3가 추가되므로 전체 공정 시간은 재계산해야 한다. Park 등(2013) Eq.(2)–(6)의 공개 HTML에서 Eq.(4) 좌변이 A2로 중복 표기되어 있는데, 세 번째 임펄스의 계수 A3로 해석한 것이다(정규화 합 1). 원저 Singer & Seering(1990), https://doi.org/10.1115/1.2894142 ; Park 등(2013), https://journals.sagepub.com/doi/10.5772/56752 .

[장비 의존] 모든 S-curve 또는 ZVD가 항상 총 이동시간을 단축한다는 증거는 not found. 고유진동수 오식별, 다중 모드, 센서 노이즈, 제어기 포화, 이미 존재하는 성형기의 중복 적용 시 별도 검증해야 한다. 특정 기판 로봇에서 성형 지연을 감수한 진동 감소가 보고됨: https://journals.sagepub.com/doi/10.5772/56752 . PPP 실험의 감소율 및 주파수 비율 의존성: https://www.mdpi.com/2673-4591/159/1/53 .

## 3. (c) 공개 계수와 측정 조건

아래 값은 문헌별 사례이지 장비군의 사양 범위 또는 통계적 모집단 신뢰구간이 아니다. 직접 원문을 읽을 수 있었던 자료와 색인에 노출된 원문 본문/표만 확인한 자료를 구분한다.

| 출처/장비 | 계수 또는 조건 | 독립 식별 및 측정 조건 | 적용상 주의 |
|---|---|---|---|
| Cheol Hoon Park, Dong Il Park, Joo Han Park (2013), International Journal of Advanced Robotic Systems, Vibration Control of Flexible Mode for a Beam-Type Substrate Transport Robot. https://journals.sagepub.com/doi/10.5772/56752 | 무하중 11.4 Hz, ζ=0.01; 적재 15.2 kg에서 5 Hz, ζ=0.01(성형 설계값). 기판 1100×1400×4 mm | §4, Fig.8; §5.2, Fig.10–11: 0–500 Hz swept-sine, P1축 엔코더 및 포크 끝 레이저의 FRF; 무하중 모드의 감쇠는 재구성 FRF에 사용. §6.2 적재 실측 | 적재 감쇠의 별도 교정 불확도 not found. 포크 스팬/유효 질량/모드 참여계수의 독립 수치 not found. H형 갠트리 자체가 아님. |
| Han, J. H., Lee, S., Lee, G. H., Lee, H. G., Jang, H. S., Jeon, B. W., Kim, T. S., Im, H. S., Yoon, J. Y. (2026), J. Korean Soc. Precis. Eng. 43(8), 825–835. https://jkspe.or.kr/journal/view.php?number=7297 ; https://doi.org/10.7736/JKSPE.025.00044 | Table 1: 가로보 0.036 kg, 하중 0.385 kg, 각 VCM 0.3625 kg, Lc 0.25 m, 하중 오프셋 거리 0.0175 m, 축 점성 마찰 9 및 11 N·s/m, 쿨롱 마찰 1.4 및 2.4 N, 접합 회전 강성 kc 290 N·m/rad | 두 VCM을 사용한 HIL 모형, 레이저 LK-G80 위치 측정. Table 1 계수의 개별 식별 절차/불확도는 직접 재열람하지 못함: not found | 강성은 회전 접합 파라미터이지 병진 k 또는 전체 합성 kθ와 자동으로 같지 않다. 축 점성 마찰은 모달 감쇠 c가 아님. |
| Cong Li, Bin Yao, Xiaocong Zhu, Qingfeng Wang (2014), IEEE/ASME AIM, 316–321. https://doi.org/10.1109/AIM.2014.6878098 ; https://www.researchgate.net/publication/268196614_Adaptive_robust_synchronous_control_with_dynamic_thrust_allocation_of_dual_drive_gantry_stage | 하중 헤드 25.5 kg; M1=61.31 kg, M2=32.19 kg; Y축 정현파 진폭 0.15 m, 0.5 Hz; X축 헤드 진폭 0.2 m, 0.1 Hz | 실제 양단 구동 산업용 스테이지, 엔코더 0.5 µm 분해능, 제어 5 kHz. §V, Fig.4–10. 저자가 공개한 논문 본문 열람 | 연속 정현파 추종 실험이지 정지 후 안정화 실험은 아니다. 스팬 및 전체 불확도 not found. |
| Xining Cui, Yi Fang, Chaochen Gu (2025), Applied Sciences 15(4), 1791. https://www.mdpi.com/2076-3417/15/4/1791 ; https://doi.org/10.3390/app15041791 | UR5e에 잡힌 PP 유연 부품+센서 약 0.4 kg, fn≈5.58 Hz, ζ≈0.01, 이동 0.55 m, Vmax=0.65 m/s, Amax=2.4 m/s² | 충격 해머 시험, 끝단 ICM-20602 가속도계 500 Hz; 안정화 기준 가속도 ±2 m/s² | 직교 갠트리가 아닌 유연부품 운반 비교 사례. 변위 안정화로 대체하지 않음. 원시 데이터 공개 아님. |
| Demian Escurra, Luis M. Prieto, Luis E. Vázquez, Shu-Hao Liang, Marnel Altius (2026), Engineering Proceedings 159(1), 53, ICEIB 2026. https://www.mdpi.com/2673-4591/159/1/53 | 평균 fn=15.34±1.9 Hz, ζ=0.032±0.007(논문 보고 평균±값), 특정 성형기 fn=11.1 Hz, ζ=0.035 | 0.192 m, 0.30 m/s, 2.20 m/s² X축 이동, Y 위치 0.045/0.095/0.145 m, 최대 Z 돌출 조건; FFT 및 로그 감쇠, 9회 평균; MPU-6050 400 Hz, 35 Hz 필터 | 분산의 정의/신뢰수준은 별도로 확인해야 함. 0.6–1.4 주파수 비율은 해당 성형기의 시뮬레이션 가이드이며 본 모델의 보편적 작동 범위가 아님. 원시자료 요청 방식. |

문헌 사례의 단순 관측 범위를 정리하면, 서로 다른 형상의 운반 시스템에 대해 fn의 보고 사례는 약 5–15.34 Hz(평균 대표값 비교; 개별 최대값이 아님), ζ는 0.01–0.035(대표값 비교)다. 그 범위 밖의 장비가 불가능하다는 의미는 없다. 출처: https://journals.sagepub.com/doi/10.5772/56752 ; https://www.mdpi.com/2076-3417/15/4/1791 ; https://www.mdpi.com/2673-4591/159/1/53 . 특히 11.4→5 Hz 변화는 적재 효과를 단일 상수로 무시할 수 없는 직접 사례다. 일반적인 산업 갠트리의 유효 질량, N/m 강성, 모달 감쇠 N·s/m, 가진 참여율 γ의 제조사 간 통계 범위: **not found**.

### 3.1 계수 식별 방법 및 독립성

1. 실제 적재·그리퍼·스팬·위치를 고정하고 외부 레이저를 부품점 또는 포크 끝단에 설치한다. 명령·엔코더·외부 계측의 시간축을 공유한다. 작은 가진의 sweep 또는 충격 시험으로 FRF를 계산한다. FRF의 예: H(ω)=X(ω)/A(ω) [s²] (변위/가속도) 또는 P(ω)=P_position(ω)/Q_base(ω) [1]; 입출력 종류를 명시한다. Park 등(2013) Fig.10–11: https://journals.sagepub.com/doi/10.5772/56752 .
2. 자유 감쇠에서 동일 부호 봉우리 A_j,A_(j+n) [m]와 시각 t_j,t_(j+n) [s]를 사용한다. δ_log=(1/n)ln(A_j/A_(j+n)), n은 지나간 주기 수(무차원). T_d=(t_(j+n)−t_j)/n, f_d=1/T_d [Hz], ζ=δ_log/√(4π²+δ_log²), f_n=f_d/√(1−ζ²). 단일 지배 모드의 자유응답에서 유도된다. 오프셋을 제거하고 초기/말기 피크 및 노이즈 영향을 확인한다. Escurra 등(2026) Eq.(3)의 로그 감쇠 방법: https://www.mdpi.com/2673-4591/159/1/53 .
3. 측정한 k와 f_n으로 m_eff=k/(2πf_n)², c=2ζm_eff(2πf_n)을 환산할 수 있다. 반대로 f_n과 ζ만 있으면 m_eff,k,c 각각은 유일하게 정해지지 않는다. γ는 알려진 실제 가진 입력과 외부 위치의 전달함수 크기/위상으로 식별한다. 계산은 §2.4에서 유도. 관련 표준 물리 부품: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Components.SpringDamper.html .
4. 위치·질량·스팬 조건별 계수표와 불확도를 작성하고, 검증 시험의 응답은 적합 과정에 사용하지 않는다. 모델 입력과 검증 변수의 불확도 분리는 GUM 및 Eça, Dowding, Roache (2020), Verification & Validation Symposium, https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

## 4. 운영 범위 및 모델 실패 조건

| 조건 | 유효성 판정(권고) | 근거 및 한계 |
|---|---|---|
| 선형 소변형, 고정 파지, 고정 하중/위치, 정상 제어 | 단일 모드 후보. FRF와 링다운의 지배 피크가 일치하고 생략 모드의 예측 오차가 사전 오차 예산 이내일 때 사용 | 포크 실측과 재구성 FRF: https://journals.sagepub.com/doi/10.5772/56752 |
| 적재·돌출·스팬·횡방향 위치 변화 | 조건별 계수표/다모드/시간가변 모델. 보간 범위와 입력 변화율도 검증 | https://doi.org/10.3390/e24081153 ; https://www.mdpi.com/2673-4591/159/1/53 |
| 두 구동축 비동기, 편하중, 가로보 비틀림 | 차동 좌표·회전 모드 포함; 한 축 속도만으로 판단 금지 | https://doi.org/10.1016/j.conengprac.2012.10.010 ; https://doi.org/10.1109/AIM.2014.6878098 |
| 마찰/백래시/구동 포화/제어기 변경 | 선형 계수 재식별 또는 비선형/제어기 FMU. 마찰의 작동 방향 및 정지 조건 기록 | 한 제어기에서 설정과 응답이 바뀐 사례: https://jkspe.or.kr/journal/view.php?number=7297 ; 모터 스테이지의 속도 제한/마찰 영향: https://journals.sagepub.com/doi/10.1177/1687814016680192 |
| 공작물 자체의 유연성, 포크 여러 모드, 변위 측정점 불일치 | 부품점 별도 모달 출력과 추가 모드. 엔코더만으로 확인 금지 | https://journals.sagepub.com/doi/10.5772/56752 ; https://www.mdpi.com/2076-3417/15/4/1791 |
| 미끄럼, 충돌, 흡착력 손실, 로프 매달림, 액체 슬로싱 | 본 모형의 가정 위반. 별도 물리/안전 상태로 전환. 진자/접촉 모형으로 확대할 때 별도 검증 | 본 모형의 명시적 제외 가정. 선형 스프링-댐퍼 모델 정의: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Components.SpringDamper.html |
| 계측 불확도가 목표 오차와 비슷하거나 기록 종료 전 재이탈 | 확정 안정화로 표시하지 않고 indeterminate/censored. 측정 방식 개선 | ISO 9283 §6.5, §7.4: https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf ; GUM: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |

확립된 일반 수치 한계(최대 허용 가속도, 스팬, 하중비, 저크, 모드 수, 감쇠비, 모델 실패 임계 주파수비): **not found**. 위 표에서 제시한 운영 전환 규칙은 모델의 가정과 관찰 가능한 오차를 기준으로 만든 공학적 권고다. 예를 들어 특정 장비의 15.2 kg 사례를 다른 갠트리의 정격 하중으로 사용하면 안 된다. 제어 방법 간 비교도 동일한 하중, 동일 궤적, 동일 측정 대역이어야 한다. https://journals.sagepub.com/doi/10.5772/56752 ; https://jkspe.or.kr/journal/view.php?number=7297

## 5. (d) 공개된 적재 이동 위치 오차/변위 시계열과 계측 불확도

### 5.1 가장 가까운 실측: 포크형 이송 로봇

Park, Park & Park (2013), International Journal of Advanced Robotic Systems. 원문 §4, §5.2, §6.1–6.2, Figures 8, 10, 11, 13, 14(a)(b), Table 2를 직접 열람했다. https://journals.sagepub.com/doi/10.5772/56752

| 조건 | 관측값 | 원문 위치 |
|---|---|---|
| 무하중, P1 수직 1 m 하강 후 | 11.4 Hz, 잔류 진동 최대 peak-to-peak 0.47 mm | Fig.8, §4 |
| 무하중, 성형 적용 | 최대 peak-to-peak 0.19 mm, 궤적에 0.0877 s 추가 | Fig.13, §6.1 |
| 15.2 kg 기판 적재, 성형 미적용 | 5 Hz, 최대 peak-to-peak 13.5 mm; 보고된 최대 가속도 3.45 m/s² | Fig.14(a), §6.2 |
| 동일 적재, ZVD 적용 | 최대 peak-to-peak 0.8 mm; 보고된 최대 가속도 0.65 m/s² | Fig.14(b), §6.2 |

전체 표의 출처: https://journals.sagepub.com/doi/10.5772/56752 . 위 원문은 포크 끝 변위를 공개한 그림과 요약값이다. 13.5→0.8 mm의 상대 감소는 (13.5−0.8)/13.5≈94.1%(분모는 무성형 적재 peak-to-peak)로 직접 계산된다. 이것은 목표 절대 위치 오차 감소율이나 안정화 시간 감소율과 같지 않다. 1 m 이동이 명시된 것은 Fig.8 무하중 조건이다. Fig.14 적재 조건의 정확한 시각별 입력 궤적·구체적 이동 거리·동일 초기 조건 보증은 not found.

Table 2 계측 사양: 기준거리 150 mm, 측정범위 ±10 mm, 분해능 2 µm, 샘플 주기 100 µs, 반복 정도 0.5 µm. 장착된 레이저를 통한 포크 끝 계측이다. 전체 동적 교정 성적서, 확대불확도 U, 원시 ADC/DAQ 시간열 CSV, 절대 목표 위치와 편향, 각 반복 시험 자료: **not found**. 분해능·반복 정도를 확대불확도로 대신하지 않는다. 동일 논문 Table 2: https://journals.sagepub.com/doi/10.5772/56752 .

실제 다운로드용 원시 표가 아니므로 Fig.14를 디지타이즈할 경우 축 보정 및 그림 해상도에 따른 추가 불확도, 시각 정렬, 원본 곡선 식별이 필요하다. 본 조사에서는 디지타이즈하지 않았고, 수치 예측 오차를 실측해 검증했다고 주장하지 않는다.

### 5.2 H형 갠트리 HIL의 적재 상태 정지 응답

Han 등(2026), J. Korean Soc. Precis. Eng. 43(8), 825–835, Precision Synchronization Control of Dual-drive Gantry Stage via Sliding-mode Controller with Torque Disturbance Compensation, https://doi.org/10.7736/JKSPE.025.00044 ; https://jkspe.or.kr/journal/view.php?number=7297 .

검색 색인에 공개된 원문 본문/그림 설명 및 Table 1–3을 확인했다. §2의 시험기는 회전 모터 하중이 부착된 두 VCM HIL이고, 각 모터는 Keyence LK-G80으로 위치를 측정한다. Fig.5에서 이동 후 3 µm 대역의 안정화 시간은 conventional master–master 215.4 ms, SMC-UDE 50.2 ms로 보고되었다. 감소율은 (215.4−50.2)/215.4≈76.7%이다. Fig.6은 정지 토크 외란 중 동기 오차, Fig.7은 이동 외란 중 동기 오차를 보여준다. Table 3은 외란 종류별 요약값이다. https://jkspe.or.kr/journal/view.php?number=7297

이것은 해당 시험기 및 제어기 비교다. 실제 산업 장비의 실부품 TCP 기준 위치 안정화와 동일하지 않다. 원문 페이지 직접 재열람은 cache miss, DOI 재열람도 실패했으므로 Fig.5의 전체 시간축·축별 실제 명령 가속도·기록 샘플링 주기·교정 성적서·원시 데이터 파일·정확한 대역 유지시간은 **not found**. 결과 그림 위치는 확인되었지만 수치열을 독립 추출하지 않았다.

제조사 Keyence LK-G80 사양: 확산 반사 기준거리 80 mm, 범위 ±15 mm, 직선성 ±0.05% F.S., 반복 정도 0.2 µm(표준 SUS 타깃, 기준거리, 4096회 평균 조건), 선택 가능한 샘플 주기 20/50/100/200/500/1000 µs. 이 반복 정도가 해당 고속 실험에서 실현되었다는 근거는 not found. 동적 계측 불확도가 3 µm 대역보다 충분히 작다고 확정할 수 없다. 출처: https://www.keyence.com/products/measure/laser-1d/lk-g3000/models/lk-g80/ ; https://www.keyence.co.kr/products/measure/laser-1d/lk-g3000/models/lk-g80/ .

### 5.3 실제 산업용 양단 구동 추종 자료: 정지 검증과 구분

Cong Li, Bin Yao, Xiaocong Zhu, Qingfeng Wang (2014), IEEE/ASME International Conference on Advanced Intelligent Mechatronics, pp.316–321. 저자 Bin Yao가 공개한 원문 §V를 직접 열람했다. https://doi.org/10.1109/AIM.2014.6878098 ; https://www.researchgate.net/publication/268196614_Adaptive_robust_synchronous_control_with_dynamic_thrust_allocation_of_dual_drive_gantry_stage .

25.5 kg 헤드, Fig.4 명령, Fig.5(Set1) 및 Fig.8(Set2) Y축 추종 오차. 저자의 보고에서 Set1 정적 추력 배분은 최대 약 100 µm, 동적 배분은 70 µm 미만; Set2의 동적 배분은 50 µm 미만. Fig.6–7,9–10은 제어 입력. 엔코더 분해능 0.5 µm, 제어 갱신 0.2 ms. 교정 불확도 U와 디지털 원시표 not found. 주기 운동에서의 추종 오차이므로 정지 후 settling time으로 환산하지 않는다. 제어기와 편하중 모형의 독립 검증 후보로만 활용한다. 출처 동일.

### 5.4 공개 원시 데이터 후보: RoboLoc-G (2025)

Tomás Domínguez-Bolaño, Ángel Carro Lagoa, Valentín Barral Vales, Carlos J. Escudero, José A. García-Naya (2025), Zenodo, RoboLoc-G: Multisensor Localization Dataset from a Robotic Gantry System. v1 공개 메타데이터를 직접 열람했다. https://zenodo.org/records/15857197 ; 후속 버전 메타데이터 https://zenodo.org/records/15989282 .

실제 3축 갠트리, 작업영역 5.3×5.2×1 m로 설명된 장비, LinuxCNC 및 엔코더, OptiTrack. 명령 파일과 위치 로그가 별도 ZIP으로 공개된다. 구체적 파일 위치:
- GANTRY_LINUX_CNC.zip → GANTRY_LINUX_CNC/{take}_gantry.ngc
- GANTRY_MEASUREMENTS.zip → GANTRY_MEASUREMENTS/{take}_gantry.csv
- OPTITRACK_MEASUREMENTS_CSV.zip → OPTITRACK_MEASUREMENTS_CSV/{take}_optitrack.csv
- GROUND_TRUTH.zip → {take}_ground_truth_gantry.csv, {take}_ground_truth_optitrack.csv
- OPTITRACK_CALIBRATION.zip → 카메라 캘리브레이션 파라미터
- take: circle, random1, random2, zigzag1~4, still. 메타데이터는 OptiTrack 시각을 +0.016 s 정렬할 필요가 있다고 명시한다.

출처: https://zenodo.org/records/15857197 . 본 조사에서는 ZIP 내부를 다운로드/파싱하지 않았다. 장비 설명의 sub-centimeter precision은 실험 목적에 대한 개괄적 표현이며 각 정지 구간의 확대불확도가 아니다. 탑재 질량·스팬(작업영역과 구분)·고주파 링다운 계측 대역·G-code에서 실제 적용된 가속도/저크·각 이동의 정지 유지 이력: not found. 특히 가공된 ground truth는 갠트리 자체 계측을 참조하므로 독립 외부 OptiTrack과 구분한다. 이 자료는 파일 형식·동기화·좌표 처리 검증에 가치가 있지만 정밀 적재 안정화 모델의 완전한 검증 증거는 아니다.

### 5.5 가속도 자료 및 기타 비교군

Cui, Fang & Gu(2025), Applied Sciences 15(4), 1791: 충격 해머로 유연부품 모드를 식별하고 점대점 이동 후 끝단 가속도(500 Hz)를 기록했다. 논문은 가속도 기준으로 안정화 시간을 정의하고 데이터는 저자 요청 방식이며 공개 원시 파일이 아니다. https://www.mdpi.com/2076-3417/15/4/1791 . 변위 trace not found.

Escurra 등(2026), Engineering Proceedings 159(1), 53: PPP Cartesian AOI 플랫폼의 post-stop 가속도 RMS 감소 및 설정 의존성을 보고한다. Figure 1은 시뮬레이션, Figure 2는 실험 RMS 감소와 주파수비 관계; 위치 오차 원시 시계열 및 직접 변위 교정은 not found. 데이터는 저자 요청 방식이다. https://www.mdpi.com/2673-4591/159/1/53 . 가속도 이중 적분을 한다고 절대 위치 오차가 자동으로 확보되지는 않는다(적분 상수·바이어스가 필요; 수학적 성질).

García-Herreros 등(2013), Control Engineering Practice: 두 점대점 시험과 Ballbar 시험의 존재를 출판사 초록/본문 발췌에서 확인했다. 기관 저장소에는 저자 원고 PDF가 있으나 이 조사에서는 해당 PDF 열기가 실패했다. 해당 시험의 그림 번호, 측정 하중/공차, 원시 응답과 교정 불확도 상세는 not found. https://www.sciencedirect.com/science/article/pii/S0967066112002328 ; https://sam.ensam.eu/handle/10985/7016 .

### 5.6 계측 불확도 설계

[표준 및 본 보고서 제안] ISO 9283 §6.5는 계측기의 교정 및 불확도 추정·기록을 요구하며 시험 대상 특성 크기에 대해 총 계측 불확도 한계를 제시한다. 해당 조항의 25%는 ISO 특성 시험 조건이며, 모든 현장 허용오차의 보편적인 대체 공식이 아니다. https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf

측정 모형을 p_meas=f(reading,scale,offset,alignment,temperature,time,...)로 선언한다. 입력 표준 불확도 u_i, 민감도 g_i=∂f/∂x_i, 공분산 cov_ij를 사용하여 선형 전파:

$$
u_p^2=\sum_i g_i^2u_i^2+2\sum_{i<j}g_i g_j\,{\rm cov}_{ij},\quad U_p=k_{\rm cov}u_p.
$$

u_p,U_p [m], k_cov 무차원 포함계수. 분해능 Δx의 양자화 오차가 균등하고 독립이라는 가정하에 u_quant=Δx/√12이다. 시간 동기 오차 u_t [s]는 운동 중 근사적으로 |v|u_t [m]의 위치 오차 기여가 있으므로 함께 평가한다. 이 수식은 GUM의 불확도 전파 원리를 적용한 것이며 분포와 포함계수의 선택은 실제 시험 보고서에 근거해야 한다. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

권고: 시계열 각 샘플에 센서 잡음만이 아니라 정렬·스케일·타임스탬프·동특성 보정의 불확도를 포함한다. 지연의 불확도는 대역 교차 부근의 기울기가 작을 때 단순 Δe/|ė|가 불안정해질 수 있으므로 오차 대역과 재표본화로 검토한다. 공정 통과의 보수적 기준 예는 |e_meas|+U_p≤ε. 반대로 |e_meas|−U_p>ε이면 확실한 범위 밖, 그 사이는 미확정이다(본 보고서 권고). 계측 근거: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

외부 위치 계측의 한 예: Renishaw XL-80 제조사 사양은 선형 측정 정확도 ±0.5 ppm, 분해능 1 nm, 최대 취득 50 kHz, 최대 속도 4 m/s다. 해당 사양은 실험 설치의 전체 동적 불확도를 대신하지 않으며 이번 연구의 논문들이 모두 사용한 센서라는 뜻도 아니다. https://www.renishaw.com/en/--8268

## 6. (e) 독립 보류 검증(held-out validation) 계약

### 6.1 구분: 현재 확보한 공개 사례 vs 새로 수행할 블라인드 시험

위 공개 논문의 응답 요약과 그래프 위치를 이미 읽었으므로, 이를 본 보고서가 사전 블라인드한 검증 결과라고 부를 수 없다. 완전한 사전등록 및 독립 보류 시험을 실제 완료한 상태도 아니다. 다음은 장비에 적용할 **실행 가능한 사전등록 계획**이다. 계수 식별 데이터와 검증 대상 시계열을 분리하고 결과 열람 전에 계획/소스 버전/계수를 동결한다. Eça, L., Dowding, K., Roache, P. J. (2020), Verification & Validation Symposium, DOI 10.1115/VVS2020-8826은 비교오차 S−D와 불확도를 구분하며 V&V20 자체는 단순 합불 규칙이 아니라고 설명한다. 해당 방법론을 기계 모형에 참고 적용하는 것이지 CFD 표준으로 로봇을 인증하는 것은 아니다. https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

### 6.2 신규 적재 갠트리 검증 사례 H1(수치는 제안 시험 조건, 문헌 실측값 아님)

실험 장비가 이 조건을 안전하게 실행 가능한 경우에 한한다. 정격 미확인이라면 사용하지 않고 실제 정격 이내의 별도 조건으로 **결과 열람 전** 다시 등록한다.

| 항목 | 동결할 값/이력 |
|---|---|
| 장비 | 직교 XY, 고정 Z, H형 양단 구동 여부/제어기 버전 기록 |
| 질량 및 형상 | 예시 부품 5.0 kg, 레일 중심 스팬 L=1.00 m; 그리퍼 및 캐리어 질량/CG/J는 독립 측정하여 동결. 본 예시 두 값은 안전 정격이나 문헌 범위가 아님 |
| 시작·목표 | p0=(0.10,0.10,0) m, p*=(0.40,0.25,0) m, 출발 전 정지, 1 s 이상 사전 기록 |
| 참조 운동 | T=1.0 s, τ=t/T, s=10τ³−15τ⁴+6τ⁵; p_ref=p0+(0.30,0.15,0)s, 0≤t≤1.0 s; 이후 10 s 동안 목표 유지. t<0이면 p0 유지 |
| 파생 입력 | a_ref=Δp(60τ−180τ²+120τ³)/T², v_ref=Δp(30τ²−60τ³+30τ⁴)/T, j_ref=Δp(60−360τ+360τ²)/T³. t<0 또는 t>1 s에서 v,a,j=0. 두 축의 최대 속도 0.5625, 0.28125 m/s, 최대 가속도 약 1.732, 0.866 m/s², 최대 구간 내 저크 18,9 m/s³ (위 수식 유도값) |
| 실제 입력 | 타임스탬프가 있는 실측 q_b,a_b, 참조 이력, 모터 양단 YL/YR 또는 추력, 하중 위치, 제어기 설정. 실제 입력 재생 버전과 명령만으로 예측하는 전체 버전을 분리 |
| 출력 | 외부 계측 부품점 X/Y/Z의 목표 기준 위치 오차 [mm], 동기 오차 [mm], 필요 시 회전 [mrad], Tmove/Tpost/Tready [s], peak-to-peak [mm], 관찰시간 내 미안정 여부 |
| 공정 판정(예시) | εx=εy=0.10 mm, H=0.20 s; Z/각도 공차는 실제 공정 도면을 읽어 시험 전 등록. 목표 기준 밴드, t≥tm, tr=ts+H 및 인터록 |
| 데이터 취득 | 예시 1 kHz 이상 동기 수집, 외부 변위계 대역 검증 및 교정; 종료 전 10 s 동안 기록. 식별된 주파수에 따라 결과 열람 전 상향 가능 |
| 반복 | 예시 동일 조건 10회, 접근 방향을 바꾼 별도 케이스, 부품 위치가 다른 케이스를 통째로 보류. 반복수는 시험 계획값이며 ISO의 3회 정의와 혼동하지 않음 |
| 독립성 | 동일 질량/위치에서 별도 소진폭 FRF/정적 하중 시험을 학습에 사용하되 H1의 위치 응답/잔류 피크/안정화 결과를 사용하지 않음 |

수치와 절차는 본 보고서 제안이다. 5차 궤적 적용 근거는 Park 등(2013) §3.2, 계측/하중 근거는 ISO 9283, 다축 동기화 근거는 Ruckig이다. https://journals.sagepub.com/doi/10.5772/56752 ; https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf ; https://www.roboticsproceedings.org/rss17/p015.html

### 6.3 사전 동결할 허용오차와 점수

예측과 실측의 시각은 실제 트리거와 동기 교정 값으로만 정렬한다. 실측 곡선에 맞추려고 사후 time shift, 스케일, ζ, γ, 정적 편향을 조정하지 않는다. i축의 j번째 공통 시각에서 r_ij=e_pred,ij−e_obs,ij [mm], N은 해당 축의 비교 샘플 수(누락 및 필터로 제외한 샘플 명시), R은 반복 시험 수:

$$
{\rm RMSE}_i=\sqrt{N^{-1}\sum_{j=1}^N r_{ij}^2},\quad
{\rm MAE}_i=N^{-1}\sum_{j=1}^N|r_{ij}|,\quad
E_{\max,i}=\max_j|r_{ij}|.
$$

단위 모두 mm. MAE는 본 보고서에서 mean absolute error로 정의한다(다른 논문의 maximum absolute error 약어와 혼용 금지). Tpost 비교오차 ΔT=Tpost,pred−Tpost,obs [s]; 반복 평균 시간편향 R^−1 ΣΔT [s]; 시간 RMSE=√(R^−1ΣΔT²) [s]. Peak-to-peak A_pp=max e−min e [mm]의 시간 창을 tm~tend로 통일한다. %를 쓸 경우 분모가 ε인지 측정값인지 반드시 표시하고 0 또는 근영 측정시간에는 절대오차를 쓴다. 이상은 본 보고서의 정의이며 V&V 비교오차 방법론 출처: https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

허용오차의 사전 선택 방법: 공정 도면의 허용 위치 오차에서 상류/하류 공정 및 측정에 할당된 예산을 먼저 뺀다. 시간 예산은 목표 takt 여유와 제어 인터록 해제 오류에 허용할 수 있는 시간으로 정한다. 예를 들어 H1의 가상 ε=0.10 mm에 대해 모델 위치 최대오차 예산 δ_x=0.025 mm, 시간 절대오차 δ_T=0.05 s를 **시험 전 예시로** 동결할 수 있다. 이는 실측 결과로 선정한 수치가 아니며 실제 제품의 위치/시간 예산으로 대체해야 한다. 예시 판정은 전체 축 최대오차≤δ_x 및 |ΔT|≤δ_T를 각 보류 반복에 대해 요구하고, 별도로 조기 방출 오판(측정 공차를 만족하기 전 예측이 준비 완료라고 선언)을 0건으로 요구한다. 관측 중 안정화되지 않았으면 검열 처리하고 임의로 10 s를 실측값으로 채우지 않는다. 단순 평균이 안전 관련 오판을 가릴 수 있으므로 원본 반복별 결과를 유지한다.

측정 표준 불확도 u_D, 수치 오차 불확도 u_num, 입력 전파 u_inp가 독립이라는 경우 u_val=√(u_D²+u_num²+u_inp²), U_val=k_cov u_val, E=S−D. 같은 단위의 스칼라(예: Tpost [s] 또는 A_pp [mm])에 적용한다. 본 연구의 보수적 합격 제안은 |E|+U_val≤δ, 확실한 불합격은 |E|−U_val>δ, 나머지는 미확정이다. 다중 상관이 있으면 공분산 또는 적절한 별도 전파를 사용한다. Eça 등(2020)은 정확도 평가와 사용 목적 합불을 구분한다. GUM 및 원 저자 자료: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

### 6.4 공개자료를 이용한 보류 시험 후보 H2/H3

H2 (포크형 비교 모형): Park 등(2013) Fig.10–11/§5.2를 모드 구조 참조에 사용하고 별도 작업자가 실제 적재 명령/기초 가속도 전체를 확보한 경우에만 Fig.14의 적재 무성형/성형 변위 곡선을 평가한다. 알려진 조건은 15.2 kg, 5 Hz, ζ=0.01 설계값; 입력은 수직 P1 실제 가속도 시계열 [m/s²] 및 시작/정지 시각, 성형 유무. 입력 전체 및 독립 적재 감쇠 불확도는 not found라 지금은 블라인드 합불을 수행하지 않는다. 측정 observable은 포크 끝 상대 수직 위치 [mm], 비교는 사전 합의한 절대 peak-to-peak 오차 [mm]와 대역/유지시간 지정 시 Tpost [s]. Fig.14 요약값을 이미 열람했으므로 완전한 blind test라 할 수 없다. https://journals.sagepub.com/doi/10.5772/56752 .

H3 (실제 3축 로그 파이프라인): RoboLoc-G v1의 zigzag1, zigzag2, still을 좌표/시간 동기 학습에만 사용하고 random2 전체를 보류하는 후보. 입력 history는 GANTRY_LINUX_CNC.zip의 random2_gantry.ngc와 실제 운동 설정이며 측정 출력은 GANTRY_MEASUREMENTS.zip 및 독립 OptiTrack CSV에서 시간 정렬된 장비/마커 위치. 0.016 s 오프셋은 메타데이터에 명시된 보정이지 사후 fit이 아니다. 보류 전 확인해야 할 정지 구간, 가속도 설정, 하중, 계측 불확도가 아직 not found 또는 미열람 상태이므로 정밀 settling validation으로 승격하지 않는다. 서브센티미터 수준의 데이터 설명만으로 µm 공차를 정할 수 없다. https://zenodo.org/records/15857197 .

결론적으로 H1이 해당 공정 모델을 위한 권고 독립시험이고, H2/H3는 부분적 공개 benchmark 후보다. 현재 H1/H2/H3의 동결된 실제 결과 대비 예측 RMSE/시간 오차: **not found / 미실행**.

## 7. 이산시간 제조 시뮬레이터 구현 상세

### 7.1 내부 적분 및 공장 이벤트

상태 X=[x,ẋ]^T, A=[[0,1],[-ω_n²,-2ζω_n]], B=[0,-γ]^T, u=a_b. 단위는 각 행의 상태 도함수에 맞춘다. 상수 입력 구간 길이 h에 대한 직접 유도한 정확 이산화:

$$
X_{k+1}=\Phi X_k+G u_k,\quad
\Phi=e^{Ah},\quad G=\int_0^h e^{A\tau}B\,d\tau.
$$

ω_n>0이면 A 가역이므로 G=A^−1(Φ−I)B를 사용할 수 있다. 또는 증강행렬 exponential로 계산한다. a(t)가 구간 내 선형 또는 다항식이면 구간을 분할하거나 증강 상태/정확 적분으로 처리한다. 근거 연속모형: https://journals.sagepub.com/doi/10.5772/56752 . 이산화는 그 선형 방정식에서 직접 유도했으며, 큰 시간 간격에서 포락선 사이의 교차를 놓치지 않는다는 뜻은 아니다.

공장 tick과 진동 적분 h를 분리한다. 경험적 시작점(권고)은 h≤1/(20 f_max) 및 가장 짧은 저크 전환/제어 주기의 해상도를 함께 고려하고, h와 h/2에서 Tpost 및 오차 피크의 변화가 할당된 수치 예산 이하인지 확인하는 것이다. 20은 문헌에서 얻은 보편 법칙이 아니라 초기 격자 제안이다. f_max는 보존하려는 최대 모드 주파수 [Hz]. 예시로 f=15 Hz이면 h≈3.33 ms 이하에서 시작한다(직접 계산). 대역 교차는 내부 시각으로 보존하고 필요할 때 근찾기/포락선 검사한다. ISO 9283 §6.5의 계측 대역 요건과 비교하며, 모델 내부 적분과 센서 취득 간격은 별도로 관리한다. https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf .

장비 자원의 물리적 점유시간은 Tready. 상위 tick이 Δt_factory라면 이벤트 시각을 정수 tick으로만 예약할 수 있는 경우 N_tick=ceil(Tready/Δt_factory)이며 양자화 지연은 0 이상 Δt_factory 미만이다(직접 유도, 정확 경계 포함). 그러나 가능한 한 물리 시간 이벤트를 유지한다. 공장 tick이 길다고 진동 ODE에 그대로 사용하지 않는다. 고정 tick에서 안정화가 완전히 보이지 않는 문제를 예방한다.

### 7.2 공통 엔진 연결 및 상태 계약

프로세스 어댑터 예시(필드는 본 보고서 제안):

~~~text
GantryTransferInput
  partId, equipmentId, modelVersion, calibrationId
  payloadMassKg, movingToolMassKg, cgM[3], inertiaKgM2[3x3]
  railSpanM, crossBeamPositionM, zExtensionM
  targetM[3], initialM[3], initialVelocityMps[3]
  vmaxMps[3], amaxMps2[3], jmaxMps3[3]
  trajectoryType, controllerId, synchronizedAxisGroups
  modes[{frequencyHz,dampingRatio,participation,outputShape}]
  absoluteBiasM[3], tolerancesM[3], dwellSeconds, timeoutSeconds
  measurementUncertaintyM[3], internalStepSeconds
GantryTransferState
  physicalTime, trajectoryPhase, elapsed, commandHistory
  baseState, modalDisplacement, modalVelocity, yawState
  shaperQueue, timeInBand, lastViolationTime, status
  energyJ, nextEventTime, optionalFMUState
GantryTransferOutput
  positionM, targetErrorM, synchronizationErrorM, yawRad
  moveSeconds, settleSeconds, readySeconds, peakToPeakM
  energyJ, validityFlags, calibratedEnvelopeId
  releaseAllowed, censored, uncertaintySummary, evidenceId
~~~

상태 복원에는 진동 좌표와 속도, 마지막 가속도/성형 버퍼, 경계 진입 카운터, 타이머와 에너지 적분도 포함한다. Modelica의 1D 질량 및 SpringDamper를 사용하여 참조 구현을 만들 수 있고, FMU 경계를 설정할 수 있다. 상태 저장/복원은 FMU의 실제 지원 capability를 확인한 후 FMI 함수를 사용한다. FMI 3.0의 co-simulation Step Mode 설명: https://fmi-standard.org/docs/3.0/ ; Modelica 병진 라이브러리: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.UsersGuide.Overview.html ; SpringDamper FMU 입출력 예: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Examples.Utilities.SpringDamper.html .

### 7.3 구현 계층 및 검증 순서

L0 (운동학만): 거리와 설정으로 Tmove 계산. 진동·정밀 방출은 unknown. L1 (기초 가진+단일 모드): 독립 측정 f_n, ζ, γ 및 외부 위치 데이터가 있을 때 적용. L2 (다모드/차동): 편하중, 가변 Z, 양단 비틀림을 포함. L3 (정밀 물리): 선형화 유효성이 낮거나 안전/고정밀 접촉이 핵심이면 제조사 제어/FMUs/구조모델을 실제 데이터와 결합한다. 각 계층은 동일 output 계약을 사용하되 validityFlags를 달리한다. 이는 모형 간 직접 전환을 위한 본 보고서 제안이다. 근거: https://www.roboticsproceedings.org/rss17/p015.html ; https://journals.sagepub.com/doi/10.5772/56752 ; https://doi.org/10.1016/j.conengprac.2012.10.010 .

수치 단위시험 권고: D=0이면 궤적 시간 0(단 기존 진동은 제거하지 않음), 가속도 0이고 초기 상태 0이면 진동 0, 일정한 초기 x와 무가진이면 해석 자유감쇠와 일치, 감쇠가 없는 경우 자유 운동에서 에너지 보존, 동일 물리시간 save/restore 전후 상태 일치, 축 동기화와 비틀림 오차 분리, 밴드를 잠깐 통과한 뒤 재이탈하는 경우 releaseAllowed=false, 관찰 기간 종료 시 검열 처리. 위 검사는 수식의 성질로부터 직접 유도하며 실측 검증에 갈음하지 않는다. 참조: https://journals.sagepub.com/doi/10.5772/56752 ; https://fmi-standard.org/docs/3.0/ .

모델 스모크 테스트 예시(실측 결과 아님): tm 직후 R0=1 mm, b_eff=0, ε=0.10 mm, fn=5 Hz, ζ=0.01을 가정한다. α=0.314159 s^−1, Tenv=ln(10)/0.314159≈7.33 s. fn=11.4 Hz에서 다른 값이 같다고 가정하면 α≈0.71628 s^−1, Tenv≈3.21 s. 두 fn과 ζ의 출처는 Park 등(2013)의 서로 다른 적재 조건이며 R0, ε는 계산 확인용 가정값이다. 따라서 7.33/3.21 s를 그 로봇에서 측정한 실제 안정화 시간이라고 하면 안 된다. https://journals.sagepub.com/doi/10.5772/56752 .

## 8. 확립·관행·논쟁/미확립 분류 및 조사 한계

| 구분 | 판정 |
|---|---|
| 확립 | 선형 감쇠 2차 시스템의 운동방정식과 해석 해, 정지-정지 사다리꼴 궤적의 적분, ISO 안정화 지표의 정의. 출처 및 수식 유도 기반: https://journals.sagepub.com/doi/10.5772/56752 ; https://www.roboticsproceedings.org/rss17/p015.pdf ; https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf |
| 사례에서 확인 | 하중에 따른 고유진동수 변화, 제어기/추력 배분에 따른 추종·정지 응답 차이. https://journals.sagepub.com/doi/10.5772/56752 ; https://jkspe.or.kr/journal/view.php?number=7297 ; https://doi.org/10.1109/AIM.2014.6878098 |
| 공학 관행/권고 | FRF와 링다운 식별, 다축 시간 동기화, S-curve/ZVD 검토, 공정 허용대역과 교정 불확도 설정. https://journals.sagepub.com/doi/10.5772/56752 ; https://www.roboticsproceedings.org/rss17/p015.html ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
| 논쟁 또는 미확립 | 어떤 제어기/프로파일이 모든 작업공간·질량·공차에서 최적이라는 일반화: not found. 상충하는 보편 결론이 아니라 조건 의존 문제로 분류. https://doi.org/10.1016/j.conengprac.2012.10.010 ; https://www.mdpi.com/2673-4591/159/1/53 |
| 증거 공백 | 적재 실제 갠트리의 완전한 raw 위치 오차+입력 history+하중·스팬+교정 불확도와 독립 파라미터가 함께 공개된 자료: not found. H1의 실제 검증 결과: not found. |

조사 방식 및 한계: 일반 웹 검색을 다수 수행하고, ISO 공식 페이지 및 공개 조항, RSS 논문, SAGE Park 논문의 본문/그림 설명/표, Li 등의 저자 공개 원문, Zenodo 자료 설명, GUM 및 MARIN 자료를 확인했다. ISO 공개 PDF/RSS PDF의 텍스트는 확인했으나 페이지 이미지 재열람은 오류가 났다. Han 논문의 학회 페이지는 검색 색인에 노출된 원문 본문/표를 읽었지만 직접 열람 재시도 실패. Xie & Wang 및 일부 MDPI 원문은 색인 본문 확인 후 직접 열기에서 429 또는 CAPTCHA가 발생했으며, García-Herreros의 기관 원고 PDF는 타임아웃이었다. 해당 자료의 읽지 못한 세부 정보는 보완하지 않고 not found로 두었다. 논문 이미지의 정량 디지타이즈, 원시 데이터 다운로드·처리, 실제 장비 실험 및 독립 검증은 수행하지 않았다. 위 문헌을 전체 산업의 확률 분포로 해석하지 않는다. 본 보고서가 선택한 H1 수치·보수적 기준·계층 구조는 설계 제안이지 사용자가 미리 정한 장비 사양이 아니다.

## 9. 최종 권고와 근거 URL 대응표

| ID | 권고 | 채택 조건 및 결과 | 근거 URL |
|---|---|---|---|
| R1 | 동기 축 운동과 구조 안정화를 분리 | 이동 명령 종료와 실부품 준비 완료 분리 | https://www.roboticsproceedings.org/rss17/p015.html ; https://journals.sagepub.com/doi/10.5772/56752 |
| R2 | 축별 V/A/J 제한 및 3차 운동학 적분 | 정지-정지 사다리꼴은 초기 하한, S-curve/Ruckig는 실제 설정에 맞게 | https://www.roboticsproceedings.org/rss17/p015.pdf ; https://github.com/pantor/ruckig |
| R3 | 단일 기초 가진 2차 모드부터 시작 | 적재 FRF 및 감쇠·참여율의 독립 식별 필요 | https://journals.sagepub.com/doi/10.5772/56752 ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Components.SpringDamper.html |
| R4 | 하중/스팬/돌출/CG에 따라 모드 교정 | 문헌값을 일반 장비 상수로 사용하지 않음 | https://journals.sagepub.com/doi/10.5772/56752 ; https://www.mdpi.com/2673-4591/159/1/53 ; https://doi.org/10.3390/e24081153 |
| R5 | H형 양단 차동 및 회전 상태 | 편하중 및 축 상호작용을 별도 모델링 | https://doi.org/10.1016/j.conengprac.2012.10.010 ; https://jkspe.or.kr/journal/view.php?number=7297 ; https://doi.org/10.1109/AIM.2014.6878098 |
| R6 | 목표 허용대역·유지시간 및 ISO 지표 분리 | 절대 위치 편향·재이탈·검열 보존 | https://www.iso.org/standard/22244.html ; https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf ; https://www.iso.org/standard/55295.html |
| R7 | 외부 부품 위치 측정과 불확도 예산 | 엔코더/분해능/반복성만으로 TCP 오차 승인 금지 | https://journals.sagepub.com/doi/10.5772/56752 ; https://www.keyence.com/products/measure/laser-1d/lk-g3000/models/lk-g80/ ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.renishaw.com/en/--8268 |
| R8 | ZVD/S-curve를 레버로 선택적 적용 | 성형기 추가 시간 포함, 조건별 효과 비교 | https://doi.org/10.1115/1.2894142 ; https://journals.sagepub.com/doi/10.5772/56752 ; https://www.mdpi.com/2673-4591/159/1/53 |
| R9 | 공개 그림과 원시자료를 구분 | Park Fig.14, Han Fig.5–7, Li Fig.5/8은 종류가 다름; RoboLoc-G는 별도 CSV 후보 | https://journals.sagepub.com/doi/10.5772/56752 ; https://jkspe.or.kr/journal/view.php?number=7297 ; https://www.researchgate.net/publication/268196614_Adaptive_robust_synchronous_control_with_dynamic_thrust_allocation_of_dual_drive_gantry_stage ; https://zenodo.org/records/15857197 |
| R10 | 독립 보류 H1과 사전 허용오차 | 동결 계수·입력·목표 관측량·불확도·검열; 실제 검증 없이는 미확정 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf |
| R11 | 공통 물리 엔진의 서브스텝 및 상태 저장 | 수치 수렴·대역 교차·재생을 시험, FMI capability 확인 | https://fmi-standard.org/docs/3.0/ ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Mechanics.Translational.Examples.Utilities.SpringDamper.html ; https://journals.sagepub.com/doi/10.5772/56752 |
| R12 | 근거 없는 보편 계수 및 장비 안전 판정 차단 | not found인 값은 미등록/검증 대기. 범위 밖에는 다모드/별도 물리 및 실제 계측 필요 | https://doi.org/10.1016/j.conengprac.2012.10.010 ; https://doi.org/10.3390/e24081153 ; https://previewnorm.com/iso/ISO%209283-1998%20PDF.pdf |
