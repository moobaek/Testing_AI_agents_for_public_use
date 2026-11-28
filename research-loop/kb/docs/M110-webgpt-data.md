---
id: M110-webgpt-data
question_id: M110
domain: manufacturing-processes
source: webgpt-data
title: 기어 호빙의 절삭 시간과 칩 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — GEAR_HOBBING 행의 공정 모델·실측 연결 한계
---
# M110 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M110 추가 연구 보고서 — 기어 호빙의 시간·부하 모델을 위한 재사용 가능한 검증 자산

조사일: 2026-11-29. 대상: TAKT 제조 공정 라이브러리 및 공통 물리 엔진. 관점: 공개 데이터, 벤치마크 인스턴스, 코드, 재현 패키지, 경진대회. 기존 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M110/webgpt.md (master, 읽은 blob SHA da0453516f3e5d8a7d9bd1bbccfdfcf4c8482b1e)를 읽고 그곳의 일반 이론·ISO 표준 설명을 되풀이하기보다 새 자산 및 기존 자료의 실제 재사용 등급을 조사했다. Deep Research 미사용. 검색 범위는 영어 gear hobbing data/torque/cutting time/benchmark/open source, 독일어 Wälzfräsen Messdaten, 중국어 滚齿加工 数据集 切削力, 공개 논문·대학/국가 데이터 저장소·GitHub·PHM 경진대회였다.

## 0. 결론 및 근거 등급

**결론: 호빙 모듈 하나를 검증하는 단일 공개 골드 데이터셋을 기다리기보다, 기하·시간·절삭계수·관측계·실제 가공의 다섯 검증 층을 각각 확보해야 한다.** 새로 찾은 자산 중 즉시 읽을 수 있는 가장 직접적인 수치 근거는 Winkel의 산업 시간 사례, Stachurski 등의 호빙 절삭력 그림, Dong 등의 공구 수명별 토크 비교, Klocke 등의 전력/모사 토크 동기화 비교이다. 코드는 pygear/pygear3 및 Gear_Modeller, 원시 데이터 형태의 간접 실측은 Klippel 등의 직교절삭 시험, NIST 밀링 계측 실험 및 PHM 2010이다. 중국에는 실제 양산 호빙의 공개 공유 등록 자료가 두 종류 있으나 원시 파일과 이용허가 세부를 확인하지 못했다. 출처: https://ik.imagekit.io/agmamedia/gt/issues/0310x/winkel.pdf ; https://doi.org/10.17531/ein.2016.1.16 ; https://doi.org/10.1007/s00170-016-8400-3 ; https://doi.org/10.1016/j.promfg.2017.11.016 ; https://github.com/enomado/pygear3 ; https://github.com/RichardEuler/Gear_Modeller ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; https://catalog.data.gov/dataset/cutting-force-monitoring-experiment-01 ; https://phmsociety.org/phm_competition/2010-phm-society-conference-data-challenge/ ; https://www.nbsdc.cn/general/dataSetHome?searchKey=%E6%89%B9%E9%87%8F%E5%8C%96%E5%8A%A0%E5%B7%A5

| 등급(본 보고서 제안) | 판정 조건 | 이번 조사 결과 |
|---|---|---|
| E4 독립 실측 완전셋 | 전체 실제 축 이력, 형상, 절삭계수의 독립 보정, 교정된 토크/시간/제거량, 반복 및 허가 | 호빙 1회 패스에 대해 not found |
| E3 부분 실측 파일 | 실제 공정 파일이나 표에 측정값이 있고 비교할 분모가 정의됨 | 직교절삭/밀링의 재사용 파일 후보; 호빙 직접 파일은 중국 목록까지 확인, 내용 미검증 |
| E2 출판 그림·표 | 저자 측정 또는 산업 사례, 위치를 명시, 원시 파형과 구분 | 호빙 토크, 힘, 시간에 여러 건 |
| E1 계산·코드 | 분석해, 공개 형상 코드, 가상 신호, 단위·보존·회귀 시험 | 기하와 수치 검증 가능, 현실 정확도 아님 |
| E0 비공개 또는 범위 밖 | 비공개/요청 시 제공, 기어 운전 중 고장 데이터, 기어 연삭·밀링 등 | 본 공정 실측의 대용 불가 |

이 분류는 외부 표준이 아니라 자산 관리 권고다. **확립**은 정의·물리 관계 또는 출판된 해당 조건 관측, **관행**은 산업 공정 계획과 계측 방식, **조건부/논쟁**은 모델 가정이나 특정 실험 결과의 일반화, **제안**은 본 프로젝트용 실험·판정 방법이다. not found는 검색·접근 범위에서 확인하지 못했다는 뜻이다. 공개 논문, 무료 다운로드, 재배포 허가, 오픈소스는 서로 다른 속성이다. 이번 보고서는 원문 HTML·PDF 추출 내용 및 공개 저장소 README/목록을 읽은 자산 탐색이지 파일을 내려받아 실행하거나 파형을 디지타이징한 결과가 아니다. PDF 그림 페이지 스크린샷도 요청했으나 Winkel/Klocke/Stachurski/KIT 자료의 캐시 실패 때문에 그림 설명과 추출 텍스트로 확인했다. 수치 추출이 필요한 그림은 예약 상태로 남겼다.

## 1. (a) 데이터 계약: 어느 공정을 측정하는가

외접 원통 인벌류트 스퍼 기어의 축방향 호빙 한 번을 기본 범위로 가정한다. 헬리컬은 추가 차동운동을 명시할 때만 지원한다. 공작물 장착, 진입, 정상 절삭, 이탈, 후퇴, 교환, 치형 계측을 분리한다. Dong, Liao, Shin & Zhang (2016), International Journal of Advanced Manufacturing Technology 86, 2771–2779, §2.2는 진입/완전 절삭/이탈을 구분했으나 상세 FEM은 정상 절삭을 대상으로 삼았다. 산업의 다단 절삭 및 장착 시간 예는 Oliver Winkel (2010), Gear Technology, March/April, Figs. 6, 17, 20 참조. https://doi.org/10.1007/s00170-016-8400-3 ; https://www.researchgate.net/publication/292338812_Machinability_improvement_of_gear_hobbing_via_process_simulation_and_tool_wear_predictions ; https://ik.imagekit.io/agmamedia/gt/issues/0310x/winkel.pdf

| 데이터 열/변수 | 정의와 단위 | 재사용 자료에서 요구할 원본 |
|---|---|---|
| m_n, m_t, z, d, beta | 법선·정면 모듈 mm, 목표 이 수(정수), 기준 원 직경 mm, 나선각 rad | 기어 설계도/CAD, 검사표. d는 이끝 직경과 다름 |
| b, a_r, L | 공작물 축방향 치폭 mm, 패스 반경 절입 mm, 실제 절삭 이송 총 길이 mm | 절삭 전후 CAD, 시작/종료 축 좌표, 진입·오버런 및 고정구 간섭 |
| D_h, s, g | 호브 이끝 외경 mm, 독립 나사줄 수(starts), 원주 배출 홈 수(gashes) | 호브 성적서, 실제 재연마 후 외경, 홈/줄 수 분리 |
| theta_h(t), theta_g(t), x_a(t) | 시간 s에 대응하는 두 축 풀린 각 rad 및 이송 좌표 mm | CNC 엔코더 원시 로그, 시계/좌표계/부호, 가상 창성각인지 실제 테이블각인지 |
| f_a, n_h, n_g, v_a | mm/work-rev, rev/min, rev/min, mm/min | 명령과 실측 별도; f_a 분모가 공작물 회전인지 호브 회전인지 |
| material, tool, lubricant | 등급, 경도, 재료·코팅·날끝 반경·마모·냉각/윤활 | 실험 로트/공구 ID/윤활 유량, 범위 확인 |
| F_i, M_h, P_grid | 힘 N, 호브 축 기계 토크 N·m, 입력 유효전력 W | 센서 위치/방향/교정·대역폭·필터·무부하 |
| V_rem, m_before, m_after | 제거 체적 mm³, 세척·건조 질량 kg | 전후 CAD/측정, 밀도 kg/m³ |
| T_pass, T_cycle | s/pass, s/cycle | 동일 정의의 이벤트 타임스탬프, 동시 가공 수 |

계측 계약 자체는 제안. 기하 변수 정의의 권위 출처 ISO 21771-1:2024 https://www.iso.org/standard/84949.html ; 호브 정확도 ISO 4468:2020 https://www.iso.org/standard/75592.html ; 치면 품질 ISO 1328-1:2013 https://www.iso.org/standard/45309.html ; 기어 측정값으로부터 m_t=d/z, m_n=m_t cos(beta)를 확인한다. 표준 전문·재배포 허가 not found(유료 표준 전체를 입수하지 않음). 축방향 이송·공구 줄 수의 분모는 Mitsubishi Materials C004G-H §2-6 식 (3) https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf 참조. 측정된 각으로부터 f_a=2πΔx_a/|Δtheta_g|, n_g=60Δtheta_g/(2πΔt) (Δt 초)로 계산할 수 있다. 이는 분모 정의의 직접 유도이며, 헬리컬 차동을 포함한 실제 각과 가상 창성각을 혼동하지 않는다.

데이터를 가져올 때 원본 열 이름을 보존하고 표준 단위로 변환한 열을 추가한다. 그림에 'time'이 있어도 가공 시간인지 센서 기록 창인지, 'torque'가 모사 결과인지 전류 환산값인지 직접 토크 센서인지 먼저 구별한다. 예를 들어 아래 Klocke 2017의 전력 정규화는 절대 토크의 직접 계측과 다르다. https://doi.org/10.1016/j.promfg.2017.11.016

## 2. (b) 검증 대상으로 노출할 최소 수식

이론 상세는 기존 webgpt.md를 참조한다. 다음은 각 데이터 자산이 정확히 어떤 식과 결과를 확인할 수 있는지 연결하기 위한 모델 계약이다.

### 2.1 L0: 시간과 창성 운동학

스퍼, 일정 속도, 축방향 이송이 공작물 창성 회전당일 때:

$$n_h=\frac{1000v_c}{\pi D_h},\quad n_{g,gen}=\frac{s}{z}n_h,\quad v_a=f_a n_{g,gen},\quad T_{pass}=\frac{60Lz}{s f_a n_h}.$$

$v_c$는 m/min, $D_h,L$은 mm, $f_a$는 mm/work-rev, $s,z$는 무차원 양의 정수, $n_h,n_{g,gen}$은 rpm, $v_a$는 mm/min, $T_{pass}$는 초다. 원래 식의 분 단위를 초로 환산했다. $L=l_{entry}+b+l_{exit}$는 축 이송 경계 전체다. 출처 Robert Endoy (1989), Gear Technology, 식 (1)–(7), https://ik.imagekit.io/agmamedia/gt/issues/0789x/endoy.pdf ; Mitsubishi Materials §2-6 https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf . 별도의 공개 공구 계획자료에서도 같은 관계를 명시한다: https://www.frezyslimakowe.pl/pliki/gear_cutting_tools.pdf (p.22). 제조사 계산은 관행이며 독립 실측이 아니다.

제안 이산식(시간 단위 초): $q_{k+1}=\min(L,q_k+v_{a,k}\Delta t/60)$, 종료 이벤트 $\delta t=60(L-q_k)/v_{a,k}$로 부분 틱을 처리한다. 실제 축 이력이 주어지면 위치 이력을 적분한다. 0 이송일 때 양의 L을 이 식으로 완료시킬 수 없으며 플런지 정삭은 별도 경로로 구분한다. 속도·이송 변화를 수치적으로 다루는 것은 구현 제안이다.

### 2.2 G: 공개 기하 코드로 검증하는 창성 외피와 체적

외피 조건(기구학):

$$\mathbf N(\mathbf x)\cdot\mathbf v_{rel}(\mathbf x)=0.$$

$\mathbf N$은 절삭 공구 표면의 단위 법선, $\mathbf v_{rel}$은 해당 위치의 상대속도(mm/s)다. 외피를 구하는 조건이며 그 자체는 절삭력이 아니다. 구현 근거 pygear3 README https://github.com/enomado/pygear3/blob/master/README.md . 두 솔리드 사이의 제거 체적 $V_{rem}=V_{before}-V_{after}$ [mm³], 질량 기준 $V_{rem}=10^9(m_{before}-m_{after})/\rho$ [mm³] ($m$ kg, $\rho$ kg/m³)는 체적·질량 보존의 정의(동일 밀도, 부착 오염물 없음 가정)다. 독립 측정값과 비교하기 전에는 수치적 보존 검사에 그친다.

### 2.3 L1: 평균 부하, 에너지

$$Q_k=\frac{\Delta V_k}{\Delta t_k},\quad P_{cut,k}=u_cQ_k,\quad M_{h,k}\simeq\frac{P_{cut,k}}{\omega_h},\quad \omega_h=2\pi n_h/60.$$

$Q$ mm³/s, $u_c$ J/mm³, $P_{cut}$ W, $\omega_h$ rad/s, $M_h$ N·m이다. $M_h$ 근사는 순절삭 일률이 주로 호브 축에 걸린다는 조건부 가정이다. 필요시 다른 축의 일률을 $\sum_i M_i\omega_i+\sum_j F_j v_j$로 분리한다(힘 N, 선속도 m/s). 전체 전력은 $P_{grid}=P_{idle}+P_{cut}/\eta+P_{aux}$의 간이 모델(효율 $\eta$는 무차원, 보조전력 및 유휴 기준 중복 금지). $\omega_h=0$에서 토크를 이 식으로 계산하지 않는다. 기존 연구 Ohtubo (1989), JSME Series C 55(511), https://doi.org/10.1299/kikaic.55.818 ; https://doi.org/10.1299/kikaic.55.820 ; 관측계가 왜 별도인지에 대한 새 출처 Klocke et al. (2017, 2018), https://doi.org/10.1016/j.promfg.2017.11.016 ; https://doi.org/10.1016/j.promfg.2018.11.006 .

### 2.4 L2: 간헐 부하와 별도 계측 전달 함수

$$F_{t,j}=K_{tc} A_j+K_{te}\ell_j,\quad M_h(\phi,q)=10^{-3}\sum_{j}(\mathbf r_j\times\mathbf F_j)\cdot\mathbf e_h.$$

$j$는 현재 접촉 중인 절삭날 또는 분할 요소, $A_j$ 미절삭 칩 단면 mm², $\ell_j$ 접촉 날 길이 mm, $K_{tc}$ N/mm², $K_{te}$ N/mm, $\mathbf r_j$ mm, $\mathbf F_j$ N, $\mathbf e_h$ 호브 축 단위벡터, $\phi$ 호브 위상 rad, $q$ 축 진행 mm. $10^{-3}$은 N·mm를 N·m로 바꾸는 계수. 절삭력이 3차원이므로 접선·반경·축 방향을 같은 좌표계로 변환한다. 이 구조는 Svahn, Vedmar & Andersson (2018), IJMR 13(4), 식 (9), https://doi.org/10.1504/IJMR.2018.095376 ; Azvar et al. (2021), CIRP Annals 70(1), https://doi.org/10.1016/j.cirp.2021.04.082 에 근거한다. 계수 독립 확보 전에는 L2의 물리 정확도는 미검증이다.

별도의 Kienzle 대안(§4의 새 독립 직교절삭 자료):

$$F_c=k_{c1.1}b_c h(h/h_0)^{-m_c},\quad F_f=k_{f1.1}b_c h(h/h_0)^{-m_f},\quad h_0=1\ \mathrm{mm}.$$

$F_c,F_f$ 절삭 및 이송 방향 힘 N, $b_c$ 칩 폭 mm(기어 치폭 $b$와 별개), $h$ 미절삭 칩두께 mm, $k_{c1.1},k_{f1.1}$ N/mm², 지수 $m_c,m_f$ 무차원. $h=0$에는 별도 비접촉 조건을 적용한다. 원문의 수치식 $F=b_c k h^{1-m}$은 mm 단위의 기준 두께를 전제로 한다. 출처 Klippel et al. (2024), 식 (9),(10), https://link.springer.com/article/10.1007/s00170-024-14597-2 . Kienzle의 두 계수와 날끝 힘 모델의 계수는 동일하지 않다. 두 모델을 중복 합산하지 않는다.

모터 관측값의 간단한 시험 대상(제안):

$$y_k=a_1y_{k-1}+a_2y_{k-2}+b_0M_k+b_1M_{k-1}+b_2M_{k-2}+\epsilon_k.$$

$M_k$는 물리적 절삭 토크 N·m, $y_k$는 토크 등가로 환산한 센서 출력 N·m(전력 W를 직접 쓰면 $b_i$의 단위가 달라짐), $a_i,b_i$는 이 경우 무차원, $\epsilon_k$는 관측 오차 N·m. 계수 및 지연은 독립 가진 또는 교정 자료에서 보정하고 재사용 시 장비별 식별을 요구한다. Klocke et al. (2017), Fig.5와 2018년 후속 연구가 전달 특성 보정 필요성을 보여준다: https://edocs.tib.eu/files/e01mv19/1067805044.pdf ; https://doi.org/10.1016/j.promfg.2018.11.006 . 그 논문의 예시 전달함수 계수를 다른 호빙 머신의 계수로 사용하지 않는다.

홈 통과 대표 주파수 $f_g=g n_h/60$ Hz(동일 간격 홈의 명목 주파수)와 공장 단계 시간은 다른 스케일이다. 호브의 개별 날 피크가 불필요한 스케줄링은 위상 적분 평균, 필요한 경우는 미세 위상 테이블로 계산한다. 외부 큰 틱에서 순간 피크를 직접 샘플링하지 않는 것은 구현 제안이다.

## 3. 신규 직접 자산: 실제 호빙·형상 코드·공개 데이터 목록

### 3.1 중국 국가기초학과 공공과학 데이터센터 — 양산 호빙 두 후보

공식 검색 목록 https://www.nbsdc.cn/general/dataSetHome?searchKey=%E6%89%B9%E9%87%8F%E5%8C%96%E5%8A%A0%E5%B7%A5 에서 다음 두 건을 확인했다. 사이트의 完全共享(완전 공유) 표시는 접근 정책이지 CC BY/MIT 등의 라이선스 식별자가 아니다. 목록에는 로그인/등록과 신청 목록 UI가 있다. 본 조사에서는 실제 신청·로그인·다운로드를 수행하지 않았다.

| ID / 자료 (기관·일자) | 내용·규모(공식 목록) | 획득 경로·허가 | 검증 가능 / 불가능 |
|---|---|---|---|
| D01 批量化加工过程滚齿机振动监测数据集, 浙江大学(저장대), 2023-08-11 | 양산 호빙 주축 진동, 1.45 GB | 공식 검색 목록; 상세 후보 https://www.nbsdc.cn/general/dataDetail?id=64edc59fbb16e07753c33cf9&type=1 (접근 실패). 공유 표시 있음; 구체 라이선스 not found | 실제 공정 진동/상태 진단·공구 교환 후보. 토크·RPM·축위치·가공 시작/종료 라벨·샘플링·교정·결측 여부 not found. 절대 토크/시간 검증 불가 |
| D02 批量化滚齿加工过程机床及工件精度监测数据集, 重庆大学(충칭대), 2023-08-11 | 기계 온도, 열변위, 기어 공법선 길이; 21.9 MB | 위 공식 목록에서 정확한 중국어 제목으로 상세 조회 및 신청. 상세 고유 URL/라이선스 not found | 온도→열변위→치형 측정의 상태 연계 후보. 절삭 토크/속도/이송/원시 시간열 유무 not found. 시간 및 부하 모델 직접 검증 불가 |

D01 상세 주소는 보조 인덱스 https://www.selectdataset.com/dataset/a78b63715851a848141b2d12f83e450a/%E6%89%B9%E9%87%8F%E5%8C%96%E5%8A%A0%E5%B7%A5%E8%BF%87%E7%A8%8B%E6%BB%9A%E9%BD%BF%E6%9C%BA%E6%8C%AF%E5%8A%A8%E7%9B%91%E6%B5%8B%E6%95%B0%E6%8D%AE%E9%9B%86 에서 추적했다. 이 페이지의 266개 파일은 2차 요약이며 원본에서 확인되지 않았으므로 공식 파일 수로 채택하지 않는다. D02의 공법선 길이는 치수 측정값이지 호브 절삭력의 대용값이 아니다. 파일별 결함: not found(파일을 열지 못함). 데이터 확보 우선순위는 D01에서 CNC·공구·시간 라벨 존재 확인, D02에서 부품별 조인 키와 반복 측정의 존재 확인이다. 전체 배치 중 인접 샘플만 무작위 분할하면 같은 공구·환경의 정보가 양쪽에 섞일 수 있으므로 공구/로트/기간 단위 보류를 제안한다. 위 공식 목록에 별도로 등장하는 磨齿(기어 연삭) 9.38 GB 데이터는 호빙 자료로 분류하지 않는다.

### 3.2 공개되지 않은 직접 자료 — 접근성의 반증

| 논문 | 실제 자료의 범위와 공개 상태 | 판정·출처 |
|---|---|---|
| Vera Schiller, Stefan Klaus, Ali Bilen, Gisela Lanza (2023), Algorithms 16, 183 | 미세 기어 호빙 AE 연구, 논문 Table 1의 z=13, m=0.28 mm. 생산기업 협력 때문에 원시 데이터 비공개, 저자 요청 방식 | 공개 그림/표만 후보, 요청은 접근 보장 아님; 파일 크기·재사용 허가 not found. https://www.mdpi.com/1999-4893/16/4/183/xml |
| Ali Bilen, Max Decman, Florian Stamer, Gisela Lanza (2026), Measurement Science and Technology 37, 265005 | 미세 크라운 기어 AE 기반 기하 품질/불확도, 가공 시작 동기 트리거, 광대역 계측 설명 | 전용 원시 자료의 공개 파일 not found. 원형 외접 스퍼의 부하를 검증하지 않음. https://doi.org/10.1088/1361-6501/ae739c |
| Amine Heddoub, Ali Bilen, Lazhar Homri, Ali Siadat, Gisela Lanza (2026), Measurement Science and Technology 37, 445003 | 75가지 조건×3개=225개 미세 크라운 기어, §4 및 Table 1; 부품 원시 데이터는 산업 협약상 비공개라고 Data availability에 명시 | 완전요인 실험 구조의 참고만 가능. 실제 장기간 마모/드리프트와 교환가능성 가정은 미검증. 파일/라이선스 not found. https://publikationen.bibliothek.kit.edu/1000199022/195847105 |
| Troß et al. (2022, online 2021), Forschung im Ingenieurwesen 86, thermomechanical tool load in gear hobbing | 논문 자체가 해당 연구 데이터·코드 미공개라고 명시 | 공개 논문 그래프의 위치는 기존 보고서 참조. 재현 패키지 not found. https://publications.rwth-aachen.de/record/828542/files/828542.pdf ; https://doi.org/10.1007/s10010-021-00531-5 |

기어 크라운의 기하 품질과 AE 관측값은 절삭 토크 및 원통 스퍼의 축방향 생성 시간과 동일한 관측 대상이 아니다. 위의 비공개 자료도 카탈로그에는 기록하되 다운로드 가능으로 표시하지 않는다.

### 3.3 형상용 오픈소스 후보

| ID | 코드·획득 경로·라이선스·크기 | 사용 가능 / 불가 / 결함 |
|---|---|---|
| O01 pyGear (SourceForge jdamerau; GitHub e-dub 공개 저장소) | https://sourceforge.net/projects/pygear/ ; https://github.com/e-dub/pygear ; GPL-3.0. SourceForge 등록 2010, 상태 Alpha, 표시 갱신 2023-04-19. 소스 압축 크기 not found. 저장소 README/Download/clone | 랙형 공구 외피, 스퍼/헬리컬의 최종 치형, STEP 등. 외접 호빙 지원, 내부 호빙을 검증된 것으로 보지 않음. 오래된 Python/OCC 환경, 예전 헬리컬 루트 계산 결함을 changelog가 기록. 실제 칩 두께 시계열·가공시간·토크 기준 데이터 없음 |
| O02 enomado/pygear3 | https://github.com/enomado/pygear3 ; https://github.com/enomado/pygear3/blob/master/README.md ; GPL-3.0. GitHub 표시 9 commits, 소스/환경 크기 not found. 저장소 clone 및 tools/setup_occ_env.sh, pythonocc-core conda 환경 | 공구 외피, 루트 필렛, 언더컷, STEP, 회귀·속성 시험 후보. README의 알려진 결함: 내부기어 루트 과절삭 및 팁 미도달, 일부 남은 결함 strict xfail, 기존 examples의 제거된 API. 물리시험 또는 독립 측정 정확도 not found |
| O03 RichardEuler/Gear_Modeller | https://github.com/RichardEuler/Gear_Modeller ; MIT(저장소 LICENSE/README). MATLAB File Exchange 1.1.1 표시 2.88 MB: https://www.mathworks.com/matlabcentral/fileexchange/183305-gear-model-involute-and-cycloidal-meshing-simulation ; GitHub에는 2026-02-25 v1.0.0 표시. 서로 버전 동일하다고 가정하지 않음 | 랙 창성 및 MAAG 모델, 인벌류트/사이클로이드, 2D CSV 등. MATLAB R2025b 시험은 개발자 주장. MATLAB 실행환경 별도 라이선스, 제작자가 미해결 버그 존재 가능성을 인정; 실제 버그 수·토크·3D 칩 원자료 not found |
| O04 SPARTApro | Klocke et al. (2017), https://doi.org/10.1016/j.promfg.2017.11.016 ; https://edocs.tib.eu/files/e01mv19/1067805044.pdf | 연구용 절삭 교합 및 토크 계산 결과는 논문에 공개. 실행 소스·재현 패키지·공개 라이선스·크기 not found. 상용/연구 프로그램 결과와 오픈소스 동일시 금지 |
| O05 AdvantEdge 모델 | Dong et al. (2016), https://doi.org/10.1007/s00170-016-8400-3 ; 공개 저자 사본 https://www.researchgate.net/publication/292338812_Machinability_improvement_of_gear_hobbing_via_process_simulation_and_tool_wear_predictions | 실제 호빙의 다날 FEM과 비교 그림을 사용. 원본 CAD·mesh·solver input deck·오픈 라이선스·크기 not found. 정상 절삭 해석을 패스 전체로 확장 금지 |

O02의 README가 제공한 예제의 파라미터를 고정한 뒤 테스트를 재현하는 획득 경로(아래 실행은 미실행):

~~~bash
git clone https://github.com/enomado/pygear3.git
cd pygear3
git rev-parse HEAD
sh tools/setup_occ_env.sh
# 실제 설치 안내에 맞춰 생성된 occ 환경을 활성화한 후
python -m pytest pygear/tests
PYGEAR_FUZZ_EXAMPLES=5000 PYGEAR_FUZZ_SIM_EXAMPLES=400 python -m pytest pygear/tests/test_fuzz.py
~~~

위 환경 스크립트/환경 명령은 해당 README를 참고한 실행 계획이며 현재 프로젝트의 Python 버전과 바로 호환된다고 확인한 것은 아니다. README의 m=5 mm, alpha=20°, z=20, beta=30°, b=30 mm 예제와 pygear/tests/test_port.py를 우선 사용하고, 사례의 형상 및 단위는 원본 파일에서 재확인한다. 권고: GPL 소스 내장/배포의 의무와 MIT 코드의 의무를 각각 검토하고, 외부 비교 프로그램으로 먼저 사용한다. GPL 정책 출처 https://www.gnu.org/licenses/gpl-3.0.html ; 소스 표시 근거 O01/O02/O03 각 저장소. 라이선스가 허용하는 구체적 결합 방식은 프로젝트 배포 구조에 따라 별도 검토할 사항이다.

기하 검증 지표(제안): 원점·축·위상을 정합한 참조 치형 좌표 $S_{ref}$와 시뮬레이터 $S_{sim}$에 대해 지정 피치 구간의 양방향 최대 최단거리
$$d_H=\max(\max_{p\in S_{ref}}\min_{q\in S_{sim}}\|p-q\|,\max_{q\in S_{sim}}\min_{p\in S_{ref}}\|p-q\|)$$
[mm], 치근/이끝 각각의 오차, $V_{rem}$ 상대 오차 $100(\hat V-V_{ref})/V_{ref}$ [%]($V_{ref}>0$)를 계산한다. 두 구현이 같은 랙 외피 가정을 공유하면 오차가 작아도 공구 설치 오차·열변형·실제 표면을 검증하지 못한다. 두 형상 코드의 출력 비교는 E1이지 E4가 아니다.

## 4. (c) 독립 계수의 재사용: 실제 파일과 유효 범위

### 4.1 D03 — Klippel 등의 Ck45·Ti6Al4V 직교절삭 대규모 시험

Hagen Klippel, Stefan Süssmaier, Nanyuan Zhang, Michal Kuffa, Konrad Wegener (2024), The International Journal of Advanced Manufacturing Technology, Large-scale investigation of dry orthogonal cutting experiments Ti6Al4V and Ck45. DOI https://doi.org/10.1007/s00170-024-14597-2 ; 전체 HTML 및 표 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; https://link.springer.com/article/10.1007/s00170-024-14597-2 .

**획득:** 논문 §3.8 및 Table 13의 pCloud 링크들을 사용한다. 각 항목별 전체 시험자료, 시간 s/세 방향 힘 N의 파형, 새 날 및 시험 후 날의 스캔, 칩 사진·단면 이미지가 연결된다. Appendix 3 Tables 17,18에 개별 시험 결과, Appendix 4 Tables 19,20에 적합된 계수가 있다. 원문은 CC BY 4.0, 외부 저장소 파일 자체의 별도 라이선스 및 총 바이트/파일 수는 not found. 원문 표와 연결 경로는 확인했으나 pCloud 파일 다운로드 및 해시 검증은 미실행이다.

조건: 두 재료, 건식, 명목 속도 10–500 m/min 및 이송 0.01–0.4 mm/rev(Table 1), 미사용 Sandvik CCMW 09T304 H13A 무코팅 초경 인서트, 일반적으로 각 속도/이송 조합 3회 반복, 짧은 시험과 새 날 사용. Kistler 9121A5 동력계, 5019A 증폭기, NI USB-6211, 30 Hz 저역통과 후 1.1 kHz 표본화(§2); 무접촉 힘 오프셋을 빼는 식 (1). 출처 위 전체 HTML. 이 범위는 시험 계획 범위이지 모든 조합이 유효하거나 호빙에서 검증되었다는 뜻이 아니다.

Ck45에 대한 Table 20의 계수 범위(11개 발표 속도점의 최솟값/최댓값을 재계산, 실제 힘 예측 범위가 아님):

| 계수 | 발표점 범위 | 측정/추정의 의미 |
|---|---:|---|
| 속도 v_c | 10–450 m/min | Table 20에 실제 계수 행이 존재하는 속도 범위 |
| k_c1.1 | 1368–1935 N/mm² | 기준 칩두께 1 mm로 외삽한 절삭력 계수 |
| m_c | 0.17–0.51 | 칩두께 크기 효과 지수 |
| k_f1.1 | 587–1446 N/mm² | 기준 칩두께 1 mm로 외삽한 이송력 계수 |
| m_f | 0.20–0.96 | 이송력 크기 효과 지수 |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ Table 20. 계수 범위를 모든 조합에 자유롭게 조합하지 말고 원래 속도점의 튜플을 보존한다. 예를 들어 150 m/min에서 $(k_c,m_c,k_f,m_f)=(1707,0.28,765,0.60)$; 300 m/min에서 $(1851,0.22,1446,0.29)$이다. 전자는 후자보다 두 k가 작다. 단순한 속도 단조 감소 가정은 해당 데이터의 점값과 일치하지 않는다. 저자들은 동적 변형 시효를 가능한 원인으로 제시하나 확정된 일반 법칙이 아니다(§3.7). 표준오차 및 계수 공분산 전체: not found.

**재사용 가능한 실제 결함/한계:** Appendix 3의 품질 표시에는 절삭 안정구간 부족, 증폭기 한계, 신뢰할 수 없는 시험과 추가 검증이 필요한 시험이 구분되어 있다. 무조건 전행을 학습시키지 말고 원본 상태 라벨과 제외 사유를 보존한다. 칩두께/날 반경과 접촉 마찰, built-up edge, 날끝 플라우잉이 영향을 미치는 조건을 포괄한다. 원문 §4에서는 마찰과 칩 두께 측정의 한계도 설명한다. 필터 30 Hz이므로 샘플링 1.1 kHz라는 사실만으로 고주파 호빙 절삭날 피크를 검증할 수 없다. 호빙 다날 교합, 곡면·측면 칩 간섭, 코팅 HSS, 실제 마모, 윤활, 16MnCr5/34CrNiMo6에 대한 전이 검증: not found. 따라서 이 계수는 L2의 직교절삭 서브모델 후보이며 호빙 계수 인증으로 사용하지 않는다.

독립 계수 적합 제안: 일정 폭 $b_c$에서 각 속도별 유효 반복 평균 힘을 $F_c/(b_ch)$로 나눈 뒤,
$$\log\left(\frac{F_c/(b_ch)}{k_0}\right)=\log(k_{c1.1}/k_0)-m_c\log(h/h_0),$$
$k_0=1$ N/mm², $h_0=1$ mm로 무차원화한다. 반응 방향별 적합 및 반복 단위 부트스트랩으로 공분산을 얻는다. 1 mm 자체가 시험 이송 범위 밖일 수 있으므로 기준값은 적합 파라미터이지 1 mm에서 독립적으로 계측한 값이 아니다. $h$는 실제 미절삭 두께이고 준직교 시험에서 이송에 근사적으로 대응한다. 실험 단위 재표본화 및 데이터 분리 방식은 본 보고서 제안이다.

### 4.2 D04 — 더 작은 독립 절삭 파일 후보

Czech Technical University in Prague, Rotana, Pavel Vítek, Antonín Novotný, Pavel Zeman, Petr Mašek, Jan Malý, Jaroslav Kovalčík (2026), Zenodo v1.0, DOI https://doi.org/10.5281/zenodo.20696006 ; https://zenodo.org/records/20696006 . 7.8 MB, Experimental_machining_dataset.zip. 원시 절삭력 CSV 및 공구 날끝의 측정/설명 문서, 마모 및 표면 거칠기 포함. 페이지 표시 MD5 5cfda0605c7034396698d43742ae9798. 라이선스 구체 식별자 not found(이 조사에서 확인 못함). 원문 페이지로 가서 Download, MD5 검증, RTF 조건 문서를 읽은 다음 파일별 계수 적합 가능 여부를 결정한다. 선삭 조건으로 얻은 파일이며 호빙 자료가 아니다. 파일 내부 행 수, 힘 샘플률·교정 불확도·실험별 결측/결함 not found. 실제 파일을 내려받아 확인하지 않았다. 작은 입문용 파서 및 조건별 공구 상태 자료로 우선 검토하되, 재배포 전 권리를 확인한다.

### 4.3 D05 — NIST 계측계 및 전달 함수 공개 실험

NIST/University of Tennessee Knoxville, Cutting Force Monitoring Experiment 01 (2023), 공개 카탈로그 https://catalog.data.gov/dataset/cutting-force-monitoring-experiment-01 ; https://data.nist.gov/od/id/mds2-3023 ; 카탈로그가 명시한 라이선스 https://www.nist.gov/open/license . 7개 자원(6 ZIP 및 README PDF); 총 용량·패스 수 not found. 구체 다운로드:
- 설정: https://data.nist.gov/od/ds/mds2-3023/Configurations.zip
- 절삭: https://data.nist.gov/od/ds/mds2-3023/Cutting%20data.zip
- FTF: https://data.nist.gov/od/ds/mds2-3023/FTF%20data.zip
- 충격: https://data.nist.gov/od/ds/mds2-3023/Impact%20data.zip
- 사진/동영상: https://data.nist.gov/od/ds/mds2-3023/Pictures%20and%20Videos.zip
- 설명: https://data.nist.gov/od/ds/mds2-3023/README.pdf
- 모사 절삭: https://data.nist.gov/od/ds/mds2-3023/Simulated%20cutting%20data.zip

실험 설계는 자기 가진력·기계 진동 등을 먼저 측정하고, 엔드밀 실제 가공에서는 별도의 테이블 동력계와 가속도계로 관측했다. 독립 힘을 기준으로 가속도→힘 전달 모델을 시험할 수 있다. Experiment 02 카탈로그도 존재한다(https://catalog.data.gov/dataset/cutting-force-monitoring-experiment-02-e2dba ; 원문 재열기 실패, 라이선스/용량 추가 검증 not found). 이 자산은 호빙 전력–토크 추정 구조의 독립 계측 방법을 검토하는 데 유용하나, 밀링과 호빙의 물리적 전이 또는 호빙 모터 전달함수 계수 자체를 보장하지 않는다. 교정표·실험별 불확도·원시 파일 결함은 파일 미확인으로 not found. 데이터로 추정한 모델을 같은 절삭 기록에 맞추고 검증이라고 부르지 않는다.

### 4.4 B01 — PHM 2010 경진대회: 알려진 데이터 결함이 있는 인접 벤치마크

PHM Society (2010), Conference Data Challenge, https://phmsociety.org/phm_competition/2010-phm-society-conference-data-challenge/ . 6개 커터 기록 c1–c6, 압축 약 800 MB/기록(전체 약 4.8 GB라는 단순 합산), 학습 c1,c4,c6의 각 약 300개 절삭 CSV, 테스트 c2,c3,c5. 힘 XYZ [N], 진동 XYZ [g], AE-RMS [V], 마모 레이블 10^-3 mm. 10,400 rpm, 1555 mm/min, 반경/축 절입 0.125/0.2 mm, 50 kHz/channel. 모든 수치는 공식 챌린지 페이지의 조건이다.

획득은 공식 cutter 링크, bZip2 지원 압축 도구. 현재 실제 다운로드 동작은 확인하지 않았으며 명시적 재사용·재배포 라이선스 not found. **알려진 데이터 결함:** 공식 주최측이 c3.zip에 포함됐던 마모 파일이 잘못됐다고 고지하고 삭제하라고 한다(계측 파일은 유효하다는 주최측 설명). 공개된 테스트 신호를 훈련과 섞지 않는다. 링크 장애를 보완하는 제3자 미러는 원본과 라이선스를 확인하기 전 배포하지 않는다. 2010년 경진대회의 목적은 고속 CNC 밀링 커터의 잔여수명 예측이다. 공구 단위 분할, 고주파 파형 파서, 마모/힘 관계의 검증 방법을 가져올 수는 있지만 호빙 절삭계수, 호브 줄 수 동기, 치홈 제거 체적 및 시간 정확도의 증거는 아니다. 호빙 시간/토크 자체를 과제로 삼은 공개 경진대회와 공인 리더보드: not found.

## 5. (d) 직접 호빙 논문 파형·시간: 데이터카드와 결함

### 5.1 F01 — 전력 정규화와 토크 시뮬레이션을 분리해야 하는 사례

Fritz Klocke, Benjamin Döbbeler, Sven Goetz, D. Chandra (2017), Data Synchronization for Model-Based Process Monitoring, Procedia Manufacturing 14, 136–142, DOI https://doi.org/10.1016/j.promfg.2017.11.016 ; 공개 회의록 PDF https://edocs.tib.eu/files/e01mv19/1067805044.pdf , 논문 인쇄 pp.138–140, Figs.1–5. 접근: PDF에서 제목 또는 DOI 검색. 원문 읽기 공개; 개별 파형 데이터 파일·코드 라이선스·파일 용량 not found.

| 항목 | 논문 보고 값/위치 |
|---|---|
| 기어 및 공구 | Fig.1, §2.1: 스퍼 NUDU, 16MnCr5 무열처리, 모듈 3.9 mm, z=29; PM-HSS (Al,Cr)N 코팅, D_h=120 mm, 15홈 |
| 운전 조건 | v_c=160 m/min, f_a=1.5 mm/rev, Gleason-Pfauter P400, SINUMERIK 840 Dsl, 스핀들 정격 19.5 kW |
| 관측계 | Montronix PS200-DGM 유효전력, 10 kHz, 증폭 8, High bandwidth 설정 |
| 공개 파형 | Fig.2(a) 모사 절삭 토크 1회전, (b) 피크에 맞춰 정규화한 측정 전력; Fig.3 두 신호 비교, Fig.4 13개 구간 상관, Fig.5 전달함수 실험 |
| 규모 | 본문 기준 0.8° 간격, 450 계산점/회전, 약 121 ms/회전, 13개 비교 구간. 그림 자체의 실제 디지털 측정 샘플 수와 원시 타임스탬프 not found |
| 실측 비교 결과 | 상관계수 0.35–0.55, 평균 0.46; §3.1에서 15 모사 피크 대 14 전력 피크라고 보고 |
| 기기 불확도 | 시험별 교정성적, 신호 위상·대역폭의 수치 전달특성, 절대 W 오차 not found |

**중요 결함:** Fig.2(b)는 예측 토크의 최대치에 맞춰 전력 피크를 스케일링했다. 그러므로 절대 토크 N·m나 피크 진폭 정확도를 검증하는 참값이 아니다. 상관계수만 잘 맞추는 변환 역시 절대 부하 검증과 다르다. 본문의 16 flutes 표현과 Fig.1/§3.1의 15홈이 상충한다. 또한 명목 원주속도 160 m/min, 외경 120 mm로 위 L0 식을 사용하면 $n_h=424.4$ rpm, 1회전 $60/n_h=0.1414$ s인데, 본문은 약 0.121 s를 보고한다(회전주기의 약 20 ms 차이). 원문에 실제 엔코더 이력이 없으므로 어느 값이 옳은지 not found. 두 불일치를 원 데이터카드에 기록하고 무단 보정 금지. 이는 논문 출판 수치와 산술 검산의 차이이지 실험이 잘못됐다고 단정하는 것이 아니다. 위 출처 §2–3. 이 사례는 E2로 관측계 전달 함수의 정성/정규화 파형 비교와 누락 입력 탐지에는 유용하지만 실제 시간·토크 검증에는 제한적이다.

후속 연구 F. Klocke, B. Döbbeler, S. Goetz (2018), Estimation of the load torque in a hobbing machine using effective power signals, Procedia Manufacturing 18, 43–49, https://doi.org/10.1016/j.promfg.2018.11.006 는 ANN을 통한 토크 추정을 제안한다. 초록은 저역통과 및 전달 특성의 문제를 명시한다. 별도 실행 코드·교정된 독립 토크와 전력 원시 쌍·용량·라이선스 not found. 2017 자료와 같은 계열인 만큼 서로 독립적인 검증 캠페인으로 가정하지 않는다.

### 5.2 F02 — C45 실제 호빙의 힘 파형과 윤활 조건

Wojciech Stachurski, Stanisław Midera, Bogdan Kruszyński (2016), Mathematical model describing the course of the process of wear of a hob cutter for various methods of cutting fluid supply, Eksploatacja i Niezawodnosc – Maintenance and Reliability 18(1), 123–127, https://doi.org/10.17531/ein.2016.1.16 ; 공개 5페이지 원문 https://bibliotekanauki.pl/articles/1365833.pdf .

§2.1, Table 1(인쇄 p.124) 조건: C45 (20±2 HRC), 블랭크 외경 72 mm, 치폭 15 mm, 모듈 3 mm, 압력각 20°, 스퍼, ZFC-20, 무코팅 HSS HS6-5-2 호브 NMFc-3/20°/B. 절삭속도 34.4, 44.2, 54.0, 69.9 m/min, 이송 0.50 또는 1.25 mm/rev, 절입 6.6 mm, 시험에서 일정 호빙 경로 400 mm. WM 오일 약 10 L/h, MQL 15 mL/h. 400 mm를 단일 치폭 패스의 이송거리로 쓰지 않는다. 힘 센서 Kistler 9321B 단성분 피에조, 5011B 증폭기, Keithley KPCMCIA–12AI–C. 원문 Fig.1은 약 10 s, 세로축 0–500 N의 절삭력 그래프; 저자는 그 구간 약 20 호브 회전에서 회전별 피크 평균을 결과로 사용했다. 이는 평균 절삭력이나 RMS와 다르다. 정확한 그림의 조건 조합, 원시 배열, 샘플링률, 교정 성적·불확도, 코드 SKZ 공개 다운로드·라이선스 not found. 논문 공개 열람 가능; 데이터 재배포 허가는 별도 not found.

논문의 통계량을 재현할 때
$$\bar F_{peak,rev}=\frac{1}{R}\sum_{r=1}^R\max_{t\in \mathrm{rev}(r)}F_c(t)$$
[N], $R$은 유효 완전 회전 수를 사용한다. 검증 대상은 힘의 시간적 반복성 또는 조건별 피크 평균이고, 토크로 바꾸려면 센서 방향과 유효 지레팔/각 날 기여가 필요하다. $M=rF$에 임의 반경을 대입하여 참 토크로 만들지 않는다. 마모와 윤활 조건별 비교용 E2, 한 패스 입력-출력 완전쌍은 not found. 절삭력 그림의 값을 그대로 합성 토크 데이터로 붙이지 않는다. 근거 위 원문.

### 5.3 F03 — 실제 생산 개수에 따른 스핀들 토크·마모 비교

X. Dong, C. Liao, Y. C. Shin, H. H. Zhang (2016), Machinability improvement of gear hobbing via process simulation and tool wear predictions, IJAMT 86, 2771–2779. https://doi.org/10.1007/s00170-016-8400-3 ; 대학 서지 https://mst.elsevierpure.com/en/publications/machinability-improvement-of-gear-hobbing-via-process-simulation-/ ; 공개 저자 사본 https://www.researchgate.net/publication/292338812_Machinability_improvement_of_gear_hobbing_via_process_simulation_and_tool_wear_predictions .

획득: 저자 사본 §4.3, Figs.9–10 및 §4.4 Figs.11–13. 도구 설계 비교에서 개선형 rake 3°, clearance 10°를 사용했다고 보고했고, 100개 가공마다 기록한 토크 이력 및 초기 무마모 평균 토크 비교에서 개선형이 기존보다 14% 낮았다고 보고했다. 저자의 소재 모델은 34Cr4, 공구 초경. Fig.9는 누적 가공 개수에 따른 토크이지 초 단위 고주파 파형이 아니다. Fig.10은 두 공구의 측정/예측 평균 토크 막대, Figs.11–13은 마모 근거다. 정확한 원시 기록 길이, 파형, 데이터·코드 용량, 센서 계측 체인 및 시험별 불확도, 독립 사용 가능한 도구 CAD, 재배포 라이선스 not found. 공개 저자 사본의 읽기 가능 상태만 확인. 이 보고서에서는 막대 좌표를 수치로 추정하지 않았다. 검증 가능한 것은 공구 변경 시 평균 토크 상대 변화의 방향/크기 및 마모 상태가 별도 축이라는 사실. 재료/날 형상 변경을 한 개 보편 $u_c$로 설명할 수 있는지는 미검증이다.

14% 비교의 분모는 원래 공구 평균 토크이다. 제안 지표 $\Delta_M=100(\bar M_{new}-\bar M_{old})/\bar M_{old}$ [%], $\bar M_{old}>0$; 원 논문 조건에서 보고한 값은 -14%. 예측할 때 두 공구의 별도 계수를 결과에 맞춰 재추정하지 않는다. 별도 공구 CAD/계수/동일 속도와 이송 이력 없으면 이 사례도 재현 대기 상태로 남긴다.

### 5.4 F04 — 새 산업 시간 사례와 플런지/축방향 모형의 분리

Oliver Winkel (2010), New Developments in Gear Hobbing, Gear Technology, March/April, pp.46–50 등, https://ik.imagekit.io/agmamedia/gt/issues/0310x/winkel.pdf . PDF에서 Fig.6(p.47), Fig.17(p.49), Fig.20(p.50) 검색. 원문은 AGMA 저작권자의 허가로 인쇄되었다고 명시. 그림 원시 표/다운로드 CSV와 재배포 라이선스 not found; 논문 공개 PDF. 이 사례는 공정 계획/산업 보고 수준이며 시간계의 교정·반복 횟수·실제 축 시작/종료 시각 not found.

| 위치 | 공개 조건 및 시간 | 시간 모델 검증에 필요한 누락 정보 |
|---|---|---|
| Fig.6 비용 사례 | m_n=2.5 mm, z=38, b=14 mm, beta=20°; PM-HSS 180 m/min에 t_h=0.60 min(36 s), 초경 320 m/min에 0.47 min(28.2 s) | 호브 외경·줄 수·이송 이력·절삭 스트로크의 해당 비교값 not found. 시간비는 비교 관찰이지 동일 조건에서 속도만 바꾼 시험이 아님 |
| Fig.20 Speed Gear, LC130 | m=2.77 mm, z=40, beta=25.28°, 치폭 15.5 mm; 초경 외경 70 mm, 19홈, 황삭/정삭 starts 2/1, 속도 400/750 m/min, feed 22.2/0.0 mm/WR(그림 추출 값), 두 패스 | 실제 설치각·축 이력·첫 패스 총 스트로크, 정삭의 플런지 이력 not found. 숫자 22.2는 그림 추출값으로 이미지 재확인 필요 |
| Fig.20 시간 열 | 가공 0.23/0.40 min, idle 0.14 min, cycle 0.77 min | 경계 정의의 세부 타임스탬프와 분해 불확도 not found |

Fig.20의 초 단위 변환은 13.8+24.0+8.4=46.2 s이다. 이는 출판 표의 내부 합계에 대한 산술 검증이며 독립 시간 예측이 아니다. 특히 두 번째 이송 0.0 mm/WR인데 시간 24 s가 보고되어, 양의 축방향 이송 길이를 요구하는 L0 식을 모든 정삭 패스에 적용할 수 없다는 경계 사례다. 원 논문 §Finish Hobbing은 두 공구 부분과 다른 줄 수/형상을 설명한다. 정삭 시간에 관한 누락 축 이력을 보충하지 않고서는 플런지/다른 경로를 정확히 재현할 수 없다. 이 자료는 잘못된 L0 적용을 방지하는 E2 경계 벤치마크이다.

### 5.5 기존 자료의 재사용 위치(중복 설명 최소화)

| 기존 원문 | 관측과 정확한 위치 | 재사용 상태 |
|---|---|---|
| Klocke, Gorgels, Schalaster, Stuckenberg (2012), Gear Technology, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf | Fig.7, 호브 1회전 0–360°의 실측/계산 스핀들 토크(N·m); Fig.8 기하/조건 | 절대 토크 실측 그림 우선 후보. 원시 CSV·교정·Fig.7 전 축 입력의 일치 여부·재배포 허가 not found |
| Duta et al. (2022), Applied Sciences 12, 8027, https://www.mdpi.com/2076-3417/12/16/8027 | Table 3 및 Fig.4(a) 시간-토크, (b) 주파수-토크 | 표의 정의/단위·그림 원본을 확보해 사용. 원시 시계열·교정성적 not found |
| Milner & Raafat (1976), IJPR 14(5), 569–581, https://doi.org/10.1080/00207547608956376 | 속도·이송·경도 등과 피크 토크/평균 동력 연구, 자체 변형률 동력계 | 공개 초록까지만 접근한 상태. 전체 실측 표·코드·불확도·데이터 용량 not found |
| Soares et al. (2021), IJAMT, https://doi.org/10.1007/s00170-021-08331-5 ; https://assets-eu.researchsquare.com/files/rs-663069/v1/e87e914b-d2d0-47dc-b7ae-5278cc77792f.pdf?c=1637049815 | Fig.7: 황삭 130 s, 정삭 35 s, 사이클 200 s(기존 보고서에서 확인) | 실측/전력 경계 체크. 독립 예측에 필요한 스트로크·축 이력·원시 파일 not found |
| Nabekura et al. (2006), MHI Technical Review 43(3), https://www.mhi.com/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e433/e433041.pdf | Fig.8 실제 처리 사례 14.3 s/cycle; Fig.9 별도 35 s/cycle | 산업 사례 비교. 패스 시간과 사이클 혼동 금지; raw/계측기 불확도 not found |
| Milad Azvar (2023), University of Waterloo 박사학위논문, https://uwspace.uwaterloo.ca/items/61f4b2c1-8405-4696-9daf-243de26964c0 | 공개 PDF 36.26 MB, 2021 CIRP Annals 논문 https://doi.org/10.1016/j.cirp.2021.04.082 의 tri-dexel/CNC/힘 측정 연구를 확장 | PDF 크기이지 원시 데이터 크기가 아니다. 실행 가능한 동일 tri-dexel 소스·동기 계측 CSV·독립 라이선스 not found |

위 표는 기존 webgpt.md와 겹치는 부분을 재사용 위치·권리·누락 필드만으로 정리했다. 실제 토크 직접 파형을 우선할 때 Fig.7/4는 F01의 정규화 전력보다 상위 관측 근거다. 그럼에도 그래프 좌표만으로 계측기 불확도를 복원하지 않는다.

## 6. 간접 데이터/잘못된 벤치마크 사용을 막는 선택 기준

| 후보 | 관측량 및 규모 | 판정·출처 |
|---|---|---|
| Zou & Zhou (2025), Laboratory Scale Gear Faults Data, Zenodo v1 | 기어 시스템 고장 9조건, 부하 3조건, 센서 위치 6; 총 414.4 MB | 기어가 회전하는 시험대의 고장 진단. 기어를 깎는 호빙 절삭시험이 아님. 라이선스는 이번 확인에서 not found. https://zenodo.org/records/15265237 |
| QIT-CEMC | 68 force/torque 텍스트, 파일당 약 5백만 행, 67 진동·음향 파일 | 밀링 공구 마모. 원문이 두 번째 진동/음향 수집 손실을 고지. 다운로드 https://www.qlit.edu.cn/datasets2/ 또는 저장소 설명, 명시 라이선스·실제 다운로드 확인 not found. https://github.com/wwz456/QIT-CEMC-dataset |
| 공개 직교절삭 D03 | 실제 힘과 칩, 개별 시험 표 | 소재·날별 간이 힘 모델의 독립 교정 후보. 호빙 기하와 동적 피크는 별도 |
| NIST D05, PHM B01 | 밀링 실제 독립 센서/시험 단위 | 관측계/파일 처리/분할 방법의 벤치마크. 호빙 물리 검증 불가 |

검색 결과에 'gear', 'torque', 'dataset'이 함께 등장해도 공정 종류, 입력 분모, 센서 위치, 원시값 여부를 확인하기 전에는 직접 검증 태그를 부여하지 않는다. 미세 페이스 기어, 연삭, 밀링, 선삭, 기어 맞물림 진동, 합성 데이터를 각각 별도 공정 ID로 분리한다.

## 7. (e) 사전등록 held-out 검증 인스턴스

완전한 독립 호빙 입력-출력 공개 데이터는 not found이므로 다음 세 층의 실행 가능한 부분 시험과 실제 현장 검증 계약을 제안한다. 현재 공개 논문 출력은 이미 게시되어 있으며 본 조사에서도 일부 읽었으므로 진정한 블라인드 실험이라고 주장하지 않는다. 공개 재현은 계수/코드 개발자가 선택된 관측값을 보지 않고 검증 담당자가 분리 보관할 경우에만 내부 블라인드 절차로 쓸 수 있다.

### 7.1 V-GEO: 코드 간 형상 보류 시험 (E1)

입력: O02 README의 m=5 mm, z=20, beta=30°, alpha=20°, b=30 mm 참조 예제 및 tool/blank 파라미터 원본. 별도 스퍼와 전위/언더컷 사례는 테스트 파일에서 선택하되 개발 세트와 분리한다. 획득: https://github.com/enomado/pygear3/blob/master/README.md . 버전 SHA와 입력 딕셔너리를 고정하고 STEP 및 2D 단면을 출력한다. 우리 CAD 결과를 기준 출력과 치면 거리 mm, 제거 체적 mm³ 및 축 기준으로 비교한다. 기준 출력 생성 전 허용오차는 제품 치면 검사/계획 목적의 mm 예산과 CAD 커널 수치오차 예산을 나누어 결정한다. 참조 형상의 실제 가공·계측 오차는 not found. 코드 테스트는 실제 미실행. 내부 기어 xfail은 실패가 예상되는 음성 대조군으로 보존한다.

### 7.2 V-TIME: 명확한 합성 변속·정지 시험 + 산업 경계 사례

새 합성 시험을 정의한다(모든 수치는 본 보고서가 만든 단위 테스트 입력, 실제 안전한 가공 권장값이나 실측이 아님). m_n=3 mm, z=30, beta=0, D_h=100 mm, s=2, g=12, 전체 축 진행 L=48 mm. 입력은 순간 전환하는 구간별 상수이며 가감속 생략.

| t 구간 (s) | n_h rpm | f_a mm/work-rev | v_a mm/min | 끝 진행 mm |
|---|---:|---:|---:|---:|
| [0,30) | 300 | 1.0 | 20 | 10 |
| [30,45) | 0 | 0 | 0 | 10 |
| [45,75) | 600 | 1.5 | 60 | 40 |
| [75,…) | 300 | 2.0 | 40 | L=48에서 종료 |

마지막 8 mm에 12 s, 예측 완료 시각 87 s, 정지 포함 시간 87 s, 이송 활성 시간 72 s, 공작물 창성 회전수는 10+0+20+4=34 rev이다(각 행의 $n_g=s n_h/z$를 적분). 호브 회전수 510 rev. 위 산술은 §2의 L0 정의에서 유도했다. 틱 30 s와 7 s, 0.1 s 등 구현 시험용 임의 격자에서 모든 명령 경계/종료 이벤트를 분할하고 동일 결과가 나오는지 확인한다. 에너지 모델은 별도이며 정지·가감속·무부하를 이 산술 예제로 검증하지 않는다. 시간 오차 $e_T=\hat T-87$ [s], 위치 오차 $\hat q-q_{ref}$ [mm]. 수치 허용오차는 double 및 단위변환/시간 이벤트 정확성의 사전 수치 예산으로 정한다(예시 구현 목표 $10^{-6}$ s, $10^{-6}$ mm, 근거는 단위 테스트 설계이며 산업 정확도 아님). 저장/복원 t=35 s와 t=76 s의 결과도 같은 계약으로 비교한다. 독립 산업 검증은 별도 F04: 46.2 s 합계 및 정삭 f_a=0인데 완료시간이 양수인 사례를 unsupported-path 판정이 제대로 잡는지 체크한다. F04 출처 https://ik.imagekit.io/agmamedia/gt/issues/0310x/winkel.pdf .

### 7.3 V-COEF: D03 개별 시험 홀드아웃(실측 서브모델)

대상 Ck45, 무코팅 인서트, 건식, 원문 Table 18 개별 측정 행. 입력 파일은 Table 13의 raw force와 Table 18의 유효 시험 ID, 속도·이송·날반경·폭을 연결한다. 출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ . 본 보고서의 사전 분할 규칙: 유효 측정만 사용, 특정 속도점 200 m/min에 속한 모든 반복을 보류하며 나머지 속도/반복으로 계수 함수 및 보간법을 고정한다. 200 m/min은 Table 20에서 이미 계수가 공개되어 있으므로 개발자에게 값을 숨기지 않았다면 재현 확인일 뿐 블라인드 검증 아님. 그 행들을 재적합에 사용하지 않는다. 한 속도점 보류만으로 범위 전체 검증을 주장하지 않고, 나머지 자료로 leave-one-speed-out을 추가할 수 있다. 실제 파일 연결 및 분할 가능한 유효 수, 폭/센서 불확도 확인: not found(미다운로드).

입력 이력: 각 파일의 실제 시간·속도·이송·절삭폭·날끝 정보 및 기록된 무접촉 창, 정상 절삭 창(원본 절차가 정한 값). 그 창을 결과를 본 뒤 선택하지 않는다. 예측 관측량은 $F_c,F_f$ 정상 구간 평균 N. $\hat F$는 §2.4의 Kienzle 또는 날끝력 모형 중 미리 하나를 지정한다. 계수 모델의 속도 의존성을 미리 고정, 시간축의 30 Hz 필터 특성을 준수한다. 합격 여부는 아래 허용오차 계약을 사전에 동결한 뒤 판단한다. 실제 측정 파일이 없어서 잔차와 합격 여부 not found. 이 검증을 호빙의 L2 최종 검증으로 승격하지 않는다.

### 7.4 V-SIGNAL: NIST와 출판 호빙 파형의 역할 분리

NIST D05에서 독립 가진/충격 기록으로 전달함수 보정하고, 절삭 패스별 그룹을 보류해 독립 테이블 동력계와 비교한다. 파형 입력(가속도/회전 정보) 및 출력(힘 N) 시계열은 원시 기록에서만 결정, 보류 인덱스는 파일 이름의 정렬/해시를 고정한 후 개발 전에 선택한다. 입력 파일의 정확한 ID, 동력계 교정 수치와 완전 샘플 수는 아직 not found. NIST 공개 레코드 https://data.nist.gov/od/id/mds2-3023 .

호빙 F01은 정규화/전달함수 경계의 별도 비교 대상으로만 쓴다. 주 관측량은 Fig.3 두 파형의 무차원 상관과 위상/피크 개수. 정규화 전력을 절대 토크 라벨로 쓰지 않는다. 파형 디지타이징을 수행할 경우 x/y 축 위치, 그림 해상도, 픽셀 변환, 곡선 가림·중복, 정렬 규칙을 기록하고 두 명이 독립 추출한 차이를 불확도 예산에 넣는다. F01의 명목 RPM과 회전주기 불일치·15/16홈 불일치가 해결되지 않으면 물리적 위상 기준 합격 보류. https://doi.org/10.1016/j.promfg.2017.11.016 .

### 7.5 V-HOB: 최종 독립 현장 호빙 패스(미실행, E4 목표)

실험을 진행할 경우 다음을 시험 전에 등록한다. 수치 예시는 합성 시험 설계이며 기계 안전 설정은 해당 설비 담당자가 실제 공구 제조사/기계 한계를 확인하여 결정한다. 이 예제 자체를 산업 현장 가공 명령으로 사용하지 않는다.

| 항목 | 시험 설계 및 봉인 항목 |
|---|---|
| 소재/기하 | C45 등 재료 등급과 실제 경도, 블랭크와 목표 형상 CAD, 예시 m_n=3 mm, z=30, beta=0, 실제 치폭·이끝/이뿌리 직경 측정 |
| 공구 | 예시 D_h=100 mm, s=2, g=12; 실제 공구 성적서, 코팅·날끝반경·마모·윤활, 공구 시프트 고정 |
| 입력 이력 | 독립 CNC 프로그램 및 실제 축각/위치/속도 파일, 시작·종료 이벤트, 유휴 기준 구간; 예시 상수 입력 L=48 mm, n_h=300 rpm, f_a=1.0 mm/work-rev라면 L0 사전 계산 144 s(실측 아님) |
| 계수 | 동일 재료·날·윤활·속도/두께 범위의 독립 절삭시험으로 얻은 $u_c$ 또는 $K$와 공분산. 보류 패스의 토크/전력에서 재적합 금지 |
| 관측 | 독립 회전 토크 센서 N·m, 회전 엔코더, 절삭 전후 질량/체적, 시간 s, 전력 W/에너지 J 또는 kWh; 실제 계측 불확도 및 보조부하 측정 |
| 비교 | passTime_s, meanTorque_Nm, cuttingEnergy_J, removedVolume_mm3. 파형·peak는 독립 대역폭 검증 후 보조 평가 |
| 보류 단위 | 하나의 전체 신규 패스, 가능하면 새로운 공구/소재 로트 및 서로 다른 조건의 독립 반복. 같은 패스의 다른 샘플을 학습·시험 양쪽으로 나누지 않음 |

관련 실험 근거(방법 참조): Klocke et al. (2012) 직접 토크, https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; Dong et al. (2016) 공구 변경, https://doi.org/10.1007/s00170-016-8400-3 ; Klippel et al. (2024) 독립 절삭 계수, https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; NIST 독립 센서, https://data.nist.gov/od/id/mds2-3023 . 해당 현장 시험의 실제 축 이력, 관측값, 반복수, 불확도, 합격 기준 수치 모두 not found/미실행이다.

### 7.6 오차 및 허용오차 계약

같은 구간·단위·좌표·대역폭에서 예측과 관측을 $\hat y_i,y_i$, $e_i=\hat y_i-y_i$라 한다. $N$은 유효 비교 샘플 수(동일 시간격자 파형) 또는 독립 패스 수(패스 통계), 둘을 혼합하지 않는다. 본 보고서의 정의/제안:

$$MAE=\frac1N\sum |e_i|,\quad RMSE=\sqrt{\frac1N\sum e_i^2},\quad Bias=\frac1N\sum e_i.$$

단위는 시간 s, 힘 N, 토크 N·m, 제거 체적 mm³, 에너지 J 또는 kWh다. 시간 가중 평균 토크 $\bar M=\sum M_i\Delta t_i/\sum\Delta t_i$ [N·m]. 에너지 $E=\sum P_i\Delta t_i$ [J]($P$ W, 시간 s), kWh 환산은 $E/(3.6\times10^6)$. 오차 백분율은 사전 고정된 양의 기준 $y_{scale}$에 대해 $100RMSE/y_{scale}$로 계산하며 0 인근 데이터의 점별 MAPE를 사용하지 않는다. 정규화 파형에는 Pearson 상관
$$r=\frac{\sum (x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum(x_i-\bar x)^2\sum(y_i-\bar y)^2}}$$
(무차원; 두 표준편차가 모두 양수, 동일 정렬·동일 창) 및 피크 개수/주기 차이를 보조 보고한다. 상관은 진폭·오프셋 오차를 대신하지 않는다. 위 F01의 실제 정규화 비교 근거 https://doi.org/10.1016/j.promfg.2017.11.016 .

확장 불확도 $U=k u_{val}$, 독립 가정 아래
$$u_{val}^2=u_{obs}^2+J_x\Sigma_xJ_x^T+u_{param}^2+u_{num}^2+u_{digit}^2.$$
$u_{obs}$는 교정·반복성·동기·센서 필터 영향, $J_x$ 입력 민감도, $\Sigma_x$ 입력 공분산, $u_{param}$ 독립 적합 계수 불확도, $u_{num}$ 시간/기하 수치 오차, $u_{digit}$ 그림 추출 오차(원시값이면 해당 항 없음). 상관된 항은 공분산을 포함한다. 단위는 해당 관측량, $k$는 목표 포함 확률과 분포에 따라 선택. 원리 출처 JCGM 100:2008, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . 아래 의사결정은 본 프로젝트 제안이지 JCGM이 호빙 공정의 수치 합격선을 규정했다는 뜻이 아니다.

| 관측량 | 실제 데이터를 보기 전에 허용오차를 정하는 방법 | 판정 유보 조건 |
|---|---|---|
| T_pass [s] | 생산능력 목표의 허용 오차에서 역산. 참조 사이클 $T_{plan}$과 주어진 허용 처리량 오차 $\epsilon$에 대해 시간 예산을 미리 결정 | 경계/교정 시간 불명 |
| 평균 토크 [N·m] | 구동계 계획·평균 부하 경보의 여유 중 모델 오차에 할당 가능한 절대 값 | 독립 토크 또는 계수·센서 불확도 없음 |
| 에너지 [J] | 단위 부품 원가/전력 목표 허용 오차를 에너지 단위로 환산, P_idle 포함 범위 사전 결정 | 절삭/전체 전력 경계 또는 전력계 교정 없음 |
| 형상·체적 [mm, mm³] | 도면 공차·재고 변화량·수치 메시 오차 예산으로 용도별 결정 | 참조 치형/전후 재료 계측 없음 |
| 순간 피크 및 파형 [N·m] | 장비 한계/안전 마진과 측정 대역폭을 기준으로 독립 합격선을 별도 결정 | 정규화 모터 전력뿐, 공진·필터 불명 |

예를 들어 계획용 5%와 기준 144 s이면 7.2 s라는 예시 예산을 정할 수 있으나 이는 프로젝트 임의 예시로 표준·실측 근거가 아니다. 실제 생산량은 $3600/T_{cycle}$ [개/h, 1개/사이클 가정]이므로 사이클 기준으로 시간 허용 오차를 정확히 역산할 수 있다. 보수적인 가드밴드 제안: $|e|+U\le\tau$이면 해당 관측량 합격, $|e|-U>\tau$이면 실패, 그 사이면 보류. 예측 불확도를 임의로 조정해 합격을 얻지 않는다. 측정 불확도·사전 $\tau$를 못 얻은 공개 그림은 정량 판정 보류한다. 모든 주요 관측량이 합격해야 해당 조건의 물리 정확도 승인. 이것은 공정 범용 허용오차가 아니다. 범용 수치 허용오차는 not found.

## 8. 저장·재현 패키지 설계(본 보고서 제안)

다음 파일 형식은 추후 우리 저장소에 만들 수 있는 구조 제안이며 이번 커밋은 요청된 webgpt-data.md 한 파일만 만든다.

~~~text
assets/M110/<asset-id>/<version>/
  manifest.json          # URL, 조회일, 라이선스, 저자·연도, 원본 해시
  acquisition.md         # 정확한 다운로드·접근 단계 및 오류
  raw/                   # 허가된 원본만; 비공개면 내부 참조
  schema.json            # 단위, 시각, 좌표, 채널, 라벨 및 분모
  defects.md             # 결측, 필터, 상충 숫자, 센서 교정 상태
  splits.json            # 공구/로트/패스/속도/시간 단위 보류 규칙
  parameters.json        # 모델식·계수 출처, 공분산, 유효 조건
  acceptance.json        # 사전 목표와 허용오차·불확도 및 실패 규칙
  expected/              # 승인/봉인된 기준 출력 또는 해시
  report.json            # 예측/오차/단위/결과: pass/fail/undetermined
~~~

필수 태그: evidenceKind=measured_raw/published_figure/published_table/synthetic/code_reference/private_catalog; domain=hobbing/orthogonal_cut/milling/gear_operation; observable=shaft_torque_Nm/normalized_power/force_N/AE/vibration/geometry/time_s; targetRole=calibration/verification/validation; status=located/downloaded/parsed/reproduced/accepted; licenseStatus, independentCalibration, inputHistoryCompleteness, uncertaintyStatus, knownDefects, sourceURL, sourceLocator(그림·표·페이지·행), transformVersion. 파일 해시만으로 계측 정확성이 확보되는 것은 아니다. 모델 출력에 evidenceID와 outsideEnvelope를 연결하고, 조건 밖에서는 보정되지 않은 수치가 사용자에게 검증된 부하로 보이지 않게 한다.

구현 권장 순서: (1) O02/O03 비교로 G/L0 수치·형상 테스트, (2) D03/D04로 별도 계수 보정·보류, (3) D05/B01로 계측/시계열 처리 구조 확인, (4) F01–F04 및 기존 Fig.7/4 등의 직접 관측을 표/그림 단위로 별도 비교, (5) D01/D02 실제 자료 확보·권리·열 확인, (6) V-HOB의 실측 및 합격 계약. 어느 단계도 이전 단계의 성적을 실험 정확도로 승격하지 않는다. 공장 시뮬레이터는 큰 틱에서 위상 평균 전력·제거량·완료시간을 기록하고 물리 엔진은 필요한 구간만 세분화한다.

## 9. 조사 한계와 판정

- 새로 확인한 자료는 문헌/목록/공개 코드 README에 대한 접근이며 실제 원시 ZIP, CAD, 프로그램, 실험 실행 및 독립 검증을 하지 않았다. 따라서 이번 단계의 산출물은 데이터 후보 카드, 비교 경계와 실행 계약이다.
- 중국 호빙 공유 데이터의 열 목록·원시 자료·라이선스·교정은 not found. 공개 논문 다수의 실제 원시 토크 및 축 이력 쌍도 not found. PDF 그림 스크린샷 요청은 일부 캐시 실패로 실제 픽셀 검증을 하지 못했다. 따라서 그림의 근삿값을 참값으로 만들지 않았다.
- Kienzle의 새 계수 수치 범위는 Ck45 직교절삭의 속도별 발표점에서 유도된 범위이지 호빙에 적용 가능한 보편 계수 범위가 아니다. 호빙의 절삭날별 재료/코팅/속도/두께 전 범위에 대한 독립 검증, 센서 교정성적 포함 한 패스 원시 데이터, 표준 공개 호빙 경진대회, 공통 물리 엔진의 실제 오차: not found.
- 본 보고서가 자체 결정한 것은 근거등급 E0–E4, 자료 ID, 스퍼 기본 범위, 합성 변속 사례, 보류 속도와 가드밴드 예시 및 저장 계약이다. 실제 승인 기준은 현장 용도와 측정 불확도에 따라 사전에 고정해야 한다. 기존 보고서의 일반 모델 구조는 변경하지 않고 독립 검증 승격 조건을 강화했다.

## 10. 이 관점에서 우리 사례에 달라지는 것 → 출처(최종 표)

| 권고 | 우리 사례의 변경 및 판정 | 근거 URL |
|---|---|---|
| R-D01 | 실제 양산 호빙 후보 두 건을 획득 대기 목록으로 추가; 토크/시간 자료로 미리 분류하지 않음 | https://www.nbsdc.cn/general/dataSetHome?searchKey=%E6%89%B9%E9%87%8F%E5%8C%96%E5%8A%A0%E5%B7%A5 |
| R-D02 | 공개 형상 코드를 외부 기준 형상 생성·언더컷·STEP 회귀 시험에만 우선 적용. GPL/MIT 구별, 내부기어 xfail 포함 | https://github.com/e-dub/pygear ; https://github.com/enomado/pygear3 ; https://github.com/RichardEuler/Gear_Modeller |
| R-D03 | Ck45의 속도별 Kienzle 튜플과 독립 시험 파일을 L2 계수 후보로 등록; 불량 시험·30 Hz 필터·재료 전이 제한 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; https://doi.org/10.1007/s00170-024-14597-2 |
| R-D04 | 작은 절삭 CSV로 조건/측정 파서부터 검토. 선삭의 힘을 호빙 정답으로 쓰지 않음 | https://zenodo.org/records/20696006 |
| R-D05 | 모터 전력의 전달함수·스케일을 실제 절삭 토크 모델과 분리. Fig.2 정규화 및 속도·홈 수 상충을 결함 메타데이터로 등록 | https://doi.org/10.1016/j.promfg.2017.11.016 ; https://edocs.tib.eu/files/e01mv19/1067805044.pdf ; https://doi.org/10.1016/j.promfg.2018.11.006 |
| R-D06 | C45 실제 호빙 힘 파형은 회전별 피크 평균 N으로 비교하고 임의 반경으로 절대 토크를 만들지 않음 | https://doi.org/10.17531/ein.2016.1.16 ; https://bibliotekanauki.pl/articles/1365833.pdf |
| R-D07 | 공구 상태·형상별 토크 변화를 별도 레버/계수 범위로 검증. 누적 개수 이력과 초 단위 파형 분리 | https://doi.org/10.1007/s00170-016-8400-3 |
| R-D08 | 절삭/idle/cycle 및 황삭·정삭 경로 분리. 축이송 0의 정삭을 L0 일반식으로 처리 금지 | https://ik.imagekit.io/agmamedia/gt/issues/0310x/winkel.pdf |
| R-D09 | 직접 토크 파형은 출판 Fig.7/4 우선; 원시 파일과 시험별 교정 없으면 정량 승인 보류 | https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf ; https://www.mdpi.com/2076-3417/12/16/8027 |
| R-D10 | 독립 가진/실측 힘 및 공구 단위 보류 파이프라인을 NIST·PHM으로 시험; c3 잘못된 라벨 제외 | https://data.nist.gov/od/id/mds2-3023 ; https://www.nist.gov/open/license ; https://phmsociety.org/phm_competition/2010-phm-society-conference-data-challenge/ |
| R-D11 | 비공개 AE·기어 품질 자료는 벤치마크 획득 완료로 집계하지 않음 | https://www.mdpi.com/1999-4893/16/4/183/xml ; https://publikationen.bibliothek.kit.edu/1000199022/195847105 ; https://publications.rwth-aachen.de/record/828542/files/828542.pdf |
| R-D12 | 공개 재현/합성 해/독립 실제 패스 판정을 분리하고 입력 이력·계수·관측·오차단위·허용오차를 동결. 불확도 없으면 보류 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1016/j.cirp.2021.04.082 ; https://data.nist.gov/od/id/mds2-3023 (보류 및 가드밴드는 본 보고서 제안) |
