---
id: G104-webgpt
question_id: G104
domain: game-design
source: webgpt
title: 보호구를 착용한 NPC의 확인·곤란 표정 식별
origin: platform_all/factory_automation_mvp_web/claude/npc-affect-references-and-claude-review-20261011.md — 작업 동작 위에 시선·고개 반응을 추가할 때 상태 전달 미확인
---
# G104 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G104 연구 보고서 — 마스크를 쓴 애니메이션 NPC의 이산 작업 상태 전달

- 조사 기준일: 2026-11-28
- 연구 대상: TAKT와 같은 공장·물류 시뮬레이션 게임의 NPC, 작업·계약·진행 상태 표시 및 플레이어의 해석·행동
- 조사 방법: 일반 웹 검색에서 마스크 유무 비교, 얼굴 단서와 시선·머리의 상호작용, 가상 캐릭터의 인지 실험, 눈썹의 대화행위 전달, 접근성 규범 및 공개 자료를 교차 조사했다. 출판사 원문, 공개 원고의 검색 색인, 저자 데이터 저장소, 공식 표준을 우선했다. 체계적 문헌고찰 또는 메타분석은 아니다. 일부 OSF 및 원문 링크는 열람 제한 또는 캐시 오류가 있어 논문의 데이터 공개 문구와 실제 파일 열람을 구별했다.
- 판정 표기: **[확립]** 반복 관찰 또는 명시적 표준·정의. **[조건부]** 특정 실험에서 관찰된 결과이며 일반화 미확정. **[관행]** 기존 연구·표준·도구에서 사용하는 구현 또는 평가 방법. **[논쟁]** 해석·적용 범위가 일치하지 않는 결과. **[설계안]** 본 보고서가 제안한 게임 규칙·수식·실험값; 경험적 보정값 아님. **not found**는 이번 조사에서 해당 증거를 찾거나 검증하지 못했다는 뜻이며 존재하지 않는다는 단정이 아니다.
- 가정: 코와 입을 가리는 불투명 마스크, 눈·눈썹·머리의 가시성, 2D 또는 3D 화면 속 사람형 캐릭터, 상태의 참값은 시뮬레이션 이벤트에 의해 결정, NPC 표정은 실제 인간의 감정이나 능력을 진단하는 용도가 아님. 실제 TAKT 상태 열거형, 현재 애니메이션 자산, 성능 계측, 이용자 로그를 확인한 것은 아니다. 이하 상태와 수치는 명시적 실험 가정이다.

## 0. 요약과 결론

**권장: 마스크 NPC는 작업 상태를 표현하는 보조 채널로 도입하되, 작업 상태의 정답은 독립된 상태 기계와 지속적으로 표시되는 문자·아이콘으로 전달하고, NPC의 시선·눈썹·머리 동작은 사용자 행동 실험을 통과한 경우에만 채택한다.**

[확립] 입과 코 주변이 가려지면 의도적으로 연출된 얼굴 표정의 인식률과 혼동 패턴이 달라진다. 그러나 효과의 크기와 방향은 표현 종류에 의존한다. Carbon(2020), Rinck 등(2022), Williams 등(2023)에서 서로 다른 실험 설계로 이 현상을 확인했다. https://doi.org/10.3389/fpsyg.2020.566886 ; https://doi.org/10.1186/s41235-022-00430-5 ; https://doi.org/10.1038/s41598-023-35381-4

[조건부] 눈·눈썹·머리의 동작은 가상 캐릭터의 감정 인식이나 대화행위 전달에 실제로 도움이 될 수 있다. 그러나 각각의 실험은 서로 다른 과제이다. 특히 눈썹을 찌푸리는 동작의 질문 식별 효과는 감정 분류를 넘어 의사소통 행위를 대상으로 했다는 점에서 유용하다. https://doi.org/10.1371/journal.pone.0246001 ; https://doi.org/10.1111/cogs.13392 ; https://doi.org/10.1109/VS-Games.2018.8493406

[논쟁] 얼굴 모양만으로 실제 사람이 느끼는 감정이 일의적으로 결정된다는 전제는 근거가 부족하며, 맥락·문화·개인별 차이가 있다. Barrett, Adolphs, Marsella, Martinez, Pollak(2019), Psychological Science in the Public Interest의 비판적 종합 검토: https://doi.org/10.1177/1529100619832930 . 따라서 '화난 얼굴=설비 고장', '슬픈 얼굴=계약 실패' 같은 대응은 보편적 사실이 아니라 게임 내 부호화 약속이다.

[설계안] 작업 상태를 감정 대신 조작적 상태로 정의한다. 시선은 대상 지시, 눈썹과 머리는 상태 변경을 알려 주는 후보 신호로 사용한다. 중요한 상태에는 항상 정적인 대체 채널을 제공한다. 마스크 유무, 동작 추가 유무, 모션 축소 설정을 분리한 무정답 피드백 식별 시험과 실제 게임 행동 시험을 실시한다. 최적화 목적은 정확도, 위험 혼동, 정답·오답 응답시간, 불필요한 동작과 실제 과제 수행이다. 이 권고의 접근성 근거: https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

**직접 근거의 공백:** 마스크를 쓰는 공장/물류 게임 NPC에 대해 동일한 작업 상태를 정답으로 두고, 마스크 유무를 무작위 배정하고, 눈썹·시선·머리 단서를 조작하며, 참가자의 상태별 혼동행렬과 반응시간 및 실제 작업 선택을 모두 공개한 연구·데이터: **not found**. 따라서 G104는 검증 완료가 아니라 검증 가능한 설계 제안이다.

## 1. (a) 무엇을 결정하는가 — 조작적 정의, 관측 단위, 결정 시점 정보

### 1.1 목표 변수와 정보 경계

[설계안] NPC에게 실제 감정을 추정하게 하는 것이 아니라 이미 알려진 이산 상태를 사용자에게 부호화해 전달한다. 동일 작업 이벤트에서 상태 참값, 표출값, 플레이어의 해석, 실제 행동을 독립 기록한다.

$$
s_t=f(E_{\le t},r_t),\qquad
u_t=\pi(s_t,I_t;\theta),\qquad
\hat s_i=h_p(O_i),\qquad a_i=g_p(O_i)
$$

- $t$: 시뮬레이션 이벤트 시각(시뮬레이션 초 또는 틱). 플레이어의 반응시간은 이 시간과 별개인 실제 경과시간(ms).
- $E_{\le t}$: 해당 시각까지 확정된 작업 이벤트·계약 변경·승인·정지 사유.
- $r_t$: 상태 우선순위 및 접근 권한 규칙.
- $s_t$: 정답 상태, 명목형 변수. $f$: 결정적 상태 투영 함수.
- $I_t$: NPC가 그 시점에 합법적으로 볼 수 있는 정보(해당 NPC의 담당 작업, 확정된 대상, 표시 권한, 현재 카메라/화면 레이아웃, 접근성 설정).
- $u_t$: 제어 출력(시선 대상, 눈썹 채널, 머리 회전, 상태 아이콘/텍스트, 전환 길이).
- $\pi$: 표시 정책, $\theta$: 설계·보정할 파라미터.
- $i$: 식별 시행 1회, $p$: 참가자. $O_i$: 실제 화면에 전달된 자극(프레임, 문자, 아이콘, 선택지, 음성 사용 여부); $\hat s_i$: 참가자 해석, $a_i$: 실제 선택한 행동.
- 미래에 완료될 계약, 숨겨진 고장 원인, 아직 승인되지 않은 결과를 NPC가 미리 표시하지 않게 한다. 추정치라면 '예상'이라고 구별한다.

이 구분은 본 프로젝트용 정의이지 심리 법칙이 아니다. 방법론의 근거는 얼굴 움직임이 맥락적 전달 신호가 될 수 있으며 내면 감정과 동일하지 않다는 검토와 대화행위 식별 실험이다. https://doi.org/10.1177/1529100619832930 ; https://doi.org/10.1111/cogs.13392

### 1.2 상태 사전(가상 예시, 설계안)

| ID | 참값 정의(예시) | 플레이어에게 필요한 판단 | 눈·눈썹·머리 단서 후보 | 정적 대체 |
|---|---|---|---|---|
| S0 대기/가능 | 실행 가능한 작업 없음, 신규 작업 수락 가능 | 다음 계약을 찾거나 대기 | 안정된 정면 자세, 낮은 동작량 | 대기 텍스트 + 대기 아이콘 |
| S1 실행 중 | 작업 시작 이벤트 이후 아직 종료·차단 아님 | 진행 현황 확인, 중복 조작 금지 | 작업 대상 응시, 안정된 자세 | 진행 중 + 진행값 |
| S2 승인/입력 요청 | 사용자 입력 또는 승인이 필요해 해당 단계 진행 불가 | 승인, 자료 입력 또는 거절 | 플레이어/승인 UI로 시선 이동, AU4 또는 질문 눈썹 후보 | 승인 요청 + 대상 + 가능한 버튼 |
| S3 차단/자원 부족 | 작업 시작/진행 조건 중 하나 이상 미충족 | 원인 상세 열고 자원 확보 | 문제 대상으로 시선·머리 방향 전환, 눈썹 후보 | 차단 + 부족 사유 |
| S4 완료 | 작업 완료 이벤트가 확정됨 | 결과 확인, 다음 단계 | 고개 한 번 끄덕임 후보 | 완료 + 결과 |
| S5 긴급 대응 | 정의된 경보 조건 발생, 우선적 조치 필요 | 지정 대응 실행 또는 확인 | 즉시 대상 지시; 중립과 명확히 구분 | 긴급 텍스트 + 고유 아이콘 + 조치 |
| SX 불명/미확인 | 유효한 상태 스냅샷이나 권한 없음 | 상세 확인/갱신 | 의미 없는 반복 애니메이션 금지 | 미확인 + 갱신 시각 |

SX는 예외 경로이며 기본 6지선다 상태 시험에는 별도 '모르겠다/무응답' 열을 둔다. SX 자체를 제품 상태로 포함하는 실험은 별도의 7개 상태 시험으로 사전 명시한다. S2와 S3가 동시에 참이 될 수 있는 엔진이라면 우선순위를 예컨대 S5 > S3 > S2 > S4 > S1 > S0로 정하되, 상세 창에서는 나머지 상태도 숨기지 않는다. 이 순서는 임의의 첫 설계이며 실제 계약/작업 엔진 담당자의 승인 필요. 긴급과 차단 등 중요 상태의 의미를 NPC 감정으로만 전달하지 않는다.

표의 매핑·상태 수·우선순위에 대한 공장 특화 실측 근거: **not found**. 후보 선정 근거는 눈썹의 질문 전달, 시선·머리·표정 상호작용, 접근성 원칙이며 실제 상태 대응은 시험으로 결정한다. https://doi.org/10.1111/cogs.13392 ; https://doi.org/10.3389/fnins.2022.937939 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

### 1.3 관측 단위와 도메인 보정의 구별

| 계측 단위 | 정의/분모 | 수치 성격 |
|---|---|---|
| 상태 이벤트 | 상태 버전이 바뀐 대상 작업 1건 | 엔진 사실(정답) |
| 참가자-자극 시행 | 참가자 1명이 상태 하나를 제시받아 한 번 응답 | 인지 실험 관측 단위 |
| 상태 노출 에피소드 | NPC/상태 UI가 최초 실제 표시된 시점부터 변경·이탈까지 | 사용성 계측 |
| 플레이 과제 | 동일 상황에서 주어진 목표를 수행하는 1회 | 실제 결과 평가 |
| 렌더 프레임 | 실제 표시되는 1프레임 | 성능 계측; 사람 수 또는 시행 수 아님 |

도메인 모델(예: 작업 개시 조건, 실제 납기 또는 재고 기준)은 도메인 데이터로 보정하는 대상이다. UI의 AU 강도, 눈썹 지속시간, 시선 각도, 애니메이션 개수, 반응시간 판정 기준은 게임 실험값이다. 이들을 물리 모델의 계수와 같은 수준의 검증으로 취급하지 않는다. 인간 반응시간을 시뮬레이션 틱으로 측정하거나, NPC 표정이 작업 상태 참값을 바꾸게 하지 않는다. 정보 누출을 방지하기 위해 각 시행마다 상태 이벤트와 실제 렌더 스냅샷의 버전, 권한, 표출 지연, 화면 노출 여부를 저장한다.

## 2. (b) 표준·참조 방법과 수식

### 2.1 얼굴 동작: FACS를 표현 기술어로 사용

[관행] Ekman & Friesen(1978), Ekman, Friesen & Hager(2002)의 Facial Action Coding System(FACS)은 눈에 보이는 얼굴 움직임을 Action Unit(AU)으로 기술한다. 매뉴얼은 판매되는 자료이고 2002 개정판을 기준으로 하라는 공식 안내가 있다. 무료 공개 표준 전문이라는 뜻은 아니다. https://www.paulekman.com/facial-action-coding-system/

| 채널 | 기술적 의미 | G104에서 쓰는 방식 |
|---|---|---|
| AU1 | 눈썹 안쪽 올림 | 후보 애니메이션 채널 |
| AU2 | 눈썹 바깥쪽 올림 | AU1과 조합한 후보 |
| AU4 | 눈썹을 낮추고 모음 | 질문/재확인/차단 후보; 충돌 여부 검증 |
| AU5 | 윗눈꺼풀 올림 | 눈의 개방도 후보 |
| AU6 | 볼 올림 | 마스크 경계에서 보이는 정도를 실제 확인 |
| AU7 | 눈꺼풀 긴장 | AU4와의 혼동 점검 |
| 눈 깜빡임/시선 | 지속·방향과 자연스러움 | 상태 코드와 장식 동작을 분리 |

AU1/2/4 정의 및 질문과의 연결: https://www.cs.cmu.edu/~face/facs.htm ; https://doi.org/10.1098/rsos.241632 . AU5/6/7 및 하안면과 조합된 표현 예시: Langbehn 등(2022), Affective Science, 그림 2: https://doi.org/10.1007/s42761-021-00097-z

[조건부] Krumhuber, Tamarit, Roesch, Scherer(2012), Emotion, FACSGen 2.0은 개별 AU와 조합을 가상 얼굴에 구현하고, 4명의 인증 코더가 35개 단일 AU 및 54개 조합을 평가한 연구다. AU를 직접 애니메이션 파라미터로 관리할 근거이지만 마스크 NPC의 상태 코드 검증은 아니다. https://doi.org/10.1037/a0026632 ; https://pubmed.ncbi.nlm.nih.gov/22251045/

[관행] Baltrušaitis, Zadeh, Lim, Morency(2018), IEEE FG, OpenFace 2.0은 시선, 머리 자세, AU 등을 추출한다. 공개 출력 설명은 AU 강도를 0~5로, 머리 회전을 rad 단위로 기록한다. https://doi.org/10.1109/FG.2018.00019 ; https://github.com/TadasBaltrusaitis/OpenFace/wiki/Output-Format . 이 0~5는 도구의 추정 출력 척도이지 마스크 인식률 또는 엔진 블렌드셰이프 보정값이 아니다. 가려진 얼굴·만화형 렌더에서 정확한지 **not found**. 따라서 가능한 경우 애니메이션 내부의 실제 채널 값과 렌더 이미지의 사람이 판단한 가시성을 사용하고, 외부 AU 검출기는 보조로 제한한다.

### 2.2 시선과 머리 회전: 목표 참조 + 가시성

[조건부] Peters & Qureshi(2010), Computers & Graphics 34(6), 677–687은 시선 목표에 눈과 머리의 기여를 분배하고 시선에 수반되는 깜빡임을 모델링했다. https://doi.org/10.1016/j.cag.2010.09.007 . Krejsa, Kerouš, Liarokapis(2018), IEEE VS-Games는 눈·머리·눈꺼풀·눈썹을 포함하는 시선 제어 모델을 30명 사용자 연구로 평가했다. 인간 협조자의 시선 목표 전달에 근접했다는 저자 보고가 있다. 정확한 집계 성공률과 각도별 추정값은 공개 기관 요약에서 **not found**. https://www.muni.cz/en/research/publications/1430917 ; https://doi.org/10.1109/VS-Games.2018.8493406

[설계안] 다음은 이 연구에서 영감을 받은 엔진 독립적인 기하학적 제어식이며 논문의 계수를 그대로 옮긴 것은 아니다.

$$
\mathbf d=\frac{\mathbf P_{\mathrm{target}}-\mathbf P_{\mathrm{eye}}}{\|\mathbf P_{\mathrm{target}}-\mathbf P_{\mathrm{eye}}\|},\quad
\mathbf g=R_hR_e\mathbf f,\quad
e_g=\arccos(\operatorname{clip}(\mathbf d\cdot\mathbf g,-1,1))
$$

- $\mathbf P_{\mathrm{target}},\mathbf P_{\mathrm{eye}}$: 같은 좌표계의 대상·눈 위치(예: m). 두 위치가 같으면 목표 방향은 정의되지 않으므로 중립/명시적 대상 표시로 대체.
- $\mathbf d,\mathbf g,\mathbf f$: 단위 벡터(무차원); 각각 목표 방향, 실제 시선, 로컬 정면 방향.
- $R_h,R_e$: 머리·눈 회전 행렬(무차원), 곱 순서와 좌표계를 엔진 명세로 고정.
- $e_g$: 시선 방향 오차(rad; 표시용 deg = rad × 180/π). 이것은 렌더 방향 오차이며 사람이 목표를 맞혔다는 뜻이 아니다.

작은 yaw/pitch 이동에 대해서는 근사 분배식을 사용할 수 있다.

$$
\Delta h=\operatorname{clip}(\rho\Delta g,h_{\min},h_{\max}),\qquad
\Delta e=\operatorname{clip}(\Delta g-\Delta h,e_{\min},e_{\max})
$$

$\Delta g,\Delta h,\Delta e$는 각각 전체·머리·눈 목표 각도(rad), $\rho$는 무차원 머리 기여율(0~1 설계 변수), min/max는 리그의 가동 범위(rad). 큰 회전은 위의 회전 행렬/쿼터니언 방식으로 계산한다. 이 값은 자산이 눈을 실제로 움직일 수 있는지 확인하기 위한 구현 제한이며 인지 임계값이 아니다. $\rho$ 및 최적 각도에 대한 마스크 NPC용 실측 보정값: **not found**.

시선은 대상을 가리키는 신호로 사용하고, 대상 오인 가능성이 있거나 작은 초상화에서는 대상 이름·하이라이트를 함께 제공한다. 머리 방향과 눈 방향을 무조건 하나의 의미로 묶지 않는다. 실제 마스크와 시선/머리의 상호작용은 Thomas, von Castell, Hecht(2022), Frontiers in Neuroscience의 정적 자극 실험을 참조한다. https://doi.org/10.3389/fnins.2022.937939

### 2.3 동작의 시작·정점·유지·복귀

[설계안] 애니메이션 채널별 목표값 $q^*_{s,k}$를 상태에 연결하고, 전환이 발생할 때만 제한된 모션을 재생한다. 눈썹 채널의 $q$는 리그 내부 정규화 값(0~1), 머리·눈 채널은 rad, 화면 평행이동은 px로 분리한다. 연속 단위가 다른 채널은 직접 합산하지 않는다.

$$
q_k(t)=q_{k,0}+(q^*_{s,k}-q_{k,0})(3x^2-2x^3),\qquad
x=\operatorname{clip}((t-t_0)/T,0,1)
$$

여기서 $t,t_0,T$는 모두 실제 표시 시간(s), $T>0$은 전환 길이. $x$는 무차원이다. 전환 중 상태가 바뀌면 현재 표시값에서 재시작하고 더 이상 유효하지 않은 클립을 취소한다. 회전의 경우 적절한 최단 호 보간으로 대체한다. 위 smoothstep은 제안 구현식이고 생리학적 표정 법칙이 아니다. 동작을 얼굴·목·어깨에 분산할 때의 조건부 인지 근거는 Fernández-Sotos 등(2021), PLoS ONE: https://doi.org/10.1371/journal.pone.0246001

상태 변화 시각 $t_{\rm event}$와 화면 표시 시각 $t_{\rm visible}$는 각각 다른 로그에 기록하고, 같은 실제 시간 기준으로 정렬한다. $L_{\rm render}=t_{\rm visible}-t_{\rm event,wall}$ (ms). 경보 지연과 사용자 응답시간을 혼합하지 않는다. 핵심 상태 텍스트는 애니메이션 완료를 기다리지 않고 상태 확정 즉시 업데이트한다.

### 2.4 모션 예산(인지·렌더)과 모션 축소

[설계안] 동작 강도를 정량화하는 다음 예산을 사용한다. 이 수식은 공학적 계측안이지 검증된 멀미 지수는 아니다.

$$
B_{\rm rot}=\sum_{k\in H,E}\sum_{j=1}^{J}\frac{|q_{k,j}-q_{k,j-1}|}{W},\qquad
B_{\rm face}=\sum_{k\in AU}w_k\sum_{j=1}^{J}\frac{|q_{k,j}-q_{k,j-1}|}{W}
$$

$$
D_{\rm motion}=\frac{\sum_{j=1}^{J}\Delta t_j\,\mathbf1[\exists k:|q_{k,j}-q_{k,j-1}|>\epsilon_k]}{W},\qquad
F_{\rm motion}=\frac{N_{\rm onset}}{W}
$$

- $W=\sum_j\Delta t_j$는 실제 관찰 시간(s), $J$는 측정 간격 수, $j$는 표시 샘플.
- $B_{\rm rot}$는 채널 각변위 총합/초(rad/s), $B_{\rm face}$는 가중치 $w_k$로 정규화한 리그 강도의 누적 변화/초(1/s).
- $\epsilon_k$는 채널별 노이즈 기준(rad 또는 무차원 강도), $\mathbf1$은 조건이 참일 때 1.
- $D_{\rm motion}$은 0~1 사이의 동작 시간 비중(동시 동작 중복 합산 금지), $F_{\rm motion}$은 의미 있는 동작 개시 수/초.
- 화면 좌표가 움직이면 별도로 픽셀 속도(px/s)와 화면 높이로 나눈 상대 화면 이동(1/s)을 기록한다. 카메라 회전·배경 이동과 NPC의 국소 모션을 분리한다.
- $N_{\rm active}(t)$: 동시 활성 NPC 수, $T_{\rm frame}$: 프레임 표시 시간(ms), p95/p99 및 드롭 프레임율=목표 프레임 간격을 넘긴 프레임 수/전체 관측 프레임 수. 이 계측은 하드웨어 성능 비교용이며 인지 안전성 한계가 아니다.

보조 목적함수(설계):

$$
J(\theta)=\sum_s p_s\sum_j L_{sj}\,P_\theta(\hat s=j\mid s)
 +\lambda_T\sum_s p_s\,\mathbb E_\theta[\min(RT,H)/H\mid s]
 +\lambda_B B_{\rm norm}
$$

$p_s$는 사전 정의한 상태 빈도(합 1; 균형 시험이면 $1/K$), $L_{sj}$는 오류의 상대 비용(무차원, $L_{ss}=0$), $H$는 시험 응답 제한(ms), $RT$는 실제 경과시간(ms), $B_{\rm norm}$은 기준판으로 정규화한 동작량(무차원), $\lambda_T,\lambda_B$는 임의 가중치. 비용 가중치의 도메인 보정값은 **not found**. 긴급 상태의 위험 혼동은 비용 평균에 묻지 않도록 별도 제약으로 둔다. RT의 절단값을 사용해 무응답을 유리하게 만들지 않는다.

[표준] W3C WCAG 2.2(2024-12-12 Recommendation) 관련 조항:
- 2.2.2(A): 자동 시작하고 5초를 넘겨 다른 내용과 나란히 표시되는 비필수 움직임 등의 경우 정지·숨김 등의 수단. 자동 갱신 정보는 별도 조건을 갖는다.
- 2.3.1(A): 1초 동안 3회를 초과하는 섬광은 일반/적색 섬광 임계값 조건을 충족해야 한다.
- 2.3.3(AAA): 상호작용이 촉발하는 비필수 모션 애니메이션을 비활성화할 수 있도록 한다.
- 1.4.1(A): 색상만으로 필요한 정보를 구분하지 않는다.
출처: https://www.w3.org/TR/2024/REC-WCAG22-20241212/ ; https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions . 5초는 최적 NPC 클립 길이가 아니며, 3회/초는 눈 깜빡임 또는 고개 회전의 일반 생리 한계가 아니다. 웹 접근성 기준을 제품 UI에 적용하는 권고이며, 게임 전체에 대한 법적 준수 주장이나 인증은 아니다. 비웹 적용 참고: W3C WCAG2ICT(2024 Group Note), https://www.w3.org/TR/2024/NOTE-wcag2ict-22-20241008/

[관행] W3C Media Queries Level 5(2026-02-19 Working Draft, 권고안과 구분)의 prefers-reduced-motion은 reduce/no-preference를 표현한다. https://www.w3.org/TR/mediaqueries-5/#prefers-reduced-motion . Microsoft Xbox Accessibility Guideline 117은 UI에서 움직이거나 자동 갱신되는 요소의 제어 및 카메라 흔들림 등 비핵심 효과의 비활성화를 권고한다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 . XAG 103은 정보 전달의 대체 채널에 대한 게임 특화 참고다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

[설계안] full / reduced / off 세 모드를 제공할 수 있다. 기본값은 시스템 모션 축소 설정을 존중한다. reduced에서는 반복 루프와 머리 전환, 배경 모션을 제거하거나 최소화하고 정적 상태 표시·대상 강조를 유지한다. off에서는 의미 전달용 NPC 모션 예산을 0으로 두며 상태 기계와 명시적 표시는 여전히 갱신한다. 같은 정보 접근과 조작이 가능해야 한다. 수치적 멀미 안전 임계값, NPC 머리 회전의 보편 최적 rad/s, 보편적인 최대 동작/분: **not found**.

### 2.5 반응시간을 설명할 수 있는 모형의 범위

[관행] Ratcliff & McKoon(2008), Neural Computation 20(4), 두 선택지 판단의 diffusion decision model. https://pubmed.ncbi.nlm.nih.gov/18085991/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC2474742/ . 두 경계에 도달할 때까지 증거가 쌓이는 과정을 모델링한다.

$$
dX_t=v\,dt+\sigma\,dW_t,\quad X_0=z,\quad
\tau=\inf\{t\ge0:X_t\notin(0,a)\},\quad RT=T_{\rm er}+\tau
$$

$X_t,z,a$는 잠재 증거 단위, $v$는 증거 단위/s, $\sigma$는 증거 단위/$\sqrt{\rm s}$, $W_t$는 표준 Wiener 과정, $t,\tau,T_{\rm er}$는 실제 초(s). 경계 0과 $a$는 두 선택지, $z$는 시작점, $T_{\rm er}$는 부호화·응답 실행 등 비판단 시간. 척도 식별을 위해 $\sigma$를 고정해야 한다. $RT$를 ms로 보고할 때 1000배한다. 이는 원 모델의 기본 연속시간 표기이며 개별 논문의 모든 변동 항을 생략했다.

[조건부] Williams, Haque, Mai, Venkatraman(2023), Scientific Reports 13:8842에서 마스크 조작 후 증거 축적 속도가 저하되는 설명을 지지하는 결과를 보고했다. 이는 모델을 적합한 결과이지 관찰된 신경계 물리량이나 모든 작업의 속도 계수가 아니다. https://doi.org/10.1038/s41598-023-35381-4

G104에서는 우선 모델 가정이 적은 상태별 혼동과 RT를 사용한다. DDM은 '긴급인가 아닌가', '승인 요청인가 아닌가'처럼 이진 하위 과제에서만 선택적으로 적용한다. 6지선다 응답에 단일 이진 DDM을 억지로 적용하지 않는다. 실제 마스크 NPC의 $v,a,z,T_{\rm er}$ 보정값: **not found**.

## 3. (c) 수치 근거와 전이 가능 범위

### 3.1 마스크·감정 인식 및 동작 관련 원문 수치

다음은 각각 다른 시험의 보고값이다. 퍼센트(정답/해당 시행)와 퍼센트포인트(pp), 반응시간(ms 또는 s), 표본 수(사람)를 구분한다. 서로 다른 선택지·자극·측정 시작점의 수치를 통합한 평균이나 게임 성능 예측치로 만들지 않는다.

| 연구(저자, 연도, venue) | 설계·분모 | 원문 수치/관찰 | 전이 조건 및 제한 | 출처 URL |
|---|---|---|---|---|
| Claus-Christian Carbon, 2020, Frontiers in Psychology 11:566886 | 41명, 얼굴 12개, 표정 6종, 무작위 마스크 유무 정적 얼굴 분류 | 무마스크 평균 정답 89.5%, 6지선다 균등 추측 16.7%; 혐오→분노 혼동 약 2%에서 38% | 포즈된 사람 사진, 특정 마스크; 감정/상태 라벨 다름 | https://doi.org/10.3389/fpsyg.2020.566886 |
| Mike Rinck, Maximilian A. Primbs, Iris A. M. Verpaalen, Gijsbert Bijlstra, 2022, Cognitive Research: Principles and Implications 7:83 | 실험1 91명(분석 자유도 기준), 168 시행/인, 배우 12명 × 표정 7종 × 마스크 2조건; 기타 포함 선택지 8개 | 87.9%→69.2%, -18.7 pp(계산); 마스크 공포→놀람 약 57% vs 공포 정답 약 38%; 반복 실험 2개도 같은 혼동 방향 | 정적 합성 마스크, 참가자별 반복; 기타 응답 처리 필요 | https://doi.org/10.1186/s41235-022-00430-5 |
| Lea Thomas, Christoph von Castell, Heiko Hecht, 2022, Frontiers in Neuroscience 16:937939 | 무마스크 39명, 마스크 45명, 표정 5종 및 선택지 8개; 시선 상대 yaw -13°, 0°, +13°; 머리 -45°, 0°, +45° | 85.1%(SD 8.3%)→75.5%(SD 8.7%), -9.6 pp(계산); 머리/시선 효과가 표현별로 달라짐 | 참가자 집단이 다르고 시선은 머리 기준, 각도 연속 보정 또는 독립적인 인과 각도 추정 불가 | https://doi.org/10.3389/fnins.2022.937939 |
| W. Craig Williams, Eisha Haque, Becky Mai, Vinod Venkatraman, 2023, Scientific Reports 13:8842 | 독립 사전등록 실험 N=228, 264; 6개 감정 각각에 대한 예/아니오 판단; 하안면/상안면 검은 가림/무마스크 | 연구1 참 양성 정답 RT 중앙값: 무가림 838.78 ms, 하안면 903.66 ms, 상안면 866.65 ms; 하안면 차이 +64.88 ms(계산) | 6지선다 RT가 아니며 실제 마스크 재질과 다름. RT는 정답·오답 및 감정별로 달라짐 | https://doi.org/10.1038/s41598-023-35381-4 |
| Fernández-Sotos, García, Vicente-Querol, Lahera, Rodriguez-Jimenez, Fernández-Caballero, 2021, PLoS ONE 16:e0246001 | 건강한 204명, 가상 표정 자극 52개/인, 7개 선택지, 클립 2 s; 얼굴만 vs 목·어깨도 사용 | 저동작 85.05% / 2.50 s(SD 0.89), 고동작 90.14% / 2.34 s(SD 0.84); 정면 89.63%, 측면 88.02% | 마스크 없는 가상 감정 표현; RT 기준은 표정 전환 시작. 장식 동작을 무한 증가시키라는 결과 아님 | https://doi.org/10.1371/journal.pone.0246001 |
| Andrew T. Langbehn, Dasha A. Yermol, Fangyun Zhao, Christopher A. Thorstenson, Paula M. Niedenthal, 2022, Affective Science 3:105–117 | 사람 14명의 원본 동영상 42개, 길이 1~3 s, 마스크 3종·직사각 가림·무가림 포함 210 자극 | 마스크 시 표적 감정 평정이 낮아지고 일부 비표적 감정 평정 증가. 미소 기능(보상·친화·우위)도 별도 실험 | 연속 평정이며 이산 선택지 혼동행렬/RT로 곧장 환산 불가 | https://doi.org/10.1007/s42761-021-00097-z ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8790014/ |
| Michael Christian Leitner, Verena Meurer, Florian Hutzler, Sarah Schuster, Stefan Hawelka, 2022, Frontiers in Psychology 13:933438 | 267명, 배우 2명; 실제 착용/미착용 영상; 처음 1 s 고정, 표정 실행 34~45 프레임(25 fps) | 상태별 표정 인식률은 아래 표. 실제 착용 영상에서도 손실이 있으나 사회적 미소·공포·중립은 유의 차이 없음 | 실제 착용 수술 마스크와 촬영 쌍; 동일 영상에 합성한 픽셀 통제와 다르고 배우 수 제한 | https://doi.org/10.3389/fpsyg.2022.933438 |
| Naomi Nota 등, 2023, Cognitive Science, e13392 | 네덜란드어 대화 기반 아바타 영상, 질문/진술 이진 식별, 눈썹 움직임 조작; 질문 80개(찌푸림 40, 올림 40) | 눈썹 찌푸림에서 정확도 상승·RT 단축, 눈썹 올림의 유의한 이득은 확인되지 않음; 선정된 시각 신호의 음성 대비 평균 선행 536 ms | 대사 동반 대화 과제, 마스크 공장 작업 상태 아님; 해당 효과량을 게임 계수로 사용하지 않음 | https://doi.org/10.1111/cogs.13392 |
| 2025, Royal Society Open Science 12:241632, Eyebrow movements as signals of communicative problems in human face-to-face interaction | 대화 코퍼스 및 수신자 아바타 개입 실험; 끄덕임과 눈썹 찌푸림 | 실험의 끄덕임/찌푸림/무반응 길이 각각 500 ms; 찌푸림을 받으면 발화가 길어지는 효과 | 정답 분류가 아니라 대화 복구 반응; 500 ms는 실험 자극 길이 | https://doi.org/10.1098/rsos.241632 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11896710/ |
| Krejsa, Kerouš, Liarokapis, 2018, IEEE VS-Games | 시선 방향 전달 및 자연스러움 연구 30명 | 인간 협조자에 근접한 시선 목표 정확도라는 저자 요약, 정확한 수치 not found | 목표 지시, 마스크 여부 및 상태 식별과 다름 | https://www.muni.cz/en/research/publications/1430917 ; https://doi.org/10.1109/VS-Games.2018.8493406 |

### 3.2 실제 착용 영상의 상태별 수치 예

Leitner 등(2022), Table 1의 정답 비율(%); 각 행은 해당 표현으로 제시된 자극의 올바른 식별률이다. 배우 2명에 대한 평균이므로 대규모 얼굴 모집단의 계수로 해석하지 않는다. 마지막 열은 마스크-무마스크의 단순 산술 차이다. 출처: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2022.933438/full

| 표정 | 무마스크 % | 마스크 % | 차이 pp |
|---|---:|---:|---:|
| Duchenne 미소 | 96 | 88 | -8 |
| 사회적 미소 | 93 | 91 | -2 |
| 분노 | 73 | 42 | -31 |
| 공포 | 86 | 85 | -1 |
| 슬픔 | 60 | 27 | -33 |
| 혐오 | 80 | 48 | -32 |
| 중립 | 94 | 95 | +1 |

이 연구에서 가려진 슬픔이 공포(35%)와 혐오(26%)로 읽혔고, 가려진 혐오가 분노(24%)로 읽혔다. 이처럼 행별 혼동이 중요하다. 원문의 보충자료에 더 자세한 혼동행렬이 있다. https://doi.org/10.3389/fpsyg.2022.933438

[논쟁/조건부] Rinck 등의 정적 사진에서는 분노 정답률의 변화가 작았지만 Leitner 등의 실제 착용 영상에서는 31 pp 감소했다. 감정·배우·자극의 동적성 및 마스크의 부착 방식이 다르므로 어느 쪽을 잘못이라고 단정할 수 없다. 동일 상태 이름이라도 새 자산에서 효과가 재현되는지 시험해야 한다. https://doi.org/10.1186/s41235-022-00430-5 ; https://doi.org/10.3389/fpsyg.2022.933438 . Thomas 등의 논문에서도 마스크×머리 방향 상호작용의 전체 검정은 유의하지 않았다(p=0.264). 따라서 머리 돌리기를 모든 상태에 대한 보편 개선책으로 주장하지 않는다. https://doi.org/10.3389/fnins.2022.937939

### 3.3 적용 가능 영역과 초기 탐색값(설계안)

| 파라미터 | 연구가 관찰한 값 | G104 후보 실험값(가설) | 전이/실패 조건 |
|---|---|---|---|
| 시선 yaw | Thomas 등: -13°, 0°, +13°(머리 상대) | 0°, ±10°, ±15° | 화면 해상도, 눈 크기, 카메라 각도와 대상 위치 변화 시 재검증 |
| 머리 yaw | Thomas 등: -45°, 0°, +45° | 0°, ±10°, ±20°; 대상 지시는 기하학 기반 | 얼굴이 너무 작거나 자가 가림 발생, 눈과 머리 방향 불일치 |
| 눈썹/끄덕임 길이 | 2025 대화 연구: 500 ms | 300, 500, 800 ms | 영상 프레임 레이트, 애니메이션 리그, 의미·대사 차이 |
| 상태 전환 클립 | Fernández-Sotos 등: 총 2 s; Langbehn 등: 1~3 s | 상태 변경 1회, 후보 클립 0.5~1.5 s, 이후 정적 유지 | 노출 시간보다 짧은 상태, 잦은 변경, 가림/화면 이탈 |
| AU 강도 | OpenFace 출력 0~5(검출 척도) | 리그 정규화 0.25/0.50/0.75 또는 실제 리그에 맞게 정의 | 강도 동일값이 자산별 동일 외형이라는 보장 없음 |
| 모션 축소 | W3C reduce/no-preference, XAG 117 제어 원칙 | off의 의미 애니메이션 0, reduced의 비필수 루프 0 | 접근성 선호가 다른 이용자에 대한 강제 모션 금지 |
| 정상 모드 모션 예산 | 보편 최적치 not found | 초기에 변화 1회/상태 전이; 잦은 전이에서는 장식 억제 | 변화 감지 실패·과도한 움직임·프레임 지연 시 재설계 |

연구 수치의 출처(각 행 순서): https://doi.org/10.3389/fnins.2022.937939 ; https://doi.org/10.1098/rsos.241632 ; https://doi.org/10.1371/journal.pone.0246001 ; https://doi.org/10.1007/s42761-021-00097-z ; https://github.com/TadasBaltrusaitis/OpenFace/wiki/Output-Format ; https://www.w3.org/TR/mediaqueries-5/#prefers-reduced-motion ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117

후보 열은 조사자가 명시적으로 제시한 탐색 격자이며 문헌에서 검증된 허용 한계가 아니다. 상태 텍스트와 버튼을 먼저 제공하고 애니메이션은 독립적으로 평가한다. 마스크 면적, 얼굴 픽셀 크기, 문화/언어, 플레이 숙련, 표시 대상 수, 동시에 진행하는 과제, 입력 장치, 프레임률, 모션 선호가 바뀌면 실험 조건을 기록한다. 이 조건들에 대해 보편적으로 적용되는 정량 보정 함수: **not found**.

## 4. (d) 공개 검증 자료 — 무엇을 실제로 재사용할 수 있는가

### 4.1 자료 접근과 권한

'블라인드'는 정답 라벨과 연구 가설/조건 명칭을 참가자에게 숨긴 상태에서 판단하는 의미로 사용한다. 참가자에게 마스크 자체의 보임/안 보임을 숨길 수는 없다. 임상적 이중맹검을 의미하지 않는다. 논문에 무작위 순서·조건 배정·무피드백 여부가 명시되어 있는 경우만 해당 사항을 적는다. 연구 가설에 대한 실제 참가자 블라인딩이 명시되지 않은 경우는 not found.

| 자료 | 실제 수록/시험 형태 | 접근 및 이용 조건 | 제한 및 확인 상태 | 원문 및 자료 URL |
|---|---|---|---|---|
| Carbon 2020 | 마스크 유무 정적 사진 6분류, 무작위 제시, 혼동행렬 Figure 5, 익명 데이터 공개 선언 | OSF 주소 논문 명시, 논문 공개 | OSF 직접 열람 캐시 오류. 원시 파일 열/라이선스/RT 수록 여부 not found. 연구 가설 블라인딩 not found | https://doi.org/10.3389/fpsyg.2020.566886 ; https://osf.io/ka3s6/ |
| Rinck 등 2022 | 같은 사진의 마스크/무마스크 버전, 168 시행/인, 블록 순서 균형, 블록 내 무작위, 응답 후 정답 피드백 없음; Table 1 및 후속 실험 혼동행렬 | 논문이 OSF 또는 저자에게서 익명 원자료·분석 코드·자극을 받을 수 있다고 명시 | OSF 첫 주소는 열렸으나 파일 목록 읽기 불가; 두 번째도 논문에 명시. RT 열 및 라이선스 not found. 마스크 가시성은 블라인드 불가 | https://doi.org/10.1186/s41235-022-00430-5 ; https://osf.io/jwmkv/ ; https://osf.io/86nm7/ |
| Williams 등 2023 | 두 독립 사전등록 연구의 마스크 3조건 이진 판단, 정확도+RT, 공개 GitHub CSV·R/Python 스크립트·웹 자극/실험 코드 | 공개 저장소 README에서 두 연구 Data/Analysis/Experiment 목록 확인 | data 하위 폴더 직접 열람 캐시 오류로 CSV 스키마/행 수 미검증; 확인한 README에는 명시 LICENSE를 발견하지 못함, 재배포·상업 이용 허가 not found. 6지선다 혼동행렬로 변환 불가 | https://doi.org/10.1038/s41598-023-35381-4 ; https://github.com/wcwill/FaceMasksEmotion ; https://github.com/wcwill/FaceMasksEmotion/tree/main/study1/data ; https://github.com/wcwill/FaceMasksEmotion/tree/main/study2/data |
| Thomas 등 2022 | 마스크와 무마스크 별도 실험, 시선·머리·감정 조합, 원문/보충자료 및 저자 연락처 | 논문 공개, 원자료가 논문/보충자료에 포함된다는 선언 | 참가자별 짝이 아니라 집단 간 비교; 연속 각도 아님. 시행별 RT 자료 및 전체 원자료 열 구조 not found | https://doi.org/10.3389/fnins.2022.937939 ; https://www.frontiersin.org/articles/10.3389/fnins.2022.937939/full#supplementary-material |
| Langbehn 등 2022 | 원본 동일 영상에 추적 합성한 N95/수술/천/사각 가림, 감정 강도 및 미소 기능 평정 | 논문에 영상 자극·자료 공개 OSF view-only URL 명시, PMC 원문 검색 가능; 출판사 전체 원문은 구독 화면 | OSF 직접 열람 실패, 다운로드/재사용 라이선스 not found. 평정값은 이산 분류/RT가 아님 | https://doi.org/10.1007/s42761-021-00097-z ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8790014/ ; https://osf.io/rbhxd/?view_only=1f01c0205c884f54b7472fb3a617c15b |
| Leitner 등 2022 | 실제 마스크 착용/미착용 영상 판단, 순서 무작위, 감정 분류·강도·확신; 보충 혼동행렬 | 원문과 보충자료 공개; 익명 원자료는 저자가 제공한다는 선언 | 직접 다운로드 가능한 시행 데이터/동일 클립 라이선스/RT not found; 배우 2명 | https://doi.org/10.3389/fpsyg.2022.933438 |
| Till Kastendieck, Nele Dippel, Julia Asbrand, Ursula Hess, 2023, Scientific Reports 13:14848 | 성인/아동 표정 모핑 영상에 추적 합성한 수술 마스크, 감정 지각·모방 실험; 참가자 235명 | 논문 공개, 자극 OSF view-only 링크 | 작업 상태 시험과 다름; RT·이산 분류 원자료·재배포 조건 직접 검증 not found | https://doi.org/10.1038/s41598-023-40007-w ; https://osf.io/smqpk/?view_only=f2681fb953f54a149238efaf243bb9c0 |
| Fernández-Sotos 등 2021 | 가상 얼굴의 고/저동작 비교, 7지선다, 혼동행렬 및 RT, 논문 S1 영상 예제 | PLoS 논문 CC BY; 대학 저장소에 실험 소프트웨어와 원자료가 있다고 명시 | 대학 저장소 직접 열람 실패, 소프트웨어/자산 라이선스 별도 확인 필요. 마스크 없음 | https://doi.org/10.1371/journal.pone.0246001 ; https://hdl.handle.net/10578/27021 ; https://doi.org/10.1371/journal.pone.0246001.s001 |
| 2025 눈썹 대화 복구 연구 | 아바타 끄덕임/눈썹 찌푸림과 반응, 양적 자료 | OSF view-only 데이터; 동영상은 윤리 제약으로 비공개 | 상태 식별용 짝/RT 아님; 공개 원자료 열 구조와 이용 조건 not found | https://doi.org/10.1098/rsos.241632 ; https://osf.io/rnv9z/?view_only=cf50164be0494c91b9a7c8dc031b6ad6 |

### 4.2 공개 원자료와 자산의 권리를 구분

RaFD(Langner, Dotsch, Bijlstra, Wigboldus, Hawk, van Knippenberg, 2010, Cognition & Emotion 24(8), 1377–1388)는 여러 마스크 연구의 기반 얼굴 데이터다. 공식 홈페이지에 모델 67명, 표정 8종, 시선 3방향과 카메라 5각도라고 명시되어 있다. 공식 FAQ는 인가된 대학 연구자의 비상업 과학 연구에 무료 접근을 허용하며, 상업·치료 용도로는 접근을 허용하지 않는다고 설명한다. https://doi.org/10.1080/02699930903485076 ; https://rafd.nl/ ; https://rafd.nl/FAQ.html

따라서 연구 표/공개 수치의 검토와 원본 사진·모델·코드의 게임 자산 재배포는 별개로 판정한다. 이 보고서에서는 해당 인물 사진이나 동영상 파일을 제품에 복제하지 않는다. 공개 저장소라고 해서 확인되지 않은 상업 라이선스를 추정하지 않는다. 새 자극은 자체 제작 또는 적법한 라이선스의 NPC를 사용한다.

### 4.3 근거 공백 표

| 요청된 직접 근거 | 조사 결과 |
|---|---|
| 마스크/무마스크의 동일 작업 상태 NPC 자극 + 무피드백 상태 식별 + 시행별 RT를 포함한 공개 원자료 | **not found** |
| 공장·물류 작업 상태별 권장 시선/머리 회전, 눈썹 강도와 전이시간의 독립 실측값 | **not found** |
| reduced-motion NPC의 상태별 정답률·RT·실제 플레이 성공률 공개 비교 | **not found** |
| 특정 모션 예산이 멀미/주의 분산을 일으키지 않는 보편적 수치 한계 | **not found** |
| 감정 연구의 시선/표정 수치에서 계약 상태 인식률로 변환하는 식 | **not found** |
| 공개 데이터 원시 파일의 재분석 결과, 이 채팅에서 직접 수행한 사람 대상 시행 | **not found**; 수행하지 않았다 |

## 5. (e) 재현 가능한 비교 방법: 기준판, 보류 사례, 반증 조건

### 5.1 이미 공개된 결과의 산술 재현(실측을 새로 했다는 의미 아님)

| 비교 | 기준 | 변경 | 원문 값으로부터 계산 | 근거 URL |
|---|---:|---:|---:|---|
| Rinck 등 실험1 정답률, 마스크 효과 | 87.9% | 69.2% | -18.7 pp | https://doi.org/10.1186/s41235-022-00430-5 |
| Carbon 혐오→분노 방향 오류 | 약 2% | 약 38% | 약 +36 pp | https://doi.org/10.3389/fpsyg.2020.566886 |
| Williams 등 연구1 정답 RT 중앙값 | 838.78 ms | 903.66 ms | +64.88 ms | https://doi.org/10.1038/s41598-023-35381-4 |
| Fernández-Sotos 등 가상 얼굴 고동작 효과 | 85.05%, 2.50 s | 90.14%, 2.34 s | +5.09 pp, -0.16 s | https://doi.org/10.1371/journal.pone.0246001 |

표는 원문에 보고된 점추정치의 차이를 재계산한 것이고 원자료 분석, 독립 검증, 인과적 통합, NPC 성능 추정은 아니다. 이진 RT와 다지선다 정답률을 같은 데이터의 성능으로 결합하지 않는다.

외부 자료 재현 계획: Rinck/Carbon의 정답 상태×마스크×응답의 행별 비율을 원자료에서 재산출하고 논문 표/그림과 비교한다. Williams의 자료는 target emotion×mask×binary response별 정답/오답 RT 분포를 산출하고 연구1에서 정한 전처리로 연구2를 보류 검증한다. 연구2는 새 참가자 집단이지만 실험 조건 및 자극 구성이 완전히 동일하지 않으므로 순수 반복 측정이라 부르지 않는다. 원자료 다운로드 및 스키마 확인이 이번에는 이루어지지 않아 실제 계산 실행 결과 **not found**.

### 5.2 시험 1: 눈·눈썹·머리의 순수 식별 기여

[설계안] 상태 라벨 자체를 화면에 표시하면 정확도 차이가 묻힐 수 있으므로 단서 검증에서는 텍스트를 숨기되 실제 제품에는 적용하지 않는다. 다음 팔은 같은 상태 이벤트, 카메라, NPC, 노출 시간, 응답 UI를 공유한다.

| 팔 | 마스크 | 상태 신호 | 목적 |
|---|---|---|---|
| U0 | 없음 | 현재 기준판 애니메이션(없는 경우 동일 중립 자세/기본 표현을 정의) | 무마스크 기준 |
| M0 | 있음 | U0와 같은 동작, 마스크만 추가 | 가림 손실 계측 |
| U1 | 없음 | 제안 눈·눈썹·머리 조합 | 무마스크에서도 변경 효과 분리 |
| M1 | 있음 | U1과 같은 제안 조합 | 마스크 보상 효과 |
| M1-G | 있음 | 제안에서 목표 지시 시선만 제거 | 시선 기여 |
| M1-B | 있음 | 눈썹만 제거 | 눈썹 기여 |
| M1-H | 있음 | 머리 의미 동작만 제거 | 머리 기여 |
| M1-R | 있음 | 같은 의미의 정적 최종 자세, 동작 없이 표시 | 모션 자체 기여 |

핵심은 U0/M0/U1/M1의 2×2 비교다. 제거 시험은 후속 탐색 또는 별도 사전등록 부가 시험으로 둔다. 기본 시선·깜빡임이 상태와 무관하게 유지되는지 검증한다. U0/M0의 기준판 자산 및 상태 매핑은 시험 전에 해시로 봉인한다. 현재 TAKT의 기준판이 제공되지 않았으므로 위 기준판 정의는 제안이다.

한 시행의 순서: 동일한 중립/전환 전 화면 → 로그로 확인한 표시 시각 → 무작위 상태 자극(마스크와 애니메이션 조건) → 선택 응답 또는 시간 초과. 정답을 알려주지 않으며 선택지 위치는 참가자 또는 블록별 균형화한다. 상태 정의만 공통 설명하고, 신호 매핑 학습 효과는 별도 훈련 전/후 시험으로 측정한다. 같은 참가자가 마스크 유무의 완전히 동일한 클립을 바로 연달아 보지 않도록 상태·자극 쌍을 블록/참가자에 균형 배정한다. 조사자는 분석 코드에서 조건을 임시 A/B 코드로 처리하고 사전 판정 기준을 고정한 후 해제한다.

예비 시험 격자(문헌값이 아닌 설계): 48명, 주요 4개 팔, 각 팔 6상태×2클립을 균형 제시하면 48 시행/참가자, 총 2,304 시행(결측 전)이다. 클립 정답 식별 제한시간 H=5,000 ms를 탐색값으로 사전 고정한다. 이는 접근성 표준의 5초 규정에서 유도된 값이 아니다. 모션 제거 시험을 동일 참가자에게 모두 추가할지는 피로와 예비시험 분산에 따라 결정한다. 참가자별 두 팔의 차이 및 자극별 변동을 추정해 본시험 표본 크기를 시뮬레이션하고, 예비 결과로 효과 판정을 확정하지 않는다. 2,304 시행을 2,304 독립 참가자로 처리하지 않는다.

방법론 참조: 무작위 마스크 비교와 무피드백 분류 https://doi.org/10.1186/s41235-022-00430-5 ; 시선/머리 조작 https://doi.org/10.3389/fnins.2022.937939 ; 눈썹 제거 실험 https://doi.org/10.1111/cogs.13392 ; 정확도+RT 및 공개 자료 https://doi.org/10.1038/s41598-023-35381-4

### 5.3 시험 2: 실제 UI와 플레이 결과

| 팔 | 상태 정보 | 검증 목적 |
|---|---|---|
| P0 기준판 | 마스크 NPC 정적 + 문자·아이콘·조작 버튼 | 의미 정보와 접근성이 동일한 강한 기준 |
| P1 | P0 + 제안 정상 모션 | 플레이 행동의 추가 가치 |
| P2 | P0 + 모션 축소 모드 | 대체 정보가 유지되는지 |
| P3 | P0 + 모션 off | 모션 없이 완전히 수행할 수 있는지 |

P0와 P3가 기능적으로 같다면 불필요한 별도 팔을 제거하고 동일 기준으로 취급한다. 같은 맵의 작업/계약/진행 사건 스크립트, 랜덤 시드, 정보량을 공유한다. 실제 플레이에서는 애니메이션 외에도 상태 라벨이 보이게 한다. 모션에 민감하거나 사용자가 축소 모드를 요청한 경우 정상 모션 강제 노출 없이 해당 사용자 선택 설정에서의 사용성과 과제 결과를 측정한다. 별도 일반 참가자 교차 실험은 사전 동의·중단 선택을 제공한다.

과제 예시(설계): S2의 승인 대상 선택, S3의 부족 물자 또는 차단 원인 찾아가기, S4에서 다음 계약 진행, S5에서 올바른 대응 선택. NPC 등장 빈도, 시선 대상과 버튼 위치, 업무량은 균형화한다. 결과는 실제 올바른 첫 행동 비율, 완료율, 잘못된 조작 수, 최초 올바른 조작까지 경과시간, 불필요한 메뉴 재확인, 선호도/불편감과 화면 성능이다. 긴급 상태의 가짜 경보와 실제 경보를 함께 시험한다. 데이터 수집은 동의한 시험 참가자 및 가명 식별자만 대상으로 한다.

접근성 및 대체 정보 방법 근거: https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

### 5.4 보류 검증(held-out case) 및 누출 금지

[설계안] 개발 자극/튜토리얼/리그는 A세트, 미사용 자산은 B세트로 완전히 분리한다. A에서 조합과 타이밍을 조정한 뒤 코드와 판정 계약을 봉인한다. B는 개발 시 본 적 없는 NPC 정체성·마스크 모양·카메라/배경·신규 참가자와 새로운 맵 사건을 사용한다. B의 상태 정의는 동일하게 유지하되 해당 상태를 발생시키는 맥락을 바꾼다.

예: A는 반도체 공장의 자재 부족/승인/설비 상태와 기존 NPC, B는 물류 허브의 계약 승인 대기/상차 지연/긴급 배송 문제와 새 NPC. 실제 B맵을 제공받은 것은 아니므로 이는 보류 검증 시나리오 제안이다. B에서 우선 S2↔S3, S5→S0/S1을 검정한다. B의 상태를 미리 보여 주어 테스트 정답을 가르치거나, 개발 자극을 자산 이름만 바꿔 B로 넣지 않는다. 정상 시야/좁은 초상화/측면 카메라/다중 NPC 및 모션 축소 설정을 조건별로 보고한다.

정체성·표현별 차이가 실제 관찰된 근거: https://doi.org/10.3389/fpsyg.2022.933438 ; https://doi.org/10.3389/fnins.2022.937939 . 별도 자료에서의 재현 필요성은 Williams 등의 독립 연구 2개 설계 참고: https://doi.org/10.1038/s41598-023-35381-4

### 5.5 혼동행렬과 정답률: 모든 분모 명시

상태 수 $K$, 조건 $c$, 정답 상태 $s$, 응답 $j\in\{1,\dots,K,\mathrm{unknown},\mathrm{timeout}\}$에 대해

$$
N^c_{sj}=\sum_{i\in c}\mathbf1[s_i=s\land \hat s_i=j],\quad
n^c_s=\sum_jN^c_{sj},\quad
C^c_{sj}=N^c_{sj}/n^c_s
$$

$N$과 $n$은 시행 건수, $C$는 조건부 확률(0~1). $n_s=0$이면 not found/NA로 표시하고 0으로 채우지 않는다. 각 행은 무응답 포함 합 1. 분모는 그 상태의 유효한 노출 시행 전체이고 오답만을 분모로 쓰지 않는다. 렌더 실패는 별도 품질 지표로 공개하고, 분석 포함/제외 정책은 사전 정의한다. 실험 참가자의 중단·탈락은 무응답과 구별해 발생 이유와 수를 보고한다.

$$
R_s^c=C_{ss}^c,\quad
P_s^c=\frac{N^c_{ss}}{\sum_rN^c_{rs}},\quad
A_{\rm macro}^c=\frac{1}{K}\sum_{s=1}^KR_s^c,\quad
A_{\rm micro}^c=\frac{\sum_s N^c_{ss}}{\sum_s n^c_s}
$$

$R_s$ 상태별 재현율, $P_s$ 정밀도(해당 응답 선택 전체 중 정답), $A_{\rm macro}$ 균형 정답률, $A_{\rm micro}$ 시행 전체 정답률. 모두 무차원이며 ×100으로 % 표현. 정밀도의 분모 0은 NA. 균등하게 무작위 선택하는 기본 K개 선택지에서 추측 확률은 $1/K$(K=6이면 16.67%); unknown 선택지까지 무작위로 누르는 가정이면 다른 값이다. 시간 초과는 선택지가 아니다. 주결과는 상태별 재현율과 혼동이며 단순 평균 정답률만으로 채택하지 않는다.

위험 혼동은 별도 정의한다.

$$
E^c_{\rm miss}=\sum_{j\in J_{\rm unsafe}}C^c_{5j},\qquad
E^c_{\rm false}=\frac{\sum_{s\ne5}N^c_{s5}}{\sum_{s\ne5}n^c_s}
$$

$J_{\rm unsafe}$는 긴급 상태에서 위험한 미대응을 유발하는 응답 집합(예: S0/S1 또는 시간 초과, 프로젝트가 사전 결정). S5 참값의 위험 오분류 비율 및 비긴급 상태에서 긴급으로 응답한 오경보 비율을 별도 보고한다. 실제 행동의 위험 오류는 상태 판단 오류와 별개로 집계한다. 감정 인식 연구의 혼동행렬 사용 근거: https://doi.org/10.3389/fpsyg.2020.566886 ; https://doi.org/10.1186/s41235-022-00430-5

마스크 보상 및 차이의 차이(설계):

$$
\Delta_M=A(M1)-A(M0),\quad
G_0=A(U0)-A(M0),\quad G_1=A(U1)-A(M1),\quad
D=G_0-G_1
$$

$A$는 사전 고정한 macro accuracy. $\Delta_M>0$이면 마스크 조건에서 개선, $D>0$이면 마스크와 무마스크의 차이가 줄었다는 뜻. 단, U1이 악화되어도 D가 커질 수 있으므로 U1 및 M1의 절대 상태별 결과도 함께 요구한다. 모든 차이는 ×100으로 pp. 보상률 $\Delta_M/G_0$는 $G_0>0$일 때만 참고 지표로 계산하고 불안정한 작은 분모 및 음수·100% 초과를 숨기지 않는다.

### 5.6 반응시간과 실제 과제 지표

$$
RT_i=t_{i,\rm first\ response}-t_{i,\rm visible}\quad[\mathrm{ms}]
$$

두 값은 같은 단조 증가 실제 시계(ms)로 계측한다. 의미 전환의 첫 표시 프레임을 기준으로 하고 정적 자극은 첫 표시 프레임이다. 전환 전 중립 대기 시간을 RT에 포함하지 않으며 클릭/키 입력 시각을 기록한다. 정상·축소 모드에서 기준 시각이 불공정하게 달라지지 않도록 동시에 제공하는 상태 표출 시각도 별도 기록한다.

상태·조건별 보고: 정답 RT 중앙값, IQR(25~75 분위), p90, 오답 RT 중앙값과 수, 시간 초과율, 정답률. RT 분석에서 정답 시행만 고르면 빠르게 틀린 응답이 누락될 수 있으므로 다음 결합 지표를 함께 사용한다.

$$
S_c(\tau)=\frac{\sum_{i\in c}\mathbf1[\hat s_i=s_i\land RT_i\le\tau]}{n_c},\quad 0\le\tau\le H
$$

$S_c(\tau)$는 해당 시간 내 정답 도달 비율, $n_c$는 시간 초과/오답을 포함한 해당 조건의 시행 전체, $\tau,H$는 ms. 시간 초과는 실패로 처리한다. 임의의 역효율 지표 하나로 정답률과 RT를 상쇄하지 않는다. 반응시간과 정확도 및 증거 축적을 구별하는 근거: https://doi.org/10.1038/s41598-023-35381-4 ; https://pubmed.ncbi.nlm.nih.gov/18085991/

$$
Q=\frac{\#\{\text{목표를 충족한 플레이 과제}\}}{\#\{\text{시작한 플레이 과제}\}},\quad
F=\frac{\#\{\text{첫 행동이 올바른 과제}\}}{\#\{\text{시작한 플레이 과제}\}}
$$

$Q,F$는 무차원 비율, 미완료/시간 초과는 실패로 포함. 잘못된 조작/과제 및 실제 완료시간(s)을 별도 보고한다. 상태 확인에서 실제 조작 성공까지의 연결률도 측정한다. 게임 실험 지표 정의는 본 보고서의 설계안이다.

### 5.7 데이터 기록 형식 및 재현 코드(설계안)

저장 대상: participant_id, trial_id, phase(A/B), arm, state, response, mask, npc_asset_id, clip_hash, map_case_id, seed, condition_code, motion_mode, cue_mask, target_id, camera_yaw_deg, face_height_px, event_wall_ms, visible_ms, first_response_ms, timeout, exposure_valid, actual_action, task_success, discomfort_score, frame_time_ms, build_hash, policy_version. 프레임별 q 기록은 별도 테이블로 분리해 시행 중복을 방지한다. 참가자가 상태별로 동일 가중치가 필요한 경우 참가자 내부에서 먼저 집계하고, pooled count와 동일하지 않을 수 있음을 명시한다.

아래 Python 예시는 자체 시험용 정규화 CSV를 대상으로 한다. 외부 저장소 원자료의 컬럼을 확인하지 못했으므로 외부 CSV에서 바로 실행되는 코드라고 주장하지 않는다. 상태별 빈 행과 타임아웃, 모르겠다를 남기고 전체/정답/오답을 분리한다.

~~~python
import pandas as pd
import numpy as np

STATES = ["S0", "S1", "S2", "S3", "S4", "S5"]
RESP = STATES + ["unknown", "timeout"]
H = 5000  # 제안한 실험 제한, ms
d = pd.read_csv("trials.csv")
assert not d.duplicated(["participant_id", "trial_id"]).any()
# 렌더 실패는 별도 표를 먼저 출력. 사전에 정한 품질 제외만 시행.
print(d.groupby(["phase", "arm"])["exposure_valid"].agg(["sum", "count"]))
d = d.loc[d.exposure_valid.eq(1)].copy()
assert d.state.isin(STATES).all()
assert d.timeout.isin([0, 1]).all()
d["rt_ms"] = d.first_response_ms - d.visible_ms
# 무응답은 시간 초과로 명시; 이상한 음수 RT는 조용히 제거하지 않는다.
assert (d.loc[d.timeout.eq(0), "rt_ms"] >= 0).all()
assert d.loc[d.timeout.eq(0), "response"].isin(STATES + ["unknown"]).all()
assert d.loc[d.timeout.eq(0), "rt_ms"].notna().all()
d.loc[d.timeout.eq(1) | d.rt_ms.gt(H), "response"] = "timeout"
d["correct"] = d.state.eq(d.response)
for (phase, arm), g in d.groupby(["phase", "arm"]):
    counts = pd.crosstab(g.state, g.response).reindex(
        index=STATES, columns=RESP, fill_value=0
    )
    den = counts.sum(axis=1)
    cm = counts.div(den.replace(0, np.nan), axis=0)
    rec = pd.Series({s: cm.loc[s, s] for s in STATES})
    print(phase, arm, "counts", counts, "row_rates", cm,
          "macro", rec.mean() if rec.notna().all() else np.nan,
          "micro", g.correct.mean())
    for s, z in g.groupby("state"):
        ok = z[z.correct]
        err = z[(~z.correct) & z.response.ne("timeout")]
        print(s, "n", len(z), "recall", z.correct.mean(),
              "rt_correct_n", len(ok),
              "rt_correct_median", ok.rt_ms.median(),
              "rt_correct_iqr", ok.rt_ms.quantile([.25, .75]).tolist(),
              "rt_correct_p90", ok.rt_ms.quantile(.9),
              "rt_error_n", len(err), "rt_error_median", err.rt_ms.median(),
              "timeout_rate", z.response.eq("timeout").mean(),
              "success_1s", (z.correct & z.rt_ms.le(1000)).mean())
    miss = cm.loc["S5", ["S0", "S1", "timeout"]].sum(min_count=3)
    nonurgent = counts.loc[STATES[:-1], :]
    false = nonurgent["S5"].sum() / nonurgent.to_numpy().sum() \
        if nonurgent.to_numpy().sum() else np.nan
    print("urgent_miss", miss, "false_alarm", false)
~~~

위 코드의 1초 및 5초 값, 위험 상태 집합은 제안값이다. 실제 시험 로그와 데이터 파일은 현재 없으므로 실행 결과 not found. 본시험에는 참가자와 자극을 반영하는 불확실성 추정 및 실제 플레이 지표를 추가한다.

### 5.8 통계 판정, 합격 계약 및 반증

[설계안] 참가자와 자극의 반복 관측을 고려하기 위해 혼합모형 또는 참가자·자극 수준의 군집 재표집을 사용한다. 분석의 예:

$$
\operatorname{logit}P(Y_{pis}=1)=
\beta_0+\beta_m M+\beta_u U+\beta_{mu}MU+
\gamma_s+\delta_{sm}M+\delta_{su}U+b_p+b_i
$$

$Y=1$은 올바른 응답, $M$은 마스크 유무(0/1), $U$는 제안 동작 여부(0/1), $s$는 상태, $\beta,\gamma,\delta$는 로그오즈(무차원), $b_p,b_i$는 참가자·자극 랜덤 절편. 필요한 경우 랜덤 기울기를 추가하고, 수렴/분리 문제와 신뢰구간을 보고한다. RT는 양수 관측에 대해 별도 로그 RT 모형(단위 기준 1 ms) 또는 분위수/부트스트랩 분석을 수행한다. 정답/오답을 나눠 분석한다. 이 식은 G104 설계이고 특정 논문의 계수를 재현하는 식은 아니다. 참가자와 항목을 고려한 대화 아바타 분석 예: https://doi.org/10.1111/cogs.13392

참가자 내 차이는 참가자 기준으로 짝을 묶는다. 새로운 자극으로 일반화하려면 자극 역시 독립적인 불확실성 원천으로 처리한다. 보류 세트 B에서 판정한다. 단순 시행 수를 독립 n으로 두는 신뢰구간은 금지. 비교 수를 사전 선언하고 위험 상태 다중 비교는 가족 단위 오류율 통제 또는 동시 신뢰구간을 적용한다. 동일 데이터에서 최적 타이밍을 고른 뒤 그 데이터로 최종 통과를 주장하지 않는다.

임시 판정 계약 예시(모두 조사자 선택 가설; 실증적으로 확정된 인간 기준은 not found):

| 판정 | 제안하는 기준/단위 | 실패 또는 불확실 시 |
|---|---|---|
| 주 효과(시험1) | M1−M0 macro 정확도 차이의 95% CI 하한 > 0 pp; 점추정 +5 pp 이상 목표 | 개선 불확실/목표 미달이면 보상 효과 확정 보류 |
| 상태별 안전 | 보류 세트 S5 위험 혼동과 비긴급 오경보의 차이 95% CI 상한 ≤ 사전 합의 위험 여유 δ; 예비 제안 δ=2 pp | 안전 여유 초과가 확인되면 방법 무효; CI가 여유를 넘으면 미입증 |
| 핵심 상태 혼동 | S2↔S3, S5→S0/S1/timeout 등 사전 지정 오류가 증가하지 않아야 함(허용 여유 별도) | 해당 매핑 폐기 또는 명시적 정보 강화 |
| 반응시간 | 상태별 정답 RT와 S(τ)를 함께 평가; 예비 제안 P1의 정답 RT 중앙값 차이의 CI 상한 < +200 ms | 정확도 상승에도 실제 시간 비용이 허용치를 넘으면 동작 조합 재설계 |
| 모션 축소 | P2/P3의 실제 과제 완료율이 P0보다 나쁘지 않음(예비 비열등 여유 2 pp); 핵심 정보 누락 0건 | 필수 상태가 동작 없이는 전달되지 않으면 접근성 실패 |
| 실제 플레이 | P1의 첫 올바른 행동 또는 완료율이 P0보다 유의하게 개선되고 안전·시간 제약 충족 | 감정 식별만 개선되고 과제 이득 없으면 의미 전달 기능으로 채택하지 않음 |
| 일반화 | A에서 고정한 매핑을 B에서 변경 없이 적용 | B에서 핵심 결과가 재현되지 않으면 전이 주장 무효 |
| 모션 예산/성능 | 정상·축소·off별 D_motion/B_rot/F_motion, 프레임 p95/p99, 중단/불편감 공개; 절대 한계 not found | 불편감 또는 화면 성능 악화가 허용 여유를 넘으면 모션 제한 |

95% CI, +5 pp, 2 pp, +200 ms 등은 임시 판정값이며 도메인 보정 기준이 아니다. 실제 게임의 위험 수준·행동 비용·실험 분산을 바탕으로 연구 시행 전에 프로젝트 소유자가 채택하거나 수정해야 한다. '유의하지 않음'은 비열등/동등하다는 증거가 아니다. 결과 CI가 이득과 손해 양쪽을 포함하면 불확실로 분류한다.

**반증 조건의 예:** (1) 눈썹·머리·시선 조합이 M0 대비 위험 상태 혼동을 늘리거나, (2) RT만 빨라지고 정답 도달률/실제 플레이 성공률이 떨어지거나, (3) 보류 자산·새 맵·새 참가자에서 효과가 사라지거나, (4) 모션 off에서 상태를 알아낼 수 없거나, (5) 충분한 정밀도의 비교에서 P1이 P0보다 실제 과제 성과를 개선하지 못한다면 '마스크 NPC 애니메이션을 의미 있는 작업 상태 보조 채널로 사용하자'는 해당 구현 가설을 기각한다. 충분한 자료가 없는 경우 기각도 채택도 하지 않고 미입증으로 둔다. 장식적 NPC 선호도만 좋아졌다면 그것은 별도 목표로 평가한다.

## 6. 구현 및 연구 운영 권고

[설계안] 상태 엔진에 npc_expression이라는 물리 변수를 집어넣지 말고 상태 표시 어댑터에 독립 정책을 둔다. UI가 직접 작업 사유를 숨기거나 생성하지 않는다. 상태 변경 이벤트와 표시 정책 버전, 실제 애니메이션 클립·가시성·상태 표출 지연을 연계한다. 루프는 다음과 같다.

~~~text
authoritative task/contract state
 -> state projection and visibility/permission check
 -> persistent explicit status + action target
 -> optional NPC cue policy (gaze, brow, head)
 -> motion preference and budget gate
 -> actual rendered snapshot + timing
 -> recognition and action logs
 -> held-out judging contract
 -> adopt / reject / insufficient evidence
~~~

상태 설명과 대상 지시는 즉시 제공하고, 표현 정책은 정적 폴백이 존재해야 한다. 과제 성공과 위험 행동을 목적함수의 상위 목표로 삼으며, 표정의 자연스러움·매력·감정 인식은 별도 보조 지표다. 해당 접근성 근거: https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 ; https://www.w3.org/TR/WCAG22/

연구 루프에서 보관할 산출물(계획): state_schema 버전, asset manifest/hash, signal dictionary, baseline build hash, A/B split, preregistration, anonymized trials.csv 및 data dictionary, 혼동행렬·RT 표와 코드, 상태별 판정 계약, accessibility mode 결과. 현재 이 보고서만 작성했고 코드 변경·실제 시험·자산 제작은 하지 않았다.

## 7. 조사 한계 및 최종 판단

이번 조사에서 사람의 감정, 질문/진술 대화행위, 시선 목표 지시, 가상 얼굴의 동작 효과, 게임·웹 접근성의 원문을 확인했다. 직접적으로 TAKT 작업 상태의 효과를 입증하는 논문은 찾지 못했다. OSF 원시 자료 다운로드, 일부 출판사 페이지의 직접 열람(403/구독/캐시 오류), 대학 저장소 파일, 정확한 코드·자극 라이선스는 모두 확인하지 못했다. 따라서 명시된 공개 선언과 실제로 읽은 원문/저장소 목록을 구별했고, 미확인 사항을 not found로 남겼다. 수치 표는 논문에서 보고된 결과와 단순 계산이지 통합 추정이나 실험 재현이 아니다. 본 연구에 별도의 참가자 모집 또는 실제 플레이테스트 실행은 없었다.

특히 본 보고서에서 정한 6상태+예외, 동작 후보, 보류 맵 예시, 표본 격자, RT 제한, 임시 합격 기준 및 목적함수는 명시적 사용자 지시로 결정된 것이 아니라 검증을 위한 조사자 제안이다. 실제 계약 및 위험 등급과 대응시켜 판정 계약을 승인해야 한다.

**최종 판정: 제한적 채택(검증할 설계 원칙), 수치 보정 및 제품 효과는 보류.** 명시적 상태 표시와 접근성 폴백부터 설계하고, 마스크 착용 NPC의 눈·눈썹·머리 동작은 가설로 도입한다. 사람의 감정 인식 연구에서 얻은 성공률을 NPC 상태의 정답률이라고 기록하지 않는다.

## 8. 권고–근거 URL 매핑(최종 표)

| ID | 권고 | 근거 성격/강도 | 근거 URL(전체 주소) |
|---|---|---|---|
| G104-R01 | 실제 상태 참값과 얼굴 표현을 분리하고 감정을 상태 정답으로 간주하지 말 것 | 인간 얼굴 해석의 조건성에 대한 종합 검토; 게임 상태 기계는 설계안 | https://doi.org/10.1177/1529100619832930 ; https://doi.org/10.1111/cogs.13392 |
| G104-R02 | 동일 자극의 마스크 유무를 조작하고 상태별 혼동행렬을 기록 | 반복된 정적 얼굴 실험과 공개 혼동행렬; 게임 전이는 미검증 | https://doi.org/10.3389/fpsyg.2020.566886 ; https://doi.org/10.1186/s41235-022-00430-5 |
| G104-R03 | 시선으로 대상 지시, 눈/머리 분배·가시성·상호작용을 점검 | 가상 시선 모델과 마스크 정적 상호작용 실험; 최적 각도는 not found | https://doi.org/10.1016/j.cag.2010.09.007 ; https://doi.org/10.1109/VS-Games.2018.8493406 ; https://doi.org/10.3389/fnins.2022.937939 |
| G104-R04 | 눈썹 채널을 FACS AU로 기술하고 AU4 등 후보를 제거 비교 | 기술 체계, 가상 얼굴 구현, 대화행위 인지 실험 | https://www.paulekman.com/facial-action-coding-system/ ; https://doi.org/10.1037/a0026632 ; https://doi.org/10.1111/cogs.13392 ; https://doi.org/10.1098/rsos.241632 |
| G104-R05 | 정적 대비 동적, 적은 동작 대비 추가 동작을 비교하되 무한 증가 금지 | 가상 얼굴 고/저동작 실험 및 실제/합성 마스크 영상 연구; 작업 상태 모션 예산은 설계안 | https://doi.org/10.1371/journal.pone.0246001 ; https://doi.org/10.1007/s42761-021-00097-z ; https://doi.org/10.3389/fpsyg.2022.933438 |
| G104-R06 | 항상 문자·아이콘·대상 정보 제공, 색/표정/동작 하나만으로 필수 정보 전달 금지 | 웹 접근성 규범 및 게임 특화 권고 | https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| G104-R07 | 시스템 모션 선호 반영 및 정지/축소/off 제공 | 웹 표준과 게임 가이드, 비웹 적용 참고 | https://www.w3.org/TR/mediaqueries-5/#prefers-reduced-motion ; https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions ; https://www.w3.org/TR/2024/NOTE-wcag2ict-22-20241008/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 |
| G104-R08 | RT와 정확도 동시 계측, 오답/타임아웃 유지, 이진 DDM은 제한 사용 | 마스크 증거 축적 실험과 이진 모델 참조; G104 계수 not found | https://doi.org/10.1038/s41598-023-35381-4 ; https://pubmed.ncbi.nlm.nih.gov/18085991/ |
| G104-R09 | 공개 자료로 분석기 재현 시험, 공개 여부와 라이선스 구별 | 저자 공개 선언 및 README 확인, 일부 다운로드 미확인, RaFD 공식 제한 | https://osf.io/ka3s6/ ; https://osf.io/jwmkv/ ; https://osf.io/86nm7/ ; https://github.com/wcwill/FaceMasksEmotion ; https://osf.io/rbhxd/?view_only=1f01c0205c884f54b7472fb3a617c15b ; https://hdl.handle.net/10578/27021 ; https://rafd.nl/FAQ.html |
| G104-R10 | 리그/캐릭터/참가자/맵을 보류 검증하고 위험 혼동·실제 행동으로 반증 | 감정 및 배우별 이질성, 독립 반복 연구, 접근성 원칙; G104 판정 계약은 설계안 | https://doi.org/10.3389/fpsyg.2022.933438 ; https://doi.org/10.3389/fnins.2022.937939 ; https://doi.org/10.1038/s41598-023-35381-4 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 |
| G104-R11 | AU·시선·회전 단위와 모션량/프레임 성능을 독립 계측 | OpenFace 출력 규약과 가상 시선 모델; 모션 예산 수식은 설계안, 보편 기준 not found | https://doi.org/10.1109/FG.2018.00019 ; https://github.com/TadasBaltrusaitis/OpenFace/wiki/Output-Format ; https://doi.org/10.1016/j.cag.2010.09.007 |
| G104-R12 | 공장·물류 작업 상태의 절대 인식률 및 최적 애니메이션 수치는 직접 플레이테스트로 결정 | 직접 일치하는 공개 근거 not found. 비교 방법의 근거만 있음 | https://doi.org/10.1111/cogs.13392 ; https://doi.org/10.1371/journal.pone.0246001 ; https://doi.org/10.1186/s41235-022-00430-5 |
