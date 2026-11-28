---
id: X004-webgpt
question_id: X004
domain: dispatch-loading
source: webgpt
title: 트럭 가용시간의 파편화 비용
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #4 — 가용 트럭이 적다는 진단과 별개로 남은 운행시간·위치·적재능력이 잘게 쪼개져 실제 투어를 만들지 못하는 문제를 찾아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X004 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X004 연구보고서 — GPU 자원 파편화 기울기를 자동차 지역 물류의 운송 기회 보존에 적용할 수 있는가

조사일: 2026-11-28. 방법: 일반 채팅에서 직접 웹 검색, 출판사 및 연구자 공개 원문·그림·수식·공개 저장소 문서 확인. 딥리서치 미사용.

## 0. 결론과 판정

**조건부로 가능하다. 그러나 지금 채택할 것은 새로운 배차 비용 항목이 아니라 계측 지표와 기존 배차 점수의 동점 해소 실험이다.** 트럭의 빈 적재공간이나 남은 운전시간을 모두 더하면, 개별 화물이 실제로 이용할 수 있는 연속적인 운송 기회를 식별할 수 없다. 위치, 출발·도착 시각, 운전자의 법적 상태, 견인차와 트레일러의 결합 가능성, 각 정차 후 적재 상태를 함께 고려해야 한다.

- [확립된 연구 결과] Weng 등(2023, USENIX ATC)은 GPU 공유 클러스터에서 요청 분포에 대한 잔여 자원의 배정 불가능량을 정의하고, 배정 전후 변화가 가장 작은 배정을 선택했다. 생산 트레이스 기반 에뮬레이션에서 기존 패킹 정책 대비 미할당 GPU 감소를 보고했다. 출처: https://www.usenix.org/conference/atc23/presentation/weng ; https://www.usenix.org/system/files/atc23-weng.pdf
- [확립된 물류 모델] 수거·배송 선후관계, 시간창, 적재 접근성, 축하중 및 운전자 휴식, 트레일러의 공간·시간 동기화는 각각 독립적인 제약이다. 출처: https://doi.org/10.1016/j.ejor.2016.04.016 ; https://link.springer.com/article/10.1007/s00291-021-00645-w ; https://doi.org/10.1287/trsc.1070.0226 ; https://doi.org/10.1287/trsc.1110.0400
- [연구 가설] 위 제약을 만족하는 잔여 운송 가능창에 수요 가중 파편화 함수 F를 정의하면 동일한 총 차량시간·적재량에서 놓치는 기회를 구별할 수 있다. F의 감소가 실제 정시율 및 생산 서비스 개선을 유도하는지는 미검증이다.
- [not found] 자동차 인바운드 물류에서 이 GPU FGD를 직접 이식하여 동일 차량 대수·동일 수요·동일 장부의 짝지은 실험으로 재현한 공개 논문 또는 공개 실측 결과는 이번 조사에서 확인되지 않았다. GPU에서 나온 개선율을 트럭의 기대 개선율로 인용하지 않는다.

권장 순서: (1) 정차별 실행가능성 검증기 → (2) 잔여창과 파편화 계측 → (3) 동일 총 용량 통제 반례 → (4) 독립적인 서비스 가능성 예측 검증 → (5) 기존 점수 동점 해소 A/B → (6) 비용·OTIF·법규·미완료 작지 판정. 1~6은 본 보고서의 제안이며 기존 실증 결과가 아니다.

## 1. 문제 경계와 자료의 확실성

### 1.1 대상 시뮬레이터

사용자가 제공한 과제 및 프로젝트 내부 요약(00-PROJECT-BRIEF.md, 2026-11-28)에 따라 자동차 부품 공급망의 유한 기간 이산 사건 시뮬레이션으로 가정한다. 1틱=30초, Leipzig 판은 24,780틱(약 8.6일). 차량·화물·정차를 구별하며 집하와 납품의 순서 및 법규가 제약이다. 내부 문서의 공개 URL: not found. 이는 외부 산업 통계가 아니며 해당 내부 측정의 독립 재현도 하지 않았다.

동일한 차량 수의 기준판과 실험판에서 외부 작지 발생, 품목별 수량, 납기, 초기 재고, 초기 차량 상태, 도로 및 도크 설정, 운영 정책, 법규와 장부를 동결한다. 향후 예측에만 과거 수요를 이용하고 실제 미래의 난수·작지 정보를 의사결정 시점에 누설하지 않는다. 화물 분할·환적·트레일러 교환·새 정차의 허용 여부는 기존 엔진의 정책을 상속한다. 엔진이 지원하지 않는 기능은 별도 대안 실험으로만 취급한다.

### 1.2 문헌 범위

| ID | 저자·연도·발행처 | 확인한 내용과 URL |
|---|---|---|
| S1 | Qizhen Weng, Lingyun Yang, Yinghao Yu, Wei Wang, Xiaochuan Tang, Guodong Yang, Liping Zhang, 2023, USENIX ATC, pp. 995–1008 | GPU FGD 원 논문, §2–7 및 그림/수식 직접 확인. https://www.usenix.org/conference/atc23/presentation/weng ; https://www.usenix.org/system/files/atc23-weng.pdf |
| S2 | Alibaba, 2023 공개 트레이스, GitHub | GPU 공유 작업과 노드 데이터의 정의. https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md |
| S3 | HKUST ADSL, 2023 논문 아티팩트, GitHub | 스케줄러/에뮬레이터, 실험 실행·결과 파일 안내. https://github.com/hkust-adsl/kubernetes-scheduler-simulator ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md |
| S4 | Asvin Goel, 2009, Transportation Science 43(1), 17–26 (온라인 2008) | 운전·휴식·취급활동의 일정 결합. https://doi.org/10.1287/trsc.1070.0226 ; https://aigaion.telematique.eu/index.php/attachments/single/130 |
| S5 | 유럽의회·이사회, 2006, Regulation (EC) No 561/2006, Arts. 4, 6–9, 2024-12-31 통합본 | 유럽 운전시간 및 휴식 규정. https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en |
| S6 | Corinna Krebs, Jan Fabian Ehmke, Henriette Koch, 2021, OR Spectrum 43, 835–875 | 3차원 적재와 시간창, 축하중, 하역 접근성. https://link.springer.com/article/10.1007/s00291-021-00645-w |
| S7 | Corinna Krebs, Jan Fabian Ehmke, 2021, EURO Journal on Transportation and Logistics 10, 100043; 2020 공개 working paper | 견인/트레일러 구성의 정역학, 적재 위치 변경 후 축하중 검증. https://doi.org/10.1016/j.ejtl.2021.100043 ; https://journals.ub.ovgu.de/index.php/FEMM-WPS/article/view/1954 |
| S8 | Dirk Männel, Andreas Bortfeldt, 2016, European Journal of Operational Research 254(3), 840–858 | 3L-PDP 및 재적재 제한, 공개 인스턴스 안내. https://doi.org/10.1016/j.ejor.2016.04.016 ; https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html |
| S9 | Michael Drexl, 2012, Transportation Science 46(3), 297–316 | 차량 간 위치·시간·적재 동기화 분류. https://doi.org/10.1287/trsc.1110.0400 |
| S10 | Ann-Kathrin Rothenbächer, Michael Drexl, Stefan Irnich, 2018, Transportation Science 52(5), 1174–1190 | 트럭-트레일러 시간창 및 분리/적재 이동 시간. https://doi.org/10.1287/trsc.2017.0765 ; https://logistik.bwl.uni-mainz.de/files/2018/12/LM-2016-06.pdf |
| S11 | Marlin W. Ulmer, Dirk C. Mattfeld, Felix Köster, 2018, Transportation Science 52(1), 20–37 (온라인 2017) | 미래 요청에 대비하는 잔여 시간 예산의 가치. https://doi.org/10.1287/trsc.2016.0719 |
| S12 | Haibing Li, Andrew Lim, 2001, ICTAI, pp. 160–167; SINTEF TOP, 2008 데이터 페이지 | 수거/배송 시간창 기준 인스턴스. https://doi.org/10.1109/ICTAI.2001.974461 ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ |
| S13 | Paul Glasserman, David D. Yao, 1992, Management Science 38(6), 884–908 | 공통난수의 분산 및 성립 조건. https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf |

원문 접근 범위: S1은 공식 PDF의 수식 및 해당 실험 그림을 확인했다. S6은 공개 본문(특히 §4.5), S2·S3은 공개 README를 열었다. S4·S7·S8·S9·S10·S11·S13은 공개 저자 원고/기관·출판사 초록 또는 서지·검색 색인으로 확인한 범위만 사용한다. 일부 ScienceDirect 본문은 403, 일부 기관 및 EUR-Lex 페이지는 로봇 검사/캐시 오류로 본문 재열기에 실패했으며 공식 검색 색인에서 확인한 내용으로 한정한다. S8 ZIP 다운로드 및 실행, S3 전체 소스 빌드 및 재현 실험은 not found(본 조사에서 미수행). 그 결과를 재현했다고 주장하지 않는다.

## 2. GPU FGD 원 논문의 지표와 수치

### 2.1 정의

[원 논문 §3.2, 식 (1)–(6), 알고리즘 1] 노드 n의 GPU g의 미배정 비율을 r_ng ∈ [0,1], CPU 잔여량을 c_n [코어], 작업 m의 CPU·GPU 요구량을 d_m^C [코어], d_m^G [GPU 수 또는 비율], 요청 빈도를 p_m ≥ 0, Σ_m p_m=1로 둔다. 논문이 허용하는 GPU 요구는 부분 GPU 1개 또는 정수 개의 GPU이다. GPU들의 경계를 보존한 가능 용량 표현은 다음과 같다.

$$
u_n=\sum_g \lfloor r_{ng}\rfloor+
\max_g(r_{ng}-\lfloor r_{ng}\rfloor)
$$

잔여 GPU 양 U_n=Σ_g r_ng와 u_n은 다르다. 예를 들어 0.4와 0.9 GPU는 합계 1.3이지만 하나의 완전한 GPU 요청을 수용하지 못한다.

$$
F_n(m)=
\begin{cases}
U_n,& d_m^C>c_n\ \text{or}\ d_m^G>u_n\ \text{or}\ d_m^G=0,\\
\sum_g r_{ng}\mathbf 1[r_{ng}<\min(d_m^G,1)],&\text{otherwise}.
\end{cases}
$$

$$
F_n(M)=\sum_{m\in M}p_m F_n(m),\quad
F_N(M)=\sum_n F_n(M),\quad
f_N(M)=\frac{F_N(M)}{\sum_n U_n}.
$$

F_N은 GPU 환산 개수, f_N은 미배정량 대비 비율이다. 분모 0일 때는 별도 처리한다. CPU-only 작업에 대한 GPU 잔여는 해당 작업 관점에서 사용되지 않으므로 원 지표에 포함된다. 위 수식은 CPU/GPU 중심 원 논문의 표현을 기호만 바꾸어 정리한 것이며 메모리·GPU 종류는 추가 필터가 된다.

$$
n^*,g^*=\arg\min_{(n,g)\in\mathcal A_{\mathrm{feas}}}
[F_N(s\oplus(m,n,g))-F_N(s)].
$$

실행 가능한 배정만 대상으로 가상 배정 전후의 유한 차분을 비교한다. 여기서 gradient는 미분 가능한 연속 최적화가 아니라 이산 선택의 변화량이다. 출처: Weng 등, 2023, USENIX ATC §3–4, pp. 998–1003, https://www.usenix.org/system/files/atc23-weng.pdf

### 2.2 원 연구가 보고한 수치와 분모

| 관측/실험 | 보고 수치 | 의미 및 분모 | 출처 |
|---|---|---|---|
| 혼잡 클러스터 H | GPU 배정 92%, CPU 배정 75%, 미배정 GPU 약 500개 | 생산 스냅샷, 총 GPU·CPU 대비 | S1 §2.2 https://www.usenix.org/system/files/atc23-weng.pdf |
| 절대적 파편화 정의의 둔감함 | 전체 GPU 용량 대비 5% 미만 | 소수 작은 작업만 가능해도 파편화 아님으로 처리되는 비교 | S1 §3.1 Fig.5 https://www.usenix.org/system/files/atc23-weng.pdf |
| 기본 실험 | 미할당 GPU 33–49% 상대 감소, 150–290 GPU 추가 배정 | 기존 정책과 비교, 약 6.2천 GPU 클러스터 | S1 §6.2 Fig.9 https://www.usenix.org/system/files/atc23-weng.pdf |
| 실험 초기 | 점유 노드 55–70% 감소 | GPU 배정률 20%일 때 비교 정책 대비 | S1 §6.2 https://www.usenix.org/system/files/atc23-weng.pdf |
| 포화 전 파편화 | 파편화율 24–44% 감소 | 누적 도착 GPU 요구량/총 GPU 용량=90%에서 비교 | S1 §6.2 https://www.usenix.org/system/files/atc23-weng.pdf |
| GPU 공유만 있는 변형 | 미할당 GPU 125–290개 감소 | 합성 구성의 정책 간 차이 | S1 §6.3 https://www.usenix.org/system/files/atc23-weng.pdf |
| 다중 GPU 요청 변형 | 미할당 GPU 26–45% 감소 | 다중 GPU 작업이 GPU 요구량의 50%일 때 | S1 §6.4 https://www.usenix.org/system/files/atc23-weng.pdf |
| GPU 종류 제약 변형 | 파편화 GPU 32–40% 감소 | 종류 제약 작업이 총 GPU 요구량의 33%일 때 | S1 §6.5 https://www.usenix.org/system/files/atc23-weng.pdf |
| 실험 설계 | 반복 10회, 평균·표준편차 | 복원추출 작업 인플레이션, 누적 GPU 요구량/총 용량=100%에서 미할당 비율 | S1 §6.1 https://www.usenix.org/system/files/atc23-weng.pdf |

중요한 구분: 미할당 GPU 상대 감소율 = (기준 미할당량−FGD 미할당량)/기준 미할당량. 총 GPU 대비 배정률의 퍼센트포인트 증가와 다르다. 실험은 운영 트레이스 기반의 에뮬레이션이지 대형 실서버에 적용한 현장 A/B 결과가 아니다. GPU 배정률은 연산 장치의 실측 활성시간이나 작업 완료율과도 동일하지 않다. 위 GPU 수치의 물류 효과 외삽: not found.

### 2.3 한계와 이식 가능성 판정

S1 §3.1, §4.2, §5, §6.1, §7의 가정과 본 보고서의 대응:

| GPU 원 문제 | 트럭에서 깨지는 가정 | 처리 |
|---|---|---|
| 동일 노드 안에서 호환 GPU를 서로 바꿔 배정 | 차량이 공간상 떨어져 있고 접속 가능한 도크도 다름 | 위치 및 실제 연결·이동 시간을 상태로 둠 |
| 한 요청의 순간적 다차원 배치 | 한 운송은 집하→납품 연속 일정과 자산 점유를 요구 | 실행 가능 경로 전체를 검사 |
| GPU 일부 용량 공유 | 견인차/운전자는 동일 시각 두 장소에 존재 불가, 불가분 화물 존재 | 동일 자산·시각 예약 배타성, 화물 분할 금지 상속 |
| 알려진 인기 분포 | 수요 시간대·지역·공장 상태에 따라 변동 | 현재 알려진 요청 및 별도 학습 수요 분포, 홀드아웃 검증 |
| 주어진 요청 하나에 대한 다음 배정 | 요청 둘이 동일 차량·도크·트레일러를 경쟁 | 공동 실행가능성 오라클로 중복 평가 보정 |
| 배정하면 남은 용량 감소 | 하역·휴식·회송·교환 후 잔여 용량이 복구되고 위치 변경 | 시간 확장 상태 전이, 정차별 재계산 |

출처(왼쪽 열): https://www.usenix.org/system/files/atc23-weng.pdf ; (물류 제약 근거) https://doi.org/10.1287/trsc.1110.0400 ; https://doi.org/10.1287/trsc.1070.0226 ; https://doi.org/10.1016/j.ejor.2016.04.016 . 오른쪽 열은 X004 설계 제안이다.

원 저자들도 다음 단일 요청만 보는 지표의 초기 저부하 한계와 다른 휴리스틱 결합을 논의한다(§7). 물류에서의 다단계 최적성은 더 강하게 보장할 수 없다. 직접 이식된 모형, 보편적인 최적 가중치·예측 horizon: not found. 관련 연구 Ulmer 등의 시간 예산 가치는 동적 차량 경로에서 미래 요청에 대비하는 접근을 보여주지만 FGD의 물류 실증은 아니다. https://doi.org/10.1287/trsc.2016.0719

## 3. 실행가능한 운송창 정의: 위치·법정 시간·적재·호환 정차

이 절의 상태, 수식 및 알고리즘은 X004 제안이다. 기존 PDPTW/적재/동기화 문헌을 설계 근거로 한다.

### 3.1 자산과 수요 상태의 분리

결정 시각 t [틱], 분석 종료 T=min(t+H, 판 종료 틱), H [틱]를 정의한다. 상태 s(t)는 다음을 포함한다.

| 엔티티 | 필수 상태 | 단위·불변식 |
|---|---|---|
| 견인차/동력차 v | 위치 x_v, 주행 중 도로 및 남은 거리, 운전자 ID, 결합 트레일러 ID, 가용시각, 확정 정차 목록 | km, 틱, ID. 동일 시각 중복 경로 불가 |
| 운전자 d | 마지막 적법 휴식 이후 연속운전 C_d, 일일 D_d, 주간 W_d, 2주 누계 B_d, 휴식·근무 상태 및 기한 | 틱. 운전자 교체 시 시간원장을 차량에서 분리 |
| 트레일러 h | 위치 x_h, 연결 v, 적재 한도, 치수, 현재 화물, 축구조, 장비·온도 등 종류, 예약 | kg, m³, m, 팔레트 위치 수, ID |
| 화물 i | 품목, 물리 단위 ID, 집하/납품 노드, release, 각 시간창, 수량, 질량/치수, 적재 방향·취급 제약 | 틱, kg, m, 개수. 분할 가능 여부 고정 |
| 정차 j | 노드, 서비스 시작/종료, 내릴/실을 화물 ID, 도크 규격·예약, 대기·결합/분리 가능 여부 | 틱, ID |
| 요청/후보 투어 m | 수거·배송 쌍과 순서 또는 순서 후보, 수량·유형, 공개 시각, 기한, 허용 자산 집합 | 동일 요청 ID를 여러 경로가 중복 서비스하지 않음 |

세미트레일러를 떼어낸 견인차는 적재함 있는 일반 트럭과 다르다. 트럭-트레일러 연구의 트럭 단독 서브투어를 세미트레일러 견인차의 단독 화물 운송 허가로 해석하지 않는다. Drexl (2012), Rothenbächer 등(2018): https://doi.org/10.1287/trsc.1110.0400 ; https://doi.org/10.1287/trsc.2017.0765

### 3.2 정차 전후 실행가능성

경로 π=(j_0,j_1,...,j_k)에서 j_0은 현재 위치, τ_ab(u)는 출발 u의 a→b 이동 틱, b_j는 취급 틱, [e_j,l_j]는 해당 정차의 허용 서비스 시작창이라 하자. a_j는 도착, y_j는 서비스 시작, z_j는 서비스 종료이다.

$$
a_j=z_{j-1}+\tau_{j-1,j}(z_{j-1})+\rho_j,\quad
y_j\ge\max(a_j,e_j),\quad z_j=y_j+b_j,\quad y_j\le l_j.
$$

ρ_j [틱]는 이동에 포함되지 않은 추가 휴식·결합 및 기타 활동 중 이 구간에 배정된 시간(중복 합산 금지)이다. 도크 대기나 결합 활동이 b_j에 이미 포함되면 ρ_j에서 제외한다. 실제 창이 종료 기준이면 y_j≤l_j 대신 z_j≤l_j를 적용한다. 각 지점에서 도크 점유·예약, 허용 정차, 재고의 물리적 확보, 기존 확정 운송의 마감 및 자산 배타성을 검사한다. 같은 운송 요청의 수거가 배송에 선행한다. 마감이 비용으로만 처리되는 작지를 임의로 하드 제약으로 변경하지 않는다. 하드 정차창과 소프트 작지 납기는 구분한다.

적재 화물 집합 L_j^−, L_j^+는 각각 정차 직전·직후, U_j는 하역 집합, P_j는 적재 집합이다.

$$
U_j\subseteq L_j^-,\quad
L_j^+=(L_j^-\setminus U_j)\cup P_j,\qquad
Q_{hj}^r=\sum_{i\in L_{hj}^+}q_i^r\le C_h^r.
$$

r은 자원 차원(질량 kg, 체적 m³, 팔레트 슬롯 개수), q_i^r은 화물 요구량, C_h^r은 트레일러 허용량이다. 이 부등식은 필요조건이지 3차원 적재의 충분조건이 아니다. 각 상자의 방향 선택, 적재함 경계, 상자 중첩 금지, 지지면, 적재 순서, 하역 통로, 취급장비 및 품목 혼재 제한을 검증한다. 재적재 허용/금지는 기존 정책에 따르며 허용 시 이동·취급 비용과 시간이 누락되지 않아야 한다. 근거: Männel & Bortfeldt(2016), EJOR https://doi.org/10.1016/j.ejor.2016.04.016 ; Krebs 등(2021), OR Spectrum https://link.springer.com/article/10.1007/s00291-021-00645-w

### 3.3 축하중: 총중량을 줄여도 불가능해질 수 있는 이유

단순 2지점 지지 정역학을 예로 들면, 앞축을 원점으로 한 화물 중심거리 x_i [m], 축간거리 L [m], 질량 m_i [kg], 공차 앞/뒤축 질량 환산 A_f^0,A_r^0 [kg]에 대해:

$$
A_r=A_r^0+\sum_i m_i x_i/L,\qquad
A_f=A_f^0+\sum_i m_i(1-x_i/L).
$$

A_f,A_r은 kg 환산 축하중으로 힘(N)은 gA이다. 각각의 허용 최소·최대 범위를 만족해야 한다. x_i가 지지점 범위 바깥에 있을 때 한쪽 반력의 기여가 음수가 될 수 있어, 특정 화물을 하역해 총 질량이 줄었는데도 반대편 축하중이 증가할 수 있다. 견인차+세미트레일러는 킹핀과 트레일러 축군의 반력을 먼저 구하고, 킹핀 반력을 견인차의 축으로 전달하는 실제 구성별 정역학을 적용한다. 위 2축 식을 모든 트레일러 구성에 무조건 적용하지 않는다. 출처: Krebs & Ehmke (2021), https://doi.org/10.1016/j.ejtl.2021.100043 ; Krebs 등(2021) §4.5 식 (4)–(10) https://link.springer.com/article/10.1007/s00291-021-00645-w

회귀 테스트 예(본 보고서 합성): L=4m, A_f^0=3000kg, A_r^0=4000kg, 뒤축 상한 9000kg. 화물 A=1000kg, x_A=−1m; B=3500kg, x_B=6m. 초기 뒤축은 4000−250+5250=9000kg, 앞축 2500kg. A만 먼저 하역하면 뒤축 9250kg, 앞축 1250kg으로 뒤축 상한 위반. 나머지 제약은 만족한다고 가정하는 단위 시험이며 실제 차량 인증용 제원 아님. 정차 이후 재검증이 없으면 통과하는 버그를 잡는다. 실차 측정 또는 제조사 인증 하중: not found.

### 3.4 법적 운전시간

EU 규정 561/2006 제6–8조의 기본값: 연속 운전 4.5h 후 45min 휴게, 일일 기본 운전 9h, 정규 일일 휴식 11h. 주간 운전 56h, 연속 2주 90h, 일일 10h 연장(주당 최대 두 번), 분할 휴게·단축 휴식 등 예외 조항이 있다. 출처: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en

30초/틱 환산(위 법정 기본값의 산술 변환): 540, 90, 1080, 1320틱. 내부 요약이 밝힌 기존 구현과 이 값은 일치하나, 주간·2주 누계 및 예외의 실제 코드 지원 여부는 not found. 기존 구현에 없는 규칙을 FGD 실험팔에만 추가하지 않는다. 실차 법규 준수 인증은 별도 업무이다. 다른 국가 판에서는 해당 판에 설정된 동일 법규 모델을 유지한다.

연속 및 일일 운전 누계는 운전 동안만 증가시키고 적법한 활동 완료 시에만 해당 누계를 초기화한다. 휴게 상태 자동기계 ℒ_d는 주행·다른 작업·대기·휴식의 시간 및 기한을 상태 전이로 기록한다.

$$
R_d(t)=\min(L_C-C_d(t),L_D-D_d(t),L_W-W_d(t),L_B-B_d(t))
$$

R_d는 추가 휴식/일일 재시작 없이 남은 운전 틱의 한 상계이다. 적용 대상인 누계만 포함하며, 이것이 해당 경로의 실현 가능 시간을 모두 결정하지 않는다. 휴게·일일 휴식 완료 후 새로운 허용량을 평가하는 ℒ_d의 경로 전이가 필요하다. 하역/적재 활동은 자동 휴식으로 인정하지 않는다. 근거: Goel(2009), Transportation Science https://doi.org/10.1287/trsc.1070.0226 ; EU 규정 위 URL.

### 3.5 잔여 운송 가능창

w=(v,d,[a,b),x(a),x^*,deadline,ℒ_d,h,L_h,예약 상태)로 표현한다. a,b는 같은 자산의 가용 구간 시작·종료 틱, x(a)는 시작 위치, x^*는 기존 예약을 이어갈 때 필요한 종료 위치, deadline은 기존 확정 활동이 시작될 시각이다. 경로 삽입을 허용할 때에도 기존 확정 정차의 시각·화물을 보존해야 한다.

$$
\mathcal W_m(s)=
\{(v,d,h,u,\pi):t\le u<T,\ \pi\text{ is feasible from }s,\ 
m\text{ served},\ \pi\text{ preserves commitments}\}.
$$

여기서 u는 출발 앵커, π는 모든 수거·납품 및 필요한 복귀/후속 예약·결합/휴식까지 포함한 운송 경로이다. 후보 투어가 복수 트레일러를 쓸 때에는 h를 일정으로 확장한다. 고정된 강제 복귀를 폐지하거나 임의의 위치에서 트레일러가 순간이동하도록 허용하지 않는다.

정차마다 실제 상태를 읽어 가용창을 업데이트한다. 장래 가용창은 당시 알려진 예약과 동일한 예측 모델로 생성한 조건부 투영값이며 실제 미래가 아니다. 후보 탐색의 시간 초과, 누락된 치수, 미확인 호환성은 infeasible이 아니라 unknown으로 기록한다.

## 4. 수요 가중 파편화 함수와 한계 변화량

### 4.1 분모와 의미

제안하는 1차 자원은 불가분인 견인차의 시간이다. 유효한 운송창의 길이를 틱으로 세되, 같은 견인차의 같은 틱을 여러 트레일러 후보·여러 출발 후보에 중복 합산하지 않는다. 특정 견인차 v에서 [t,T)의 이미 확정된 운송 활동을 제외한 자유 계획 구간을 서로 겹치지 않는 최대 가용 구간 w로 분해한다. 확정된 정비/휴식의 틱은 자유 구간에서 제외한다. 구간 경계를 임의 분할하여 파편화를 인위적으로 높이지 않는다. 미리 예약된 자유 구간의 출입 조건과 운전자 휴식 전이까지 가능성 검사에 포함한다. 단순 빈 시간과 법적으로 운전 가능한 시간은 같지 않다.

$$
c_w(s)=b_w-a_w\quad[\mathrm{tractor\!-\!tick}],\qquad
U(s)=\sum_{w\in W(s)}c_w(s).
$$

기존 투어의 적재공간 삽입 가능성은 §4.5의 별도 지표로 측정한다. 그 시간까지 1차 자유 견인차 시간에 더하지 않는다.

대상 요청 분포 M_t는 결정 시각에 공개된 미서비스 요청 중 즉시 검토할 후보들의 원 요청 ID 또는 과거 학습한 요청 유형이다. 동일 요청의 여러 투어 후보는 하나로 묶는다. 비교할 모든 가상 배정은 동일한 M_t, H, 가중치, 확정 약속, 예측 모형을 사용한다. 현재 선택하는 요청이 같은 경우, 그 요청을 M_t에서 제외한 나머지 독립 기회에 대하여 이전 상태와 이후 상태를 비교한다. 서로 다른 현재 요청을 선택하는 경우에는 서비스 자체의 차이를 F로 보상하지 않도록 동점 해소 대상에서 제외하거나 별도로 공통 probe 세트를 사용한다.

가중치 α_m ≥ 0은 수요 건수, 발생 빈도 또는 사전 고정된 물량 가중치를 나타낸다. 1차는 요청 1건당 동일 가중치, 유형 집계 시 그 유형의 건수 n_m. 임의로 정시율 가중치를 최적화하여 평가 기준을 바꾸지 않는다.

$$
p_m=\alpha_m/\sum_{k\in M_t}\alpha_k,\qquad \sum_{m\in M_t}p_m=1.
$$

M_t가 비어 있거나 가중치 합이 0이면 F와 비율을 NA로 둔다. 수요 없음은 파편화가 아니라 측정 대상 없음이다. 기준 참고: Weng 등(2023)의 확률 가중식 https://www.usenix.org/system/files/atc23-weng.pdf ; 잔여 시간 가치의 별도 물류 근거 Ulmer 등 https://doi.org/10.1287/trsc.2016.0719

### 4.2 1단계 실행 가능성에 대한 통계적 파편화

$$
I_{wm}(s)=\mathbf1[
\exists (v,d,h,u,\pi)\in\mathcal W_m(s)
\text{ whose added tractor duty fits in }w].
$$

가능성 검사에서 w의 종료 조건, 기존 약속, 트레일러·도크·물량의 중복 예약을 확인한다. 한 요청에 여러 경로가 있어도 I는 최대 1이다. 일단은 하나의 가용 구간에서 독립적으로 수행 가능한 추가 투어를 평가한다. 여러 자유 구간에 걸쳐 휴식을 포함하는 경로가 가능하면, 휴식 포함 시간 확장 경로와 자원 점유 마스크를 이용한 확장 오라클로 검증하고 1단계의 범위 제한을 기록한다.

$$
f_w(s)=\sum_m p_m(1-I_{wm}(s)),\qquad
F(s)=\sum_w c_w(s)f_w(s).
$$

$$
\phi(s)=F(s)/U(s),\qquad A(s)=U(s)-F(s).
$$

F는 요청 분포가 주어졌을 때 해당 자유 구간을 쓸 수 없는 기대 자유시간 [견인차·틱], φ는 미점유 계획시간 대비 그 비율(무차원), A는 호환되는 기대 시간 [견인차·틱]이다. 0≤F≤U이고 U=0이면 F=0이나 φ=NA이다. F=0이어도 자유시간이 0일 수 있으므로 양과 비율 및 U를 반드시 병기한다. F와 A는 실제 운송 가능 건수도 법적 운전시간도 아니다. 작은 요청 하나가 긴 구간을 사용 가능하다고 하면 구간 전체에 I=1을 부여한다는 근사다. 필요 시 구간의 각 출발 틱을 앵커로 분해하되 전체 경로의 완수 여부를 확인하고, 후반 출발 불가능분을 단순한 계획 경계 효과와 구분한다.

절대 파편화량과 수요 적합 잉여의 구분:

$$
F_{\mathrm{abs}}(s)=\sum_wc_w(s)\mathbf1[\forall m\in M_t:I_{wm}=0].
$$

F_abs는 현재 후보를 전혀 서비스할 수 없는 시간이다. F는 일부 수요에만 사용 불가능한 시간도 가중한다. F_abs≤F이며, F_abs=0이라도 F>0일 수 있다. 수요 집합에 유효한 새 후보가 생기면 이전의 절대 파편화가 사라질 수 있다. 영구적으로 버려지는 용량이라고 부르지 않는다.

| 시간/용량 상태 | 분류 | 기록 |
|---|---|---|
| 확정 운송·하역·필수 회송·도크 대기 중 | 점유 | 운행/취급/대기/빈 회송별 틱 |
| 정비·법정 휴게 등으로 확정적으로 가용 불가 | 비가용 | 자유 구간에서 제외, 원인 별도 |
| 자유 시간이고 해당 후보에 사용할 수 있음 | 유효 잉여 | A 및 I=1 |
| 자유 시간인데 일부/모든 후보에 부적합 | 상대/절대 파편화 | F 및 F_abs |
| 후보 수요 없음 또는 계산 불확실 | 수요 없음/unknown | NA 및 계산 커버리지 |

Unknown은 별도 행렬로 기록한다. F_lower는 unknown을 적합으로 간주, F_upper는 unknown을 부적합으로 간주한 동일 식이며 진짜 F가 그 사이에 있다(동일 후보 정의 및 알려진 판정이 정확할 때). 변화량 구간이 겹치거나 시간 예산 초과면 기존 동점 해소로 복귀한다. 시간 초과를 파편화로 몰아가지 않는다.

### 4.3 총량 부족과 파편화 및 중복 기회

개별 가능성 I가 높아도 모든 후보를 동시에 서비스할 수 있다는 뜻은 아니다. 예: 요청 2개가 같은 차량·동일 시간대에만 가능하면 둘 다 I=1일 수 있으나 둘 모두 수행할 수 없다. 이를 교정할 독립 오라클은 수요 ID와 자산별 시간 구간의 충돌을 적용한 작은 set-packing 문제이다.

R(s)는 가능한 완결 투어의 유한 집합. x_r∈{0,1}은 경로 채택, A_ir=1은 요청 i 포함, B_kr=1은 자원-틱 k 점유(견인차, 운전자, 트레일러, 도크 슬롯, 사용 가능한 출발 물량 예약 등), C_k는 자원별 허용 점유 수, u_i≥0은 건별 가치(첫 시험은 1건=1)이다.

$$
V(s)=\max_x\sum_{r\in R(s)}x_r\sum_i u_i A_{ir}
$$
$$
\sum_r A_{ir}x_r\le1\quad\forall i,\qquad
\sum_r B_{kr}x_r\le C_k\quad\forall k.
$$

x는 개별 경로의 연쇄 및 선후 제약을 만족해야 한다. 다중 경로가 연속 사용되는 경우 위치·시간·상태 연결을 포함한 완전한 duty 또는 네트워크 흐름 모델로 확장한다. 단순 비중첩만으로는 위치 연결이 성립하지 않는다. V의 단위는 가중 서비스 건수이며 F와 단위가 다르다. 소규모 사례에서는 완전 열거로 정답을 만들고, 큰 사례는 오라클의 하한/상한·최적성 갭을 함께 보관한다. 독립 solver가 후보 생성기 오류를 그대로 공유하지 않게 한다.

같은 총량의 낙관적 pooled relaxation에서 얻는 V_pool은 동일 후보·서비스 요구, 총 자원량은 유지하되 위치·연속성·호환·개별 자산 경계를 일부 완화한 상계로 설계한다. 반드시 실제 가능한 해를 포함하도록 완화한다.

$$
D_{\mathrm{total}}=\sum_i u_i,\quad
D_{\mathrm{short}}=D_{\mathrm{total}}-V_{\mathrm{pool}},\quad
D_{\mathrm{frag}}=V_{\mathrm{pool}}-V,\quad
D_{\mathrm{total}}-V=D_{\mathrm{short}}+D_{\mathrm{frag}}.
$$

D_short는 그 완화 모델에서도 부족한 가중 수요, D_frag는 물리·시간·호환 경계로 인해 사라진 가중 서비스 상계 차이이다. pooled relaxation은 현실의 운송 정책이 아니며 법규 위반 경로를 실행하지 않는다. 완화 집합에 따라 값이 바뀌므로 명세를 고정한다. 이 식은 X004의 독립 진단 제안이며 실제 데이터로 검증되지 않았다. 참고: Rothenbächer 등(2018)의 경로 기반 set-partitioning/labeling https://doi.org/10.1287/trsc.2017.0765

### 4.4 배차 행동의 파편화 기울기와 비교 점수

a는 지금 확정할 행동(차량/운전자/트레일러 선택 및 투어/정차 삽입), s^a=commitShadow(s,a)는 실제 시계를 진행시키지 않고 동일 t에서 예약·예정 위치·적재·법정 상태의 향후 투영만 갱신한 사본이다. 이동 종료 시각이 서로 다른 두 상태를 직접 비교하지 않는다.

$$
\Delta F_a=F(s^a;M_t,H)-F(s;M_t,H).
$$

최소화 방향은 ΔF_a가 작은 쪽이다. 확정 운송이 기존 파편을 소비하면 ΔF<0일 수도 있다. 실제 유효 잉여의 증감과 구별하기 위해 다음을 저장한다.

$$
\Delta F=\Delta U-\Delta A.
$$

잔여시간을 불필요하게 많이 소비하면 F가 감소하는 역설이 생길 수 있다. 그래서 모든 행동에 대한 단독 ΔF 최소화 정책을 바로 배치하지 않는다. 특히 현재 요청, 확정 서비스, 길이 또는 사용 자원량이 다른 행동 비교에는 ΔU와 ΔA 및 V를 같이 검토한다.

기존 높은 값 우선 점수를 S_0(a)라 하고, a가 실행 가능한 경우에 한하여 최고 S_0와의 차가 ε 이하인 집합을 정의한다.

$$
\mathcal T_\epsilon(s)=
\{a\in\mathcal A_{\mathrm{feas}}:S_0^{max}-S_0(a)\le\epsilon\}.
$$
$$
a^*=\operatorname{argmin}_{a\in\mathcal T_0(s)}\Delta F_a.
$$

첫 실험은 ε=0(엔진이 원래 사용하던 점수 양자화/동등성 그대로) 및 같은 요청 서비스의 진정한 동점 집합이다. 기존 점수 비교와 tie set 정의를 대조팔도 동일하게 사용한다. 남는 동점은 기존 tie-breaker. 이후 ε>0 근접 동점이나 S_0−λΔF 같은 가중 합은 명확히 분리한 대안 실험이다. λ의 단위는 점수/(견인차·틱)이며 기존 장부의 돈 환산율이 아니다. 경험적 최적 λ: not found.

| 점수 | 정의/단위 | 놓치는 것 |
|---|---|---|
| 거리 | ΔD_a [km], 작을수록 선호 | 도크 대기·휴식·품목 및 미래 호환성 |
| 점유시간 | ΔB_a=추가 예약 견인차·틱, 작을수록 선호 | 동일 길이의 시간창 위치·연속성 |
| 순수 패킹 | 예: Σ_r β_r(C_h^r−Q_h^r)/C_h^r, 무차원, β 합=1; 적재 차원별 best-fit | 이동·시간·결합·하역 순서; 안전성은 별도 검사 |
| 기존 S_0 | 동결된 엔진 점수 및 원래 단위 | 일부 운송 기회의 희소성 |
| ΔF | 위 기대 불일치 자유시간 변화, 견인차·틱 | 기회 간 충돌·가동시간 소비 및 다단계 미래 |
| V | 독립 오라클 가중 서비스 건수 | 예측 밖의 요청 및 실제 하류 공정의 재료 동시 충족 |

거리/점유시간/패킹 점수는 진단·비교 팔의 정의 예이다. 본 실험에서는 기존 S_0 및 기존 비용 계산식을 교체하지 않는다. 원 GPU FGD 비교 정책 근거: https://www.usenix.org/system/files/atc23-weng.pdf ; 시간 예산 근거: https://doi.org/10.1287/trsc.2016.0719

### 4.5 트레일러·견인차·화물의 기여 분리

1차 F에 적재공간을 억지로 더해 kg+틱 같은 물리적으로 의미 없는 합을 만들지 않는다. 적재 상태가 이미 배정된 투어라도 현재 계획에 삽입할 수 있는 신규 화물이 있을 수 있으므로 별도 트레일러 잔여공간시간 계측을 둔다. 동일 트레일러·틱의 적재 여유를 한 번만 센다.

$$
c_{hk}^{r}=\max(0,C_h^{r}-Q_{hk}^{r}),\quad
F_{\mathrm{load}}^{r}=\sum_{h,k}c_{hk}^{r}\sum_m p_m(1-J_{hkm}).
$$

k는 투영된 구간의 틱, r은 kg/m³/팔레트 슬롯 등 하나의 차원, J_hkm은 해당 트레일러·틱을 포함하는 추가 화물 운송 경로가 전체 정차·일정을 보존하면서 가능한가의 지표이다. 여기에는 삽입 후 하역 접근성 및 실제 견인차/운전자 연결도 포함한다. F_load 단위는 kg·틱, m³·틱 등이며 합치지 않는다. 분모 Σ_hk c_hk^r, 0일 때 NA. 활동 중인 트레일러의 삽입 여유와 1차 견인차 자유시간을 중복 비용으로 쓰지 않는다.

불가능 원인 분석: 정차 창, 운전시간, 위치 및 연결, 적재량, 3D/축하중, 도크, 수거·배송 순서, 재고 및 계약을 개별 플래그로 보관한다. 각 원인만 가상 완화하여 I가 0→1이 되는지 검사하면 해당 조건이 단독 병목인지 알 수 있다. 예를 들어 견인차를 그대로 두고 트레일러 종류만 바꾼 counterfactual, 적재량은 그대로 두고 하역 순서만 바꾼 counterfactual을 만든다. 원인 간 상호작용이 있으므로 각 기여를 단순 합산하지 않는다. 필요하면 모든 제약 그룹의 부분집합에서 오라클 V를 비교한 Shapley식 평균 한계 기여를 별도 진단으로 정의할 수 있으나, 해당 계산은 실제 정책이 아니다. 기여도에 대한 차량별 공개 계측 자료: not found. 관련 연구: https://doi.org/10.1287/trsc.1110.0400 ; https://doi.org/10.1287/trsc.2017.0765 ; https://link.springer.com/article/10.1007/s00291-021-00645-w

## 5. 공개 데이터와 아티팩트, 물류 트레이스 대응 설계

### 5.1 원 자료 확인

| 자료 | 실제 확인한 공개 자료와 데이터 범위 | URL |
|---|---|---|
| Alibaba GPU 2023 trace | README의 전체 노드 1,523개, GPU 노드 부분집합, 작업 8,152개, CPU milli, 메모리 MiB, GPU 개수·종류·GPU milli, 작업 생성/배정/삭제 시각 초 | https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md |
| 입력 스키마 | openb_node_list_all_node.csv, openb_node_list_gpu_node.csv, openb_pod_list_default.csv 및 gpu spec 변형, prepare_input.sh 안내 | https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/data/README.md |
| FGD 구현 | HKUST ADSL Kubernetes Scheduler Simulator, Go, Apache-2.0 표기, FGD 및 BestFit/DotProd/Packing/Clustering/Random, 예제와 Docker 안내 | https://github.com/hkust-adsl/kubernetes-scheduler-simulator |
| 재현 방법 | 실험 생성·실행·로그 분석, expected_results 캐시, 시드 42–51 예제, allocation/fragmentation/failure 결과 | https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md |
| 물류 PDPTW | 약 100/200/400/600/800/1000 task 규모 데이터 ZIP, pickup/delivery 짝, Euclidean 거리 및 시간, 기준 해 | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ |
| 3L-PDP | Männel & Bortfeldt (2016), 54개 인스턴스와 재적재 변형, 대학 연구자 페이지에서 데이터 안내 확인(파일 내용 재검증 not found) | https://doi.org/10.1016/j.ejor.2016.04.016 ; https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html |
| 3L-VRPTW/적재 | Krebs 등(2021), 논문의 적재 실험과 상세 결과 공개 저장소 안내 | https://link.springer.com/article/10.1007/s00291-021-00645-w ; https://github.com/CorinnaKrebs/Results |
| TTRPTW | Rothenbächer 등(2018), 연결/분리, 시간창, 적재 이동 시간 모델 및 벤치마크 연구. 기계 판독 인스턴스 ZIP 직접 검증: not found | https://doi.org/10.1287/trsc.2017.0765 |

GPU 아티팩트의 연구용 실행 절차: README에 따른 Go 의존성 및 빌드(go mod vendor, make), 또는 연구자가 안내한 qzweng/kubernetes-scheduler-simulator:atc23 Docker 이미지, bin/simon apply의 예제 설정 실행, data/README에 따른 YAML 입력 준비, experiments/README의 run_scripts/generate_run_scripts.py 및 scripts/generate_config_and_run.py와 분석 스크립트 사용. 원 소스의 실행 결과가 아닌 문서상 절차이다. 재현 시 커밋 SHA, Docker 이미지 digest, CSV 해시, config, seed, 결과의 배정률/파편화율 분모를 저장한다. 실제 실행 결과·현재 Docker 이미지 digest·정확한 FGD 구현 함수의 파일/라인 검증은 not found. 출처: https://github.com/hkust-adsl/kubernetes-scheduler-simulator ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md

### 5.2 트럭-window equivalent: 공개 재현용 스키마 제안

| 파일명(제안) | 키 및 필드 | GPU 데이터에서 대응하는 개념 |
|---|---|---|
| tractors.csv | tractor_id, driver_id, region, node_id, ready_tick, attached_trailer_id, type, status | node 식별 및 가용 상태 |
| trailers.csv | trailer_id, node_id, ready_tick, kg_max, volume_m3, dimensions_m, slot_count, axle_geometry, type, compatible_tractor_types | GPU 종류 및 개별 장치 경계 |
| driver_events.csv | driver_id, tick, activity, continuous_drive_ticks, daily_drive_ticks, weekly_drive_ticks, rest_state | CPU/GPU 동시 가용 제약의 시간적 확장 |
| loads.csv | load_id, order_id, part_id, release_tick, pickup_node, delivery_node, earliest/latest, qty, mass_kg, dimensions_m, compatibility, splittable | pod 요청 및 유형 |
| nodes_arcs.csv | from_node, to_node, departure_bin, drive_ticks, km, allowed_vehicle_types | GPU에서는 없는 이동 제약 |
| stops.csv | tour_id, seq, planned_tick, actual_tick, dock_id, load_ids_unload, load_ids_pickup, handling_ticks, action | 예약·서비스 활동 및 순서 |
| docks.csv | dock_id, node, slots, windows, access_types, coupling_permission | 추가 자원 |
| windows.csv | decision_id, state_hash, window_id, tractor_id, start_tick, end_tick, start_node, next_required_node, free_ticks, legal_state_hash | 노드의 잔여 용량 |
| candidates.csv | decision_id, request_id, candidate_id, ordered_stops, feasible_status, fail_mask, solver_ms, model_version | 작업 배정 후보 및 필터 |
| fragmentation.csv | decision_id, arm, seed, candidate_id, U_before/after, F_before/after, phi, F_abs, A, V_bounds, unknown_weight, p_version, H, deltaF, deltaU, deltaA | GPU 파편화 양·율 및 배정 결과 |
| realized.csv | seed, arm, work_order_id, due_tick, close_tick, delivered_qty, delivery_tick, stopped_ticks, cost_components, violations | 물류 고유 서비스 및 장부 결과 |

GPU 원 자료의 creation_time/scheduled_time/deletion_time은 초 단위이지만 이를 트럭의 수거·배정·납품 시간으로 등치하지 않는다. 단지 이벤트 테이블을 설계하는 참고다. 트럭 trace는 엔진에서 별도로 생성한다. 원 자료 스키마 출처: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md

고객·시설 ID는 비식별화하고 차량/운전자/트레일러/화물 참조 무결성 유지. 입력 manifest에 판, seed, 시뮬레이터 버전, 정책 버전, 법규 설정, 가격 및 장부 버전, 트레이스 해시, 공개 시각 정의를 둔다. 이벤트 순서가 같은 틱에 겹칠 경우 기존 엔진의 tie-order를 재현한다. 정차 전후 스냅샷 및 독립 검사기의 결과를 함께 저장한다. 이 통합된 자동차 OEM 공개 트레이스(실제 운전자 법정 잔여시간, 축하중·트레일러 위치, 화물 치수, 정차 및 작지 장부의 연결): not found. 따라서 공개 PDPTW와 3L-PDP/TTRPTW 자료는 제약 단위시험용이며 자동차 운영 통계의 대체가 아니다.

## 6. 동등 총량 통제 사례 및 수치 예제

아래 수치는 전부 X004의 합성 단위 테스트이며 산업 수치 또는 이미 실시한 시뮬레이터 실험이 아니다. 기존 FGD, PDPTW, 적재·동기화 문헌의 구조에서 착안했다. https://www.usenix.org/system/files/atc23-weng.pdf ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://doi.org/10.1287/trsc.1110.0400 ; https://link.springer.com/article/10.1007/s00291-021-00645-w

### 6.1 시간창, 공간창, 적재창을 하나씩 교란

모든 경우 같은 차량 수와 명목 총 용량, 같은 외부 요청을 유지하고 하나의 경계만 바꾼다. 비교 시 자유시간 U, 잔여 적재량 합, 도크·이동·법규 및 동일 수요의 일치 여부를 assert한다.

| 테스트 ID | A 상태 | B 상태 | 수요 및 예상 정답 |
|---|---|---|---|
| X004-C01 시간 분절 | 두 자유창 60, 0분 | 30, 30분 | 불가분 투어 60분. 둘 모두 자유시간 60분, A는 1건 가능·F=0, B는 0건·F=60분 |
| C02 위치 | 적합 차량이 집하·납품 시간창 도달 | 동일 차량 수·잔여시간이지만 다른 위치 | 동일 1건 요청; 도달 불가라면 B에 파편 발생 |
| C03 적재 분절 | 두 차량 여유 8, 0 슬롯 | 4, 4 슬롯 | 분할 불가 6슬롯 화물; 총량 8, A 가능/B 불가 |
| C04 차종·도크 | 유일 적합 트레일러가 견인차와 같은 위치 | 같은 트레일러·견인차 대수, 위치 교환 | 연결 이동 시간이 마감 초과이면 B 불가 |
| C05 휴식 경계 | 총 남은 운전시간이 한 운전자에 연속 확보 | 동일 합계가 여러 운전자/휴식 전후로 분절 | 적법 휴게 포함 경로가 기한을 충족하지 못하면 B 불가 |
| C06 정차 후 적재 | 적절한 하역 순서/축배분 | 동일 질량과 초기 적합 상태, 하역 후 축초과 | §3.3 합성 하중 테스트 및 독립 검사 |
| C07 공유 자원 | 요청 두 개에 서로 다른 자산/도크 | 두 요청이 같은 자산·시간만 공유 | I 개별 통과를 같게 설계, V는 A=2, B=1 |
| C08 후보 없음 | 자유시간 있음, 알려진 요청 없음 | 같은 시간, 부적합 후보 존재 | A는 NA, B만 F_abs>0 |
| C09 포화 | U=0 | U>0이나 전부 불가능 | A는 F=0, φ=NA, B는 φ=1. F 단독 비교가 잘못됨 |
| C10 미래 회복 | 현재 부적합, 휴식 후 정상 복귀 | 복귀 후에도 마감 불가능 | 시간 확장 경로로 구분, 현재 스냅샷 지표의 한계 검증 |
| C11 정차 삽입 | 동일 적재량이지만 통로 확보 | 화물 위치 때문에 예정 하역 막힘 | 체적 best-fit만 같은 경우 J가 다름 |
| C12 무효 지표 | 모든 요청이 동질적·충분한 여유 | 동일 총량, 어떤 선택도 서비스에 영향 없음 | 차이를 과장하거나 비용만 늘리면 기각 |

C01은 30초 단위에서 A=(120,0)틱, B=(60,60)틱이다. U=120 견인차·틱, p=1. F_A=0, F_B=120, φ_A=0, φ_B=1. A,B의 동일 총 자원량으로 인해 단순 활용률은 구별할 수 없지만 제안 지표는 구별한다. 시간창 분절 때문에 불가능한 요청을 대상으로 한 수학적 예이지 실제 판의 개선 결과가 아니다.

### 6.2 동점 해소의 최소 반례

같은 위치의 두 트럭 A,B가 각각 60분 자유창을 보유, 같은 현재 화물 X를 60분에 운송 가능하며, 기존 점수·거리·점유시간·적재량은 동일하다고 가정한다. 알려진 다른 요청 Y는 차종 호환성으로 A에서만 가능하고 전체 60분을 필요로 한다. 평가 수요는 M={Y}로 고정(p_Y=1). X와 Y는 같은 창에 중복 수행할 수 없다.

| 상태 | A 자유시간 | B 자유시간 | U(분) | F(분) | φ | Y 가능 | ΔF(분) |
|---|---:|---:|---:|---:|---:|---|---:|
| 전 | 60 | 60 | 120 | 60 | 0.5 | 예 | — |
| X를 A에 배정 | 0 | 60 | 60 | 60 | 1 | 아니오 | 0 |
| X를 B에 배정 | 60 | 0 | 60 | 0 | 0 | 예 | −60 |

ΔF 최소인 B 배정을 선택하면 A를 Y에 보존한다. 후속 외부 수요 Y가 실제로 존재하고 정차 및 도크가 독립이면 X와 Y 2건 서비스, A 배정은 X 1건만 가능하다. 기존 동점 해소가 A를 고르는 것으로 설정하면 처리 건수 1→2. 이는 계산으로 얻은 합성 사례의 기대 정답이다. 실제 차량 수 증설 효과 또는 비용 절감 주장 아님. 틱 환산 시 위 분 값을 2배 한다.

반대로 Y가 취소되거나 다른 차량이 뒤늦게 적합해지면 보존의 가치가 사라진다. F가 개선되어도 이미 정해진 조립의 다른 필수 부품이 부족하면 작지 정시율이 개선되지 않을 수 있다. 그 여부는 아래 실제 판의 평가에서 판정한다.

## 7. 실험 계획 — 동일 장부, 동일 외부 수요, 동일 법규, 짝지은 시드

### 7.1 팔 구성 및 동결 계약

| 팔 | 변경 | 목적 |
|---|---|---|
| A0 | 현재 S_0, 현재 후보 생성기·필터·기존 동점 해소 | 봉인 기준판 |
| A1 | A0와 동일, F/φ/V 계측만 수행, 정책 변경 없음 | 계측의 무영향 검증 |
| B1 | A0와 동일, 동점이며 같은 현재 요청/서비스인 후보에서 ΔF 최소, 나머지는 기존 방식 | 핵심 인과 비교 |
| C1 | 동일 동점 집합에서 추가 거리 최소 | 거리 대안 |
| C2 | 동일 동점 집합에서 추가 점유시간 최소 | 시간 대안 |
| C3 | 동일 동점 집합에서 pure packing | 적재 대안 |
| C4 | 같은 동점 집합에서 단순 요청 커버리지 또는 A 최대 | F가 특유의 추가 가치를 갖는지 비교 |
| E1 | ε>0 또는 별도 λ, 예측 수요 사용 | 1차 판정 이후 별도 등록 대안 |
| O | 소규모 오프라인 V 오라클/완전 열거 | 독립 진단; 운영 정책 비교가 아님 |

A1은 A0와 이벤트·장부 해시가 같아야 한다(실행시간과 계측 로그만 제외). 아니면 실험 중단. B1의 후보 생성기, 보이는 데이터, 시간 예산, 차량·운전자·트레일러·초기 상태 및 기본 점수는 A0와 같다. 법규 검사는 두 팔 동일한 엔진 검증기를 사용한다. 배차 정책 외 어떤 레버도 변경하지 않는다. F 계산 실패나 제한 초과 시 기존 동점 해소로 복귀. fallback 빈도와 변경된 결정 수를 기록한다. 동점이 없으면 실험은 무노출로 판정하며 임의로 ε를 넓혀 효과를 만들지 않는다.

### 7.2 검증의 두 단계: 예측과 실제 서비스

**I. 결정 독립 진단.** C01~C12 및 봉인 기준판에서 추출한 동일 U/적재량 조건의 상태 쌍에서 현재 후보 외의 홀드아웃 요청을 표본추출한다. 검증 요청의 실제 데이터는 F의 학습·가중치 튜닝에 사용하지 않는다. 단순 I를 그대로 정답으로 재사용하지 말고 독립 완전 열거/제약 solver의 완결 가능한 요청 수 V 및 일정 검증 결과를 정답으로 한다. 각 상태의 단순 이용률·거리·점유시간·패킹에 F를 추가한 예측기를 비교한다. 요청별 가능/불가능 AUROC 또는 PR-AUC(양성=실행가능 요청), 확률 Brier score = (1/n)Σ_j(p̂_j−y_j)^2, 순위 Spearman ρ(예측 A/낮은 F와 V/실현 서비스의 순위), 동일 총량 상태 쌍의 정답 순서 적중률을 기록한다. p̂_j는 검증 전 고정된 적합 가능성 예측값, y_j는 독립 정답 0/1. 동일한 시드·판의 상태가 학습/검증으로 섞이지 않도록 그룹 분리한다.

**II. 정책 효과.** Leipzig 판을 1차, 나머지 판을 전이 검증으로 둔다. 독립 시드 n을 사전 고정하여 A0/B1을 같은 외부 난수로 짝지어 실행한다. 수요 생성·외부 이동시간 교란·외부 작업 중단 등 난수는 이벤트 ID 및 원천별 독립 스트림으로 정렬한다. 정책에 따라 발생하는 도크 대기나 재고·공정 반응은 내생 결과이며 외부 입력으로 억지 고정하지 않는다. 동일 정수 seed만 공유하는 것으로 충분하다고 가정하지 않는다. 정책이 사건 순서를 바꾸면 난수 대응이 틀어질 수 있으므로 입력 로그 해시를 검증한다. 근거: Glasserman & Yao (1992), Management Science https://doi.org/10.1287/mnsc.38.6.884

권장 등록안(본 연구 설계값, 표준 수치 아님): 소규모 합성 사례 전수 및 15개의 독립 pilot 짝, 이후 실질 최소 개선 δ와 pilot 짝차이 표준편차를 이용한 검정력 설계. 최종 평가는 pilot과 분리한 봉인 시드, 사전 고정 n으로 실시한다. 15짝은 충분함을 보장하지 않는다.

$$
n\approx[(z_{1-\alpha/2}+z_{1-\beta})\,\sigma_D/\delta]^2
$$

여기서 δ는 검출하려는 최소 짝평균 차이(정시율이면 퍼센트포인트), σ_D는 pilot 짝차이 표준편차, α는 양측 유의수준, 1−β는 검정력이다. 정상근사 계획식으로 표본 수를 올림하고 작은 n/비정규 분포에서 시뮬레이션 검정력 또는 보수적 대안을 사용한다. δ, α, 검정력은 운영자 판정 계약으로 확정하며 이번 보고서가 임의로 채택하지 않는다.

### 7.3 기존 장부 보존 및 KPI

제공된 내부 프로젝트 설명(공개 URL: not found)을 그대로 반영한다. H_run은 전체 판 종료 틱, c_p^{stop}은 공장별 정지 비용 [비용단위/틱], I_p(t)는 기존 엔진이 정지 비용을 기록하는 상태 표시이다. 실제 구현의 조건을 수정하지 않는다. 작지 i의 닫힌 시각 c_i, 납기 d_i, 수량 q_i, 지각 비용률 r_i [비용단위/(틱·수량)].

$$
C_{\mathrm{stop}}=\sum_{p,t<H_{\mathrm{run}}} c_p^{stop}I_p(t),
\qquad
C_{\mathrm{late}}=\sum_{i:\mathrm{closed\ in\ run}} r_iq_i\max(0,c_i-d_i).
$$
$$
C_{\mathrm{total}}=C_{\mathrm{stop}}+C_{\mathrm{late}}+
C_{\mathrm{wage}}+C_{\mathrm{fuel}}+C_{\mathrm{depr}}+
C_{\mathrm{holding}}+C_{\mathrm{other}}.
$$

기존 임금·연료·감가·재고·기타 비용을 동일한 장부로 평가한다. F를 금액 비용으로 새로 더하지 않는다.

$$
OTIF=\frac{\sum_{i\in D}\mathbf1[\mathrm{closed}_i\land c_i\le d_i]}{|D|},\quad
D=\{i:0\le d_i<H_{\mathrm{run}}\}.
$$

기존 정의가 종료 틱 포함이면 그 경계 규칙을 그대로 사용하고 양팔에 고정한다. D=0이면 NA. 사용자 과제의 기존 정시율 정의에 따른 것이며 일반적인 물류 업계 OTIF를 재정의하는 것이 아니다.

유한 기간의 알려진 위험: 지각 비용이 닫힌 작지에만 발생하므로 종료 시 열린 늦은 작지의 지각비용은 현재 장부상 0일 수 있다. 비교 장부를 변경하지 않되 종료 미완료 작지 수와 이미 지나간 납기 부족량을 독립 진단으로 기록한다.

$$
B_{\mathrm{end}}=\sum_{i:d_i<H_{\mathrm{run}}}\mathbf1[\neg \mathrm{closed}_i],
\quad
L_{\mathrm{open}}=\sum_{i:\neg\mathrm{closed}_i}q_i\max(0,H_{\mathrm{run}}-d_i).
$$

L_open [수량·틱]은 진단이며 현재 비용이 아니다. 이를 비용으로 전환하는 대안 장부는 따로 등록해야 한다.

| 지표 | 계산 및 단위 | 판정 역할 |
|---|---|---|
| F_abs, F, U, A | 견인차·틱, 각 결정에서 동일 H | 파편화 원인 및 양 |
| φ | F/U, U>0, %로 보고 | 미점유 시간 중 상대 파편 |
| 시간 가동률 | 점유 견인차·틱 / (차량 수×관측 틱 수) | 비교용 총량 |
| 실제 주행률·빈 주행률 | 실제 주행 틱/총 차량 틱; 빈 주행 km/전체 주행 km | 분모 명시 및 공차 이동 진단 |
| 적재 이용률 | 적재 kg·km / 가능한 kg·km; 부피/슬롯도 별도 | 질량과 거리 가중 활용 |
| V 및 독립 적중률 | 서비스 가능한 가중 요청 수 | 예측 검증 |
| 완료 납품 및 운송량 | 고유 요청 완료 건수·품목별 물량 | 실현 물류 서비스 |
| OTIF | 기존 due cohort 정시 닫힌 작지 비율 | 생산 서비스 1차 지표 |
| 총비용 및 정지·지각 | 위 기존 비용단위 | 사전 계약 비용 비열등성 |
| 종료 미완료/차단 작지 | 건수, 물량 및 기한초과 | 유한 기간 편향 및 보호 조건 |
| 위반·성능 | 법규·적재·예약 위반 건수, 계산시간 p50/p95, 후보 계산 커버리지 | 안전 및 실행비용 |

정지/지각 장부 및 OTIF는 내부 정의 외 공개 원문 URL: not found. 나머지 지표는 명시적으로 제안한 계산식이다. 측정 시각에 F를 적분한 누적 값과 결정시점 스냅샷 평균을 혼동하지 않는다. 동일 간격의 시간가중 평균 또는 사전 정의한 결정 가중 평균을 각각 기록한다.

### 7.4 짝차이 통계

시드 i의 동일 판 결과 Y_Ai, Y_Bi에 대해 D_i=Y_Bi−Y_Ai. 정시율은 퍼센트포인트 차이를 사용한다. 비용 상대 차이 D_i^C=(C_Bi−C_Ai)/C_Ai, C_Ai>0. 전체 평균에 대한 비율과 시드별 비율 평균은 구분한다.

$$
\bar D=\frac1n\sum_iD_i,\quad
s_D=\sqrt{\frac{\sum_i(D_i-\bar D)^2}{n-1}},\quad
CI_{95\%}=\bar D\pm t_{n-1,0.975}s_D/\sqrt n.
$$

독립 시드 짝 및 평균 추론 조건을 전제로 한다. 짝차이 부트스트랩은 개별 사건을 섞지 말고 seed pair 전체를 재표본화한다. 비용·OTIF·서비스·법규 등 다중 판정은 사전 계층/계약을 정하고 탐색적 지표를 확증 지표로 바꾸지 않는다.

공통난수의 분산 이점은 Cov(Y_A,Y_B)>0일 때 나타난다.

$$
\mathrm{Var}(Y_B-Y_A)=\mathrm{Var}(Y_B)+\mathrm{Var}(Y_A)-2\mathrm{Cov}(Y_A,Y_B).
$$

근거: Glasserman & Yao (1992) https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf . 신뢰구간, pilot, 판정 한계 선택은 본 실험 설계이며 효과가 있다는 증거가 아니다.

## 8. 반증 조건과 결정 규칙

| 가설 | 반증·보류 조건 | 처리 |
|---|---|---|
| H1. F는 같은 이용률에서 실행가능성 정보를 추가한다 | 충분한 커버리지의 독립 통제·홀드아웃에서 F 추가가 기존 이용률/시간/패킹보다 예측을 개선하지 않거나 반대로 순위를 왜곡 | F를 배차에 채택하지 않음. 원인별 지표만 검토 |
| H2. ΔF가 낮은 선택은 잔여 공동 서비스 기회를 보존한다 | 동일 서비스·용량 동점에서 ΔF 방향과 독립 V 변화가 일관되게 불일치 | 단일 후보 F의 한계 확인, V/매칭 기반 지표 연구 |
| H3. 창 보존이 실제 납품·정시율로 연결된다 | B1이 충분한 동점 노출과 창 개선에도 고정 차량 수에서 서비스의 실질 최소 개선을 달성하지 못한다는 정밀한 구간, 또는 서비스 악화 | 정책 이식 기각 |
| H4. 기존 판정 계약을 만족한다 | 비용 상한/정시율 하한 미충족, 새 법적·물리 위반, 새로운 차단 작지 | 채택 금지 |
| H5. 계산이 운영 가능하다 | 시간 예산을 초과하거나 unknown 비중 때문에 F 효과를 판정할 수 없음 | 계측만 유지, 탐색 범위·캐시 개선 후 재등록 |

예시 계약 형식(값은 운영자가 확정): 서비스 차이의 신뢰구간 하한>δ_min, 비용 상대 증가 상한≤허용 비용 마진, 기존 정시율 판정 계약 만족, 새 위반=0, 새 차단 작지 없음. 실질적 개선 최소값을 초과할 수 없다는 정밀한 결과(예: CI 상한≤δ_min)는 실용 가설의 기각 근거다. 신뢰구간이 양쪽을 포함해 넓으면 효과 없음으로 단정하지 말고 보류한다. no-tie/낮은 커버리지는 무노출이며 실패와 구분한다.

성공의 필요조건: 동일한 fleet, 알려진 수요, 같은 장부에서 파편화 예측력이 증가하고 ΔF 선택이 V 보존에 유리하며 실현 납품/정시율 개선 및 판정 계약을 동시에 만족. 미할당 시간 또는 F만 감소하는 것은 성공 아님.

## 9. 구현 최소 경로 및 실행 부담

아래 순서는 제안이다. 코드·시뮬레이터 수정이나 실제 실행은 이번 조사 범위에서 하지 않았다.

    snapshot = read_state_at_decision()
    feasible = existing_candidate_filter(snapshot)
    best = existing_score(feasible)
    ties = existing_tie_group_with_same_current_service(best)
    baseline_choice = existing_tie_break(ties)
    if ties.size <= 1: return baseline_choice
    probes = freeze_known_residual_demand(snapshot, ties)
    if probes.empty: return baseline_choice
    before = measure_windows(snapshot, probes, fixed_horizon)
    for a in ties:
        shadow = reserve_without_advancing_clock(snapshot, a)
        validate_all_stop_transitions(shadow)
        after[a] = measure_windows(shadow, probes, fixed_horizon)
        log_delta(a, before, after[a], unknown_bounds)
    return min_deltaF_or_existing_tie_break(ties, after)

measure_windows는 독립적인 정차 검증기, 위치 도달 하한, 남은 법정시간 하한 검사, 정확한 호환성·적재 검사로 구성한다. 전체 후보 수 K, 자유창 수 W, 요청 유형 수 M, 한 쌍의 feasibility 검사 비용 C_feas라면 단순 완전 평가의 상계 차수는 O((K+1) W M C_feas). 이는 알고리즘의 직접 연산 추정이며 실제 측정이 아니다. 도달 불가/호환 불가의 안전한 하한 필터, 상태 해시 기반 캐시 및 변화 자산만 재검사, 동일 요청 유형의 공통 결과를 활용한다. 다만 도크·트레일러·물량 예약은 전역 공유이므로 변경 자산 외 창이 영향을 받지 않는다고 무조건 가정하지 않는다. 실제 게임의 처리시간과 적정 H/후보 수/샘플링 간격: not found.

실제 구현 시점의 정차 검증 API, 차량 및 트레일러 데이터 구조, 후보 열거의 완전성, 기존 점수 양자화 기준, 코드 버전과 GPU 재현 수치 검증: not found. 이번 조사에서 리포지토리의 시뮬레이터 코드를 열어 수정하거나 게임 실행 결과를 생성하지 않았다.

## 10. 최종 판단과 근거 한계

확립: GPU 공유에서 통계적 파편화 및 변화량 최소화가 특정 에뮬레이션 실험의 배정률에 유효했다. 물류 연구에서도 잔여 시간의 미래 가치와 시간창·적재·동기화 제약이 독립 연구 주제이다. 공통 관행/연구 모델: 경로 유효성 검사, 배타적 자원 예약, 요청별 가중치 및 공통난수 비교. 논쟁/미검증: 어느 시간창·수요 분포·점수 결합이 이 게임의 정시율과 경제성을 가장 잘 개선하는가. 특히 GPU 효과 크기의 외삽, F의 다단계 최적성, 단일 합산 점수가 실제 서비스 부족을 정확히 나타낸다는 주장은 채택하지 않는다.

이번 작업의 산출물은 문헌 검토, 수식 유도, 합성 정답 사례와 실험 계획이다. 실제 판에서 B1을 실행하거나 GPU 아티팩트를 재빌드하지 않았으므로 실제 비용/OTIF 개선율, 실제 CPU 시간 및 실측 견인차·트레일러별 파편화 수치는 not found. 공급망의 수요·공정 결합 때문에 물류 배송 성공과 작지 완료는 별도 평가해야 한다. 따라서 권장 판정은 **계측·검증 후보 채택, 정책 채택 보류**이다.

## 11. 최종 권고–근거 URL 매핑

| 권고 | 근거 및 적용 확실성 | 출처 URL |
|---|---|---|
| R1. 단순 잔여 용량 합계 대신 수요 분포 가중 F, F_abs, U, φ를 함께 기록 | GPU에서 확인된 지표 구조를 운송창으로 새로 유도; 물류 효과 미검증 | https://www.usenix.org/conference/atc23/presentation/weng ; https://www.usenix.org/system/files/atc23-weng.pdf |
| R2. 이동·시간창·선후·운전자 휴식 상태를 전체 경로에서 검사 | Goel의 운전자 일정 모델, PDPTW 및 EU 규정; 기존 판 법규 변경 금지 | https://doi.org/10.1287/trsc.1070.0226 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ |
| R3. 각 정차/적재·하역 후 질량·치수·하역 접근·축하중 재검증 | Krebs 등의 적재 연구 및 Männel/Bortfeldt의 3L-PDP; 물리 제약 근거 | https://link.springer.com/article/10.1007/s00291-021-00645-w ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1016/j.ejor.2016.04.016 |
| R4. 견인차, 운전자, 트레일러, 화물 및 도크의 ID와 시간·장소 예약을 분리 | 물류 동기화·트럭-트레일러 연구; 제안 엔티티 구조 | https://doi.org/10.1287/trsc.1110.0400 ; https://doi.org/10.1287/trsc.2017.0765 |
| R5. 같은 시점·같은 probe·같은 horizon에서 ΔF 및 ΔU, ΔA를 평가 | 원 FGD 이산 배정 차분 및 물류 미래 시간 예산 연구; 기울기 물류 이식은 가설 | https://www.usenix.org/system/files/atc23-weng.pdf ; https://doi.org/10.1287/trsc.2016.0719 |
| R6. F를 서비스 가능 건수로 오해하지 않고 독립 경로 오라클 V 및 완화 상계로 검증 | 경로 기반 최적화 및 동기화 연구; V_pool 차이 자체는 본 보고서 제안 | https://doi.org/10.1287/trsc.2017.0765 ; https://doi.org/10.1287/trsc.1110.0400 |
| R7. GPU trace와 artifact를 재현 형식 참고로 쓰되 트럭 trace는 독립적으로 공개 | 데이터/README 및 실행 문서 확인; 통합 OEM 자료 not found | https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md |
| R8. 공개 PDPTW/3L-PDP와 축하중/분절 합성 반례를 회귀 테스트로 사용 | 공개 인스턴스 안내 및 물리 모델 근거; 사례의 수치는 제안 | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://www.mansci.ovgu.de/en/-richtung-desc-sortierung-type-p-532.html ; https://link.springer.com/article/10.1007/s00291-021-00645-w |
| R9. 기존 S_0의 동점에만 ΔF를 적용하고 동일 점수·동일 fleet·동일 외부수요로 짝지어 비교 | FGD 휴리스틱과 CRN 근거; 실제 서비스 효과 not found | https://www.usenix.org/system/files/atc23-weng.pdf ; https://doi.org/10.1287/mnsc.38.6.884 |
| R10. 비용 장부·법규·OTIF 고정, 미완료 작지 보조계측, 서비스 개선 실패 시 기각 | 사용자 요구 및 내부 프로젝트 요약(공개 URL: not found); 외부 GPU 성과를 경제효과로 대체하지 않음 | https://www.usenix.org/conference/atc23/presentation/weng ; https://doi.org/10.1287/trsc.2016.0719 ; https://doi.org/10.1287/mnsc.38.6.884 |
