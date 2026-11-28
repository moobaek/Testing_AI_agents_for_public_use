---
id: G104-webgpt-adjacent
question_id: G104
domain: game-design
source: webgpt-adjacent
title: 보호구를 착용한 NPC의 확인·곤란 표정 식별
origin: platform_all/factory_automation_mvp_web/claude/npc-affect-references-and-claude-review-20261011.md — 작업 동작 위에 시선·고개 반응을 추가할 때 상태 전달 미확인
---
# G104 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G104 심화 연구 — 마스크 NPC의 작업 상태 전달: 이웃 분야의 방법과 2021–2026년 동향

- 조사 기준일: 2026-11-29.
- 범위: 일반 조사 보고서의 반복이 아니라 인간–로봇 상호작용(HRI), 산업 경보/제어, 자율주행차 외부 HMI, 대화의 복합 시각 신호, 정보이론·통계적 의사결정 및 접근성 분야에서의 전이 가능성.
- 선행 보고서: GitHub master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G104/webgpt.md 를 읽고, 제목·절 구조·출처 목록을 확인했다(읽은 blob SHA eabe51e5402a84b1bb6618b670232dbbb9f0582a). 기존 보고서의 FACS, 마스크 감정 인식, 기본 혼동행렬 및 모션 계측 설명은 참조만 한다. 이번 문서는 새 출처 중심의 보완편이다.
- 방법: 일반 채팅에서 웹 검색, 학술지 원문/저자 공개 원고 HTML, 학회·기관 메타데이터, 공식 표준 소개, 공개 저장소를 확인했다. 체계적 문헌고찰, 메타분석 또는 독립 실험 재현은 아니다. 원문 전체를 읽을 수 없는 경우에는 확인 가능한 초록·결과 색인으로 범위를 한정했다.
- 표기: [확립] 수학적 정의 또는 확인된 표준의 범위; [조건부] 특정 실험에서 관찰된 결과; [관행] 해당 분야의 설계/측정 방법; [논쟁/미확정] 일반화나 인과 해석이 제한된 주장; [설계안] TAKT의 검증 가설·선택값(문헌 보정값이 아님). **not found**는 이번 조사에서 확인하지 못했다는 뜻이다.
- 가정: 코와 입을 가리는 불투명 마스크, 눈·눈썹·머리가 가시적인 애니메이션 캐릭터, 편집 가능한 공장/물류 지도와 계약/작업 UI, 정답 상태는 시뮬레이션 엔진이 알고 있음. 현재 캐릭터 리그와 실제 상태 스키마, 플레이 로그는 미확인이다. 기존 보고서의 S0~S5 및 SX 예시를 설명에만 재사용한다. 실제 사람의 내면 감정이나 근로자 평가를 추론하는 기능은 범위 밖이다.

## 0. 핵심 결론 — 감정을 연기하는 문제가 아니라 제한된 통신 채널의 설계 문제

**권장 방향: 작업 참값을 독립적인 명시적 상태 UI로 계속 표시하고, NPC의 눈·눈썹·머리 동작은 상태와 대상에 관한 정보를 추가하는 선택적 통신 채널로 검증한다. 상태를 알아챈 것, 무엇을 뜻하는지 이해한 것, 올바른 행동을 한 것, 그리고 동작을 좋아한 것은 서로 다른 결과 변수로 둔다.**

새로운 근거 중 직접적인 유사 사례는 Schreiter, Rüppel, Rudenko, Magnusson, Lilienthal(2026), IEEE RO-MAN, 683–690이다. 산업용 이동 로봇이 정상 작동·주의 요청·회전·오류·장애물에 막힘 등의 메시지를 LED 단일 방식과 시선·제스처·음성 등이 결합된 방식으로 전달했다. 저자 공개 원고의 평균 정답률은 복합 방식 55%, LED 방식 42%; 온라인 65%, 대면 실험 35%였다. 이 차이는 대상·환경에 따라 통신 성공률이 크게 달라질 수 있음을 보여 준다. 음성·제스처를 모두 포함하는 비교이므로 마스크 NPC 눈썹만의 효과를 입증하지는 않는다. 출판 기록 https://doi.org/10.1109/RO-MAN72286.2026.11714802 ; 원고/결과 https://arxiv.org/html/2606.24445v1

Trujillo & Holler(2024), Scientific Reports 14:2286은 고개 돌림·기울임·눈썹 올림을 단독 또는 결합해 같은 질문의 의도가 다르게 해석되는 현상을 보고했다. 단서를 여러 개 추가한다고 정보가 단순 합산되는 것이 아니다. https://doi.org/10.1038/s41598-024-52589-0

Lee 등(2024 온라인 공개), Human Factors의 자율주행차 연구는 익숙한 신호가 더 빨리 도로를 건너게 했지만 차량의 실제 양보 의도와 맞지 않을 때 충돌이 더 많아지는 경우를 보고했다. 이 사례의 함의는 빠른 반응 자체를 성공으로 놓으면 안 된다는 것이다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11734357/

따라서 이 관점의 신규 판정은 세 가지다. (1) 단서가 일치할 때뿐 아니라 서로 어긋나거나 일부가 보이지 않을 때의 혼동을 측정한다. (2) 상태 표시를 단일 NPC 클립이 아니라 주의 자원의 공유·경보 중복·복수 캐릭터의 스케줄링 문제로 평가한다. (3) 익숙한 맵이나 캐릭터에서 높은 점수를 얻더라도 새로운 맵, 다른 자산, 축소 모션, 실제 플레이에서 효과가 유지되지 않으면 적용 범위를 제한한다. 근거는 위 HRI·교통 연구 및 Wan & Sarter(2024), Human Factors 66(1):234–257, https://doi.org/10.1177/00187208211063991 이다.

마스크 NPC가 이산적인 공장 계약/작업 상태를 전달하는 사람 대상 공개 시험에서 마스크 유무, 눈썹·시선·머리의 개별 조작, 시행별 정답·응답시간, 실제 게임 행동, 접근성 조건을 모두 갖춘 검증 자료: **not found**. 즉, 이웃 분야에서 전이할 수 있는 것은 설계 원리와 비교 방법이지 완성된 표현 코드북 또는 성능 보증이 아니다.

## 1. (a) 조작적 정의 — 상태 인식이 아니라 상태·대상·행동의 통신

### 1.1 다른 분야에서 문제를 정의하는 방식

| 이웃 분야 | 실제 과제 또는 수량 | TAKT로 옮기는 부분 | 옮기면 안 되는 부분 | 근거 |
|---|---|---|---|---|
| 산업 경보 | 이상 상태/오작동을 통지하고 적절한 대응을 지원 | 작업 상태와 조치 필요성 분리, 경보 기록 및 확인 | 모든 상태를 경보 취급하거나 공정 표준을 게임 인증으로 주장 | IEC 62682:2022 https://webstore.iec.ch/en/publication/65543 ; ISA-TR18.2.3-2024 소개 https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards |
| 이동 로봇 HRI | 로봇의 메시지가 의도대로 식별되는가 | 상태별 사전 지정 정답, 단일/복합 신호 비교, 환경 간 재검증 | 음성 포함 결과를 무음 얼굴 성능으로 치환 | Schreiter 등 2026 IEEE RO-MAN https://doi.org/10.1109/RO-MAN72286.2026.11714802 |
| 로봇 동작 계획 | 관찰자가 초기에 의도를 맞히는가, 동작이 예상과 맞는가 | 명확성(legibility)과 자연스러움(predictability)의 구분 | 물리 로봇 팔의 최적 궤적 비용을 눈썹 움직임에 그대로 사용 | Dragan, Lee & Srinivasa 2013 ACM/IEEE HRI https://doi.org/10.1109/HRI.2013.6483603 |
| 자율주행차 eHMI | 안전하다고 판단하는 시각·실제 횡단, 오류 | 올바른 행동과 위험한 조기 행동의 분리 | 도로 횡단 초 단위를 공장 NPC의 목표 RT로 전용 | Lee 등 2024 https://pmc.ncbi.nlm.nih.gov/articles/PMC11734357/ ; Eisma 등 2023 https://doi.org/10.1016/j.trf.2023.07.005 |
| 대화·인지과학 | 동일 발화에 대한 의도 분류와 반응 분포 | 눈썹/머리 동작 조합의 상호작용 검증 | 질문/회의/승인의 언어 의미를 공장 상태에 보편적으로 매핑 | Trujillo & Holler 2024 https://doi.org/10.1038/s41598-024-52589-0 |
| 사용성 평가 | 지정된 사용 맥락에서의 사용 결과 | 실제 과제 완수와 효율, 만족도 분리 | 만족도가 높으므로 상태 인식도 정확하다고 판단 | ISO 9241-11:2018(2023년 재확인) https://www.iso.org/standard/63500.html |

### 1.2 참값과 판단 시점의 정보 집합

[설계안] 단일 상태 레이블뿐 아니라 메시지의 대상 및 다음 행동의 정답을 분리한다.

$$
m_t=(s_t,z_t,r_t,v_t),\qquad
x_t=\pi_\theta(m_t,I_t,a_{\rm pref})
$$

$$
(\hat{s}_i,\hat{z}_i,a_i)=h_p(x_{\le t_i},c_i),\qquad
a_i^*\in\mathcal{A}_{\rm correct}(m_{t_i})
$$

- $t$: 이벤트의 기준 시각(시뮬레이션 tick 또는 s); $i$: 참가자 한 명의 자극 노출/응답 시행; $p$: 참가자.
- $s_t$: 작업 상태(명목형); $z_t$: 작업·계약·설비·차량 등의 참 대상 ID; $r_t$: 조치 필요 여부/우선순위(명목·순서형); $v_t$: 이벤트 버전.
- $m_t$: 엔진이 확정한 메시지. $I_t$: 그 시점에 NPC에게 표시 권한이 있는 정보, 작업/계약 스냅샷, 현재 화면상의 대상 위치와 가시성, 카메라, 알려진 입력 제약. 숨겨진 미래 정보 제외.
- $\theta$: 애니메이션 선택·세기·타이밍·스케줄 파라미터. $a_{\rm pref}$: 사용자가 지정한 정상/축소/off 모션 설정.
- $x_t$: 눈·눈썹·머리, 아이콘·문자·하이라이트 등 실제 표시 신호; $c_i$: 해당 시행에서 보이는 맥락.
- $\hat{s},\hat{z}$: 사람이 선택한 상태 및 대상; $a_i$: 최초 행동. $\mathcal A_{\rm correct}$는 하나 이상의 허용 행동 집합. 행동 시간(ms)은 실제 시계로 기록.
- 엔진 판정, 표시 정책, 사람 판단을 혼동하지 않는다. 실제 산업의 경보 목적 및 HRI의 사전 정의 메시지와 비교할 수 있는 구조이나 이 식 자체는 TAKT 제안이다. https://webstore.iec.ch/en/publication/65543 ; https://arxiv.org/html/2606.24445v1

예: 공장 차단(S3)이라는 정답을 맞혔더라도 부족한 부품이 아니라 잘못된 공급처를 지목하면 대상 판단 실패이다. 긴급(S5)을 맞혔더라도 생산을 재개해 위험을 높이는 조작을 한다면 행동 실패이다. 작업이 완료되었다(S4)고 눈으로 표시하지만 아직 작업 이벤트가 닫히지 않았다면 표시 정책 자체의 오류이다. 이들은 서로 다른 원인·수정 방법을 갖는 것으로 정의한다.

### 1.3 관측 단위 및 도메인 보정/게임 실험 구분

| 기록 | 관측 단위 | 데이터 성격 |
|---|---|---|
| 엔진 이벤트 | 상태 버전이 바뀐 작업 1건 | 도메인/게임 규칙의 정답, 엔진 기록 |
| 판단 시행 | 참가자 × 자극 × 조건 1회 | 인지 결과; 반복 측정 |
| 대상 지시 시험 | 노출된 목표 후보 집합에서 대상 선택 1회 | 시선 지시의 효과 |
| 실제 작업 과제 | 하나의 작업 목표와 행동 기회 1회 | 행동 및 사용성 결과 |
| 동시 이벤트 구간 | 일정 실제 시간 창에 표시된 모든 메시지 | 주의 경쟁/모션 예산 |
| 접근성·렌더 세션 | 실제 실행 환경 및 설정 | 프레임·불편·중단·가시성; 행동 자료와 분리 |

도메인 값(예: 설비 정지 조건, 운송 제약, 납기 및 물리량)은 해당 도메인 검증의 대상이다. UI 신호의 각도·동작량·조합·개수·지속시간, 모션 대체 및 허용 오인율은 게임 디자인 가설로 등록한다. 플레이어에게 경보의 의미를 학습시켰다면 학습 전과 후의 효과를 별도로 기록한다. ISO 9241-11의 사용 결과·맥락 개념과 교통 eHMI의 익숙함 효과가 이러한 구분의 근거이며, 특정 게임의 최적 값은 not found. https://www.iso.org/standard/63500.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11734357/

## 2. (b) 이웃 분야의 방법 — 시선·눈썹·머리, 통신 최적화와 모션 제한

### 2.1 HRI: 시선은 목표를 가리키는 단서이지만 상태 전체를 말하지 못한다

[조건부] Yang, Sejima & Watanabe(2024), Journal of Advanced Mechanical Design, Systems, and Manufacturing 18(5):JAMDSM0060은 눈·머리·오른팔을 독립적으로 움직이는 CG 캐릭터가 어느 컵을 집으려는지 예측하는 과제를 사용했다. 눈의 방향이 의도 추정에 중요한 단서였다는 결과이다. 이 연구가 보여 준 것은 공간상 목표 추정이지 공정 지연과 완료의 구별은 아니다. 원문 페이지와 CC BY-NC-ND 4.0 기사 라이선스 확인; 시행별 자료·정확한 수치 공개 확인은 not found. https://doi.org/10.1299/jamdsm.2024jamdsm0060

Scandola, Cross, Caruana & Tidoni(2023), International Journal of Social Robotics 15:1365–1385는 여섯 실험에서 인간/로봇/삼각형 단서와 객체·과제 지시의 영향을 비교했다. 맥락상 조작 가능한 객체 하나를 보여 줄 때 인간형 로봇의 행동 해석이 개선되는 경우가 있었지만 삼각형에는 같은 효과가 나타나지 않았다. 시선으로 어느 대상을 보고 있는지와 그 대상에 무엇을 할지 추정하는 것은 과제 자체가 다르다. https://doi.org/10.1007/s12369-022-00962-2

[설계안] 대상 후보가 많거나 NPC가 작은 초상화로만 표시되는 경우에는 화면에서 시선의 목표 투영이 분리되는지 검사한다.

$$
\mathbf d_z=\frac{\mathbf P_z-\mathbf P_{\rm eye}}{\|\mathbf P_z-\mathbf P_{\rm eye}\|},
\quad e_z=\arccos(\operatorname{clip}(\mathbf g\cdot\mathbf d_z,-1,1))
$$

$$
\Delta_{\rm sep}=\min_{z'\ne z}\arccos(\operatorname{clip}(\mathbf d_z\cdot\mathbf d_{z'},-1,1))
$$

$\mathbf P_z,\mathbf P_{\rm eye}$는 동일 월드 좌표계 위치(m 또는 엔진 단위), $\mathbf g$ 및 $\mathbf d$는 단위벡터, $e_z,\Delta_{\rm sep}$는 rad(보고시 deg로 변환). 좌표가 일치하거나 비교 대상이 없으면 NA. $\Delta_{\rm sep}$가 작으면 시선만으로 어느 대상을 뜻하는지 애매할 수 있으므로 명시적 대상 ID·강조 표시를 사용한다. 이 수식은 기하학적 검사이며 사람의 지각 각도 임계값이 아니다. 최소 분리각의 실험 근거(마스크·TAKT 자산·카메라별): not found. 전이 근거 https://doi.org/10.1299/jamdsm.2024jamdsm0060 ; https://doi.org/10.1007/s12369-022-00962-2

### 2.2 Legibility와 predictability — 제어·로봇 궤적 최적화의 전이

[확립/정의] Dragan, Lee & Srinivasa(2013), ACM/IEEE HRI 301–308은 목표가 주어졌을 때 예상되는 동작과 동작이 관찰될 때 목표를 역추론하는 문제를 구분한다. 저자들은 두 개념이 충돌할 수 있음을 실험했다. Dragan & Srinivasa(2013), Robotics: Science and Systems의 후속 연구는 과도하게 뜻밖인 움직임을 피하는 trust region을 두었다. https://publications.ri.cmu.edu/legibility-and-predictability-of-robot-motion ; https://doi.org/10.1109/HRI.2013.6483603 ; https://publications.ri.cmu.edu/generating-legible-motion

[설계안] TAKT에서 애니메이션의 일부만 본 시점 $\tau$까지의 단서 $X_{0:\tau}$를 통해 상태·대상을 얼마나 맞힐 수 있는지 추정한다.

$$
P(s,z\mid X_{0:\tau},c)=
\frac{P(X_{0:\tau}\mid s,z,c)P(s,z\mid c)}
{\sum_{s',z'}P(X_{0:\tau}\mid s',z',c)P(s',z'\mid c)}
$$

확률은 무차원, $\tau$는 실제 노출 시간(ms), $c$는 보이는 UI·맵·역할 등의 조건이다. 분모는 가능한 모든 상태·대상 조합으로 정규화한다. 불가능한 조합은 사전 정의하고 정답 이벤트에 없는 미래 사실로 priors를 만들지 않는다. 전체 영상을 본 뒤의 정확도와 초기에 맞힌 비율을 나눌 수 있다.

한 가지 후보 목표함수는 다음과 같다.

$$
L(\theta)=
\sum_{j=1}^{J}w_j P_\theta(s^*,z^*\mid X_{0:\tau_j},c),\quad
\sum_jw_j=1,\;w_j\ge0
$$

$L$은 무차원, $w_j$는 시점 가중치(가령 조기에 올바른 신호가 중요한 경우 사전 정의). $s^*,z^*$는 정답. $P_\theta$는 모델이 아니라 실제 사람이 해당 시간에 상태/대상을 맞힌 비율로 추정하는 것을 우선한다. 동일 참가자가 연속 중단된 같은 클립을 여러 번 보면 기억이 생기므로 길이 조건 간 자극을 분산한다. 제어에서의 trust region에 해당하는 제한은 리그 변형·시간·동작량을 별개로 둔다. 자연스러움 점수는 별도 종속변수이지 $L$의 정답 대체물이 아니다. 최적 가중치 및 허용 영역: not found. 근거 https://publications.ri.cmu.edu/generating-legible-motion

### 2.3 눈썹·머리 조합: 정보이론과 복합 단서의 상호작용

[조건부] Trujillo & Holler(2024), Scientific Reports 14:2286은 MetaHuman 기반 영상의 단일 머리 회전, 머리 기울임, 눈썹 올림 및 모든 조합을 이용해 동일한 말로 된 질문의 의도 분포가 어떻게 바뀌는지 측정했다. 고개 기울임+돌림 조건에서 회의적 해석과 불찬성 해석이 두드러졌으며, 구성 요소의 단순 평균과 다르게 해석될 수 있었다. 자료·예비시험·본시험 보고서는 OSF 프로젝트 https://osf.io/z4q2j/ 에 연결되어 있다. 논문 https://doi.org/10.1038/s41598-024-52589-0

[확립/정의] Shannon(1948), Bell System Technical Journal 27:379–423, 623–656의 정보이론을 활용한다. $C^c_{sj}=P(\hat S=j\mid S=s,c)$는 각 조건의 행 정규화 혼동행렬, $p_s=P(S=s)$는 미리 정한 상태분포, $q_j=\sum_s p_sC^c_{sj}$는 응답의 주변분포이다.

$$
H(S)=-\sum_s p_s\log_2 p_s,\qquad
I_c(S;\hat S)=\sum_{s,j}p_s C^c_{sj}\log_2\frac{C^c_{sj}}{q_j}
$$

단위 bit, $0\log 0=0$. 6개 상태가 균등하면 $H(S)=\log_2 6\approx2.585$ bit(계산값). $I$는 응답으로 구별되는 상태 정보량이며 0~$H(S)$의 범위이다. 단, 모든 상태를 일관되게 서로 바꿔 대답해도 정보량이 높을 수 있다. 그래서 $I$를 보조로만 쓰며 정답률·위험 오류와 함께 보고한다. 출처 https://doi.org/10.1002/j.1538-7305.1948.tb01338.x ; https://doi.org/10.1002/j.1538-7305.1948.tb00917.x

[설계안] 눈(시선) $G$, 눈썹 $B$, 머리 $H$를 각각 0/1(신호 없음/있음)으로 두고, 마스크 상태 $M$ 및 상태별로 2^3 요인 실험을 설계한다. 모든 조건에서 정적 상태 표시가 있는 실제 플레이 시험은 별도 수행한다. 예를 들어 각 단서의 이득을 정보량이나 정확도 $U$로 측정할 때,

$$
\mathcal{J}_{GB}=U_{110}-U_{100}-U_{010}+U_{000}
$$

$U_{gbh}$는 지정된 조건의 정확도(비율) 또는 정보량(bit)이며 두 단위는 혼용하지 않는다. $\mathcal J_{GB}$는 눈과 눈썹의 상호작용: 양수이면 단독 효과를 단순 합산한 것보다 증가, 음수이면 간섭/중복 가능성. 같은 방식으로 머리와의 상호작용도 평가한다. 상호작용은 척도에 의존하므로 로짓 모형의 상호작용과 비율의 상호작용을 구별한다. 단일 cue가 좋아도 조합이 좋다고 미리 정하지 않는다. 기준이 없는 임의의 눈썹 강도·각도: not found. 설계 근거 https://doi.org/10.1038/s41598-024-52589-0

별도 일치성 시험에서는 NPC 시선 대상과 하이라이트가 일치하는 경우, 다른 객체를 가리키는 경우, 대상이 없는 경우를 무작위 배정한다. 실제 제품에서 거짓 신호를 생성하라는 뜻이 아니라 통제된 테스트에서 대체 채널의 오류 복원력을 확인하는 방법이다. 서로 다를 때 명시적 상태와 대상 ID를 신뢰할 수 있도록 한다. 자율주행차의 불일치 실험이 이 설계의 근거다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11734357/

### 2.4 상태에 대한 오인 비용: 통계·의사결정·운영 연구

[확립/정의] 이진 신호검출이론(SDT)은 검출 민감도와 응답 편향을 나눌 수 있다. Stanislaw & Todorov(1999), Behavior Research Methods, Instruments, & Computers 31:137–149, https://doi.org/10.3758/BF03207704 .

긴급 상태를 S5로 정의할 경우,

$$
h=\frac{N_{55}}{\sum_jN_{5j}},\quad
f=\frac{\sum_{s\ne5}N_{s5}}{\sum_{s\ne5,j}N_{sj}},
\quad d'=\Phi^{-1}(h)-\Phi^{-1}(f),
\quad b=-\tfrac12[\Phi^{-1}(h)+\Phi^{-1}(f)].
$$

$N$은 시행 개수, $h$는 hit 비율, $f$는 false-alarm 비율, $\Phi^{-1}$는 표준정규분포 분위수 함수, $d',b$는 무차원 정규화 지표. $b>0$은 더 보수적인 긴급 응답 기준을 뜻하는 일반적인 equal-variance SDT 모형의 해석이다. $h,f$가 0 또는 1일 때는 사전 지정한 0.5 count 보정(예: $(n_{\rm hit}+0.5)/(n_{\rm urgent}+1)$)을 사용하고 보정 전 분자·분모도 기록한다. 미응답은 검출 실패로 포함하며, 비긴급에서 미응답이 늘어난 경우 $f$만 낮아지는 문제를 다른 결과로 통제한다. 다상태 분류 전체를 단일 $d'$로 환원하지 않는다.

[설계안] 상태별 위험 비용이 다른 경우 의사결정 위험(expected loss)을 비교한다.

$$
R_c(p,\Lambda)=\sum_s p_s \sum_j C^c_{sj}\Lambda_{sj}
$$

$p$는 실제 플레이 상태빈도 또는 균등 stress test 분포, $\Lambda_{sj}$는 특정 오인으로 인한 위험/재작업/실패에 대한 사전 지정 상대 비용(무차원; 혹은 실측된 과제 손실을 사용할 때는 그 단위). 정답 대각선은 0, unknown/timeout은 별도의 열·비용이다. 실제 게임 계약에서의 위험도와 생산 비용을 그대로 같은 단위로 가정하지 않는다. 비용표를 공개하고 빈도를 바꾼 민감도 분석을 제시한다. 경보 우선순위·조치의 이웃 근거 https://webstore.iec.ch/en/publication/65543 ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards ; https://doi.org/10.3758/BF03207704

정답 상태의 확률이 높은 경우에도 심각한 행동 오류 가능성이 있으면 해당 조작을 자동 승인하지 않는다. 본 게임의 위험 비용표·허용 오류율: not found. 게임 소유자의 판정 계약 필요.

### 2.5 모션 예산을 하나의 캐릭터가 아닌 공유 주의 자원으로 관리

[조건부] Wan & Sarter(2024 인쇄호, 2022 온라인), Human Factors 66(1):234–257은 배송 드론 8대 시뮬레이션에서 가까운 시간에 발생하는 시각/청각 경보의 검출·식별·반응시간을 비교했다. 동시 및 비동시 신호 간 방해가 나타났고 경보 수가 늘 때 효과가 강해졌다. 여기서 masking은 시간적으로 인접한 자극 간의 지각 방해로, 얼굴 마스크와는 다른 뜻이다. TAKT가 여러 캐릭터의 모션을 동시에 재생할 때의 숫자 기준은 not found. https://doi.org/10.1177/00187208211063991 ; https://pubmed.ncbi.nlm.nih.gov/35012376/

[확립/표준 범위] IEC 62682:2022 edition 2는 공정 산업의 경보 관리와 HMI, 경보 이력·성능 지표를 다루며 연속·배치·이산 공정에 적용 가능하다. ISA-TR18.2.3-2024 공식 소개는 경보의 명확성, 우선순위, 조치 가능성 및 부하 관리 방법을 다룬다. 공식 소개 범위까지만 사용하며 유료 전문의 미확인 수치 및 공장 NPC에 대한 법적 요구를 주장하지 않는다. https://webstore.iec.ch/en/publication/65543 ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards

[설계안] 기존 G104의 채널별 각변위 예산에 공유 화면의 모션 동시성과 메시지 밀도를 추가한다.

$$
\lambda_W=\frac{\#\{\text{신규 조치 요구 이벤트 in }W\}}{W},
\quad A_W=\frac{1}{W}\int_0^W \sum_{n=1}^{N}u_n(t)dt,
\quad P_W=\max_{t\in[0,W]}\sum_nu_n(t)
$$

$W$ 실제 관찰시간(s), $N$ 화면에서 확인할 수 있는 캐릭터 수, $u_n(t)\in\{0,1\}$ 의미 있는 상태 전환 모션의 활성 여부(장식 깜빡임은 별도). $\lambda_W$ events/s, $A_W$ 평균 동시 활성 NPC 수(개), $P_W$ 피크 동시 활성 수(개). 시뮬레이션 배속을 올려도 실제 초의 단위는 바뀌지 않는다. 추가로 첫 두 모션 개시 사이 $\Delta t_{\rm onset}$ (ms), 시야 내 목표 수, 동시 강조 면적(px² 또는 화면 면적 비율), UI의 프레임 시간(ms)을 로그한다.

시작 시각과 재생 여부를 최적화하는 간단한 제한:

$$
\max_{\{u_n\}}\sum_n v_n y_n-\lambda\sum_n d_n y_n,\qquad
\sum_n u_n(t)\le B,\quad
y_n\in\{0,1\}
$$

$y_n$은 해당 이벤트의 선택적 애니메이션 재생 여부, $v_n$은 검증된 중요도/전달 이득의 상대 점수, $d_n$은 동작 지속(s), $\lambda$ 상대 점수/s, $B$ 동시 모션 개수의 설계 상한. 실제 구현은 중요한 사건부터 모션을 할당하고 같은 상태 버전의 재생을 중복시키지 않는다. 이 최적화는 **장식·보조 애니메이션만** 제한하며 핵심 상태 문자, 상세 사유, 대상 표시 및 조치 기회는 절대 억제하지 않는다. 상태가 바뀌어 이전 모션이 무효면 취소한다. 대기 모션이 늦어져 참값을 왜곡하지 않도록 한다.

시험 요인: 단일 캐릭터, 여러 동시 이벤트, 화면 가장자리, 작업 중 이차 과제, 배속 변화, 알림 큐, 사용자 설정. $B=1,2,4$는 탐색 예시이며 산업 경보 기준 또는 사람의 안전 한계가 아니다. $W$와 목표 상한도 파일럿 데이터로 정해야 한다. 전이 근거 https://doi.org/10.1177/00187208211063991 ; https://webstore.iec.ch/en/publication/65543

### 2.6 축소 모션 — 플랫폼 관행과 자동 모션 제한

[관행] Apple Human Interface Guidelines의 Motion 문서는 중요한 정보가 모션 하나에 의존하지 않게 하고, 자주 반복되는 UI의 불필요한 애니메이션을 피하며, 애니메이션 완료 전에도 조작 가능하게 하라는 지침을 제공한다. Accessibility 문서는 Reduce Motion 설정에서 자동·반복 움직임, 줌·스케일·주변 시야 모션을 줄이는 구현 예를 제시한다. https://developer.apple.com/design/human-interface-guidelines/motion ; https://developer.apple.com/design/human-interface-guidelines/accessibility

[설계안] 기존 보고서의 WCAG/Xbox 관련 기준에 더해 게임 설정별 상태 정보 동등성을 기계 검증한다. NORMAL은 검증된 제한 모션, REDUCED는 안정된 포즈/필요 최소 전환, OFF는 정적 상태·대상 표시. 텍스트/아이콘/클릭 가능한 대상/조치의 가용성은 동일해야 한다.

$$
D_{\rm info}(m)=\frac{\#\{\text{모드 }m\text{에서 누락 또는 지연된 필수 필드}\}}{\#\{\text{기대 필수 필드 노출 기회}\}}
$$

$D_{\rm info}$는 비율, 분모는 상태 이벤트 × 필수 필드로 정의하고 보이지 않는 영역과 렌더 오류를 따로 기록한다. 모션 설정이 사용자의 선택이라면 설정에 따른 사용자의 성향과 모션 자체의 인과 효과를 구별해야 한다. 실험은 희망하는 사람에게만 일반 모션 조건을 제공하고, 축소/off 선호 사용자를 강제로 강한 모션에 노출하지 않는다. 중요한 정보 누락 목표 0은 제품 설계 요구이며 경험적 평균값이 아니다. 마스크 캐릭터의 멀미 방지 최적 각도·주파수·진폭·재생 시간은 not found. Apple이 일반 게임의 화면 부드러움을 위한 예로 제시하는 30–60 fps 역시 정보 전달이나 멀미 안전성의 임계값이 아니다. 출처 https://developer.apple.com/design/human-interface-guidelines/motion ; https://developer.apple.com/design/human-interface-guidelines/accessibility

## 3. (c) 2021–2026년 수치와 전이 가능성

다음은 연구가 서로 다른 과제·분모로 보고한 값이다. 논문 간 정확도를 합쳐 평균을 구하지 않는다. 차이(pp, ms)는 원문에 표시된 수치를 사용한 산술 계산이며 효과 추정의 신뢰구간이 아니다.

| 연도·연구·출판처 | 관측 단위/조건 | 보고 결과 또는 차이 | TAKT 전이 판정 | 원문 URL |
|---|---|---|---|---|
| Maniscalco, Storniolo & Messina, 2022, International Journal of Social Robotics 14:1295–1309 | 로봇의 눈 색과 애니메이션으로 대기·참여·응답·거리 조건 4개를 표시, 태블릿 병행 | 4개 메시지 방식, 자연스러운 깜빡임과 상태 신호 분리. 상태별 블라인드 혼동·RT not found | 상태 통신/장식 분리의 구현 사례. 색 코드 자체를 사람형 NPC에 전용 불가 | https://doi.org/10.1007/s12369-021-00855-w |
| Shen, Mo, Krisciunas, Hanson & Shi, 2023, PMLR 210:140–164 (Gaze Meets ML workshop) | 사람의 계층적 과제 의도를 가상 로봇이 추정; 시선 추가 | 움직임만 관측할 때보다 시선 추가가 적시성에 특히 유용하다는 저자 결과; 확인한 초록의 상세 정답률/시간 not found | 역방향 문제(사람→로봇)임. 상태 전달의 효과와 동일시 금지 | https://proceedings.mlr.press/v210/shen23a.html |
| Eisma, van Gent & de Winter, 2023, Transportation Research Part F 97:140–154 | 23명, 교통 애니메이션, 무신호/점멸/문자, 주변 시야 조작 | 두 신호 모두 무신호보다 반응이 빠름, 점멸 vs 문자는 유의한 RT 차이 없음. 점멸은 주의를 잠깐 끌고 문자는 더 오래 붙잡음. 세부 평균 RT not found | 주의 환기 vs 의미 전달 별도 측정. 점멸 채택을 의미하지 않음 | https://doi.org/10.1016/j.trf.2023.07.005 ; https://research.tudelft.nl/en/publications/should-an-external-human-machine-interface-flash-or-just-show-tex/ |
| Trujillo & Holler, 2024, Scientific Reports 14:2286 | 동일 질문의 시각 신호 조합에 대한 응답 분포 | 머리 돌림+눈썹 올림에서 clarification 응답 37%, 각 단독 조건의 통합 분포에서 information seeking 40%. 동일 범주의 전후 차이가 아니라 최빈 응답 범주 예시임 | 얼굴 채널 조합의 비가산성; 실제 작업 상태별 수치는 not found | https://doi.org/10.1038/s41598-024-52589-0 |
| Wan & Sarter, 2024, Human Factors 66:234–257(2022 온라인) | 8개 배송 드론의 경보, 자극 시작 간격 조작 | 가까운 경보 간 검출·식별 방해, 경보가 많을수록 강해짐; 정확한 SOA별 곡선·수치 not found | 동시 모션/지도 혼잡 스트레스 시험 도입; 경보 간 최소 ms는 직접 검증 | https://doi.org/10.1177/00187208211063991 |
| Klein, Huch, Reißner, Zwolsky, Weitz, Kraus & André, 2024, ACM/IEEE HRI Companion | 제조 작업자 35명, 협동로봇 고장관리 프레임워크 | 검출→고장 통신→복구 지원에 대해 긍정적 예비 결과; 객관적 상태별 혼동·RT not found | NPC 표시 뒤 실제 해결 조치까지 평가; 만족도만으로 효과 확정 불가 | https://opus.bibliothek.uni-augsburg.de/opus4/frontdoor/index/index/year/2024/docId/112823 |
| Lee 등, 2024 온라인, Human Factors | 30명, HMD 횡단 실험, 차량 양보 여부 × 친숙/신규 eHMI | 친숙한 eHMI가 의도와 무관하게 더 이른 횡단을 촉발하고 신규 방식보다 충돌 빈도가 높았음; 이번 확인 범위의 정확한 충돌 분자/분모 not found | 오인 비용이 있는 조건에서 단서 일치성·행동 검증 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11734357/ |
| Montalti & Mirabella, 2024, Frontiers in Psychology 15:1359075 | 40명 수행, 동일한 얼굴 이미지의 감정 관련 vs 성별 관련 Go/No-go 과제 | Table 1의 감정 과제 평균 RT 마스크 381.89 ms vs 무마스크 368.84 ms(+13.05 ms); 성별 과제 372.15 vs 368.52 ms(+3.63 ms). 이는 동작 개시 RT이며 6지선다 인식 RT 아님 | 상태 관련성이 없는 장식 표정은 의미 추정과 다른 결과; 행동 시험에서 동일 자극/다른 목표 조건 | https://doi.org/10.3389/fpsyg.2024.1359075 |
| Shintani, Ishi & Ishiguro, 2025, Advanced Robotics 39:1591–1603 | 두 종류 로봇(사람형 Nikola, 스타일화 CommU), 영상 평가, head-to-eye ratio(HER) | 저자 결론에서 HER 0.3 미만 눈 움직임 우세일 때 외향성 인상이 낮고, 0.5 초과 영역에서 외향성 인상이 포화되는 경향. 회상/생각의 시선 회피도 조사 | 머리-눈 분배와 자산별 인상의 상호작용. 외향성 평가이며 작업 상태 정확도 아님; 원 수식의 세부 정의·분모 직접 검증 not found | https://doi.org/10.1080/01691864.2025.2576035 |
| Tang, Luo, Wang, Xue, Zhao & Guo, 2025, Accident Analysis & Prevention 108227 | 24명 실제 환경 횡단, 문자/기호/빛띠 및 제동/양보 조작 | 양보 상황에서 eHMI가 판단 정확도 향상, 비양보 상황에서는 정확도가 이미 높았음. 문자·기호의 이해도 지표가 빛띠보다 좋음. 정밀 수치 not found | 기저 상태와 상호작용; 이득이 없는 조건도 별도 보고 | https://doi.org/10.1016/j.aap.2025.108227 |
| Libby & Scarince, 2025, PLOS ONE 20:e0330430, Exp.1 | 100명 보존, 6개 표정 참값, 10개 응답 선택지, 0.5/1/1.5 s 제시 | 무마스크 76.67%, 마스크 50.34%(-26.33 pp); 제시시간 주효과 유의하지 않음. 응답시간 미분석 | 선택지·시간조건을 검증할 자료. 고정 사진, 상태 과제 아님 | https://doi.org/10.1371/journal.pone.0330430 |
| 같은 연구 Exp.2 | 45명, 6개 표정/6개 응답, 1 s, 일부 자극 교체 | 무마스크 83.28%, 마스크 70.11%(-13.17 pp); 일부 표정에서 마스크 차이 유의하지 않음 | 정답과 유사한 distractor가 지표에 미치는 영향 점검. Exp.1 대비 차이를 순수 선택지 인과효과로 계산 금지 | https://doi.org/10.1371/journal.pone.0330430 |
| Cheng, Hindriks & Belopolsky, 2026, IEEE Robotics and Automation Letters 11(5):5486–5493 | 사람→로봇의 과제 완료 검출, Pepper 태블릿, RGB 카메라 640×480 px/10 Hz, 시스템 약 5 Hz | 평균 완료 검출 성공률 77.6%, 참가자별 중앙값 91.7%, 일부 0–50%, 다수 80–100%. 버튼보다 응답 지연 다소 증가; 편안함 등 자기보고 개선 | 평균 뒤 취약한 사용자 분포가 존재. 시선으로 완료 추정하지 말고 작업 참값 사용 | https://doi.org/10.1109/LRA.2026.3673990 ; https://arxiv.org/html/2603.15951v1 |
| Schreiter 등, 2026, IEEE RO-MAN 683–690 | 이동 로봇의 사전 정의 메시지 식별, 복합 vs LED, 온라인 vs 박물관 대면(공개 원고) | 메시지 정답률 복합 55% vs LED 42%(+13 pp); 온라인 65% vs 대면 35%(-30 pp). 회전 의도 77% vs 33%, 주의 요청 85% vs 39%. 평균은 전체 메시지/조건을 합한 연구 보고값이며 집단별·채널별 세부를 모두 대체하지 않음 | 가장 가까운 이산 상태 연구. 복합 방식에 음성이 포함되어 있으므로 무음 얼굴 효과는 not found | https://doi.org/10.1109/RO-MAN72286.2026.11714802 ; https://arxiv.org/html/2606.24445v1 |

주의: 2026년 논문 공개 원고와 IEEE 출판 기록을 대조했으나 출판 최종 PDF와 원고의 세부 수치 동일성까지 확인하지 않았다. 2026년 이동 로봇 연구는 실험 환경 간 참가자 집단 및 절차가 달라 단순 30 pp를 같은 사용자의 환경 인과효과로 해석할 수 없다. 2025년 Shintani 등의 논문은 출판사 직접 열람 시 403이어서 검색 색인된 초록·결론에 한정하였다. 따라서 HER 수치를 구현하는 실측 파라미터로 사용하지 않는다. Lee 논문과 일부 교통 논문도 직접 본문 접근 제한이 있어 위 표는 확인된 초록/색인 범위를 넘지 않는다.

### 3.1 실험 파라미터 후보(설계안)와 실측 계수의 구분

| 변수 | 탐색 후보 | 수치 근거/한계 |
|---|---|---|
| 관찰 시간 | 0.5, 1.0, 1.5 s로 중단한 자극 및 전체 클립 | Libby & Scarince(2025)에서 사진 제시시간으로 사용, 효과 자체는 유의하지 않았음. 우리 동작의 최적 길이 아님. https://doi.org/10.1371/journal.pone.0330430 |
| 눈썹 강도, 머리 yaw/pitch | 리그별 neutral과 검증할 저/중/고 수준; 실제 엔진 값과 각도 기록 | 보편적 각도/강도 범위 not found; 조합·인상 연구는 후보 변수 선정 근거만. https://doi.org/10.1038/s41598-024-52589-0 ; https://doi.org/10.1080/01691864.2025.2576035 |
| 동시 보조 모션 수 | 1/2/4개 | 설계 격자. 경보 경쟁의 일반 근거 https://doi.org/10.1177/00187208211063991 ; 해당 수치 실증 not found |
| 마스크/무마스크 및 cue 제거 | 마스크 2수준 × 눈·눈썹·머리 2수준씩, 선택한 조건 우선 탐색 | 통제된 조작의 설계안. 상태별 완전 격자의 공개 실험 not found. https://doi.org/10.1038/s41598-024-52589-0 |
| 정적 대체 | 항상 제공하는 제품 기준판, 축소/off에서는 대체 신호 유지 | 공식 플랫폼 관행; 절대 RT 허용값 not found. https://developer.apple.com/design/human-interface-guidelines/motion |
| 허용 위험 오류/최소 효과 | 사전 등록 계약으로 결정 | 도메인 보정 계수 아님, 실증 not found. 표본수는 허용 오차·최소 의미 효과와 분산에 맞춤. https://doi.org/10.1525/collabra.33267 |

## 4. (d) 공개 검증 자료 — 기존 조사에 없던 검증 자료와 접근 한계

자료의 공개와 재사용 권리는 별개이다. 공개 논문의 그림과 OSF 프로젝트에 공개 표시가 있더라도 자극 이미지(특히 CK+ 등)의 배포/상업 사용 권한을 자동으로 얻는 것은 아니다. 실제 참가자 기록이나 식별 가능한 사진은 제품 자산과 분리한다.

| 자료/저자 | 마스크 유무 및 눈가/머리 | 정답/응답/RT 여부 | 공개 접근·권리 및 검증 상태 | 활용 |
|---|---|---|---|---|
| Libby & Scarince(2025) Exp.1/2, PLOS ONE | CK+ 얼굴 이미지에 마스크 조작, 표정 6종, 조건에 따라 선택지 10/6 | 사전에 정의한 표정 및 마스크 조건의 혼동행렬 Fig.2/4 공개. 온라인 RT를 저자들이 분석하지 않음; 시행별 RT not found | 기사 CC BY; 논문에서 두 실험 자료 공개 선언. OSF https://osf.io/wrdyv/ 직접 열람 cache miss; CSV 스키마·개별 라이선스·자극 재사용 허용 not found. https://doi.org/10.1371/journal.pone.0330430 ; https://doi.org/10.1371/journal.pone.0330430.g002 ; https://doi.org/10.1371/journal.pone.0330430.g004 | 상태별 혼동 분석기 검산. 그림은 target이 열, response가 행이므로 TAKT의 행=정답으로 전치해야 함 |
| Montalti & Mirabella(2024), Frontiers in Psychology | 마스크/무마스크, 감정 관련/무관련 Go/No-go | RT·movement time·omission error 집계와 표 제공; 6지선다 상태 응답은 아님 | 데이터 공개 선언 https://osf.io/pvut6/ ; 직접 접속 cache miss. 자료 파일·라이선스 not found. 자극 KDEF 재현/수정에 대한 허락 설명 https://kdef.se/faq/using-and-publishing-kdef-and-akdef ; 논문 https://doi.org/10.3389/fpsyg.2024.1359075 | 이진 go/no-go 분석과 RT 계산, 실제 행동 오류의 계측 참고 |
| Trujillo & Holler(2024), Scientific Reports | 비마스크 아바타, 눈썹/머리 결합 | 의도 분류; 얼굴 마스크 비교 not found | https://osf.io/z4q2j/ 페이지에서 Public, 38.3 MB 및 저자 확인. 실제 파일 목록과 개별 영상/CSV 권리 및 시행별 RT 확인 not found. 사전등록 https://aspredicted.org/blind.php?x=BZ3_MDM ; 논문 https://doi.org/10.1038/s41598-024-52589-0 | 조합 효과·응답 분포·사전등록의 재현 참고; 마스크 연구에 직접 사용 불가 |
| Yang 등(2024), JAMD(S)M | CG 눈·머리·팔 독립 움직임, 마스크 비교 없음 | 컵 목표 추정 및 eye tracking. 원자료/상태별 RT not found | J-STAGE 논문 CC BY-NC-ND 4.0, 보충자료 표시 없음. https://doi.org/10.1299/jamdsm.2024jamdsm0060 | 대상 지시 실험 설계; 상업적 자산 재사용 금지 여부는 권리 확인 필요 |
| Schreiter 등(2026), IEEE RO-MAN | 비인간형 로봇의 시선/제스처/음성과 LED 비교, 얼굴 마스크 없음 | 상태별 정답 선택과 주관 난이도, 원고 Fig.4 결과. 응답시간/공개 시행 CSV not found | 공개 원고 CC BY-SA 4.0 https://arxiv.org/html/2606.24445v1 ; 출판 https://doi.org/10.1109/RO-MAN72286.2026.11714802 ; 원자료와 영상의 개별 사용권 not found | 가장 유사한 상태/의도 혼동의 벤치마크. 음성과 대면 환경 교란 주의 |
| Cheng 등(2026), IEEE RA-L | 사람의 시선→로봇 과제 진행 탐지, 마스크 조건 없음 | 버튼 기준, 검출 정확도 및 페이지 시간, 질문지/기억 시험; 공개 시행 로그 not found | 저자 공개 원고 https://arxiv.org/html/2603.15951v1 (arXiv perpetual non-exclusive license), 논문 https://doi.org/10.1109/LRA.2026.3673990 ; 개별 자료 라이선스 not found | 버튼 대비 암묵 단서의 오류와 지연 비교 |

참가자가 마스크 착용 여부를 눈으로 보므로 그 요인을 완전 블라인드로 만들 수는 없다. 가능한 블라인드는 연구 가설/기대 방향을 알려 주지 않고 정답을 가린 상태에서 응답하게 하는 것, 채점자를 조건 코드에 가리는 것, 실제 자료를 분석하기 전에 판정 계약을 봉인하는 것이다. 위 자료의 자극에 마스크가 있는지 참가자에게 보이지 않았다는 주장은 하지 않는다.

**요청 조건의 충족 여부**: 마스크/무마스크 정적 표정 식별과 상태별 혼동 공개는 Libby & Scarince에서 확인했다. 마스크/무마스크와 행동 RT는 Montalti & Mirabella에서 확인했다(이진 Go/No-go). 가상 아바타의 눈썹/머리 조합과 의도 분류는 Trujillo & Holler에서 확인했다. 이 세 유형을 모두 갖춘 공장·물류 상태 NPC의 blinded trial 공개 자료, 그 자료의 재사용 가능한 라이선스와 시행별 반응시간: **not found**. 기존 보고서의 자료 목록과 중복하지 않기 위해 위 자료를 추가했다.

## 5. (e) 재현 가능한 비교 — 이웃 분야의 증거를 TAKT의 반증 가능한 시험으로 옮기기

### 5.1 공개된 집계의 산술 재현 및 주의

[조건부] Schreiter 등(2026) 원고에서 확인한 집계값으로, 복합/단일의 전체 평균 차이는 0.55−0.42=0.13(+13 pp), 온라인/대면의 차이는 0.35−0.65=−0.30(−30 pp). 주의 요청은 85−39=46 pp, 회전 의도는 77−33=44 pp이다. 해당 연구에서 보고한 효과는 여러 단서 묶음 전체의 비교이며 저자 원자료의 재분석이 아니다. https://arxiv.org/html/2606.24445v1

Libby & Scarince(2025) Exp.1의 마스크 손실 76.67−50.34=26.33 pp, Exp.2의 손실 83.28−70.11=13.17 pp이다. 시행별 응답시간을 분석하지 않았으며 선택지, 자극 교체 및 표본이 함께 다르므로 13.16 pp의 손실 격차를 선택지 감소의 독립 효과로 보고하면 안 된다. 마스크 조건에서 두려움은 다른 표정만큼 손실이 나타나지 않았고, 일부 혼동은 비대칭이었다. https://doi.org/10.1371/journal.pone.0330430

### 5.2 실험 팔 — 매력·정답·행동을 분리

[설계안] 기존 보고서의 S0 대기, S1 실행 중, S2 승인/입력 요청, S3 차단, S4 완료, S5 긴급, SX 미확인 예시를 전제로 하되 실제 스키마를 먼저 봉인한다. 각 상태마다 최소한 서로 다른 대상·자산·맥락을 만들고 하나의 얼굴 이미지가 상태의 고유 ID가 되지 않게 한다.

| 시험 | 팔 | 자극 및 정보 | 비교가 답하는 질문 |
|---|---|---|---|
| 1: 순수 신호 해독 | U0 / M0 | 동일 표정·머리 자세, 마스크 없음/있음, 정답 표시 제거 | 마스크 자체의 채널 손실 |
| 1: 후보 탐색 | U1 / M1 | 위와 동일, 검증할 시선/눈썹/머리 추가 | 마스크와 추가 단서의 상호작용 |
| 1a: 제거 및 충돌 | M1-G, M1-B, M1-H; M1-conflict | 채널을 하나씩 제거, 또는 동일/불일치 대상 | 독립 기여, 조합 간섭과 잘못된 유도 |
| 2: 사용성 기준판 | P0 | 기존의 지속 상태 문자·아이콘·대상 표시 + 정적 NPC | 실제 제품 대비 추가 이득 |
| 2: 통합 | P1 | 동일 정보와 조작 UI + M1의 모션 | 장식 이외의 성과가 있는가 |
| 2: 접근성 | P2/P3 | P1의 축소/off 설정; 정적 정보와 조작 동일 | 필수 정보/행동의 동등성 |
| 3: 복수 사건 | Q0/Q1 | 동일 상황에서 동시 모션 제한 없음(안전한 연구 조건)/제안 제한 | 주의 경쟁 및 중요 신호 검출 |
| 3: 전이 | H0/H1 | 보류 맵·보류 리그·새 참가자에서 P0/P1 비교 | 일반화 성능 및 위험한 오인 |

시험1에서 피드백 없이 해독을 검사한다. 시험2에서 플레이어가 실제 UI를 사용하며 첫 올바른 행동, 완료율, 해결 시간과 재작업을 측정한다. 반복 플레이를 통한 학습이 관심이면 별도의 학습 시험에서 동일한 연습량과 피드백을 제공하고 즉시/지연 전이 시험을 실시한다. 선호도/자연스러움은 따로 묻는다. 제품에 거짓 긴급 신호를 넣지 않고, 실험 전용 모의 충돌·비일치 사례에서만 오인 대응을 검증한다.

원문 근거는 로봇 방식/환경 비교, 시각 신호 복합 조작 및 차량 신호 불일치이다. 위 팔의 세부 구성은 직접 제안이다. https://arxiv.org/html/2606.24445v1 ; https://doi.org/10.1038/s41598-024-52589-0 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11734357/

### 5.3 보류 사례, 정보 누출 및 무작위화

개발 A는 예를 들어 물류 계약 상태를 표출하는 유니폼 NPC와 맵 A, 조정용 B는 다른 상태 출현 순서와 카메라 위치, 최종 보류 C는 다른 공장 맵(예: 반도체 설비 작업)과 새로운 자산 및 참가자로 둔다. 이는 실제 코드에서 확인한 자산/맵이 아니라 연구자 가정이다. 상태의 의미가 새 맵에 없으면 대응 가능한 상태만 비교하고 결측 상태를 숨겨 평균에 포함하지 않는다.

- 참가자 기준으로 조건 순서를 균형 배정한다. 동일 원본 자극의 마스크 유무는 가능한 한 다른 자극 세트에 배분해 같은 참가자가 정답을 기억하는 것을 방지한다. 참가자·자극·맵 단위의 반복을 저장한다.
- 동일 상태가 반복될 때 모션 대신 맥락이나 순서만으로 정답을 맞힐 수 있는지를 검사한다. 참값 분포는 균등한 시험과 실제 사용 빈도를 따로 분석한다.
- 보류 사례는 참가자/자산/맵/상태 버전/코드북과 난수 시드를 사전에 잠근다. C 결과를 보고 재조정하면 새로운 보류 세트가 필요하다.
- 보류 조건 중 일부에는 화면 혼잡, 시간 제한, 모션 축소/off를 넣는다. 선호/불편 조건에 대한 참여자 보호 및 중단 권리를 제공한다.
- 사용자 정보 부족이나 렌더 오류를 실패와 별도로 보고하며, 평가 시점에 표시되지 않은 미래 상태를 정답 신호에 섞지 않는다.

환경 간 전이 우려의 근거 https://arxiv.org/html/2606.24445v1 ; 자극/과제 맥락의 효과 https://doi.org/10.1007/s12369-022-00962-2 ; 표본수 계획 https://doi.org/10.1525/collabra.33267

### 5.4 결과 지표: 혼동행렬·반응시간·위험 행동

$$
N^c_{sj}=\#\{i:S_i=s,\hat S_i=j,C_i=c\},
\quad n^c_s=\sum_jN^c_{sj},\quad
C^c_{sj}=\frac{N^c_{sj}}{n^c_s}
$$

행은 정답 상태 $s$, 열은 응답 $j$ (정답 후보, unknown 및 timeout 포함); 조건 $c$. $n_s$는 모든 유효 노출 시행 수, 행이 비면 NA이다. 행 비율과 원래 분자를 함께 보고한다.

$$
A_{\rm macro}=\frac1K\sum_s C_{ss},\quad
A_{\rm micro}=\frac{\sum_s N_{ss}}{\sum_s n_s},\quad
RT_i=t_{\rm first\ response,i}-t_{\rm visible,i}\;[\mathrm{ms}]
$$

$K$는 참 상태 수, RT는 동일 단조증가 실제 시간 시계로 측정한다. 시간 초과는 정확도에서 실패로 분류하며 RT 평균에 0으로 넣지 않는다. 최초 자극 표시와 최초 상태 변화 표시를 따로 로그한다. 조건별 상태별 정답 RT 중앙값·IQR·p90, 오답 RT 중앙값·수, timeout율 및 다음을 제시한다.

$$
S_{s,c}(\tau)=\frac{\#\{i:S_i=s,C_i=c,\hat S_i=s,RT_i\le\tau\}}{n^c_s}
$$

$\tau$ 실제 시간 제한(ms); 분모는 해당 상태의 모든 유효 노출(오답/timeout 포함). 속도만 빠른 응답을 보상하지 않는다. 상태+대상의 결합 성공, 실제 행동 성공 및 위험 행동을 따로 계산한다.

$$
A_{\rm both}=\frac{\#\{\hat s=s,\hat z=z\}}{\#\{\text{대상과 상태를 모두 판단하는 시행}\}},
\quad
A_{\rm act}=\frac{\#\{a_i\in\mathcal A_{\rm correct}(m_i)\}}{\#\{\text{시작한 행동 과제}\}},
\quad
R_{\rm unsafe}=\frac{\#\{\text{위험 행동 과제}\}}{\#\{\text{그 위험에 노출된 과제}\}}
$$

분모가 0이면 NA, 모든 비율은 ×100으로 % 표현한다. 실제 조작 기회가 없는 시험1에서 $A_{\rm act}$를 구하지 않는다. 위험에 노출된 과제 범위는 사전 정의하고 위험 행동 및 미대응을 따로 공개한다. 조건별 모션 밀도 $A_W,P_W,\lambda_W$와 상태 식별·행동 오류를 같이 비교한다. 근거: 혼동 측정 https://doi.org/10.1371/journal.pone.0330430 ; 행동 RT https://doi.org/10.3389/fpsyg.2024.1359075 ; 신호와 실제 횡단 차이 https://pmc.ncbi.nlm.nih.gov/articles/PMC11734357/ ; 다중 경보 방해 https://doi.org/10.1177/00187208211063991

### 5.5 재현용 인공 반례 — 평균이 좋아도 긴급 상태가 악화되는 경우

다음은 논문 측정값이 아니라 **계산 검산용 가상 데이터**이다. 각 상태당 정확히 100회 노출, 4개 참 상태로 축소(S0 대기, S1 실행, S3 차단, S5 긴급), unknown/timeout 열 X. 임의로 만든 혼동행렬이다. 실제 6상태 시험에서 필요한 표본수 또는 합격 기준을 의미하지 않는다.

| 조건 P0: 참값＼응답 | S0 | S1 | S3 | S5 | X |
|---|---:|---:|---:|---:|---:|
| S0 | 80 | 10 | 5 | 2 | 3 |
| S1 | 10 | 75 | 8 | 2 | 5 |
| S3 | 5 | 10 | 75 | 5 | 5 |
| S5 | 1 | 2 | 3 | 92 | 2 |

| 조건 P1: 참값＼응답 | S0 | S1 | S3 | S5 | X |
|---|---:|---:|---:|---:|---:|
| S0 | 90 | 5 | 2 | 1 | 2 |
| S1 | 4 | 88 | 4 | 2 | 2 |
| S3 | 3 | 4 | 88 | 3 | 2 |
| S5 | 3 | 12 | 4 | 78 | 3 |

P0 macro=micro=(80+75+75+92)/400=80.50%; P1=(90+88+88+78)/400=86.00%; 개선 +5.50 pp. 긴급 hit은 92→78%(-14 pp); 긴급을 대기/실행으로 답하는 위험 오인은 (1+2)/100=3%→(3+12)/100=15%(+12 pp). 비긴급의 오경보는 (2+2+5)/300=3%→(1+2+3)/300=2%. 따라서 오경보와 평균 정답률이 개선되더라도 긴급 누락이 심해질 수 있다.

예시 비용: S5의 S0/S1 응답에는 10, 기타 오답/미응답에는 1, 정답에는 0을 부여한다(무차원 임의 비용). 균형 분포에서 P0 기대 손실은 (400−322+9×3)/400=0.2625, P1은 (400−344+9×15)/400=0.4775. 비용을 10으로 정한 것은 실증 자료가 아니라 위험에 민감한 판정의 필요성을 보여 주는 계산 예이다.

정답 RT 예시(인공값): P0의 S5 정답 92개가 모두 1100 ms, P1의 정답 78개가 모두 800 ms라고 가정하자. 중앙값은 300 ms 개선되나 정답을 결국 얻을 확률은 낮아진다. 1000 ms 이내 정답률은 0%→78%, 1500 ms 이내는 92%→78%. 따라서 전체 시간-정답 곡선을 상태별로 보고한다. 모델링 근거 https://doi.org/10.3758/BF03207704 ; https://doi.org/10.1038/s41598-024-52589-0 ; 실제 행동 오인 근거 https://pmc.ncbi.nlm.nih.gov/articles/PMC11734357/

### 5.6 재현 코드(인공 행렬 및 향후 자체 시험 CSV)

아래 코드는 예시 수치를 재생성하고 자체 실험 로그의 지표를 출력하는 Python 3 코드이다. 외부 저장소의 컬럼을 검증하지 않았으므로 공개 외부 파일을 즉시 처리하는 코드라는 주장은 하지 않는다. numpy/pandas/scipy가 필요하다. 본 채팅에서 코드 실행이나 참가자 실험은 하지 않았다.

~~~python
import numpy as np
import pandas as pd
from scipy.stats import norm

P0 = np.array([[80,10,5,2,3],[10,75,8,2,5],
               [5,10,75,5,5],[1,2,3,92,2]])
P1 = np.array([[90,5,2,1,2],[4,88,4,2,2],
               [3,4,88,3,2],[3,12,4,78,3]])

def metrics(N):
    K = N.shape[0]
    assert N.shape[1] >= K
    den = N.sum(axis=1)
    C = np.divide(N, den[:,None],
                  out=np.full(N.shape,np.nan),
                  where=den[:,None]!=0)
    diagonal = np.diag(N[:,:K])
    p = den / den.sum()
    q = p @ np.nan_to_num(C)
    joint = p[:,None] * np.nan_to_num(C)
    ix,jx = np.where(joint > 0)
    info = np.sum(joint[ix,jx] *
                  np.log2(C[ix,jx] / q[jx]))
    h = N[-1,K-1] / den[-1]
    f = N[:-1,K-1].sum() / den[:-1].sum()
    # 0.5 count correction, also report uncorrected rates.
    ha = (N[-1,K-1]+.5)/(den[-1]+1)
    fa = (N[:-1,K-1].sum()+.5)/(den[:-1].sum()+1)
    return dict(macro=np.mean(np.diag(C[:,:K])),
                micro=diagonal.sum()/den.sum(),
                hit=h, false_alarm=f,
                dprime=norm.ppf(ha)-norm.ppf(fa),
                criterion=-.5*(norm.ppf(ha)+norm.ppf(fa)),
                information_bits=info, confusion=C)

# This part uses exactly the synthetic 4-state example.
for name,N in [("P0",P0),("P1",P1)]:
    loss = np.ones_like(N, dtype=float)
    for k in range(4):
        loss[k,k] = 0.
    loss[3,0:2] = 10.
    print(name,metrics(N),
          "unsafe_confusion",N[3,:2].sum()/N[3].sum(),
          "expected_loss",np.sum(N*loss)/N.sum())

# Optional real experiment: one row per valid or invalid exposure.
# Columns are project proposals, not published external data schemas.
def analyse_trials(path):
    d = pd.read_csv(path)
    states = ["S0","S1","S2","S3","S4","S5"]
    answers = states + ["unknown","timeout"]
    H = 5000 # pilot placeholder, not empirical limit
    assert not d.duplicated(["participant_id","trial_id"]).any()
    print("exposure_quality",
          d.groupby(["phase","arm"]).exposure_valid.agg(["sum","count"]))
    d = d[d.exposure_valid.eq(1)].copy()
    assert d.state.isin(states).all()
    assert d.timeout.isin([0,1]).all()
    d["rt"] = d.first_response_ms - d.visible_ms
    valid = d.timeout.eq(0)
    assert d.loc[valid,"rt"].notna().all()
    assert d.loc[valid,"rt"].ge(0).all()
    assert d.loc[valid,"response"].isin(states+["unknown"]).all()
    d.loc[d.timeout.eq(1) | d.rt.gt(H),"response"]="timeout"
    d["ok"] = d.state.eq(d.response)
    for (phase,arm),g in d.groupby(["phase","arm"]):
        counts=pd.crosstab(g.state,g.response).reindex(
            index=states,columns=answers,fill_value=0)
        print(phase,arm,counts)
        if counts.sum(axis=1).gt(0).all():
            print(metrics(counts.to_numpy()))
        for s,z in g.groupby("state"):
            ok=z[z.ok]
            err=z[~z.ok & z.response.ne("timeout")]
            print(s,len(z),z.ok.mean(),len(ok),ok.rt.median(),
                  ok.rt.quantile(.25),ok.rt.quantile(.75),
                  ok.rt.quantile(.9),len(err),err.rt.median(),
                  z.response.eq("timeout").mean(),
                  {t:(z.ok & z.rt.le(t)).mean()
                   for t in [500,1000,1500,3000,5000]})
~~~

계측 레코드에는 participant_id, trial_id, phase, arm, state, response, target_id, response_target_id, actual_action, action_correct, task_success, unsafe_action, mask, gaze_on, brow_on, head_on, cue_congruence, motion_mode, npc_asset_id, clip_hash, map_id, seed, state_version, policy_version, visible_ms, first_response_ms, timeout, exposure_valid, concurrent_motion_count, frame_time_ms 및 build_hash를 둔다. 반복 프레임은 별도 테이블로 보관한다. 위 코드는 점추정의 최소 예시이고 통계 모형·군집 신뢰구간·실제 행동 계측까지 완결된 분석 프로그램은 아니다.

### 5.7 통계적 판정과 반증

[관행/설계안] Lakens(2022), Collabra: Psychology 8(1):33267은 연구가 추론 목표에 맞는 표본수의 근거(최소 의미 효과, 정밀도, 검정력 등)를 명시해야 한다고 논의한다. https://doi.org/10.1525/collabra.33267 . 참가자 및 자극 반복이 있는 G104에서 시행 수를 독립 참가자 수로 놓으면 안 된다. 상태별 충분한 오차 정밀도를 갖추도록 파일럿의 분산/개인별 효과로 표본수 및 자극 수를 계획한다. 특정 숫자의 필요한 참가자 수는 not found.

예비 모형(실제 데이터로 적합할 설계안):

$$
\operatorname{logit}P(Y_{pis}=1)=\alpha_s+\beta_M M+\beta_G G+\beta_B B+\beta_H H+
\beta_{GB} GB+\beta_{MH}MH+\beta_D D+\beta_{MD} MD+b_p+b_i
$$

$Y$는 정답 여부, $M,G,B,H$는 앞 절의 0/1 변수, $D$는 화면 혼잡 조건(실험 조작), $\alpha_s$는 상태별 절편, $b_p,b_i$는 참가자/자극 랜덤 효과. 계수는 무차원 로그오즈. 실제 주가설에 필요한 상호작용과 참가자별 랜덤 기울기를 사전 선정한다. 다상태 혼동은 행별 다항모형 또는 참가자/자극 군집 재표집을 사용하고, RT는 오류·시간 초과 분리 및 정답 도달 곡선과 함께 분석한다. 일반화를 위해 맵/자산의 보류 평가가 필수이다.

판정 계약의 임시 형태(수치 여유는 사용자 승인을 받지 않은 설계값이다. 이전 보고서의 수치를 그대로 승인하지 않는다):

| 판정 | 사전 등록 규칙 | 무효 또는 미입증 결과 |
|---|---|---|
| 마스크 보상 | M1−M0 상태별/균형 정답률 개선; U1의 절대 성능도 보고 | M1이 M0 대비 위험 상태를 악화시킴, 혹은 U1 악화만으로 마스크 격차 감소 |
| 상태 vs 대상 | 명시적 대상 없는 시험과 실제 UI 조건 분리 | 상태 정확도만 개선하고 실제 대상/조치 오인이 증가 |
| 조합 | 개별 제거와 상호작용, 불일치 조건에서 안전한 대체 | 복합 단서가 상태 S2/S3 등의 특정 혼동을 늘림 |
| 실제 사용 | P1이 P0보다 올바른 첫 행동 또는 완료율에서 사전 의미 효과 $\delta_A$를 충족, 시간/위험 제약 동시 충족 | 충분한 정밀도의 비교에서 의미 있는 개선이 없거나 위험 손실 증가 |
| 긴급 보호 | S5 위험 행동·놓침 증가의 CI 상한이 허용 여유 $\delta_R$ 이하 | 악화가 확인되면 기각; 상한만 기준 초과하면 안전성 미입증 |
| 시간 | $S_{s,c}(\tau)$와 상태별 RT, 목표 시간 초과율을 모두 비교 | RT 중앙값 개선에도 정답 도달/실제 완료 악화 |
| 복수 NPC | 모션 예산 제한이 필수 정보 누락 없이 주의 경쟁을 줄임 | 미처리 경보, 상태 지연 또는 행동 오류가 증가 |
| reduced/off | 필수 상태 필드·조치 기회 누락 0, 실제 행동 비열등 여유 $\delta_{\rm access}$를 사전 합의 | 동작 없이는 필수 정보를 알 수 없거나 과제 수행 불가능 |
| 보류 C | 고정 정책으로 같은 판정 계약 통과 | 보류 사례에서의 실패는 범용 주장 무효; 특정 맵에서만 채택 가능 |

$\delta_A,\delta_R,\delta_{\rm access}$는 비율 또는 pp로 표현하되 계산 단위를 고정한다. RT 여유 $\delta_T$는 ms. 허용 여유의 경험적 근거는 not found. 위험과 실제 플레이 비용, 사용 맥락과 표본수 정밀도에 따라 사전 선택한다. 이득과 손해를 모두 포함하는 CI는 미입증이다. 유의하지 않다는 사실만으로 비열등/동등하다고 결론 내리지 않는다. 근거 https://doi.org/10.1525/collabra.33267 ; https://doi.org/10.3758/BF03207704 ; https://arxiv.org/html/2606.24445v1

## 6. 최근 동향을 반영한 구현 경계와 연구 루프

산업 경보의 관리 생명주기와 HRI의 메시지 판정 방식을 TAKT에 옮긴다. ISO 3691-4:2023은 무인 산업 차량 및 시스템의 안전 요구와 검증 범위를 다루며, 2026년 기준 차기 ISO/DIS 3691-4가 개발 중이라는 공식 기록도 확인했다. NPC 의사소통을 안전 장치 자체로 대체할 수 있다는 근거가 아니므로 표준의 산업적 적용 범위와 게임 표현 계층을 분리한다. https://www.iso.org/standard/83545.html ; https://www.iso.org/standard/88615.html

~~~text
authoritative event + state/version + target/action
  -> message validity, permission, priority
  -> persistent explicit state/action/target
  -> optional cue codebook (gaze/brow/head)
  -> motion preference + visible budget scheduler
  -> cancel stale cue / immediate fallback
  -> emitted signal snapshot and timing
  -> player state identification + target + first action
  -> task outcome, unsafe error, motion/comfort
  -> compare frozen baseline and held-out case
  -> adopt / restrict / reject / insufficient evidence
~~~

[설계안] 다음을 별도 산출물로 보관한다. 상태/대상/행동 계약, cue 코드북과 리그별 가시성, 마스크/무마스크의 동일 자극 버전, 연구 참가자 데이터 및 적법한 자극 사용권, 정상/축소/off의 표시 동등성 검사, 기준판/보류 분할, per-state 혼동/RT/행동 결과, 위험 비용표와 판정 계약. 이러한 구조는 일반 조사 보고서의 설계를 대체하는 것이 아니라 환경·표현·주의 자원 문제를 추가하는 것이다.

2021–2026년 흐름에 대한 제한적인 해석: 2022년에는 산업 경보 표준 개정 및 사회 로봇의 눈 신호와 태블릿 조합 사례, 2023년에는 맥락에 따른 시선 해석과 차량 주변 시야 연구, 2024년에는 복합 얼굴 단서의 의미 변화와 근접 경보 방해, 2025년에는 마스크 혼동의 선택지 조건 및 로봇 시선 제어·실환경 차량 검증, 2026년에는 이산 로봇 메시지의 온라인-대면 비교와 버튼 대비 시선 기반 과제 진행 검증이 추가됐다. 이 연대표는 선택된 연구의 연대이며 분야 전반의 논문 수나 성숙도의 정량 추세가 아니다. 각 항목의 원문은 3절 표 참조.

## 7. 한계·누락·결정 및 최종 판단

- 직접적인 공장 NPC 마스크의 작업 상태별 정답/응답/RT 공개 자료와 보편적 모션 예산 한계: not found.
- 특정 마스크/눈썹/머리 조합의 최적 각도, 강도, 지속시간, 메시지 개수, 접근성 모드에서의 검증된 허용 효과: not found.
- Libby & Scarince 및 Montalti & Mirabella 데이터 저장소는 원문 공개 선언을 확인했으나 접속 실패로 파일/라이선스를 확인하지 못했다. Trujillo & Holler OSF 프로젝트의 공개 표시는 확인했으나 파일의 세부 형식과 라이선스까지 검증하지 않았다.
- 일부 출판사/PMC 직접 본문이 403 또는 CAPTCHA로 막혀 초록 및 검색 색인에 한정한 경우가 있다. 2026년 HRI/RA-L은 저자 공개 HTML과 출판 기록을 읽었으며 최종 출판 버전 전문과의 차이는 검증하지 않았다.
- 신규 참가자 실험, 실제 게임 코드 실행, 공개 원자료 분석은 수행하지 않았다. 5절의 인공 수치와 코드는 검산 및 시험 설계용이며 실험 결과가 아니다.
- 상태 예시, 탐색 격자, 예시 위험 비용, 스케줄 목적함수, 시험 팔, 보류 맵, 코드와 판정 계약은 사용자에게 직접 승인받은 값이 아닌 조사자 제안이다. 표본수와 허용 여유는 확정하지 않았다.
- 확정적으로 전이할 원칙: 정답과 표출 분리, 조치와 대상의 독립 측정, 모션 필수 의존 금지. 조건부로 전이할 방법: 복합 단서의 이득과 간섭 비교, 동시 모션 스케줄링, 환경 전이 및 비용 민감 지표. 전이하지 않을 결과: 감정 인식률, 로봇 음성 포함 이득, 차량 횡단 시간, 외향성 HER 범위, 경보 빈도 또는 프레임률을 마스크 NPC의 성능 보장이나 최적 수치로 사용하는 것.

**최종 판단: 설계 원리와 검증 방법은 제한적 채택, 실제 코드북 및 숫자 보정은 보류.** 이웃 분야의 2026년 연구는 메시지 표현을 풍부하게 하는 이유와 동시에 환경·의미·채널을 분리해야 하는 이유를 제공한다. TAKT에서 상태 표현의 최종 채택은 기존 명시적 UI를 이기는 실제 행동 결과와 보류 사례의 위험 오류를 기준으로 한다.

## 8. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL(최종 표)

| ID | 변경 권고 | 전이 판정 | 출처 URL |
|---|---|---|---|
| G104-A01 | 정답 상태에 대상 ID·행동 집합·버전을 추가하여 서로 따로 채점 | 설계안; 산업 경보/로봇 메시지 근거 | https://webstore.iec.ch/en/publication/65543 ; https://doi.org/10.1109/RO-MAN72286.2026.11714802 |
| G104-A02 | 시선은 대상 지시용으로 시험하고 시야·후보 객체의 수를 통제 | 조건부, 작업 의미는 별도 | https://doi.org/10.1299/jamdsm.2024jamdsm0060 ; https://doi.org/10.1007/s12369-022-00962-2 |
| G104-A03 | 자연스러움과 초기 의도 식별을 구분, 모션 과장에는 제한 | 로봇 궤적 이론의 전이 | https://doi.org/10.1109/HRI.2013.6483603 ; https://publications.ri.cmu.edu/generating-legible-motion |
| G104-A04 | 눈썹·머리·시선 조합과 단독 제거, 일치/불일치 시험 추가 | 조합·맥락에 따라 조건부 | https://doi.org/10.1038/s41598-024-52589-0 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11734357/ |
| G104-A05 | 위험 상태 hit/false-alarm, 혼동 비용 및 실제 위험 행동을 별도 게이트로 둠 | 통계·교통의 방법 전이; 게임 비용 계수 not found | https://doi.org/10.3758/BF03207704 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11734357/ |
| G104-A06 | 화면 전체 동시 NPC 모션·이벤트 밀도·근접 개시 시간을 측정하고 보조 모션만 스케줄링 | 다중 경보 근거; 수치 한계 not found | https://doi.org/10.1177/00187208211063991 ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards |
| G104-A07 | 모션 off·축소를 정상 정보와 동등하게 만들고 재생 완료를 조작의 전제에서 제거 | 플랫폼 공식 지침; 실측 NPC 한계 not found | https://developer.apple.com/design/human-interface-guidelines/motion ; https://developer.apple.com/design/human-interface-guidelines/accessibility |
| G104-A08 | 응답 선택지·시간 제한에 따라 결과를 분리하고 2025 공개 혼동행렬로 분석기를 검산 | 정적 얼굴 연구 전이; 실제 RT not found | https://doi.org/10.1371/journal.pone.0330430 ; https://osf.io/wrdyv/ |
| G104-A09 | 실제 행동 RT와 상태 해독 RT를 분리; Go/No-go 자료를 별도 검산 | 행동 관련성과 반응 측정 방법만 전이 | https://doi.org/10.3389/fpsyg.2024.1359075 ; https://osf.io/pvut6/ |
| G104-A10 | 명시적 문자/아이콘 기준판과 복합 NPC를 같은 정보로 비교, 새로운 맵/자산/참가자를 보류 | 2026 로봇 메시지 환경 차이 근거 | https://doi.org/10.1109/RO-MAN72286.2026.11714802 ; https://arxiv.org/html/2606.24445v1 |
| G104-A11 | 평균 뒤 취약 사용자, 적시성, 버튼 기준 및 미응답을 따로 검토; 시선 추론으로 작업 완료 확정 금지 | 역방향 HRI 연구에서 방법만 전이 | https://doi.org/10.1109/LRA.2026.3673990 ; https://arxiv.org/html/2603.15951v1 |
| G104-A12 | 표본수·최소 의미 효과·위험 여유를 사전 등록, 실제 데이터 없으면 미입증 | 연구 설계 근거; 게임의 합격 수치는 not found | https://doi.org/10.1525/collabra.33267 ; https://www.iso.org/standard/63500.html |
