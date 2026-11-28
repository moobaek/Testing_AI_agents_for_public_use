---
id: M110-webgpt
question_id: M110
domain: manufacturing-processes
source: webgpt
title: 기어 호빙의 절삭 시간과 칩 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — GEAR_HOBBING 행의 공정 모델·실측 연결 한계
---
# M110 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M110 연구 보고서 — 기어 호빙(gear hobbing) 1회 패스의 가공 시간·절삭 부하 축약 모델

조사일: 2026-11-28. 대상: 제조 시뮬레이터의 금속가공 공정 라이브러리. 목적: 공작물의 형상 변화, 설비 점유 시간, 기계적 절삭 부하 및 전력·에너지 사이를 측정 가능한 변수로 연결한다.

## 0. 결론과 판정

**권고: 창성 운동학(kinematics)을 결정론적 시간 모델로 구현하고, 부하 모델은 별도로 계층화한다.** 우선 축방향 이동거리를 적분하는 시간 모델과 제거 체적에 비례하는 평균 절삭 동력 모델을 채택한다. 상세한 순간 토크가 필요할 때만 미절삭 칩 단면적 및 접촉 절삭날 길이에 기반한 절삭력 모델을 추가한다. 두 모델을 하나의 경험적 가공시간·부하 상관식으로 합치지 않는다.

- **확립:** 외접 원통 인벌류트 기어의 호빙은 공구와 공작물의 연동 회전 및 축방향 이송으로 치형을 창성한다. 일정 속도·이송인 축방향 패스의 시간은 이송 거리/이송 속도로 계산할 수 있다. Robert Endoy (1989), Gear Technology, pp. 34ff, 식 (1)~(7): https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; Mitsubishi Materials, Gear Cutter/Broach C004G-H, §2-6: https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf
- **확립된 모델 구조, 조건부 정확도:** 미절삭 칩 형상으로부터 국소 절삭력 기여를 합하는 구조는 호빙 연구에서 반복적으로 사용된다. 그러나 계수는 공구·재료·속도에 종속되며, 정적 힘의 합으로 기계 동적 피크까지 재현할 수 있다는 보장은 없다. Svahn, Vedmar & Andersson (2018), International Journal of Manufacturing Research 13(4), 342–358, https://doi.org/10.1504/IJMR.2018.095376 ; Azvar, Katz, Van Dorp & Erkorkmaz (2021), CIRP Annals 70(1), 95–98, https://doi.org/10.1016/j.cirp.2021.04.082 ; Klocke, Gorgels, Schalaster & Stuckenberg (2012), Gear Technology, May, Fig. 7, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf
- **실무 관행:** 공구 제조사의 추천 절삭속도·이송, 기계의 CNC 실제 축 위치, 시험 가공과 무부하 전력을 사용하여 해당 설비의 작업조건을 정한다. 제조사 권장 범위는 독립적인 절삭력 정확도 증명이 아니다. https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf
- **논쟁/조건 의존:** 일정 비절삭에너지를 사용하면 같은 기하·이송에서 호브 속도가 토크에 미치는 영향이 수학적으로 소거될 수 있지만, 실제 피크 토크 및 평균 소비동력은 속도에 의존한다는 실험 결과가 있다. Ohtubo (1989), Transactions of the JSME Series C 55(511), 820–822, https://doi.org/10.1299/kikaic.55.820 ; Milner & Raafat (1976), International Journal of Production Research 14(5), 569–581, https://doi.org/10.1080/00207547608956376
- **미확립:** 재료·코팅·경도·마모·냉각 조건을 포괄하는 호빙 전용 독립 측정 절삭계수의 보편 범위, 각 공개 토크 파형의 원시 CSV와 교정성적서, 모든 축 이력까지 갖춘 완전한 공개 독립 검증 세트: not found. 따라서 현 단계 권고는 시간 구조 채택 / 부하 구조 조건부 채택 / 수치 정확도 검증 보류이다.

### 0.1 조사 범위와 근거 수준

기어/호브의 기하와 측정 표준(ISO), 공구 제조사 기술자료, Gear Technology/자동차용 장비 제조사 실측 사례, J-STAGE 절삭력 연구, 대학 공개 저장소, CIRP Annals·Springer·Applied Sciences 논문 및 측정기 제조사 문서를 검색하였다. 검색 키워드는 gear hobbing time axial feed starts, gear hobbing torque dynamometer, mechanistic cutting force coefficients, hobbing specific cutting force, gear hobbing measured processing time, hobbing power LCA, ISO 21771/4468/1328, 일본어 ホブ切り 切削力/切削量 등을 사용했다. 딥리서치 도구는 사용하지 않았다.

본문의 **확립**은 물리 관계·표준 정의 또는 해당 시험에서 직접 확인한 관측을, **관행**은 제작사·실무의 선정 방식, **조건부**는 특정 재료/공구/시험의 결과, **제안**은 본 보고서의 구현 및 판정 설계를 뜻한다. **not found**는 이번 조사에서 확인하지 못했다는 뜻이지, 그런 자료가 존재하지 않는다는 뜻이 아니다. 일부 발행사 원문은 HTTP 403/429 또는 시간초과로 열리지 않아 검색에 노출된 원문 부분, 저자 공개 사본 또는 초록으로 제한했다. PDF 원문 텍스트와 그림 설명을 열어 읽었고 Endoy p.35는 페이지 이미지도 확인했다. Klocke, Soares, Mitsubishi Materials, MHI 및 Lund 일부 PDF의 페이지 이미지 요청은 캐시 오류로 실패했다. 이들의 그림/표 내용은 추출된 원문 텍스트·그림 구조에 근거하며 파형 좌표를 직접 디지타이징한 것은 아니다.

## 1. (a) 공정 경계와 계측 정의

### 1.1 1회 패스의 물리적 경계

대상은 외접 원통 스퍼/헬리컬 인벌류트 기어, 축방향 이송 호빙, 한 번의 절삭 깊이 설정에 해당하는 패스이다. 기본 가정은 강체 기구, 정상적으로 동기화된 CNC, 알려진 공구 형상, 공작물 및 공구 재료, 보정 가능한 절삭 부하이다. 내부 기어, 베벨 페이스 호빙, 비원형 기어, 기어 셰이핑·스카이빙·연삭, 플런지/대각선 이송은 기본 검증 대상에서 제외한다. 근거: Azvar et al. (2021) https://doi.org/10.1016/j.cirp.2021.04.082 ; Nabekura et al. (2006), Mitsubishi Heavy Industries Technical Review 43(3), Fig. 2–3, https://www.mhi.com/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e433/e433041.pdf

제안하는 경계는 다음과 같다.

| 상태 | 시작/종료 및 관측 | 재료 변화 및 장부 |
|---|---|---|
| READY/CLAMP | 소재 장착·클램프, 기계 시작 허가 | 제거 체적 0, 점유 및 대기 전력 별도 |
| APPROACH_RAPID | 급속 접근, 회전 가속·동기화, 절삭 깊이 설정 | 공구가 실제 재료와 만나기 전까지 제거 0; 별도 절삭이 있으면 독립 구간 |
| CUT_ENTRY | 첫 접촉에서 완전 진입까지 | 치홈 부분 제거, 부하 증가 |
| CUT_BODY | 축방향 이동 중 정상 창성 | 치홈 제거, 위상별 반복 절삭날 부하 |
| CUT_EXIT | 끝단을 지나 접촉 종료까지 | 남은 체적 제거, 부하 감소 |
| RETRACT/UNCLAMP | 공구 후퇴·정지·공작물 교환 | 제거 0, 보조 에너지 및 점유 |
| INSPECT | 치형·치선·피치 검사 | 가공 완료와 품질 합격을 독립 플래그로 기록 |

위 분할은 구현 제안이다. 이송거리의 진입·치폭·오버런 분해는 Endoy (1989), Fig. 1–4 및 Mitsubishi Materials Fig. 11에서 확인된다. 실제 2회 패스와 재위치·로봇 이송이 구분된 사례는 Soares et al. (2021), Fig. 7, https://doi.org/10.1007/s00170-021-08331-5 ; 공개 저자 원고: https://assets-eu.researchsquare.com/files/rs-663069/v1/e87e914b-d2d0-47dc-b7ae-5278cc77792f.pdf?c=1637049815

분모를 엄격히 구분한다. 패스 시간은 해당 절삭 이송의 시작~종료(초/패스), 재료 제거 시간은 실제 접촉으로 재료를 제거한 시간(초/패스), 설비 사이클은 연속 작업의 같은 기준 이벤트 사이(초/사이클), 부품당 시간은 사이클을 동시에 가공된 부품 수로 나눈 값(초/개)이다. 불량품·재작업은 별도 기록한다. 다단 가공이면 황삭과 정삭을 별도 패스로 구성한다. 근거: Endoy (1989), 식 (1),(2), https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; Soares et al. (2021), §3.3 및 Fig. 7, 위 공개 원고.

### 1.2 입력 측정 계약

ISO 21771-1:2024는 원통 인벌류트 기어의 기하와 변수 정의를, ISO 4468:2020은 호브 정확도 요구사항을, ISO 1328-1:2013은 기어 치면 허용편차를 규정한다. 이 표준들은 부하 계수 자체를 보장하지 않는다. 공식 URL: https://www.iso.org/standard/84949.html ; https://www.iso.org/standard/75592.html ; https://www.iso.org/standard/45309.html

| 변수 | 단위/분모 | 실제 계측·수집 방법(제안) |
|---|---|---|
| $m_n,m_t$ | mm; 법선·정면 모듈 | 설계도면, CAD 파라미터, 기어 측정기에서 치형/피치 적합; 법선인지 정면인지 명시 |
| $z$ | 개, 무차원 정수 | 도면의 목표 이 수; 가공 후 기어 둘레에서 치수 계수 또는 비전/기어 측정기 확인 |
| $d,d_a,d_f$ | mm; 기준·이끝·이뿌리 직경 | 기준 직경은 기하 정의·적합으로 확인, 이끝·이뿌리는 측정 가능한 형상에서 확인; 이끝 직경을 기준 직경으로 혼동 금지 |
| $b,\beta,\alpha_n,x$ | mm, rad 또는 °, rad 또는 °, 무차원 | 실제 치폭(공작물 축방향), 나선각·방향, 법선 압력각, 전위계수; CAD/도면/기어 측정기 |
| $D_h,d_{h,p}$ | mm | 호브 이끝 원 직경(실가공 유효값, 재연마 상태), 호브 기준 직경을 공구 도면·측정기로 별도 기록 |
| $s$ | starts, 정수 | 호브의 독립 나사줄 수, 제작사 공구 성적서 및 나사줄 추적; 기어 이 수나 홈 수와 다름 |
| $g$ | gashes/flutes, 정수 | 호브 원주 방향 칩 배출 홈 수; 공구 도면·실물 계수 |
| $f_a$ | mm/공작물 1회전 | CNC 축방향 위치 증분/같은 기간의 공작물 회전수. 실제 회전수와 가상 창성 회전수 중 어느 쪽인지 명시 |
| $n_h,n_g$ | rev/min | 호브·공작물 축 엔코더의 비래핑 회전각을 타임스탬프와 함께 기록 |
| $v_a,L$ | mm/min, mm | 실제 축방향 위치 이력에서 도출. 급속 이송 및 유효 절삭 이송 분리 |
| $a_r$ | mm | 해당 패스의 반경방향 설정 절삭 깊이; 황삭/정삭의 실제 잔삭형상 분리 |
| material/tool | 재료 번호, 경도 척도, 코팅, 냉각 모드 | 소재 로트, 열처리 상태, 호브 재료·코팅·경사각·날끝 반경·마모량 기록 |
| $M_h,P_{grid}$ | N·m, W | 회전형 동력계 또는 축 토크 센서 및 3상 유효전력계; 드라이브 전류는 별도 보정 필요 |
| $m_{in},m_{out},V_{rem}$ | kg, kg, mm³ | 세척·건조된 전후 부품 질량, CAD/스캔으로 형상차 또는 회수 칩과 질량수지 확인 |

변수의 표준 기하 명칭은 ISO 21771-1:2024, 공개 미리보기 §3–4: https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-21771-1-2024-en.html ; 호브·가공 변수와 접근 길이는 Endoy 및 Mitsubishi Materials 위 자료; 두 축 CNC 실측 및 회전 동력계 적용은 Azvar et al. (2021), https://uwaterloo.ca/precision-controls-laboratory/references/chip-geometry-and-cutting-force-prediction-gear-hobbing ; 전력/물질 계측 사례는 Soares et al. (2021) 공개 원고 §3.3. 계측 절차의 세부 순서는 본 보고서의 제안이며, 개별 공구·장비의 계측기 교정성적 및 측정 정확도는 별도 확보가 필요하다.

모듈 관계(외접 원통 인벌류트 기어, 기하 정의):

$$m_t=d/z,\quad m_n=m_t\cos\beta,\quad p_t=\pi m_t,\quad p_n=\pi m_n.$$

$d$는 기준 원 직경(mm), $p_t,p_n$은 각각 정면·법선 원주 피치(mm)이다. 스퍼 기어 $\beta=0$에서는 $m_n=m_t$이다. 이끝 직경을 사용한 간단 역산은 전위, 치끝 수정, 헬리컬 조건에서 일반적으로 성립하지 않으므로 우선 치수 정의로부터 확인한다. 근거: ISO 21771-1:2024 §4.3.4–4.3.8, https://www.iso.org/standard/84949.html ; https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-21771-1-2024-en.html

실측 이송과 회전의 변환식(제안, 정의에서 유도):

$$n_i(t)=\frac{60}{2\pi}\frac{d\theta_i}{dt},\qquad f_{a,meas}=\frac{2\pi\Delta x_a}{|\Delta\theta_g|},\qquad v_{a,meas}=60\frac{\Delta x_a}{\Delta t}.$$

$\theta_i$는 풀린 축각(rad), $\Delta t$는 초, $x_a$는 공작물 축방향 위치(mm)이다. 이송 방향은 별도 부호, 분모가 0이면 이송/회전당 값은 정의하지 않는다. 예컨대 제어기에서 mm/hob-rev로 표시한 값을 mm/work-rev로 입력하면 안 된다. Endoy 식 (1)의 $F$는 공작물 회전당 이송이다. https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf

치형 품질은 절삭시간과 별도로 ISO 1328-1의 피치·프로파일·헬릭스 편차를 실제 측정하여 판정한다. 기어 등급 허용범위를 부하 모델의 오차 허용범위로 전용하지 않는다. https://www.iso.org/standard/45309.html ; https://www.iso.org/obp/ui/?_escaped_fragment_=iso%3Astd%3Aiso%3A1328%3A-1%3Aed-2%3Av1%3Aen

## 2. (b) 지배 방정식과 표준·참고문헌

### 2.1 L0 — 창성 운동학과 축방향 절삭시간

스퍼 기어의 강체 동기 조건에서(부호는 실제 축 좌표계 정의에 따른다):

$$n_h=\frac{1000v_c}{\pi D_h},\qquad |n_{g,gen}|=\frac{s}{z}|n_h|,$$

$$v_a=f_a |n_{g,gen}|,\qquad T_{\mathrm{pass,min}}=\frac{L}{v_a}=\frac{zL}{s n_h f_a},\qquad T_{\mathrm{pass,s}}=60T_{\mathrm{pass,min}}.$$

$v_c$는 호브 원주 절삭속도(m/min), $D_h$는 mm, $n_h$는 rpm, $n_{g,gen}$은 가상 창성 공작물 rpm, $f_a$는 mm/공작물 창성 1회전, $L$은 실제 축 이송 길이(mm), $v_a$는 mm/min. 위 식에서 기어 이 수 $z$를 곱하고 호브 줄 수 $s$로 나누는 것이 핵심이다. $s$는 홈 수 $g$가 아니다. 이 관계는 Endoy (1989), 식 (1),(6),(7) 및 Mitsubishi Materials 식 (3)의 단위 일관 변환이다. https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf

축방향 일정 이송 시간에 포함할 이동거리:

$$L=l_{in}+b+l_{out}.$$

적층이면 각 치폭 및 스페이서의 축 길이를 합산한다. 단일 스퍼 전체 치깊이 접근의 단순 기하:

$$l_{in,geom}=\sqrt{a_r(D_h-a_r)},\qquad a_r=(d_a-d_f)/2$$

(후자는 블랭크 이끝에서 이뿌리까지 전 깊이를 절삭하는 단일 패스에서만). 실제 $l_{in},l_{out}$에는 CNC 지정 안전 간극/오버트래블을 포함한다. $a_r,D_h$가 해당 원형 접근 기하를 충족해야 한다. Endoy (1989), pp.35–37, 식 (3)–(5), https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; Mitsubishi Materials §2-6 Fig.11, https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf

헬리컬 기어의 경우 Endoy 식 (3)의 접근 근사(모든 길이 동일 단위로 변환):

$$l_{in,geom}=\sqrt{a_r\left[(D_h+d_a-a_r)/\cos^2\beta-d_a\right]}.$$

이 식은 Endoy의 gear helix angle 관례에 따른 공정 계획식이지 모든 CNC 설치각의 정확한 접촉 해가 아니다. Mitsubishi의 별도 계획식에는 호브 설치각을 사용하는 항이 있으며 정의를 혼합하지 않는다. Endoy의 오버런 근사 $l_{out,geom}=S\cos\beta\tan(SA)/\tan(PA)$에서 $S$는 기어 이끝높이(mm), $SA$는 호브 헤드 설치각, $PA$는 자료의 압력각이다. 방향 부호가 있는 각과 실제 양의 이동거리를 구별하며 공구/기어 양 끝 간섭의 CAD 확인을 우선한다. Endoy는 이론 접촉점에 실제 간극 0.040–0.100 inch(1.016–2.54 mm)를 더하는 실무 예를 제시한다. 이 수치는 해당 자료의 관행이지 기계 안전 규격이 아니다. https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf

헬리컬 기어에는 축 이동에 수반되는 차동 회전이 추가될 수 있다. 다음은 이상적 기어 나선의 위상 관계로부터 유도한 구현 제안이며 부호는 실제 CNC 축의 정의로 검증해야 한다:

$$\theta_g=\theta_{g0}+\sigma_h\frac{s}{z}(\theta_h-\theta_{h0})+\sigma_\beta\frac{2\tan\beta}{d}(x_a-x_{a0}).$$

$\sigma_h,\sigma_\beta\in\{-1,1\}$은 축·나선 방향 부호, $d,x_a$는 동일 길이 단위, 각은 rad이다. $\beta$는 크기, 방향은 $\sigma_\beta$에 포함한다. $d\theta_g/dt$에는 실제 테이블 차동 회전이 포함된다. 이 식은 기하적 나선 피치 $L_\beta=\pi d/\tan\beta$와 $2\pi/L_\beta$의 관계를 사용한 유도식이다. 축 이동 방향, 공구 자체 시프트, 설치각, 부호, 전자기어박스의 분모 정의에 따라 제어기 명령은 달라질 수 있으므로 우선 실제 CNC 축 이력을 사용한다. 다축 운동학의 직접 연구: Azvar et al. (2021), §2, https://www.sciencedirect.com/science/article/pii/S0007850621001062 ; Azvar (2023), University of Waterloo doctoral thesis, https://uwspace.uwaterloo.ca/items/61f4b2c1-8405-4696-9daf-243de26964c0 ; 기하 정의 ISO 21771-1:2024, https://www.iso.org/standard/84949.html

실제 이송이 실제 회전당 이송으로 지정되었으면 $v_a=f_a |n_g|$를 사용하며 차동 회전을 포함한 $n_g$를 센서로 취득하거나 연립 계산한다. 명목 창성 회전당 이송이라면 위 기본 식을 사용한다. $b$는 공작물 축방향 치폭이므로 이미 정의가 축방향인 길이에 임의로 $1/\cos\beta$를 곱하지 않는다. 정밀 헬리컬 CNC 검증 전에는 계산시간을 근사/조건부로 표시한다.

### 2.2 이산시간 상태 갱신

물리 시간 $\Delta t$는 초. 직선 절삭 이송의 진행량 $q$는 mm. 일정 입력 구간(피드 홀드와 가감속은 실제 이력 또는 작은 구간으로 분할):

$$q_{k+1}=\min(L,q_k+v_{a,k}\Delta t/60).$$

$$\theta_{h,k+1}=\theta_{h,k}+2\pi n_{h,k}\Delta t/60.$$

$$\theta_{g,k+1}=\theta_{g,k}+\sigma_h\frac{s}{z}(\theta_{h,k+1}-\theta_{h,k})+\sigma_\beta\frac{2\tan\beta}{d}\Delta x_a.$$

여기서 $\Delta x_a$는 방향을 포함한 실제 축 변위. 상태 종료 시 남은 길이를 $L-q_k$라 하면, $v_{a,k}>0$인 일정속도 구간의 이벤트 시간은 $\delta t=60(L-q_k)/v_{a,k}$ 초이다. 마지막 부분 틱에서 동력·시간 적분을 $\delta t$까지만 하고, 남은 틱은 다음 상태로 넘긴다. $v_a=0$에서 진척 정지, 무한시간을 가공 완료로 처리하지 않는다. 실제 접촉 중 이송만 정지하여 호브가 계속 회전하는 경우 이미 제거된 체적을 다시 제거하면 안 되며 문지름·마찰의 별도 모델이 없으면 부하를 미검증으로 처리한다.

위 이산화 및 상태 저장은 본 보고서의 제안이며 Endoy의 시간식 및 Azvar의 실제 CNC 운동학 연구에 기반한다. https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; https://doi.org/10.1016/j.cirp.2021.04.082

황삭·정삭이 다른 경우:

$$T_{cut,s}=\sum_p\frac{60L_p z}{f_{a,p}s_p n_{h,p}},\quad T_{cycle,s}=T_{cut,s}+T_{noncut,s}.$$

$T_{noncut,s}$는 장착·재위치·급속 접근·회전 가감속·교환 등을 실제 구간의 합으로 집계한다. 설정이 동일할 때만 패스 수를 곱한다. 출처 Endoy 식 (2), Soares Fig. 7: https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; https://doi.org/10.21203/rs.3.rs-663069/v1

### 2.3 L1 — 제거체적과 평균 절삭부하 (공장 시뮬레이터의 최소 부하 모델)

Ohtubo (1989)의 두 논문은 치홈 면적을 기준으로 제거량을 산정한 뒤 시험 가공에서 구한 단위 절삭동력으로 절삭부하를 산정하는 접근을 제시한다. 이는 본 라이브러리에서 체적 기반 평균 부하 모델을 채택할 근거다. 원문 초록 공개: https://doi.org/10.1299/kikaic.55.818 ; https://doi.org/10.1299/kikaic.55.820

패스의 CAD 이전/이후 체적을 각각 $V_{pre},V_{post}$ (mm³), 제거 목표 체적 $\Delta V_*=V_{pre}-V_{post}$라고 한다. 균질 치폭·일정 단면의 스퍼 기어에서 실제 새로 제거되는 치홈 단면적을 $A_{gap,p}$ (mm²/치홈)라 하면:

$$\Delta V_*\simeq z A_{gap,p}b.$$

이 식은 축방향 단면이 일정한 경우의 기하 관계이다. 정삭은 이미 황삭된 형상을 빼므로 전체 치홈 면적을 재사용하지 않는다. 헬리컬, 챔퍼, 단차, 편심에는 CAD 차집합/실측 질량을 우선한다. 축방향 진행량에 대한 누적 제거 체적 함수 $V_R(q)$를 한 번 계산해 저장한다(접촉 시작과 끝, 남은 형상, 칩 재절삭은 별도).

$$\Delta V_k=V_R(q_{k+1})-V_R(q_k),\quad Q_k=\Delta V_k/\Delta t_k.$$

$Q_k$는 mm³/s, $\Delta V_k$는 mm³, $0\le V_R\le \Delta V_*$이고 비감소한다. 평균 유효 비절삭에너지 $u_c$ (J/mm³)를 독립 시험에서 구하면:

$$P_{cut,k}=u_c Q_k\ [\mathrm W],\qquad \omega_h=2\pi n_h/60\ [\mathrm{rad/s}],$$

$$\overline M_{h,k}\simeq P_{cut,k}/|\omega_h|\ [\mathrm{N\cdot m}].$$

단, 마지막 토크식은 절삭의 기계적 일이 주로 호브축에서 공급된다는 근사이다. 실제 상대 절삭속도와 다른 축에서 공급/회수하는 일이 무시되지 않는다면 호브축 토크를 독립적으로 계산하거나 측정해야 한다. $\omega_h=0$에서는 나누지 않는다. 모든 식에서 W는 J/s이다. $1$ N·mm는 $10^{-3}$ J이므로 $k_c$ N/mm²와 $Q$ mm³/s를 쓰는 단순 에너지 대응은 $P_{cut}=k_c Q/1000$ W이며 $u_c=k_c/1000$ J/mm³이다(동일 절삭일에 대응하는 유효 값이라는 조건). $Q$를 mm³/min으로 받으면 60으로 나눈다.

일정 접촉 단면의 정상 구간에서 $Q\simeq z A_{gap,p}f_a n_g/60$이며 $n_g=s n_h/z$를 대입하면 $Q\simeq A_{gap,p} f_a s n_h/60$. 따라서 $u_c$ 일정 조건에서는 평균 토크가 $u_c A_{gap,p}f_a s/(2\pi)$가 된다. 이는 속도/이 수가 수식에서 소거된 이유를 설명하지만 실제 $u_c$와 치홈 면적이 조건에 따라 변하므로 보편적 독립성을 주장하지 않는다. 근거 Ohtubo (1989) 위 두 논문; Milner & Raafat (1976) https://doi.org/10.1080/00207547608956376 ; Troß et al. (2022) 절삭동력 식 (2) 및 속도에 따른 힘 변화, https://link.springer.com/article/10.1007/s10010-021-00531-5

**진입/이탈의 보간 대안(제안):** CAD가 없으면 $w(q)\ge0$인 부하·제거율 모양(진입 선형 상승, 정상 평탄, 이탈 감소)을 정의하고 $dV_R/dq=\Delta V_* w(q)/\int_0^L w(\xi)d\xi$로 체적을 보존한다. 이 선형 모양은 검증된 호빙 법칙이 아니라 가장 작은 테스트용 가설이며 피크 및 각 절삭날 부담 계산에는 금지한다. Svahn et al. (2018)에서 진입/이탈 경계와 각 날의 하중 차이가 중요함을 지적한다. https://www.researchgate.net/publication/323249465_Prediction_of_the_cutting_forces_in_gear_hobbing_and_the_wear_behavior_of_the_individual_hob_cutting_teeth

에너지·소재 수지(제안):

$$E_{cut}=\sum_k P_{cut,k}\Delta t_k,\qquad m_{out}=m_{in}-\rho\,10^{-9} V_R(q),$$

$\rho$는 kg/m³, $E$는 J, 질량 kg. 전력망 에너지는 $E_{grid,kWh}=\sum P_{grid,k}\Delta t_k/(3.6\times10^6)$이다. 절삭 자체와 기계의 전체 전력을 분리하기 위한 근사:

$$P_{grid}=P_{base}(\mathrm{state},n_h,n_g,\ldots)+P_{cut}/\eta_{drive}+P_{aux,increment}.$$

$P_{base}$는 동일 축 속도·유틸리티 상태의 무절삭 유효전력(W), $\eta_{drive}$는 0보다 크고 1 이하의 유효 전달 효율(무차원), $P_{aux,increment}$는 기준 전력에 포함되지 않는 추가 펌프·냉각·칩 배출 등(W). 서로 중복되는 항을 넣지 않는다. 기계 전체 전력으로부터 토크를 직접 역산하기 전에 기준 부하, 회전 관성, 다른 축, 효율을 계측·제거한다. 계측 분해의 실증 사례: Soares et al. (2021), §3.3, §4.1.2, Fig. 6,8–9, https://doi.org/10.1007/s00170-021-08331-5 ; 공개 원고 https://assets-eu.researchsquare.com/files/rs-663069/v1/e87e914b-d2d0-47dc-b7ae-5278cc77792f.pdf?c=1637049815

### 2.4 L2 — 위상별 간헐 절삭날 부하: 절삭면적 + 날끝력

호빙의 회전은 동기화된 연속 창성이지만 재료 제거는 개별 공구 절삭날의 간헐 접촉에 의해 이루어진다. 같은 순간에 다른 치홈·다른 공구 날이 절삭할 수 있고, 미절삭 칩은 앞선 절삭날이 제거한 형상에 의존한다. 따라서 단순한 $F\propto f_a$ 또는 일반 엔드밀의 $f_z\sin\phi$를 전체 호빙에 그대로 사용하지 않는다. 근거: Svahn et al. (2018) §2, §5, https://doi.org/10.1504/IJMR.2018.095376 ; Azvar et al. (2021) §3–4, https://doi.org/10.1016/j.cirp.2021.04.082

각 공구 날 $j$의 절삭날 요소 $i$에서 다음 입력을 전처리한다.

- $I_{ji}(q,\phi,\mathrm{stock})\in\{0,1\}$: 현재 미제거 재료와의 접촉 여부. $\phi=\theta_h\bmod2\pi$는 호브 위상(rad).
- $h_{ji}$: 해당 요소의 미절삭 칩 두께(mm), $w_{ji}$: 절삭날 요소의 유효 폭 또는 접촉 길이(mm, 계수 보정 시 동일 정의 사용).
- $a_{ji}=h_{ji}w_{ji}$: 미절삭 칩 단면적(mm²); 일반 형상에서는 정확히 교차 단면을 적분/삼각분할하여 구한다.
- $\mathbf r_{ji}$: 호브축에서 힘 작용점까지의 위치(m), $R_{ji}$: 국소 좌표계에서 공구/기계 좌표로의 회전 변환(무차원).

선형 mechanistic law, 성분 $\ell\in\{t,f,r\}$ (국소 접선·이송·반경 방향):

$$F_{\ell,ji}=I_{ji}(K_{\ell c}a_{ji}+K_{\ell e}w_{ji}).$$

$K_{\ell c}$는 면적 비례 계수(N/mm²), $K_{\ell e}$는 절삭날/날끝력 계수(N/mm). $F_{\ell,ji}$는 N이다. 국소 성분과 전체 기계의 축방향 성분은 다르므로 회전 변환이 필요하다. 접촉이 없으면 날끝 항도 0으로 한다. 이 식은 Azvar et al. (2021) §4의 3성분 모델, Svahn et al. (2018) 식 (9)의 두 성분 모델에 해당한다. https://www.sciencedirect.com/science/article/pii/S0007850621001062 ; https://www.researchgate.net/publication/323249465_Prediction_of_the_cutting_forces_in_gear_hobbing_and_the_wear_behavior_of_the_individual_hob_cutting_teeth

공구에 작용하는 반력의 부호를 결정한 뒤 벡터 합:

$$\mathbf F_h=\sum_{j,i}R_{ji}\mathbf F_{ji},\qquad M_{h,res}=\sum_{j,i}(\mathbf r_{ji}\times R_{ji}\mathbf F_{ji})\cdot\hat{\mathbf e}_h.$$

저항 토크 크기와 모터 구동 토크의 부호는 별개이다. $\hat{\mathbf e}_h$는 호브축 단위벡터, $M_{h,res}$는 N·m. 위치를 mm로 사용할 경우 모멘트를 1000으로 나누어 N·m로 바꾼다. $P_h=M_{h,drive}\omega_h$로 해당 축의 절삭일률을 계산한다. 모든 축의 절삭 기계일이 필요하면 각 축의 토크×각속도 및 힘×선속도를 합한다(부호·단위 일관). 근거: Azvar et al. (2021) §4, Svahn et al. (2018) 식 (9)–(11) 및 Klocke et al. (2012) Fig. 6–7, 위 링크.

대체 Kienzle 형식(해당 재료와 공구에 맞게 보정한 경우):

$$k_c(h)=k_{c,1.1}\left(\frac{h}{1\ \mathrm{mm}}\right)^{-m_c},\qquad F_c=k_c(h)hw,\quad h>0.$$

$k_{c,1.1}$은 1 mm 기준 칩 두께 및 1 mm² 기준 칩 면적의 비절삭력(N/mm²), $m_c$는 무차원 지수, $h,w$는 mm이다. $h=0$에서 특이한 $k_c$를 그대로 계산하지 않는다. 이 형식에는 별도 날끝항이 없으므로 L2 선형 계수와 같은 값이라고 간주하거나 이미 날끝효과가 포함된 결과에 다시 날끝력을 더하면 안 된다. Kienzle, O. (1952), VDI Z 94, 299–305의 서지 및 호빙 적용은 Troß et al. (2022), §2.2, ref.25, https://link.springer.com/article/10.1007/s10010-021-00531-5 ; 일반 절삭용 비절삭력 정의는 Sandvik Coromant, https://www.sandvik.coromant.com/es-es/knowledge/materials/specific-cutting-force ; Kienzle 1952 논문 원문 공개 URL: not found.

### 2.5 공장 틱과 호브 미세 위상 분리

공장 스케줄러의 틱 안에서 고주파 절삭을 직접 점샘플링하지 않는다. L2 모델은 오프라인에서 CAD/tri-dexel 또는 동일 공구/소재의 미절삭 칩 데이터로 위상·축 진행량별 테이블을 생성하고 런타임에는 보간 및 적분한다. 입력 이력이 크게 변하면 단순 정상상태 테이블이 이전 미제거 소재를 올바르게 표현하는지 확인한다. Azvar et al. (2021)의 tri-dexel과 Svahn et al. (2018)의 이전 칩 제거를 고려한 형상 산정이 이를 뒷받침한다. https://doi.org/10.1016/j.cirp.2021.04.082 ; https://doi.org/10.1504/IJMR.2018.095376

주기 $T_h=60/n_h$ 초/호브 회전, 원주 홈 통과의 기초 주파수 $f_{gash}=g n_h/60$ Hz(등간격 홈 기준)이다. 이는 회전수 및 홈 수에서 직접 유도한 위상 샘플링 지표이며, 실제 피크 주파수 스펙트럼의 모든 성분을 보장하지 않는다. 다줄 호브와 여러 날의 동시 접촉으로 추가 파형이 나타난다는 직접 사례: Klocke et al. (2012), Fig.7, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf

위상 평균과 RMS, 피크를 별도로 산정:

$$\bar M(q)=\frac{1}{2\pi}\int_0^{2\pi}M(q,\phi)d\phi,\quad M_{rms}(q)=\sqrt{\frac{1}{2\pi}\int_0^{2\pi}M^2(q,\phi)d\phi}.$$

$$M_{peak}(q)=\max_{\phi}|M(q,\phi)|,\quad E_{h,k}=\int_{t_k}^{t_{k+1}}M_h(t)\omega_h(t)dt.$$

평균식은 속도/진척이 한 회전 동안 거의 일정하고 반복 위상이 대표적이라는 근사다. 변속·진입·이탈에서는 실제 시간 적분을 사용한다. 정적 테이블의 피크는 동적 피크가 아니다. Klocke et al. (2012)는 평균에 비해 실제 측정의 진폭이 큼을 보고하였다. https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf

구현 제안: 미세 위상·진척 격자를 절반으로 줄여 평균 토크, 에너지 및 피크 변화량이 사전 지정 수치 허용 오차보다 작을 때만 테이블을 승인한다. 예시 공장 틱 30 s라면 MHI 사례의 전체 14.3 s 작업보다 길기 때문에 틱 내부 완료 이벤트가 필요하다(30 s는 설명을 위한 설계 가정, 실제 가공시간 14.3 s의 출처는 MHI Fig.8). https://www.mhi.com/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e433/e433041.pdf

## 3. (c) 계수, 측정조건, 유효 범위 및 실패 조건

### 3.1 직접 확인된 절삭 계수와 구분

| 구분 | 수치 및 단위 | 조건 및 출처 | 판정 |
|---|---|---|---|
| 선형 면적계수, 주절삭 방향 $K_{c,c}$ | 2,200 N/mm² | 34CrNiMo6, $v_c=200$ m/min, Svahn et al. (2018) Table 2, 2016년 형상 밀링 연구의 계수 재사용. https://www.researchgate.net/publication/323249465_Prediction_of_the_cutting_forces_in_gear_hobbing_and_the_wear_behavior_of_the_individual_hob_cutting_teeth | 조건부 점값 |
| 선형 면적계수, 추력 방향 $K_{t,c}$ | 1,600 N/mm² | 같은 조건, Table 2 | 조건부 점값; 주절삭과 다른 성분 |
| 날끝계수, 주절삭 방향 $K_{c,e}$ | 45 N/mm | 같은 조건, Table 2 | 조건부 점값 |
| 날끝계수, 추력 방향 $K_{t,e}$ | 75 N/mm | 같은 조건, Table 2 | 조건부 점값 |
| 3차원 모델의 독립 반경 성분 $K_{rc},K_{re}$와 재료별 계수 범위 | not found | Azvar et al. (2021) 모델 형식 공개, 이번 열람에서 계수표·교정 자료 확인 실패. https://doi.org/10.1016/j.cirp.2021.04.082 | 사용 금지/추가 측정 |
| S45C 단위 절삭동력/에너지 실측 계수 | 수치 범위 not found | Ohtubo (1989) 초록은 S45C 시험에서 조건별 단위 절삭동력을 구했다고 명시하나 원문 수치표 열람 실패. https://www.jstage.jst.go.jp/article/kikaic1979/55/511/55_511_820/_article | 실험 방법의 근거만 |
| 호빙 전용 Kienzle $k_{c,1.1},m_c$의 독립 실측 범위 | not found | Kienzle 형식 적용은 Troß et al. (2022) §2.2에 있으나 FE 기반 회귀와 실제 독립 계수 측정을 구별함. https://link.springer.com/article/10.1007/s10010-021-00531-5 | 보편값 채택 금지 |
| 구동효율 $\eta$, 무부하 및 추가 보조 전력 | 보편 수치 범위 not found | 설비·상태별 실제 계측 필요. Soares et al. (2021) Fig.8–9, https://doi.org/10.21203/rs.3.rs-663069/v1 | 설비별 보정 |

위의 1600–2200 N/mm², 45–75 N/mm는 각각 두 성분의 숫자 최솟값~최댓값일 뿐 동일 계수의 측정 분산·유효 범위가 아니다. 한 방향의 불확도 범위로 사용하지 않는다. 원 계수 출처 Svahn, Andersson & Vedmar (2016), International Journal of Advanced Manufacturing Technology 82, 111–121, https://doi.org/10.1007/s00170-015-7309-6 ; 저자 기관 공개 서지와 초록 https://portal.research.lu.se/en/publications/prediction-and-experimental-verification-of-the-cutting-forces-in/ 에서는 직교절삭 데이터의 적용 및 인덱서블 인서트 형상 밀링 검증을 확인할 수 있다. 그 연구의 상세한 직교시험 칩 두께 구간, 모든 공구 경사각, 경도, 윤활, 계수의 신뢰구간은 이번 열람에서 not found. **2018 호빙의 Table 2 값은 동일 조건의 호빙 토크 원시자료를 역회귀한 값이 아니라 인접 공정의 절삭계수를 전용한 예**이다. 해당 재료/공구 조합의 초기 후보 외에는 사용하지 않는다.

선형 주절삭 모델에서 유효 비절삭력 $F_c/(hw)=K_{c,c}+K_{c,e}/h$이다. 예를 들어 위 점값을 사용하고 설명용 $h=0.05,0.10,0.20$ mm를 가정하면 각각 3100, 2650, 2425 N/mm²이다. 이에 대응하는 유효 에너지 3.10, 2.65, 2.425 J/mm³는 수식 환산값이며 호빙에서 독립 측정된 범위가 아니다. 점값 출처: Svahn et al. (2018), 식 (9), Table 2, 위 공개 사본. 이 계산으로 보편 $u_c$ 범위를 채우지 않는다.

### 3.2 독립 계수 측정 절차(구현 권고)

실험 설계는 다음 순서를 고정한다. Klocke et al. (2012) §Force calculation은 선삭 시험에서 재료, 속도, 칩 두께별 힘 특성도를 얻는 절차를 설명한다. Umezaki & Ariura (1998)는 연속/간헐 절삭의 비절삭력 차이와 마찰각, 기계 백래시가 측정력에 영향을 준다는 것을 조사하였다. https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; https://doi.org/10.1299/kikaic.64.2255

1. 실제 공구 재료·코팅·날끝 형상 및 실제 공작물 로트와 경도, 절삭유 모드, 속도를 기록한다. 가능한 동일 조건의 직교절삭 또는 한 날 fly-cutting 시험을 별도 시행한다.
2. 폭 $w$를 알며 여러 $h>0$ 조건에서 절삭력 $F_\ell$을 동력계로 측정한다. 시편, 속도, 간헐성, 날끝 마모를 층화하고 각 조건을 반복한다.
3. $y_\ell=F_\ell/w=K_{\ell c}h+K_{\ell e}$로 회귀한다. 종속변수 N/mm, 독립변수 mm; 기울기 N/mm², 절편 N/mm. 잔차·계수 공분산·신뢰구간·반복성을 저장한다. 접촉이 없는 경우는 오프셋 측정으로 분리한다. Kienzle 모델은 $h$에 대해 다른 회귀를 수행하고 두 모델을 동일 held-out 세트에 사전 등록하여 비교한다.
4. L1의 $u_c$는 독립 가공의 순절삭 에너지/실제 제거 체적(J/mm³)으로 구한다. 호브축 토크·엔코더로 에너지를 적분하고, 다른 축의 일이 무시되지 않으면 포함한다. 공장 전체 전력의 절삭분을 사용한다면 상태별 무부하와 효율을 독립 보정한다.
5. 공구 날·재료가 다른 테스트와 완성 패스 시험은 파라미터 적합에 쓰지 않고 검증에 남긴다. 최종 검증 데이터에서 역으로 계수를 조정하면 그 데이터는 더 이상 held-out가 아니다.

이 절차는 논문들의 mechanistic/특성도 방법에서 유도한 설계이며 횟수와 허용오차는 아래 §5에서 의도 용도에 따라 결정한다. 측정 불확도 계산의 일반 근거: JCGM 100:2008, Evaluation of measurement data — Guide to the expression of uncertainty in measurement, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

### 3.3 발표된 조건 범위 (재료·장비별; 범위 안의 정확도를 보장하지 않음)

| 출처 | 조건 범위/점값 | 실제 의미 |
|---|---|---|
| Mitsubishi Materials, C004G-H §2-6 p.13, Fig.8–9 | 소·중형 모듈 기어 실무 속도 50–150 m/min; 마무리 0.8–2.0, 셰이빙 전 2.0–4.5, 연삭 전 2.0–6.5 mm/공작물 rev | 공구 제조사의 가공조건 선정 자료; 공구재료·코팅·소재 의존. https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf |
| Troß, Brimmers & Bergs (2022), Forschung im Ingenieurwesen 86, 627–638, §2.1 | FE: 18CrNiMo7-6, WC, $h=0.01$–0.25 mm, $v_c=50$–400 m/min, 경사각 −4°~+4°, 기준 $h=0.1$ mm, $v_c=200$ m/min, 0° | 수치 회귀의 입력 공간. 실제 fly-cutting은 20MnCr5, AlCrN 코팅 WC-Co K30, 건식 클라임; 논문은 최대 토크 편차 약 4% 보고. 물성이 완전히 동일하지 않아 검증 범위를 확대 해석하지 않는다. https://link.springer.com/article/10.1007/s10010-021-00531-5 |
| Klocke et al. (2012), Fig.7 | 16MnCr5N, $m_n=2.5$ mm, $z=42$, $b=30$ mm, $\beta=20°$, $D_h=80$ mm, $s=2$, $g=17$, $v_c=120$ m/min, $f_a=1.0$ mm, 절입 6.725 mm, 클라임 | 실측 한 회전 파형 및 정적 예측 비교의 점조건. https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf |
| Soares et al. (2021) 공개 원고 Fig.9 | 기준 470 rpm 및 2.3 mm/worktable rev, 속도 −5%~+12%, 이송 −7%~+10%의 표시 범위 (환산 446.5–526.4 rpm, 2.139–2.53 mm/rev) | 산업 장비의 전력 최적화 실험 영역. 도식의 허용영역은 단순 직사각형이 아님; 전체 조건 교차가 입증된 것이 아님. https://doi.org/10.21203/rs.3.rs-663069/v1 |
| MHI, Nabekura et al. (2006), Fig.8 | $v_c=250$ m/min, 1370 rpm, 4줄, 16홈, $f_a=2.0$ mm/rev, $m=1.4$, $z=34$, $b=25$ mm, $\beta=22.5°$ RH, 건식 | 한 고속 장비의 실제 가공 사례. 위 Mitsubishi Materials 50–150 m/min을 절대 물리 한계로 볼 수 없다는 예. https://www.mhi.com/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e433/e433041.pdf |
| ISO 4468:2020 | 일반용 호브 모듈 0.5–40 | 호브 정확도 표준의 범위이지 시간·절삭력 모델의 검증 범위 아님. https://www.iso.org/standard/75592.html |

제조사 §2-6은 호브 줄 수가 다른 경우 표준 이송의 경험적 축소 $S_n=0.7^{n-1}S$도 제안한다($S_n,S$는 mm/work-rev, $n$은 줄 수). 근거: https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf . 이는 특정 선정 관행이며 무조건 시간 단축을 예측하기 위해 사용하는 물리 법칙이 아니다. 같은 자료의 기하적 이송 흔적 높이 $f_R=R-\sqrt{R^2-S^2/4}$, $f_S=f_R\sin\alpha$에서 $R$은 호브 반경(mm), $\alpha$는 압력각이다. 이는 단순 이송 흔적 기하 지표이며 치면의 실제 거칠기나 치형 등급을 대체하지 않는다.

### 3.4 근사의 실패 위치와 후퇴 규칙

| 실패 조건 | 무엇이 실패하는가 | 라이브러리 대응 | 문헌 근거 |
|---|---|---|---|
| 헬리컬 차동, 대각 이송, 플런지, 호브 축방향 시프트, 다른 창성 기구 | L0의 단일 축·상수비 시간식 | 실제 CNC 축 이력 사용, 복합 운동학 별도 어댑터; 지원하지 않는 방식은 not found/unsupported | https://doi.org/10.1016/j.cirp.2021.04.082 ; https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf |
| 비정상 진입·이탈, 다른 잔삭형상, 적층·간섭 | 일정 제거 단면 및 반복 위상 | CAD 잔삭 상태, 패스별 체적·접촉 테이블 | https://doi.org/10.1504/IJMR.2018.095376 |
| 작은 칩 두께/날끝 효과 | 고정 $k_c$ 또는 면적항만 | 날끝항 또는 별도 적합; $h$의 시험 범위 밖 계산을 외삽으로 표시 | https://www.researchgate.net/publication/323249465_Prediction_of_the_cutting_forces_in_gear_hobbing_and_the_wear_behavior_of_the_individual_hob_cutting_teeth ; https://www.sandvik.coromant.com/es-es/knowledge/materials/specific-cutting-force |
| 속도·경사각·재료/열처리·코팅·냉각 변경 | 고정 힘·에너지 계수 | 측정 조건별 계수 표; 공통 범위 밖 재검증 | https://doi.org/10.1080/00207547608956376 ; https://link.springer.com/article/10.1007/s10010-021-00531-5 |
| 마모·날 파손·런아웃 | 새 공구/균일 절삭날 가정 | 마모 상태 및 각 날 형상 이력, 상태별 데이터; 미확립 계수 not found | https://doi.org/10.1504/IJMR.2018.095376 ; https://doi.org/10.1007/s00170-015-7309-6 |
| 기계 진동/채터·백래시 | 정적 L2 피크·추력·축힘 | 직접 센서, 구조 동역학·FRF, 동적 보정 전 피크를 한계판정에 사용 금지 | https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; https://doi.org/10.1299/kikaic.64.2255 ; https://uwspace.uwaterloo.ca/items/61f4b2c1-8405-4696-9daf-243de26964c0 |
| 작은 정삭 부하·신호 잡음 | 힘 예측과 측정 비교의 상대오차 | 절대 N·m 오차, 기저잡음 기록, 정삭 별도 검증 | Azvar (2023) 저자 기관 초록 https://uwspace.uwaterloo.ca/items/61f4b2c1-8405-4696-9daf-243de26964c0 |
| 장비 과부하·가속도·급속행정·정지 | 일정속도 시간/전력 추정 | 실제 속도/이송 제한 및 시간 이력으로 계산, 한계 초과 시 승인 보류 | https://doi.org/10.21203/rs.3.rs-663069/v1 ; https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf |

Azvar (2023), University of Waterloo 박사논문 저장소 초록은 여러 외접 기어, 황삭·정삭의 힘 예측에서 RMS 오차 7–21%(황삭), 24–36%(정삭)를 보고한다. 초록에는 상대 RMS 정규화 분모의 상세 정의가 없고 본문 PDF 다운로드는 이번 조사에서 시간초과했다. 따라서 이 값을 본 보고서의 RMSE나 허용오차로 그대로 전용하지 않는다. https://uwspace.uwaterloo.ca/items/61f4b2c1-8405-4696-9daf-243de26964c0

모든 조건에 공통인 임계 칩 두께·경도·속도·진동 한계, 현장 파손 위험을 정량 보증하는 기준: not found. 운영 유효 범위는 시험한 재료/코팅/공구/치형/이송/속도/상태의 조합과 계수의 교정 범위로 기록한다. 범위를 벗어나면 시간만 계산 가능하거나 부하 미검증으로 표시한다.

## 4. (d) 공개 토크 파형 및 실제 가공 시간 데이터

### 4.1 직접 호빙 토크 파형 — Klocke et al. (2012)

Fritz Klocke, Christian Gorgels, Robert Schalaster, A. Stuckenberg(논문의 표기 F. Klocke, C. Gorgels, R. Schalaster, A. Stuckenberg), “An Innovative Way of Designing Gear Hobbing Processes”, Gear Technology, May 2012, 최초 발표 VDI International Conference on Gears, 2010. 공개 PDF: https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf

**원 데이터 위치:** Fig. 7, Comparison of calculated and measured torque: process example(인쇄 p.50 이후). 그림의 x축 호브 회전각 0–360°, y축 스핀들 토크 0–100 N·m. 실제 호빙 공작물과 측정곡선, 계산곡선이 동시에 공개되어 있다. 본 조사에서는 그림 원시 좌표나 정확한 평균/피크의 디지타이징을 수행하지 않았다.

| 조건 | 값 |
|---|---|
| 소재 | 16MnCr5N |
| 법선 모듈, 이 수, 치폭 | 2.5 mm, 42, 30 mm |
| 이끝 직경, 압력각, 나선각 | 116 mm, 20°, 20° |
| 호브 외경, 줄 수, 홈 수 | 80 mm, 2(우나선), 17 |
| 절삭속도, 이송, 깊이, 방식 | 120 m/min, 1.0 mm(그림의 $f_a$ 표시; 공작물 회전당인지 원 CNC 기록 필요), 6.725 mm, 클라임 |

계측: 공구와 공구축 주 베어링 사이의 다성분 동력계. 논문은 계산과 실측의 평균 수준은 유사하지만 실측 파형의 진폭은 더 크다고 설명하고, 17개 주피크와 두 줄 호브의 작은 추가 피크를 관측한다. 센서 모델/범위/대역폭/교정 불확도/정확한 원시 CSV/시작 위상 동기화 및 해당 축 위치: not found. 그림은 중요한 직접 토크 검증 후보이지만 완전한 정량 검증 데이터 세트는 아니다. 위 PDF Fig.7 및 인접 본문.

위의 명목 속도와 직경에서 $n_h=1000(120)/(\pi80)=477.46$ rpm, $T_h=0.12566$ s, $f_{gash}=135.28$ Hz가 계산된다. 이는 발표 조건으로부터의 계산이며 측정 주파수 스펙트럼은 아니다. 축 이송을 공작물 창성 회전당 1.0 mm로 가정하면 명목 $v_a\simeq22.74$ mm/min, 한 호브 회전 중 축이동 약 $2/42=0.04762$ mm이다. 실제 헬리컬 차동 및 시간기준을 원 CNC에서 확인해야 한다.

### 4.2 직접 호빙 토크의 수치 요약 — Duta et al. (2022)

Alina Duta, Ionut-Daniel Geonea, Dragos-Laurentiu Popa, Ludmila Sass (2022), “Influence of Contact Surfaces’ Impact on the Gear Profile during Hobbing Process”, Applied Sciences 12(16), 8027. https://doi.org/10.3390/app12168027 ; https://www.mdpi.com/2076-3417/12/16/8027

**원 데이터 위치:** Table 1(호브 조건), Table 2(변위), Table 3(실측 토크 요약 및 조화식), Fig.4(a)(시간에 따른 토크), Fig.4(b)(주파수 분석). 발행사 open 접근 시 429가 발생하였지만 색인된 원문 표·수식·본문을 확보했다.

| 조건/출력 | 발표 값 |
|---|---|
| 소재/기어 | 비열처리 C45, 30치, 전위 없음 |
| 호브 | 모듈 3.5 mm, 압력각 20°, 1줄, 외경 90 mm, 이높이 7.875 mm, 표의 공구 teeth no. 14 |
| 속도/이송 | 95 rpm, Table 2–3의 $v_f=4$ mm/min |
| 최대 실측 토크(Table 3) | 52.96 N·m |
| Table 3의 축약 조화식 | $M(t)=18.207+9.224\sin(0.233t)+4.955\sin(2.623t)$ N·m (원문 표기) |

계측: Vishay 스트레인 게이지의 브리지 구성 및 회전축 신호 전달, 취득 간격 $10^{-5}$ s(100 kHz에 해당하는 계산), 변환 기준 3000 mV=48.75 N·m. 시험별 토크 교정 불확도, ADC 분해능, 정확한 주파수 전달함수, CSV: not found. 취득 간격 및 변환 비율은 측정 정확도를 뜻하지 않는다. 원문 §2.2–3.1, Table 3, Fig.4.

**중요 데이터 불일치:** 조화식 상한을 계산하면 $18.207+9.224+4.955=32.386$ N·m로 표의 순간 최대 52.96 N·m를 재현하지 못한다. 이는 축약 조화식이 모든 동적 성분을 담지 않았거나 데이터 정의가 다를 가능성을 나타내며 이유는 not found. 식의 $t$에 대한 단위/위상은 원 그림 및 원 기록으로 재확인한다. 또한 본문은 $s=4$ mm를 사용하는 반면 Table 2–3은 4 mm/min으로 표기한다. 이를 임의로 4 mm/work-rev로 바꾸지 않는다. $D_h=90$ mm, 95 rpm이면 기하적으로 $v_c\simeq26.86$ m/min이며 본문 계산 25.56 m/min와 일치하지 않는다. 원문 계산/측정 입력의 차이 원인: not found. 따라서 이 데이터는 현재 수치 정합성 검사와 파형 형태 참고용이지 무조건적인 검증 정답이 아니다.

### 4.3 다른 실험 토크/힘 자료와 계측기 사양

| 연구 | 관측량/원자료 위치 | 제약·계측 불확도 |
|---|---|---|
| Azvar, Katz, Van Dorp & Erkorkmaz (2021), CIRP Annals 70(1), 95–98 | §5, Fig.6 장착; Liebherr LC500, Kistler 9123C 회전 동력계, Kalman 필터. 실제 힘 예측/계측 비교. https://doi.org/10.1016/j.cirp.2021.04.082 ; https://www.sciencedirect.com/science/article/pii/S0007850621001062 | 발행사 403으로 전체 그림 위치/수치표·호브 토크 원시 이력·시험 불확도 not found. 저자 기관 초록 https://uwaterloo.ca/precision-controls-laboratory/references/chip-geometry-and-cutting-force-prediction-gear-hobbing |
| Azvar (2023), University of Waterloo doctoral thesis | 논문 저장소에 Azvar_Milad.pdf 공개, 힘·탄성변형 시험 및 CNC 이력 연구. https://uwspace.uwaterloo.ca/items/61f4b2c1-8405-4696-9daf-243de26964c0 | PDF 다운로드 이번 조사에서 타임아웃, 구체적인 원 표/그림 번호 및 축 이력 not found |
| Troß, Brimmers & Bergs (2022), Forschung im Ingenieurwesen 86, 627–638 | Fig.8 실험 설계, Fig.9 실측/예측 최대 토크. Liebherr LC180에서 fly-cutting, Kistler RCD 9171A. https://link.springer.com/article/10.1007/s10010-021-00531-5 | 단일 호브 날의 유사 절삭 시험이며 실제 다날 전체 패스 토크가 아님. 힘 신호 간섭 때문에 토크만 비교. 원시 파형/교정 불확도 not found |
| Umezaki, Ariura & Chiu (1988), Journal of the Japan Society for Precision Engineering 54(1),132–138 | 특수 한 피치 치홈 폭의 공작물로 호브/공작물 3분력 산정. https://doi.org/10.2493/jjspe.54.132 ; https://www.jstage.jst.go.jp/article/jjspe1986/54/1/54_1_132/_article/-char/en | 단일 치홈 유사실험과 전체 부하 구분; 이번 조사에서 그림 번호·수치·교정 불확도 not found |
| Milner & Raafat (1976), International Journal of Production Research 14(5),569–581 | 피크 토크(제작 스트레인 게이지 동력계), 평균 전력(전력계), 속도·모듈·이송 등의 통계 연구. https://doi.org/10.1080/00207547608956376 | 공개 초록으로 제한; 원 표와 회귀계수·교정 불확도 not found |

Kistler 9123C 제조사 사용설명서 9123C_002-042e-09.10, §8.1 p.42는 토크 범위 ±200 N·m 및 선택 범위 ±20 N·m, 토크 역치 0.04 N·m 미만, 선형성 ±1% FSO 이하, 히스테리시스 1% FSO 이하, 회전수 최대 10,000 rpm을 제시한다. https://kistler.cdn.celum.cloud/SAPCommerce_Download_original/002-042e.pdf . 이 사양은 센서 단품의 제조사 명시 성능이고 Azvar 시험에서 사용한 실제 범위·교정·치구의 동역학·필터까지 포함한 불확도가 아니다. 실제 시험에서 FSO가 무엇으로 설정되었는지 not found. Klocke 또는 Duta의 장비에 이 사양을 소급 적용하지 않는다.

### 4.4 시간 및 에너지 — Soares et al. (2021)

Luiz Arthur Paluch Soares, Alessandro Silveira Firmino, José Augusto de Oliveira, Diogo Aparecido Lopes Silva, Yovana María Barrera Saavedra, Virgínia Aparecida da Silva Moris (2021), “Comparative LCA of Automotive Gear Hobbing Processes with Flood Lubrication and MQL”, International Journal of Advanced Manufacturing Technology. 출판본 DOI https://doi.org/10.1007/s00170-021-08331-5 ; 원고 DOI https://doi.org/10.21203/rs.3.rs-663069/v1 ; 공개 38쪽 PDF https://assets-eu.researchsquare.com/files/rs-663069/v1/e87e914b-d2d0-47dc-b7ae-5278cc77792f.pdf?c=1637049815

**원 표/그림 위치:** 공개 원고 §3.2–3.3, §4.1.1–4.1.2; Fig.7, PDF p.32/38, 상태별 순서·시간 표; Fig.8, 같은 부근의 시간별 전력; Fig.9, p.33/38 조건별 Processing 에너지.

조건: 브라질 자동차 부품 공장, Samputensili S300(2011), Siemens Sinumerik, 모듈 4.5 mm, 32치, 기어 질량 14 kg, 다줄 인벌류트 호브(정확한 줄 수 not found). 원고 Fig.9 기준 470 rpm, 2.3 mm/worktable rev. 황삭/정삭별 RPM·이송·실제 축 거리·치폭·호브 직경·절입이 모두 갖추어진 개별 패스 입력 이력은 not found.

| 시간구간 (s) | 단계 | 시간 (s) |
|---|---|---:|
| 0–1 | 준비 | 1 |
| 1–5 | 이동/회전 준비 | 4 |
| 5–135 | 황삭 | 130 |
| 135–140 | 재위치/회전 조정 | 5 |
| 140–175 | 정삭 | 35 |
| 175–195 | 복귀 및 로봇 교환 | 20 |
| 195–200 | 준비 | 5 |
| 합계 | 전체 사이클 | 200 |

표로부터 실제 Processing 합 165 s(82.5%), Warm-up 합 29 s(14.5%), Ready 합 6 s(3.0%)를 확인한다. 위 값은 같은 기어 1개당 두 패스의 결과이며 200 s를 단일 호빙 패스 시간으로 사용하지 않는다. 시간시험 연속 5회; 각 시행의 개별 원시 기록·표준편차·시간계 종류/교정 불확도 not found. 전력은 기계 전기 패널의 Fluke 435로 5 s 간격으로 측정, 기준 설정에서 5회 및 추가 속도/이송 설정 시험을 진행. Fig.8은 5초 간격에 해당하는 전력 이력이므로 호브 홈별 피크 토크 검증 자료가 아니다.

Fluke 433/434/435 서비스 매뉴얼 §2.2 p.2-9에는 435의 유효전력/에너지 정확도 ±1% ±10 counts가 조건부로 명시되어 있다. https://assets.fluke.com/manuals/433_434_smeng0000.pdf . 분해능은 스케일 설정에 따라 달라지며 실제 전류 프로브/설치/환경·교정 이력 및 전체 실험의 확장 불확도는 not found. 이를 165 s 또는 200 s의 시간 측정 불확도로 사용하는 것은 오류이다.

### 4.5 고속 건식 산업 사례 — MHI (2006)

Masakazu Nabekura, Yukihisa Nishimura, Yoshikoto Yanase, Michiaki Hashitani, Masakatsu Fujita, Masanobu Misaki (2006), “Gear Cutting and Grinding Machines and Precision Cutting Tools Developed for Gear Manufacturing for Automobile Transmissions”, Mitsubishi Heavy Industries Technical Review 43(3), Sep. 2006. 공개 PDF: https://www.mhi.com/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e433/e433041.pdf

**원 데이터 위치:** §4.1, Fig.8 Actual processing data, 인쇄 p.4. 다른 조건의 Fig.9에도 사이클 예가 있다.

| 변수 | Fig.8 실제 가공 자료 |
|---|---|
| 기계 | GE15A |
| 기어 | 모듈 1.4, 34치, 치폭 25 mm, 압력각 17.5°, 헬릭스 22.5° RH |
| 공구 | 솔리드 호브, 외경 58 mm, 4줄, 16홈, Super Dry II 코팅 |
| 운전 | 클라임, 1370 rpm, 250 m/min, 축방향 이송 2.0 mm/rev |
| 보고 사이클 | 14.3 s |
| Fig.9의 다른 사례 | 모듈 2.5, 35치, 치폭 25 mm, 사이클 35 s |

이는 제조사 기술보고서의 실제 가공 자료이며, CNC 타임스탬프, 세부 이송 궤적, 절입, 실제 진입·오버런 길이, 기어 교환 포함 여부, 시간계 분해능·반복성 및 불확도는 not found.

명목 계산(정확한 분모 정의 및 차동 회전의 독립 확인 전 근사): $n_{g,gen}=1370\cdot4/34=161.176$ rpm; $v_a=322.353$ mm/min; 치폭만 통과하는 시간 $60\cdot25/322.353=4.653$ s. 14.3 s와의 차이는 약 9.65 s이나, 이를 접근/오버런 또는 비절삭시간으로 임의 배정할 수 없다. 전체 14.3 s를 축방향 절삭 이송이라고 가정하여 역산한 76.83 mm는 실측 이동거리와 다르며 계수 보정에 쓰지 않는다. 본 계산은 운동학적 하한 성격의 스크리닝으로만 사용한다.

### 4.6 데이터 공개 수준 요약

공개 그림은 논문의 주장 및 정성 비교의 재현에 유용하지만 원시 샘플 파일, 교정성적, 동일 시각의 실제 CNC 설정, 시편 형상, 공구 마모와 함께 배포된 자료의 수준과 다르다. 이번 조사에서 다음 항목은 not found: (1) Klocke 또는 Duta의 전체 원시 토크 CSV, (2) 시간과 토크를 동일 패스의 동기화된 원시 입력 및 계측 불확도까지 포함하여 공개한 데이터, (3) 모든 재료에 독립 검증된 계수 라이브러리. 공개 그림의 디지타이징은 원시 샘플이 아니라 그림에서 추출한 대체 데이터라는 표기를 붙여 별도 관리한다. 근거: 위 §4 각 출처의 열람 범위; 측정 불확도 개념은 JCGM 100:2008, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

## 5. (e) Held-out 검증 계획 — 입력 이력·관측량·오차·허용오차의 사전 고정

### 5.1 모델 검증과 공개 벤치마크의 구분

이번 보고서를 작성하는 과정에서 이미 공개 논문의 관측값 및 그래프 특징을 읽었으므로 그 자료는 연구자에게 완전히 블라인드된 검증은 아니다. 그러나 구현팀은 그 관측값을 계수 적합에 쓰지 않고 독립 시험으로 예약할 수 있다. 진정한 held-out은 새 패스의 출력 파일을 검증 담당자가 봉인하고 개발자는 CNC·소재·공구 입력만 받은 상태에서 예측 파일을 고정해야 한다. 다음 계획은 실행 전 등록 제안이며, 본 조사에서 실험·독립 검증을 수행하거나 합격한 것은 아니다.

검증 단위는 작업물/패스 전체이다. 같은 작업물의 연속 위상점을 무작위로 train/test 분할하지 않는다. L1 계수는 별도 제거체적/순절삭 에너지 데이터에서, L2 계수는 별도 절삭시험에서 결정한다. 계수 세트·형상 테이블·센서 전처리·오차 기준을 검증 전 해시와 버전으로 고정한다.

### 5.2 공개 자료로 수행 가능한 후보 A — Fig.7 한 회전 토크

대상: Klocke et al. (2012), Fig.7. 출처 https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf . 입력 이력은 공개 조건을 기반으로 아래처럼 정의한다.

| 항목 | 고정 입력/검증 상태 |
|---|---|
| 소재/형상 | 16MnCr5N; $m_n=2.5$ mm, $z=42$, $b=30$ mm, $d_a=116$ mm, $\beta=20°$, $\alpha_n=20°$ |
| 공구/절입 | $D_h=80$ mm, 2줄 우나선, 17홈, 절입 6.725 mm, 클라임 |
| 명목 운전 | $v_c=120$ m/min 고정, $n_h=477.46$ rpm 계산, $f_a=1.0$ mm/rev 가정(원문 표시 1.0 mm, 실제 분모 확인 필요) |
| 시간/위상 | 한 회전 0–0.12566 s, $\phi(t)=2\pi t/T_h$; 실제 회전속도와 위상 기준 not found |
| 기타 필수 | 공구 상세 형상, 코팅, 나선각/설치각, 경도, 마모, 당시 축 위치와 미제거 소재, 무부하 토크, 교정 불확도: not found |
| 독립 계수 | 동일 16MnCr5N/호브 조합으로 별도 직교/유사 절삭 시험에서 구한 계수. 34CrNiMo6 계수를 사용하여 맞춘 뒤 독립 검증이라 부르지 않는다. |
| 예측량 | N·m 단위의 한 회전 평균 토크와 위상별 토크, 정적 피크는 보조 보고 |
| 결과 | 아직 미실행, 필요한 입력 및 원시 관측 불충분; 정량 합격 보류 |

공개 곡선을 디지타이즈하게 되면 다음 절차를 등록한다. x축·y축 눈금으로 좌표 교정; 0°~360°의 측정 곡선만 추출; 같은 위상 격자에서 두 작업자가 독립 추출하여 좌표 불확도를 추정; 예측곡선과 비교하기 전 정렬 방식 고정; 동적 파형의 위상 최적화 금지(실측 엔코더 시작각이 없으면 평균만 주 판정). Fig.7의 공개 그림에 근거하되 실험 계측 불확도 not found인 점을 유지한다. 절대 오차 예산을 닫을 수 없는 경우 합격이 아니라 참고 비교로 기록한다.

### 5.3 공개 시간 검증 후보 B — Fig.7/8의 두 종류 시간

Soares et al. (2021) Fig.7은 황삭·정삭 시간 관측을 제공하고, MHI (2006) Fig.8은 전체 사이클 예를 제공한다. https://doi.org/10.21203/rs.3.rs-663069/v1 ; https://www.mhi.com/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e433/e433041.pdf

| 케이스 | 입력 이력 | 독립 관측량 | 검증 가능 수준 |
|---|---|---|---|
| Soares | 32치, 모듈 4.5, 기준 470 rpm·2.3 mm/work rev; 황삭/정삭 실제 속도·이송·축 길이·호브 줄 수 not found | 황삭 130 s, 정삭 35 s, 전체 200 s | 상태모델 이벤트 재현·경계 검증. 130/35를 입력에 넣으면 시간 예측 검증이 아니다. 독립 패스시간 비교에 필요한 입력 부족. |
| MHI | Fig.8의 조건, 명목 일정 1370 rpm 및 2.0 mm/rev; 가속/실제 스트로크·보조시간 not found | 14.3 s/사이클 | 4.653 s 치폭 통과 근사 등 물리 일관성 검사. 전체 사이클 수치 정합 독립 검증에는 불충분. |

공개 값으로 스트로크를 역산하여 계산 모델을 맞춘 다음 같은 값에 재검증하면 안 된다. 위 두 후보는 외부 자료로부터 테스트의 경계 및 기대 규모를 확인하는 자료이고, 완전한 검증 세트를 대체하지 않는다.

### 5.4 완전 독립 검증 후보 C — 현장 봉인 프로토콜

실제로 실행 가능한 시험 프로토콜(수치는 실험 설계용 예시로서 문헌에서 검증된 설정이나 권장 가공조건이 아님). 현장 책임자가 안전한 공구조건으로 바꾸어 사전에 동결한다. 일정 속도와 이송 식의 산술 검증부터 하기 위해 스퍼 기어로 제한한다.

| 변수/이력 | 제안 예시 |
|---|---|
| 기어 | 34CrNiMo6, $m_n=2.5$ mm, $z=40$, $b=25$ mm, $\beta=0$; 치끝/치근 실제 CAD, 소재 경도 기록 |
| 공구 | 외경 80 mm, 1줄, 12홈(가상의 시험 설계 값; 현장 공구 성적서로 대체), 코팅·경사각·공구 시프트 기록 |
| 경로 | 사전에 측정한 절삭 이송 시작 $q=0$, 종료 $L=50$ mm(예시 값, 실제 경로 계획과 간섭 확인 후 고정) |
| 운전 이력 | $n_h=400$ rpm, $f_a=1.5$ mm/work-rev 일정. 구간 내에서 가감속 없음; 이외 구간은 독립 로그로 기록. |
| 계수 | 해당 재료/공구·속도(명목 $v_c=\pi80\cdot400/1000=100.53$ m/min)의 독립 절삭시험 값; 본문 200 m/min 점값과 다름 |
| 목표 관측량 | 패스 시간(초), 전후 제거 체적(mm³), 축 평균 절삭 토크(N·m), 순절삭 에너지(J), 보조 전력 포함 전체 사이클 에너지(kWh) |
| 파형 | 토크·호브각·공작물각·이송 위치·전력 동기 로그; 충분한 측정 대역폭/샘플링 및 필터, 동일 상태의 무부하 측정 |

위 예시의 L0 사전 계산은 $n_g=400/40=10$ rpm, $v_a=15$ mm/min, $T_{pass}=200$ s이며 $f_{gash}=12(400)/60=80$ Hz, 호브 회전 주기는 0.15 s이다. 이는 **합성 입력에 대한 분석 해**로 단위·시간 적분·이벤트·회귀 테스트에 적합하지만 실제 장비에서 검증한 값은 아니다. $V_R(q)$를 CAD에서 독립 생성하고 L1/L2의 평균 토크 및 에너지는 독립 계수 확보 후 산출한다. 검증 실측 토크: not found, 현장 시험 미실행. 다른 세 번째 운전 이력(피드 변화, 새 공구/마모 공구 또는 헬리컬)은 기본 패스 합격 후 별도 검증 대상으로 제안한다.

### 5.5 오차 정의, 단위, 분모

독립 관측 $y_i$, 사전 고정한 예측 $\hat y_i$, 동일 비교 시각/각도에서 잔차 $e_i=\hat y_i-y_i$. 관측량별 단위: 시간 s, 토크 N·m, 체적 mm³, 에너지 J 또는 kWh(혼용 금지). $N$은 유효한 동일 격자 샘플 수 또는 독립 패스 수로, 해당 비교가 무엇인지 명시한다.

$$\mathrm{Bias}=\frac{1}{N}\sum_i e_i,\quad \mathrm{MAE}=\frac1N\sum_i|e_i|,\quad \mathrm{RMSE}=\sqrt{\frac1N\sum_i e_i^2}.$$

$$\mathrm{nRMSE}_{ref} = 100\,\mathrm{RMSE}/Y_{ref}\ [\%].$$

$Y_{ref}>0$는 사전 지정한 관측량의 특성 기준값(예: 공정 계획용 기준 토크 또는 센서 유효 범위 내 고정 참조 토크)이며, 데이터 읽은 후 편리한 분모로 바꾸지 않는다. 시간 평균의 비균등 격자에서는 동일 시간 가중치 $\Delta t_i$를 적용한다. 관측이 거의 0인 경우 점별 백분율 오차(MAPE)는 사용하지 않고 절대 오차를 유지한다.

각 패스의 평균 토크 오차 $e_{\bar M}=\bar M_{\mathrm{pred}}-\bar M_{\mathrm{obs}}$, 피크 오차 $e_{peak}=M_{peak,pred}-M_{peak,obs}$, 절삭시간 오차 $e_T=T_{pred}-T_{obs}$, 에너지 오차 $e_E=E_{pred}-E_{obs}$를 기록한다. 피크의 정의(최댓값/절댓값 최대, 동일 대역폭)와 평균의 경계(가공 전체/정상 구간/한 회전)를 사전 등록한다. 정적 L2 모델의 파형과 실제 구조 동적 파형의 비교 결과는 별도 항목이며 평균 합격이 피크 합격을 의미하지 않는다. Klocke et al. (2012), Fig.7, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf

### 5.6 허용오차를 결과 보기 전에 정하는 방법

측정과 예측에 대한 불확도를 구별한다. JCGM 100:2008의 불확도 전파 원리를 사용한다. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

입력 벡터 $\mathbf x$, 공분산 $\Sigma_x$, 예측 함수 $f$, 민감도 $\mathbf J=\partial f/\partial\mathbf x$일 때 선형화된 예측 입력 불확도:

$$u_{pred,input}^2=\mathbf J\Sigma_x\mathbf J^\mathsf T.$$

예를 들어 독립적인 $L,n_h,f_a$의 불확도(스퍼, 정확한 정수 $z,s$):

$$\left(\frac{u_T}{T}\right)^2\simeq\left(\frac{u_L}{L}\right)^2+\left(\frac{u_n}{n_h}\right)^2+\left(\frac{u_f}{f_a}\right)^2.$$

동일 엔코더로 구한 이송·속도 등은 상관될 수 있으므로 공분산을 반영한다. 숫자 $z,s$가 잘못 입력된 문제는 단순 연속 확률 오차가 아니라 입력 검증 실패로 처리한다.

합성 표준 불확도(서로 독립인 경우의 제안):

$$u_{val}^2=u_{obs}^2+u_{pred,input}^2+u_{num}^2+u_{param}^2+u_{digit}^2.$$

$u_{obs}$는 교정·반복성·오프셋·필터 등을 포함한 관측 표준 불확도, $u_{num}$은 이산화·테이블 보간 오차 예산, $u_{param}$은 별도 적합의 계수 불확도, $u_{digit}$는 공개 그래프에서의 디지타이징 불확도(원시 파일이면 0). 상관 있으면 공분산 항을 더한다. 미지 구조 모델 오차를 임의로 큰 불확도로 설정해서 합격시켜서는 안 된다. 확장 불확도 $U=k u_{val}$에서 $k$는 지정한 포함 확률, 분포 및 유효 자유도에 맞춰 선택한다. 예시 $k=2$를 자동 보장으로 간주하지 않는다.

시간 허용오차 $\tau_T$는 생산능력 판단에 허용되는 최대 오차에서 결정한다. 예컨대 공장 계획 담당자가 패스 시간의 5% 오차까지 허용하고 사전 참조시간이 합성 예제의 200 s라면 $\tau_T=10$ s이다. 이 5%는 설명용 설계 제안이지 표준 또는 연구 결과가 아니다. 실제 부하 허용오차 $\tau_M$는 장비 정격과 경보 여유, 에너지 허용오차 $\tau_E$는 비용/전력 계획의 허용 손실로 역산한다. 피크 과부하 안전 판정은 해당 기계의 동적 실측 및 정격과 별도 안전 기준이 확보되기 전 금지한다. 보편 표준 호빙 시간/토크 예측 허용오차: not found.

사전 등록 판정 계약(보수적 가드밴드 예시): 각 주 관측량 $j$에 대해 $|e_j|+U_j\le\tau_j$이면 합격, $|e_j|-U_j>\tau_j$이면 불합격, 그 사이면 판정 보류. $U_j$ 또는 $\tau_j$가 확보되지 않았으면 not found/판정 보류이다. 파형 RMSE 등 비선형 통계에는 해당 통계량 자체의 불확도를 반복 실험/적절한 전파 방법으로 산정한다. 이 판정 규칙은 본 프로젝트를 위한 제안이며 JCGM이 특정 호빙 허용오차를 규정한 것이 아니다.

등록 파일에는 다음을 포함한다: 케이스 ID/소재 및 공구 로트, CAD와 CNC 이력 해시, 전처리·계수·엔진 버전, 측정 구간·정렬 규칙·샘플 수/분모, 단위, 주/보조 관측량과 $\tau,U$ 산정 규칙, 출력 봉인 시각, 합격/실패/판정 보류 조건. 공개 자료에는 관측을 이미 읽었다는 한계를 명시하고, 현장 시험은 검증 데이터 관리자가 분리한다.

## 6. 공통 물리 엔진과 공정 라이브러리에 넣을 인터페이스 제안

다음은 구현 권고이며 외부 표준 API가 아니다. 공정 입력과 상태, 관측 및 계수의 근거를 분리한다. 단위는 내부에서 명시적으로 변환한다.

| 엔티티 | 필수 항목 |
|---|---|
| gearGeometry | normalModule_mm, toothCount, faceWidth_mm, referenceDiameter_mm, tipDiameter_mm, rootDiameter_mm, helixAngle_rad, helixHand, pressureAngle_rad, profileShift, blankCAD, targetCAD |
| hobGeometry | outerDiameter_mm, pitchDiameter_mm, starts, gashes, leadAngle_rad, coating, toolMaterial, rakeAngle_rad, edgeRadius_mm, wearState |
| passRecipe | passId, axialFeedValue, axialFeedDenominator, speed_rpm 또는 cuttingSpeed_m_min, radialDepth_mm, approach_mm, overrun_mm, actualAxisHistory, cutDirection, lubrication |
| material | grade, hardnessValue, hardnessScale, lotId, density_kg_m3 |
| coefficientSet | material/tool/state/speed/chipThickness envelope, modelType, K와 단위, covariance, calibrationDatasetId, sourceURL, fitMethod |
| state | time_s, phase_h_rad, phase_g_rad, axialPosition_mm, passProgress_mm, removedVolume_mm3, remainingStockRef, energy_J, machineState, toolWearRef |
| observation | passTime_s, cycleTime_s, chipVolume_mm3, meanTorque_Nm, rmsTorque_Nm, staticPeakTorque_Nm, dynamicPeakTorque_Nm, electricalEnergy_kWh, qualityStatus, uncertainty, reference |
| modelStatus | kinematicsValidated, loadCalibrationStatus, heldOutStatus, outsideEnvelope, unsupportedReason |

상태를 저장/복원하는 경우 제거체적, 이전 칩으로 변경된 재료 형상, 호브 및 기어 위상, 공구 시프트, 누적 에너지를 함께 보존한다. L2의 테이블을 교체할 때는 이전 형상과 계수 버전의 호환성을 확인한다. 부분 틱에서 종료되는 패스를 강제로 다음 공장 틱까지 지연시키지 않으며 상태 전환 구간을 정해 정확히 에너지를 집계한다. 시간과 부하를 분리한 구조 근거: Endoy (1989), https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; Azvar et al. (2021), https://doi.org/10.1016/j.cirp.2021.04.082 ; Soares et al. (2021), https://doi.org/10.21203/rs.3.rs-663069/v1

최소 구현 순서:

1. L0 운동학, 길이 경계, 실제 축 시간 이력 입력, 단위 검증, 정확한 부분틱 완료, 패스·사이클 분리.
2. CAD/전후 질량 기반 제거 체적 및 보존 검증. L1 평균 동력과 토크는 독립 $u_c$가 존재하는 경우만 수치 출력; 없으면 not found 또는 명시적으로 데모값.
3. 장비 기준 전력/부가 전력 및 실제 계측 전력의 일치 시험.
4. CAD 미절삭 칩/절삭날 요소 테이블을 L2로 연결, 보정 범위·위상 평균/정적 피크 분리.
5. 신규 전체 패스 봉인 검증; 정삭·마모·헬리컬 등 범위 확장은 각 조건에서 다시 검증한다.

필수 단위 테스트(제안): 스퍼의 상수 입력에서 폐형 시간 해와 일치; $f_a$의 분모 검증; $s$와 $g$ 교환 오류 탐지; 공구·이송 정지 시 진척 정지; 진입/이탈에서 체적 및 에너지 수지; $V_R$ 비감소와 최종 목표 일치; 저장 복원 시 동일 결과; 예측 구간이 하나의 공장 틱보다 짧은 경우 정확한 완료; 무접촉에서 절삭력 0; 다단 가공에서 이전 절삭체적 중복 금지. 이는 구현 정확성 확인으로 외부 실험 정확성 증명은 아니다.

## 7. 근거 문헌 및 검토 한계

표준·권위 자료: ISO 21771-1:2024(기하), https://www.iso.org/standard/84949.html ; ISO 4468:2020(호브 정확도), https://www.iso.org/standard/75592.html ; ISO 1328-1:2013(기어 치면 허용편차), https://www.iso.org/standard/45309.html ; JCGM 100:2008(불확도), https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; Mitsubishi Materials C004G-H, https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf . ISO 전체 유료 표준의 허용오차표를 본 보고서에서 검증하거나 재현하지 않았다.

핵심 1차 연구 및 기술보고: Endoy (1989), Gear Technology, https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; Ohtubo (1989), JSME Series C 55(511), https://doi.org/10.1299/kikaic.55.818 및 https://doi.org/10.1299/kikaic.55.820 ; Milner & Raafat (1976), IJPR 14(5), https://doi.org/10.1080/00207547608956376 ; Umezaki & Ariura (1998), JSME Series C 64(622), https://doi.org/10.1299/kikaic.64.2255 ; Svahn et al. (2016), IJAMT 82, https://doi.org/10.1007/s00170-015-7309-6 ; Svahn et al. (2018), IJMR 13(4), https://doi.org/10.1504/IJMR.2018.095376 ; Klocke et al. (2012), Gear Technology, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; Azvar et al. (2021), CIRP Annals 70(1), https://doi.org/10.1016/j.cirp.2021.04.082 ; Azvar (2023), University of Waterloo thesis, https://uwspace.uwaterloo.ca/items/61f4b2c1-8405-4696-9daf-243de26964c0 ; Troß et al. (2022), Forschung im Ingenieurwesen 86, https://doi.org/10.1007/s10010-021-00531-5 ; Duta et al. (2022), Applied Sciences 12, https://doi.org/10.3390/app12168027 ; Soares et al. (2021), IJAMT, https://doi.org/10.1007/s00170-021-08331-5 ; Nabekura et al. (2006), MHI Technical Review 43(3), https://www.mhi.com/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e433/e433041.pdf .

참고로 Sabkhi, Pelaingre, Barlier, Moufki & Nouari (2015), Procedia CIRP 31, 411–416, https://doi.org/10.1016/j.procir.2015.03.041 은 CAD 칩과 2D 수치모델로 얻은 힘 계수를 결합한 연구이며 독립 실측 계수와 구분했다. 전체 본문은 발행사 403으로 접근하지 못했으므로 수치계수 채택에 사용하지 않았다.

최종 결론은 **채택: 축방향 창성 시간과 체적 수지 / 조건부 채택: 평균 에너지 및 절삭날별 준정적 힘 구조 / 검증 보류: 재료별 보편 계수, 동적 피크 및 전체 사이클·토크 정확도**이다. 이 조사에서는 공개 자료의 원시 CSV를 확보·실행하거나 실제 호빙 기계를 계측하지 않았다. 임의로 정한 합성 시험 조건과 허용오차 예시는 실험 근거와 구별했으며, 보편 범위나 불확도를 추정 수치로 채우지 않았다.

## 8. 권고–근거 URL 매핑 (최종 표)

| 권고 ID | 구현/판정 | 근거의 수준과 출처 URL |
|---|---|---|
| R01 | 기어 기하에서 법선/정면 모듈·기준 원 직경·이 수 구분 | ISO 21771-1:2024, https://www.iso.org/standard/84949.html ; https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-21771-1-2024-en.html |
| R02 | 호브 줄 수·홈 수·외경·정확도 분리 | ISO 4468:2020, https://www.iso.org/standard/75592.html ; 제조사 Fig.8, https://www.mhi.com/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e433/e433041.pdf |
| R03 | $T=60zL/(s n_h f_a)$와 진입/오버런 포함, 실제 이송 분모 확인 | Endoy (1989), 식 (1)–(7), https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; Mitsubishi Materials 식 (3), https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf |
| R04 | 헬리컬 차동 및 변속은 실제 CNC 이력, 복잡 경로 별도 모델 | Azvar et al. (2021), https://doi.org/10.1016/j.cirp.2021.04.082 ; Azvar (2023), https://uwspace.uwaterloo.ca/items/61f4b2c1-8405-4696-9daf-243de26964c0 |
| R05 | 패스와 사이클, 황삭과 정삭 분리 | Endoy (1989), https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; Soares et al. (2021), Fig.7, https://doi.org/10.21203/rs.3.rs-663069/v1 |
| R06 | CAD 잔삭체적과 질량 수지, 평균 $P=u_c Q$ | Ohtubo (1989), https://doi.org/10.1299/kikaic.55.818 ; https://doi.org/10.1299/kikaic.55.820 ; Soares et al. (2021), https://doi.org/10.1007/s00170-021-08331-5 |
| R07 | 비절삭에너지 일정 가정의 속도 독립성은 보편 법칙 아님 | Milner & Raafat (1976), https://doi.org/10.1080/00207547608956376 ; Troß et al. (2022), https://link.springer.com/article/10.1007/s10010-021-00531-5 |
| R08 | 개별 칩 단면 및 날끝 길이로 절삭력 합산, 접촉 시에만 적용 | Svahn et al. (2018), 식 (9), https://www.researchgate.net/publication/323249465_Prediction_of_the_cutting_forces_in_gear_hobbing_and_the_wear_behavior_of_the_individual_hob_cutting_teeth ; Azvar et al. (2021), https://doi.org/10.1016/j.cirp.2021.04.082 |
| R09 | 34CrNiMo6의 발표 계수는 200 m/min 조건부 점값으로만 등록 | Svahn et al. (2018), Table 2, https://doi.org/10.1504/IJMR.2018.095376 ; 공개 사본 https://www.researchgate.net/publication/323249465_Prediction_of_the_cutting_forces_in_gear_hobbing_and_the_wear_behavior_of_the_individual_hob_cutting_teeth ; 원 계수 연구 Svahn et al. (2016), https://doi.org/10.1007/s00170-015-7309-6 |
| R10 | 조건별 독립 직교/간헐 절삭시험, 속도·칩두께·재료 층화 | Klocke et al. (2012), https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; Umezaki & Ariura (1998), https://doi.org/10.1299/kikaic.64.2255 ; Troß et al. (2022), https://link.springer.com/article/10.1007/s10010-021-00531-5 |
| R11 | 일반 추천 이송·속도는 스크리닝에 한정하고 외삽 표시 | Mitsubishi Materials §2-6, https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf ; Troß et al. (2022), https://link.springer.com/article/10.1007/s10010-021-00531-5 |
| R12 | 호브 위상 적분, 공장 틱과 간헐 부하 분리, 평균과 피크 별도 | Klocke et al. (2012), Fig.7, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; Svahn et al. (2018), https://doi.org/10.1504/IJMR.2018.095376 |
| R13 | 기계 전체 전력과 순절삭동력 분리, 전력·시간 경계 계측 | Soares et al. (2021), Fig.6–9, https://assets-eu.researchsquare.com/files/rs-663069/v1/e87e914b-d2d0-47dc-b7ae-5278cc77792f.pdf?c=1637049815 ; Fluke 435 사양 https://assets.fluke.com/manuals/433_434_smeng0000.pdf |
| R14 | 공개 실측 파형 후보 예약, 평균 중심 및 동적 진폭 검증 보류 | Klocke et al. (2012), Fig.7, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; Duta et al. (2022), Table 3/Fig.4, https://www.mdpi.com/2076-3417/12/16/8027 |
| R15 | 계측기 사양과 시험별 불확도 구분, 교정성적 미확보 시 not found | Kistler 9123C §8.1, https://kistler.cdn.celum.cloud/SAPCommerce_Download_original/002-042e.pdf ; JCGM 100:2008, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
| R16 | 외부 시간 관측의 경계 확인, 공개값으로 누락 입력 역보정 금지 | Soares et al. (2021), Fig.7, https://doi.org/10.21203/rs.3.rs-663069/v1 ; MHI (2006), Fig.8–9, https://www.mhi.com/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e433/e433041.pdf |
| R17 | 기어 치면 합격과 가공 완료·부하 모델 정확도 분리 | ISO 1328-1:2013, https://www.iso.org/standard/45309.html ; Azvar (2023), https://uwspace.uwaterloo.ca/items/61f4b2c1-8405-4696-9daf-243de26964c0 |
| R18 | 독립 입력 이력, 오차 단위·분모, 불확도 예산과 용도별 허용오차 사전 고정 | JCGM 100:2008, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; 실측 비교 사례 https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; https://link.springer.com/article/10.1007/s10010-021-00531-5 (봉인·가드밴드는 본 보고서 제안) |
| R19 | 최종 승인 전 동적 피크/정삭/마모·기계 강성 별도 검증 | Klocke et al. (2012), https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; Azvar (2023), https://uwspace.uwaterloo.ca/items/61f4b2c1-8405-4696-9daf-243de26964c0 ; Svahn et al. (2018), https://doi.org/10.1504/IJMR.2018.095376 |
