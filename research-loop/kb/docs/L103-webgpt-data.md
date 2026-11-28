---
id: L103-webgpt-data
question_id: L103
domain: dispatch-loading
source: webgpt-data
title: 고박에 필요한 마찰·가속도 가정
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 고박 레버의 물리 근거
---
# L103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# L103 연구 보고서: 화물 구속 여유를 재검증할 수 있는 공개 시험·벤치마크·오픈소스

조사일: 2026-11-29. 시각: 재사용 가능한 증거(reusable evidence). 본 보고서는 규정 일반론보다 **독립 시험에서 얻은 관측값, 고정된 입력 인스턴스, 독립 판정기, 재현성 패키지 및 공개 경쟁문제**를 중심으로 한다.

## 0. 결론과 조사 범위

기존 일반 조사 원문을 GitHub master에서 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L103/webgpt.md (읽은 blob: 81223ecd9cac4815c9627133ea594faf6bf48944). 기존 글의 CTU Code, EN 12195-1, MariTerm 2007/VERIFY 2004, GDV/TIS 종이 롤 시험을 다시 정리하는 대신 다음과 같은 독립 자료를 우선 조사했다.

- **가장 중요한 신규 실험 증거:** CCMTA 북미 공동 연구 보고서 #7(마찰), #2(수직 진동 하 마찰), #4(목재 묶음의 정적·동적 구속), #19(트랙터-세미트레일러-중장비의 체결력·변위), 영국 HSE RR662(현장 견인·결박 시험). 출처: https://www.ccmta.ca/en/national-safety-code ; https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf
- **가장 중요한 공개 재현성 증거:** Mazur 등 적재 안정성 벤치마크와 코드, Krebs 등 3L-VRPTW 및 SolutionValidator, Renault 자동차 부품 트럭 적재 ROADEF/EURO 대회, Leloup 등 분할 수거·시간창 재현 패키지. 출처: https://zenodo.org/records/13925610 ; https://github.com/uoc-wim/palletizing_stability_benchmark ; https://github.com/CorinnaKrebs/SolutionValidator ; https://roadef.org/challenge/2022/en/instances.php ; https://data.mendeley.com/datasets/pt8dydr77x/1
- **독립 물리 비교 도구:** Project Chrono. 공개 코드로 강체 접촉과 비매끄러운/페널티 기반 접촉 계산을 비교할 수 있지만 그 자체가 화물 구속 실측 정답은 아니다. 출처: https://projectchrono.org/ ; https://api.projectchrono.org/9.0.0/collisions.html

가장 중요한 판정은 다음과 같다. **화물의 적재 가능성, 정적 구속 여유, 실제 제동 중 상대 이동거리는 서로 다른 검증 대상이다.** 하나의 적재 최적화 대회 또는 하나의 마찰 표가 세 가지를 모두 검증하지 못한다. 실제로 CCMTA #4에서는 같은 종류의 목재 묶음이라도 정적 시험과 동적 시험에서 미끄럼 발생 조건이 달랐다. 따라서 독립적인 실측 사례와 합성 기하 벤치마크를 함께 유지하되, 어느 쪽도 다른 쪽의 정답으로 대체하지 않는다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf ; https://doi.org/10.1111/itor.70059 ; https://doi.org/10.1007/s00291-021-00645-w

### 증거 분류 및 범위

| 분류 | 이번 보고서의 의미 | 합격 주장의 범위 |
|---|---|---|
| E1 실물 시험 | 물리적 화물, 바닥, 체결장치, 계측기에서 얻은 관측 | 같은 시험 조건의 경험적 검증 |
| E2 공개 합성 기준 | 시뮬레이터 또는 분석식으로 생성한 라벨 및 수치 정답 | 계산 구현·모델 간 비교 |
| E3 운영 벤치마크 | 정해진 인스턴스, 해, 독립 체커 | 일정·기하·축중·운영 제약 검증 |
| E4 코드/표준/방법 | 실행 가능한 계산 또는 시험 절차 | 구현 방법 검토; 실물 정확도를 독립적으로 보증하지 않음 |

이는 본 보고서에서 제안하는 분류이다. 또한 문헌에서 직접 확인한 관측·규정은 **확립(해당 시험/관할 범위)**, 반복적으로 권장되는 적용 방식은 **일반 관행**, 실험 조건에 따라 바뀌는 계수 또는 서로 다른 해석은 **논쟁적/전이 미검증**으로 표시한다.

가정: TAKT는 도로용 화물차, 강체에 가깝게 단위화된 화물, 적재·수거·배송 정차 사건, 별도 트랙터 및 트레일러의 ID를 갖는다. 일반 물류 시간 간격(프로젝트 브리프상 30초)과 급제동의 물리 시간은 분리한다. 대상은 설계·게임 검증이며 실제 차량의 법적 적재 인증을 대신하지 않는다. 모든 수식은 별도 표시가 없는 한 본 보고서의 구현·검증 제안이고, 실험에서 관측된 값과 구분한다.

접근 한계: 자료 저장소의 공개 목록과 논문 본문/표를 웹으로 조사했으나 수십 GB ZIP을 내려받아 실행하지는 않았다. 일부 Wiley, Zenodo, Mendeley, PMC 페이지는 본문 재열람에서 403/429/cache miss 또는 CAPTCHA가 발생했다. 접근 가능한 색인·저자 기관·저장소 메타데이터 범위만 인용했다. PDF는 페이지 이미지 조회도 시도했으나 CCMTA, HSE, ROADEF 파일의 스크린샷 호출이 실패했다. 수치는 추출된 PDF 본문·표를 근거로 하므로 원본 이미지와의 대조는 후속 수집 단계에서 필요하다. **not found**는 이번 공개 검색에서 확인하지 못했다는 뜻이며 존재하지 않는다는 뜻이 아니다.

## 1. 데이터로 관측하는 구속 여유와 상태 소유권

관측 단위를 (시험 또는 운행 ID, 정차 이후 상태 ID, 화물 단위 또는 결합된 화물군, 접촉면 ID, 방향, 시험 조건)으로 정의한다. 이 정의는 #7의 재질쌍별 시험, #19의 차량 구성·방향별 장력·변위 계측, ROADEF의 적재순서별 상태를 서로 혼합하지 않고 연결하기 위한 제안이다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf ; https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf

| 정보의 소유자 | 정차 직후 알 수 있어야 하는 데이터 | 관측/검증 근거 |
|---|---|---|
| Freight | 질량 kg, 형상 m, 무게중심 좌표 m, 바닥 접촉 재질, 상하 적층·단위화 상태, 체결점 | CCMTA #7 및 #4: https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf |
| Trailer | 바닥 재질·홈 방향·습윤/오염, 앵커 ID와 위치·용량, 벽·막음재, 적재 좌표계, 자체 질량과 축 위치 | CCMTA #7/#19, ROADEF annex 4.4: https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf ; https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf |
| Tractor | ID, 자체 질량, 축 및 커플링 위치, 제동 성능 자료 | ROADEF annex 4.4: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf |
| Combination / leg | 연결된 tractor+trailer, 적재 상태, 노면 조건, 설계 가속도 또는 실제 가속도 시간계열의 ID | Zuska 등: https://doi.org/10.3390/app13031559 ; CCMTA #19: https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf |
| Restraint assembly | 벨트/체인 ID, 양끝 연결 객체, 방향, 실제 초기 장력 N, slack m, 하중-신장 관계, 허용력 N | HSE RR662와 CCMTA #19: https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf |
| Stop/event | 픽업·인도 시각, 순서, 작업 전후의 적재 및 체결 그래프, 작업 중 재배치 여부 | Leloup 등: https://data.mendeley.com/datasets/pt8dydr77x/1 ; ROADEF: https://roadef.org/challenge/2022/en/instances.php |

주의: 마찰은 freight 또는 trailer 한쪽의 상수가 아니라 **접촉쌍과 그 상태의 값**으로 관리한다. 제동 가속도는 tractor의 고정 능력치 하나가 아니라 조합차량·적재·노면·사건에 속하는 실측 또는 시나리오 입력으로 저장한다. 미래 실제 제동 시간파형을 출발 시점에 알고 있다고 가정하지 않는다. 관측에 사용한 시험 가속도는 사후 검증용 입력이지 실시간 정책의 미래 정보가 아니다. 근거: https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; https://doi.org/10.3390/app13031559

정차 전 화물 집합을 $L_k^-$, 배송 집합을 $D_k$, 수거 집합을 $P_k$라 하면 제안하는 상태 갱신은 다음과 같다.

$$L_k^+=(L_k^-\setminus D_k)\cup P_k.$$

체결·접촉 그래프 $G_k^+$를 별도로 갱신한다. 사라진 화물에 의존하는 막음·지지·결박을 그대로 유지해서는 안 된다. 배송-수거 중간 상태와 최종 출발 상태를 모두 검사하고, 주행 구간의 판정은 출발 상태 스냅숏과 묶는다. ROADEF P3(앞쪽 인접 제약), P4(공급처/도크 순서) 및 3L-SPVRP-TW의 분할 수거와 시간창 자료가 이 구현의 운영 시험 원형이다. 이는 해당 대회 규칙 전체를 물리 법칙으로 채택한다는 의미는 아니다. 출처: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf ; https://data.mendeley.com/datasets/y9rf4nj7rd/1

## 2. 최소 시험식과 판정 계약

### 2.1 독립 입력의 측정 방법

뉴질랜드 NZTA Truck Loading Code Appendix C는 수평 견인과 경사 시험을 통한 마찰계수 측정을 안내한다. CCMTA #7은 실제 견인 시험에서 움직이기 직전 피크와 이동 중 힘을 나누었다. 두 방법의 독립 구현 교차검증에 쓸 수 있다. 출처: https://www.nzta.govt.nz/driving-skills/learn-to-drive/roadcode/heavy-vehicle-road-code/the-truck-loading-code/appendices/appendix-c-determination-of-load-security-by-calculation-or-by-experimentation ; https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf

$$\mu_s=\frac{F_{\mathrm{onset}}}{N},\qquad \mu_k=\frac{\overline{F_{\mathrm{sliding}}}}{N},\qquad \mu_s=\tan\theta_{\mathrm{slip}}.$$

$F_{\mathrm{onset}}$는 이동 개시 직전의 수평력(N), $N$은 실제 정상력(N), $\overline F_{\mathrm{sliding}}$은 일정속도 미끄럼 구간의 평균 견인력(N), $\theta_{\mathrm{slip}}$은 무구속 화물이 미끄럼을 시작하는 경사각(도 또는 rad)이다. 계수는 무차원이다. 평탄·수평·다른 구속이 없는 견인시험이면 $N=mg$; 경사면에서는 $N=mg\cos\theta$. 전도가 먼저 일어나면 그 각도는 마찰 측정값이 아니다. 위 식에 구속된 시험의 각도를 그대로 넣어 재질 마찰계수를 얻을 수 없다.

### 2.2 방향별 미끄럼·전도 계산: 빠른 판정기와 독립 판정기

참조 기준은 기존 보고서에서 확인한 EU Directive 2014/47/EU Annex III 및 CTU Code(2014)이며, 이번에는 측정 입력과 비교하기 위한 최소식으로만 사용한다. 도로 설계 방향별 계수는 EU 전방 0.8, 후방·좌우 0.5이며, 이는 규정상 중량 대비 힘이지 모든 트럭의 실측 최대 감속도는 아니다. 출처: https://eur-lex.europa.eu/eli/dir/2014/47/oj ; https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

평탄한 단일 접촉면, 강체, 좌표계의 회전이 작은 상황에서 화물 진행 방향의 단위벡터 $\mathbf e_d$를 정의하고, 차체 기준 가속도 $\mathbf a_b$의 반대 방향이 관성 하중임을 명시한다.

$$a_d=\max(0,-\mathbf a_b\cdot\mathbf e_d),\qquad c_d=a_d/g.$$

$$N=mg c_z + \sum_j T_j\sin\alpha_j,\qquad R_{s,d}=\mu_s N+B_d+\sum_j F_{j,d}^{\mathrm{direct}}-ma_d.$$

$g=9.81\,\mathrm{m/s^2}$ (본 계산의 채택값), $m$은 평가 화물의 질량(kg), $c_z$는 유효 하향 하중계수(무차원), $T_j$는 해당 벨트 분절의 초기 장력(N), $\alpha_j$는 바닥 대비 하향 각도, $B_d$는 해당 방향에서 실제 접촉·하중전달 가능한 막음재의 저항(N), $F_{j,d}^{\mathrm{direct}}$는 체결 벡터의 저항 성분(N)이다. 한 벨트의 양쪽 장력을 합산한 값이면 두 번 곱하지 않는다. 직접 체결의 상향 힘이 있는 경우 정상력에서 빼며, 접촉 해제 시 정상력은 0으로 처리해야 한다. 벨트나 앵커가 파손되기 전의 사용 허용력, slack 및 변형을 확인하지 않은 최대 저항을 즉시 사용 가능한 저항으로 합산하지 않는다.

전도는 같은 힘을 전도축에 대해 별도 모멘트로 검사한다.

$$R_{t,d}=mgc_z b_d-ma_d h+\sum_j M_{j,d}.$$

$b_d$는 무게중심에서 해당 전도축까지 수평거리(m), $h$는 무게중심 높이(m), $M_{j,d}$는 실제 구속력의 전도축에 대한 부호 있는 모멘트(N·m). $R_s$의 단위는 N, $R_t$는 N·m. $R_t$의 구속 모멘트는 체결점에서의 힘과 전도축에 대한 레버암으로 계산한다. 동일 벨트 힘을 여러 화물이나 여러 저항 항목에 중복 배분해서는 안 된다. 기본 물리 기준: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf ; 실측 방법 보강: https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf

정규화는 다음으로 제안한다.

$$r_{s,d}=R_{s,d}/(mg),\qquad r_{t,d}=R_{t,d}/(mgh).$$

이는 수요가 0인 방향에서도 비교할 수 있게 무게 또는 무게×높이를 분모로 쓰는 본 보고서의 정의이다($m,h>0$). 기존 보고서의 $R/(ma)$와 분모가 다르므로 schema에서 구분한다. $a_d>0$인 경우 $R/(ma_d)$도 병기할 수 있다. 별도 관측 지표:

$$D_{\max}=\max_t\|\mathbf x(t)-\mathbf x(t_0)\|,\qquad D_{\rm final}=\|\mathbf x(t_1)-\mathbf x(t_0)\|.$$

좌표는 트레일러 기준, 단위 m 또는 mm. 측정 시점 $t_0,t_1$은 시험 시작과 종료다. 최종 이동, 최대 이동, 연속 피크 간 이동폭, 최초 미끄럼은 다른 필드이다. CCMTA #19 표 3의 maximum displacement는 연속 변위 간 최대 변화량이므로 $D_{\max}$에 그대로 대입하지 않는다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf

다중 접촉·사선 제동·공유 벨트에는 독립 힘·모멘트 평형을 제안한다.

$$\sum_i\mathbf f_i+\sum_j\mathbf T_j+\mathbf B+m(\mathbf g-\mathbf a_b)=\mathbf 0,\qquad
\sum_i\mathbf r_i\times\mathbf f_i+\sum_j\mathbf r_j\times\mathbf T_j+\mathbf M_B=\mathbf 0.$$

$$f_{n,i}\geq0,\qquad \|\mathbf f_{\tau,i}\|_2\leq\mu_{s,i} f_{n,i},\qquad 0\leq T_j\leq T_{j,\rm allow}.$$

각 $\mathbf r$는 무게중심에서 힘 작용점까지 벡터(m), $\mathbf f_i$는 접촉력(N), $\mathbf T_j$는 체결력(N), $\mathbf B$와 $\mathbf M_B$는 막음재의 합력(N)과 모멘트(N·m)다. 접촉법선력은 음수가 될 수 없고 마찰원뿔을 만족해야 한다. 별도 방향 시험을 통과했다고 동시에 작용하는 가속도의 마찰원뿔까지 만족하는 것은 아니다. 이 다중 접촉식은 구현 제안이며 Chrono NSC/SMC를 별도 검산기에 쓸 수 있다. 출처: https://api.chrono.projectchrono.org/collisions.html ; https://api.projectchrono.org/9.0.0/collisions.html

힘 평형의 계산 잔차 $\|\sum \mathbf F\|/(mg)$와 모멘트 평형의 계산 잔차 $\|\sum \mathbf M\|/(mgh)$는 수치 해의 정확성 지표이지 물리적 용량 여유와 같지 않다. 여유는 $R_s,R_t$ 또는 고정 방향 하중의 최대 승수 $\lambda^*$ (현재 수요를 1로 둠)로 별도 기록한다. 실제 시험 입력을 모르면 unknown을 반환한다.

### 2.3 동적 이동거리

정적 모델에서 $R_s<0$이라 해도 변위가 정해지는 것은 아니다. 단순 1축 슬라이딩 구간의 제안식은 $m\ddot x=ma_d(t)-\mu_k N(t)-F_{\rm restraint}(x,\dot x,t)$ (운동 방향 부호에 따라 마찰 방향 변경)이다. $x$는 상대 이동(m), $t$는 s, $F_{\rm restraint}$는 실제 체결·막음의 합력(N). 예컨대 slack $\ell_0$ 이후의 장력은 별도 측정된 $k$[N/m]와 $c$[N·s/m]로 모델링할 수 있으나 실험의 벨트 신장 곡선 없이 값을 추정해 확정해서는 안 된다. 수직 진동으로 $N(t)$가 변할 때의 실험 근거는 CCMTA #2이며, 장력 변화와 이동 관측은 #19에 있다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf

## 3. E1 — 공개 실물 검증 자료

### 3.1 CCMTA #7: 독립 재질쌍 마찰 라이브러리 (최우선 수집)

J. R. Billing, C. P. Lam (1997), *Friction Coefficients Between Typical Cargo and Truck Decks*, CCMTA Load Security Research Project Report 7, Ontario Ministry of Transportation. 보고서 원문: https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; 서지: https://trid.trb.org/View/541457

규모: 7개 바닥 × 9개 받침 재질 × 5개 상태(315 후보) 중 현실성 높은 90개 조합, 별도 콘크리트 파이프 시험. 보통 한 조건에서 약 5번 반복 견인. Section 3.4의 힘 처리 방식과 Table 1의 시험 행렬, Tables 2–10의 결과를 함께 가져와야 한다. 데이터는 실제 끌기 힘과 변위 기록에서 얻은 static 및 sliding 계수로 구성된다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf

다음은 전체 표의 재배포가 아니라 TAKT의 재질·방향 회귀 시험을 위한 소수 대표 관측값이다(무차원, 표 5 및 표 10).

| 바닥 / 접촉 화물 | 상태 | $\mu_s$ | $\mu_k$ 또는 슬라이딩 계수 | 의도 |
|---|---|---:|---:|---|
| 강철 / 플라스틱 skid | clean | 0.21 | 0.18 | 낮은 마찰 |
| 강철 / 플라스틱 skid | rubber mat | 0.56 | 0.53 | 접촉층 변화 |
| 강철 / 기계 받침 | clean | 0.18 | 0.15 | 저마찰 금속계 |
| 강철 / 기계 받침 | oily | 0.16 | 0.14 | 오염 |
| 강철 skid / 알루미늄 홈 바닥 | 홈 평행 clean | 0.63 | not found (이 요약 표에 미전사) | 방향 변화 |
| 강철 skid / 알루미늄 홈 바닥 | 홈 횡단 clean | 0.42 | not found (이 요약 표에 미전사) | 방향 변화 |

표의 모든 입력 출처: https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf (Tables 5, 10). 마지막 두 행은 요약 static 표에서 인용했으며 원문의 슬라이딩 상세 표는 별도 전사 대상이다. 보고서 요약의 clean 범위 0.13–0.71와 Section 5.1 표 10의 0.18–0.71는 일치하지 않으므로 표·집계 모집단을 구분해야 한다. 이 보고서에 등장하는 범위를 도로 화물 전체의 상·하한으로 채택하지 않는다.

접근/라이선스: 위 기관 PDF 직접 다운로드, TRID 서지 기준 27쪽, ISBN 0-921795-35-1. ©1997 CCMTA, 무보증·용도에 관한 면책 있음. 명시적 오픈 데이터/원시 데이터 배포 라이선스: **not found**. 원시 견인 로그 파일 다운로드: **not found**. 사용법은 링크·표 번호·독립 계산 및 제한된 관측값 인용, 전체 표/그래프를 제품 저장소에 복사하는 것은 허가 확인 후에 한다. 검증 가능: $\mu_s$와 $\mu_k$ 분리, 재질 쌍·오염·방향별 lookup, 단위변환, 반복 측정 파이프라인. 불가: 완전한 벨트 동특성, 실제 제동 변위, 전도 정답. 출처: https://trid.trb.org/View/541457 ; https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf

### 3.2 CCMTA #2: 수직 진동에서 정상력/마찰의 시간변화

S. Rakheja, P. Sauvé, D. Juras (1997), *Experimental Evaluation of Friction Coefficients of Typical Loads and Trailer Decks Under Vertical Vibration*, CCMTA Report 2, Concordia University CONCAVE Research Centre. 원문: https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf

규모: 바닥 4종, skid 9종, 수직 하중 low/medium/high, 진동 없는 경우·정현파·실도로 측정에 기반한 합성 랜덤 진동. 모든 조합의 시행 횟수: **not found** (이번 추출에서 정확한 전체 횟수 미확인). 보고서 Section 3.3 Table 3.1/3.2와 Section 5가 입력과 결과의 원천이다. 원시 데이터 ZIP/API와 재실행 프로그램: **not found**. 기관 공개 PDF이며 ©1997 CCMTA, 별도 오픈 데이터 라이선스 **not found**.

확립(실험 범위): 강한 수직 진동/큰 정상 하중에서 최소 계수가 평균보다 최대 80% 낮게 관측되었다. 최소 계수의 주파수 변화는 약 2 Hz까지의 변화와 재질별 차이가 보고되며, 해당 알루미늄 바닥의 낮은 값은 4–8 Hz 부근에서 나타났다. 평균은 비진동 조건 값과 대체로 유사했다. 높은 하중의 paper/rubber 접촉에서는 표면 파손 때문에 일부 시험을 수행하지 못했고, 시험은 clean/dry로 한정되었다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf (Section 3.3, 5).

검증 용도: 평균 마찰 하나로 접촉 상실이나 작은 최소 마찰까지 표현하는 오류를 찾는 데 적합하다. $\mu_{\rm eff}=F_\tau/N_{\rm reference}$의 분모를 시험에서 정한 정상 하중으로 보존하고, 순간 정상력으로 나눈 물성값과 혼동하지 말아야 한다. 80% 저하를 모든 진동/모든 재질의 일괄 보정값으로 쓰지 않는다. 진동 파형 없는 30초 틱에서 이 실험의 시간을 재현했다고 할 수 없다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf

### 3.3 CCMTA #4: 정적 시험에서 동적 제동으로 전이하는 반증용 자료

E. Hay, W. Williams, E. Heidersdorf (1997), *Dressed Lumber Tiedown Tests*, CCMTA Report 4, NISYMCO/FERIC. 원문: https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf

공개 PDF의 Tables 1–3, Appendix 1, Figure 16을 사용한다. 동적 시험 20회, 정적 roll/pitch 시험 및 8 ft/16 ft 목재 묶음, 목재 또는 Teflon skid, 여러 결박 장력과 개수. 표의 g-force와 이동 inch를 함께 기록하고, 미끄럼 미관측 조건은 censored(우측 검열)로 저장한다. 원시 파형 CSV, 공개 코드를 포함한 재현 패키지: **not found**. ©1997 CCMTA; 오픈 데이터 라이선스 **not found**. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf

동적 사례의 예(표 3, 중간 장력 조건, inch→mm는 25.4를 곱한 계산값):

| 시험 조건 | 발생/관측 가속도 $g$ 단위 | 보고 이동 inch | 환산 mm |
|---|---:|---:|---:|
| 8 ft 한 묶음, 목재 skid, 한 결박, 제동 40 km/h | 0.45 | 0.4 | 10.16 |
| 같은 분류, 제동 >50 km/h | 0.60 | 3.0 | 76.20 |
| 8 ft 한 묶음, Teflon skid, 두 결박, 제동 42 km/h | 0.38 | 2.5 | 63.50 |
| 같은 분류, 원형 선회 약 30 km/h | 0.30 | 1.5 | 38.10 |
| 8 ft 한 묶음, 목재 skid, 두 결박, 원형 선회 | >0.55 (미발생) | 없음 | 0(보고상 미관측) |

입력 및 결과 출처: https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf (Table 3 및 Appendix 1). 이동 거리를 최대/최종값 중 하나라고 임의 확정하지 않고 원문의 shifting 정의를 따른다. 반복 시험이 있어도 장력 분포가 같지 않았으며 정적 slip onset 해석도 불명확한 사례가 있다. 데이터 독립성의 단위는 개별 시험행보다 load configuration이다. 목재/Teflon 특수 시험을 자동차 부품 금속 컨테이너의 물성값으로 전이할 근거는 **not found**. 이 자료의 중요성은 안전계수 하나를 임의 고르는 데 있지 않고, 동일 분류의 시험도 동적 전이가 일률적이지 않다는 반증에 있다.

### 3.4 CCMTA #19: 차량·화물·결박의 독립 ID와 시계열 지표

J. Grandbois (1997), *Assessing a Securement Method for the Transportation of Heavy Machinery Using a Combination of Highway Vehicles*, CCMTA Report 19, CAMTECH Consultants. 원문: https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf

시험 구성: 조합 차량 22,640 kg, CAT 굴착기 화물 46,680 kg, 합계 69,320 kg. 4개 instrumented chain, 3개 상대 변위 계측점, 체인의 working load limit 29.4 kN. 동적 시험은 회피 8회, 제동 2회, 일정 반경 3회(총 13회). 정적 경사시험도 포함. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf (Sections 2, 4, Appendix 4).

| 표 3의 요약 | 대표 가속도 / g | 최대 장력 kN | 연속 변위간 최대 이동폭 mm | 최종 변위 mm |
|---|---:|---:|---:|---:|
| 제동 | 0.32 | 23.4 | 0.9 | 0.3 |
| 회피 | 0.37 | 29.8 | 2.5 | 0.5 |

원문 표 3의 대표값이며 반드시 동일 시간샘플의 힘과 변위라고 해석하지 않는다. 체결장력은 전체 시험 전후 비교에서 평균 26% 저하했다고 보고한다. 부재 용량을 고정 상수로 두더라도 실제 pretension이 다음 구간에서 같다는 보장은 없다는 실측 근거이다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf

접근/규모: 기관 무료 PDF, Appendix 1–6과 대표 그래프; 별도 오픈 라이선스 및 전체 디지털 파형 **not found**. ©1997 CCMTA. 검증 가능: N/kN 단위, 체결부 사용한계/최대치의 차이, 초기-최종 장력 상태의 전달, 다중 계측점 상대 이동 지표. 불가: 이 중장비 시험 결과로 일반 팔레트의 변위 상수를 추정하거나 0.8g 제동 성능을 검증했다는 주장. 초기 조건·체결 형상·마찰·파형의 충분한 독립 측정이 없으면 직접 힘 잔차를 복원하지 않는다.

### 3.5 HSE RR662: 같은 화물에서 바닥/매트/결박각을 바꾸는 실물 비교

N. C. M. Day, G. P. White, A. McGillivray (2008), *Load Security on Curtain Sided Lorries*, HSE Research Report RR662, Health and Safety Laboratory. 공개 사본: https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf ; 다른 사본: https://www.ritchiestraining.co.uk/wp-content/uploads/2016/01/Loadsecurityoncurtainsidedlorries.pdf

Section 4.2.1 Table 1: 700 kg 종이 롤, 3개 트레일러 바닥의 견인시험. 무매트 초기 이동 계수는 약 0.29–0.31; 매트를 사용한 두 트레일러에서 초기값 0.59, 0.60. 보고서가 적은 범위의 높은 끝은 초기 미끄럼이 아니라 바닥 불연속부에 의한 추가 저항이므로 마찰 피크 데이터로 함께 평균하지 않는다. 같은 보고서 Section 4.2.2의 370 kg 팔레트 사례에는 무구속, sidestrap, overstrap 80도/35도의 이동 개시 힘이 있다. Section 4.2.3은 3개 roof-mounted strap의 측방 하중 파손 시험을 제공한다. 파손 시험력은 사용 허용력을 뜻하지 않는다. 출처: https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf

접근: 공개 보고서의 외부 미러; 원본은 © Crown copyright 2008, 명시적 all rights reserved 및 복제 허가 문구. 오픈 데이터 라이선스, 전체 측정 로그 다운로드: **not found**. 현행 기관 일반 라이선스가 이 문서에도 적용되는지는 별도 확인이 필요하다. 반복 시험의 완전한 수, 두 overstrap 조건의 실제 장력·장력 편차, 시간별 이동거리: **not found**. Section 4.2.2 자체가 양쪽 장력이 같지 않을 가능성을 지적한다. 따라서 각도만으로 일반 힘 모델을 확정할 수 없으며, 6절의 반증 예로 사용한다. 출처: https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf

### 3.6 추가 실측 자료: 무엇을 보강하고 무엇이 빠지는가

| 자료 및 서지 | 얻는 법/크기/권리 | 검증 및 한계 |
|---|---|---|
| J. Lépine, A. Bégin-Drolet (2022), *Packaging Technology and Science* 35(9), 679–687, “On friction measurements and certification of slip-preventing materials for road freight usages” | https://doi.org/10.1002/pts.2655 ; https://www.fsa.ulaval.ca/en/expert/julien-lepine/ ; 3개 slip-preventing material 및 1개 baseline. 전체 조합수/원시 데이터/오픈 데이터 라이선스 not found; Wiley 본문 재열람 실패 | 시험한 재질쌍의 60%가 접촉 압력에 영향받았다는 저자 결과(분모: 시험한 접촉쌍 수). 마찰계수의 하중 독립성은 보편적이지 않음. 세부 재질별 수치 원표 not found(이번 접근 범위). |
| A. Géhin, A. Bégin-Drolet, J. Lépine (2025), *Packaging Technology and Science* 38(12), 979–985 | https://doi.org/10.1002/pts.70012 ; GPS/가속도 실측 및 동적 수직력 시험장치. 원시 데이터 크기·공개 라이선스·설계 파일 not found; 직접 본문 403 | 정상력과 견인력을 동시 계측하는 동적 마찰 연구. 연구 장치 재현 후보이지 즉시 내려받을 수 있는 데이터 패키지로 확인된 것은 아님. |
| E. Riahi, D. Lechner, J. Rebelle, T. Serre (2023), EVU lecture, “Truck emergency braking and role of load restraining in road transport safety” | https://www.evu-online.org/truck-emergency-braking-and-role-of-load-restraining-in-road-transport-safety ; 공개 초록, 상세 첨부 회원 전용; 2개 화물, 2회 제동. 데이터 라이선스 not found | 4 및 6 m/s² 시험에서 서로 다른 구속 상태의 화물 반응 비교. 낮은 감속에서는 둘 다 안정, 높은 감속에서는 간이 구속 화물만 이동. 질량/실측 마찰/이동거리 not found, 정량 잔차 계산 불가. |
| A. Zuska, D. Kurczyński, J. T. Jackowski (2023), *Applied Sciences* 13(3), 1559 | https://doi.org/10.3390/app13031559 ; 배달차와 세미트레일러 조합, 6개 series×10회 제동; 공개 논문, 원시 60회 파형 ZIP 및 데이터 별도 라이선스 not found | 차종·노면별 감속 입력 검증 후보. 화물의 미끄럼/전도와 구속장력 정답 데이터셋은 아님. |

표의 출처는 각 행 URL이다. 위 두 마찰 논문의 수치는 연구 결과의 범위로만 보존한다. 연구자가 요구하는 독립 시험자료 확보와 공개 초록 수준에서의 확인을 같은 상태로 표시하지 않는다.

### 3.7 단위화된 팔레트 변형(기초 부품의 전도와 별도)

2021년 *Sensors* 21(15), 5129, “Study of the Stability of Palletized Cargo by Dynamic Test Method Performed on Laboratory Test Bench”: https://doi.org/10.3390/s21155129 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8348108/ . 실험은 EUMOS 40509 방식의 가속 플랫폼과 스트레치필름 단위화 사례를 다룬다. 확인 가능한 가속 수준은 0.4g와 0.5g; 목표 도달 50 ms 미만, 유지 최소 300 ms. 논문에서 소개하는 허용 이동은 화물 높이의 5%, 최대 휨은 10%로 서로 다른 지표이며 단위화 팔레트에 관한 시험이다. 이를 바닥에 대한 모든 화물의 허용 mm로 확대 적용하면 안 된다. 이번 검색에서 저자 전원, 개별 시험 결과표 전체, 원시 영상/가속 로그 ZIP, 별도 데이터 라이선스는 **not found**(PMC 재열람 CAPTCHA). 따라서 문헌의 방법과 시험 범위만 보조 근거로 사용한다. 출처: https://www.mdpi.com/1424-8220/21/15/5129 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8348108/

## 4. E2/E3 — 공개 인스턴스 및 대회 자료

### 4.1 Mazur 등: 적재 안정성 벤치마크 — 단계별 물리 라벨

Philipp G. Mazur, Frederick C. Gamer, António G. Ramos, Detlef Schoder (2025), “Standing on a common ground: a comparison of static stability approaches for pallet loading,” *International Transactions in Operational Research*, 1–27(온라인 게재). DOI: https://doi.org/10.1111/itor.70059 ; 기관 저장소: https://kups.ub.uni-koeln.de/80554/

데이터: https://zenodo.org/records/13925610 (2024-10-13 version, 25.4 GB, Data_1.zip 8.2 GB / Data_2.zip 17.2 GB). 이전 버전 https://zenodo.org/records/13323774 는 약 28,000개 레이아웃과 16.1 GB 파일을 설명한다. 초기 버전 https://zenodo.org/records/11281305 는 16.2 GB 및 0.3 s 적재 단계 시뮬레이션의 설명이 있다. 버전마다 용량이 다르므로 결과 라벨을 섞지 않는다. 소프트웨어: https://github.com/uoc-wim/palletizing_stability_benchmark (원래 링크: https://github.com/philippmaz/palletizing_stability_benchmark/).

권리: GitHub README는 data/documentation CC BY 4.0을 명시하고 저장소 라이선스도 CC-BY-4.0으로 표시한다. 논문은 기관 저장소에서 CC Attribution으로 제공된다. 그러나 Zenodo ZIP의 해당 버전 Rights 실제 라이선스 값은 재열람 429 및 색인 누락으로 **not found**; 별도로 확인할 것. 일반 Zenodo의 공개 열람 가능성이 파일 재배포 권한을 뜻하지 않음: https://support.zenodo.org/help/en-gb/2-content/21-can-i-get-permission-to-use-a-specific-record . 코드 실행 환경에 필요한 MSC ADAMS는 오픈소스 재현 패키지로 확인되지 않았으므로 기존 라이선스 확보가 필요하다.

연구가 비교한 방식은 full base support(FBS), partial base support(PBS), static mechanical equilibrium(SME), physical simulation(PS)이다. 관측/평가는 시뮬레이션상 순차 적재 과정의 이동·회전 등으로 정해진다. 논문은 FBS의 제한성이 크고 SME가 계산시간과 정확도의 균형 후보라는 결론을 제시한다. 이는 air cargo palletizing에서 ADAMS 기반 합성 라벨과 비교한 결과이지 실제 운송에서의 안전성 보증은 아니다. 출처: https://doi.org/10.1111/itor.70059

저장소의 재현성 결함(저자 README에 명시):

- CoM 분포 생성 시 random seed를 고정하지 않았다. 생성물을 보존하지 않으면 동일 입력 재생성이 어렵다.
- 일부 너무 가벼운 물체 때문에 최소 질량을 설정했다. 대형 레이아웃의 계산시간 부담으로 최대 item 개수 기반 작업 선별을 사용했다.
- 외부 API 설정, ADAMS 환경, 원 데이터 전처리 단계가 있다. simulation threshold의 민감도 분석과 물성 보정이 필요하다.

출처: https://github.com/uoc-wim/palletizing_stability_benchmark ; https://zenodo.org/records/13323774

활용: 공개된 고정 job을 순차 적재/하역 상태의 E2 비교에 쓰고, gravity-only baseline부터 실행한다. 레이아웃별 label $LS=n_{\rm stable}/n_{\rm items}$ (안정한 연속 적재 단계 수/전체 적재 물체 수; 최초 불안정 전 접두 단계 기준은 원 라벨 생성기와 확인). 임계 이동/회전 허용값은 각 버전의 설정을 기록한다. 비교 방식의 정확도는 $Acc=\#(SS=LS)/N_{\rm layouts}$이며 $SS$는 비교 모델의 점수, 과대/과소 판정은 각각 $SS>LS$, $SS<LS$인 레이아웃 수로 별도 집계한다. 출처: https://doi.org/10.1111/itor.70059 ; https://zenodo.org/records/11281305

검증 가능: 지지면, 무게중심 이동, 회전·변위 라벨, 단계별 판정의 모델 차이. 검증 불가: 실제 트럭 제동, tie-down LC/STF, 재질별 마찰 실측, 하역 후 결박을 다시 설치하는 운영. 후속 논문 Mazur, Melsbach, Schoder (2025), *Operations Research Perspectives* 14, 100329는 실시간 물리·학습 모델을 비교하지만 저널 data availability는 요청 시 제공이라고 적으므로 완전 공개 패키지로 분류하지 않았다. 출처: https://doi.org/10.1016/j.orp.2025.100329

### 4.2 Krebs–Ehmke–Koch: 3L-VRPTW와 독립 SolutionValidator

C. Krebs, J. F. Ehmke, H. Koch (2021), “Advanced loading constraints for 3D vehicle routing problems,” *OR Spectrum* 43, 835–875: https://doi.org/10.1007/s00291-021-00645-w ; 데이터(2020): https://doi.org/10.24352/UB.OVGU-2020-139 ; 파일 목록: https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0

| 구분 | 규모/조건 | 권리·다운로드 |
|---|---|---|
| 인스턴스 | 600개, 고객 수 20/60/100, 요구 item 수 200/400, 유형 3/10/100, 시간창·적재 용량·축중·취약성·지지 하중 | Overview.zip 1.51 MB, CC BY-SA 4.0: https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full |
| 논문 | 방법 및 비교 실험 | CC BY 4.0: https://link.springer.com/article/10.1007/s00291-021-00645-w |
| 변환 인스턴스 코드/파일 | 2L/3L 라우팅·패킹 자료 통합 | https://github.com/CorinnaKrebs/Instances ; 별도 라이선스 not found (각 원 데이터 출처 확인) |
| 독립 체커 | C++(11 이상) / Java(11 이상), instance/constraint set/solution 입력, routing 및 loading Boolean 판정 | GPL-3.0, https://github.com/CorinnaKrebs/SolutionValidator ; 저장소 다운로드 용량 not found |

예시 데이터와 프로그램 API가 공개된 체커에 TAKT의 동일 입력·동일 배치·동일 제약을 내보내면 외부 판정기와 회귀 비교가 가능하다. 실제 공개 코드의 예시 경로는 Input/Instances/Krebs_Ehmke_Koch_2020/001_n020_m200_bt3.txt 이며 P1.txt와 pack plan을 짝지어 입력한다. API의 checkRoutingConstraints와 checkLoadingConstraints를 분리해 실행한다. GPL-3.0인 체커를 독립 검증 실행물로 둘지 제품 내부에 통합할지는 배포 방식에 맞추어 별도 라이선스 검토가 필요하다. 출처: https://github.com/CorinnaKrebs/SolutionValidator

이 자료는 차량 경로/시간창/형상/축중 등의 구현 테스트에 적합하지만 실물 마찰 실험, strap 신장, 급제동 이동 및 전도 실측 라벨은 **not found**. 명시적으로 제공된 제약에 대해 solver 출력과 비교할 뿐, 물리적 구속 합격은 TAKT에서 별도로 검증한다.

### 4.3 Leloup 등: 수거·시간창·배치 제약의 공개 재현 패키지

E. Leloup, C. Paquay, T. Pironet, J. F. Oliveira (2025), “A three-phase algorithm for the three-dimensional loading vehicle routing problem with split pickups and time windows,” *European Journal of Operational Research* 323(1), 45–61, DOI: https://doi.org/10.1016/j.ejor.2024.12.005

원 데이터: https://data.mendeley.com/datasets/y9rf4nj7rd/1 (2024-11-29, 240 practical instances, Krebs 계열 입력/벨기에 서비스 사업자 조사 기반의 조건 및 휴리스틱 결과). 전체 ZIP 크기와 해당 원 버전 라이선스는 이번 접근에서 **not found**.

확장 패키지: E. Leloup, C. Paquay, T. Pironet, 2026-08-28 version 1, https://data.mendeley.com/datasets/pt8dydr77x/1 ; CC BY 4.0이 저장소 메타데이터에 명시. 코드, 인스턴스, MILP 결과 스프레드시트, I&F 결과, solution(경로·적재·스케줄) 디렉터리를 제공한다. 총 용량 및 정확한 코드 의존 솔버/버전은 **not found**(다운로드 재열람 실패). 입력은 이전 벤치마크에서 파생되어 독립적인 원시 물리 실험은 아니다.

활용: 분할 수거, 정차마다 차량에 남는 화물과 추가되는 화물, 시간창을 함께 검증한다. stability/reachability 제약 켜기·끄기의 solution을 운영 모델의 양성/음성 사례 후보로 사용한다. 물리 구속 증거는 별도의 마찰·체결 시험을 조합한다. 해당 stability constraint의 통과가 EN/CTU 구속 검증과 같은지에 대해서는 **not found**. 출처: https://data.mendeley.com/datasets/pt8dydr77x/1

### 4.4 Renault ROADEF/EURO 2022 — 자동차 부품에 가장 가까운 경쟁문제

A. Nguyen, M.-A. Khatouf, C. Serrano (2022), *Challenge EURO/ROADEF 2022 Truck Loading*, version 1.6, 2022-08-29. 문제 정의 PDF: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf ; 대회: https://roadef.org/challenge/2022/en/ ; 데이터/체커: https://roadef.org/challenge/2022/en/instances.php ; 배포 저장소: https://github.com/renault-iaa/challenge-roadef-2022

규모: 문제 명세상 큰 인스턴스는 7주 범위에서 최대 약 260,000 item, 5,000 planned trucks. 이 수치는 명세의 예시 최대치이며 공개 파일 전체의 정확한 행 수와 동일하지 않다. A/B/C1–C3/X1–X5 데이터 그룹, checker 및 visualizer를 제공한다. 원본 ZIP 총 용량 및 전체 개별 인스턴스 수 **not found**. Java checker는 Windows/Linux 스크립트로 실행할 수 있으며 visualizer는 Windows용으로 안내된다. 공개 파일이지만 저장소에서 별도 데이터/체커의 명시적 오픈 라이선스 **not found**. 외부 재배포보다 원본 링크 및 로컬 비교를 우선한다. 출처: https://github.com/renault-iaa/challenge-roadef-2022 ; https://roadef.org/challenge/2022/en/instances.php

직접 관련된 P3 제약은 앞쪽 stack 또는 차량 전면에 맞닿을 것을 요구하며, 명세가 밝힌 동기는 급제동 시 앞쪽에 의한 지지이다. P4는 공급자·도크 순서에 따른 배치를 요구하고, 명세 3.3.4 및 Annex 4.4에는 tractor/trailer 분리 및 harness/axle 하중이 들어 있다. 출처: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf

P3는 유용한 baseline이지만 마찰이나 벽 강도를 계측한 정답이 아니다. 예를 들어 (본 보고서의 합성 반례) 앞의 화물을 먼저 배송해 뒤 화물의 전방 지지가 사라지면 새 상태에서 P3도, 실물 힘 여유도 다시 평가해야 한다. 반대로 독립적으로 강하게 구속된 화물은 앞쪽 공백이 있어도 특정 물리 조건에서 가능할 수 있으므로 P3를 모든 화물에 대한 물리 필요조건으로 선언하지 않는다.

점수의 분리는 다음과 같이 할 수 있다. 이 대회의 운영 목적함수는 운송 비용과 조기 도착 재고 비용을 합산한다. 본 연구의 목적은 비용이 아니라 별도 물리 판정 일치이므로, 대회 점수 순위를 미끄럼 안전의 순위로 사용하지 않는다. 대회의 공식 checker를 기하·운영 정답으로만 사용한다. 2025년 J. Schulte, D. Wetzel, *EJOR* 322(1), 105–120, “Two-phase matheuristic for assignment and truck loading problems,” https://doi.org/10.1016/j.ejor.2024.10.020 는 해당 경쟁문제의 후속 계산 결과로, 물리 검증 라벨은 아니다.

### 4.5 자료 사이의 결합 방식

| 검증 단계 | 우선 자료 | 사용할 정답 | 사용하지 않을 정답 |
|---|---|---|---|
| T0 수거·배송 순서와 시간창 | Renault, Leloup | checker/solution의 해당 제약 | 실제 제동 성공 여부 |
| T1 형상·접촉·지지 | Krebs, Mazur | 명시 제약 및 합성 라벨 | 실제 마찰계수 |
| T2 마찰·구속력 | CCMTA #7, #2, HSE | 시험별 마찰·개시 힘 | 전체 경로 비용 |
| T3 실제 이동 및 방향 | CCMTA #4, #19 | slip, 이동, 장력 및 가속도 요약 | 다른 재질의 절대 보정계수 |

출처: https://roadef.org/challenge/2022/en/instances.php ; https://data.mendeley.com/datasets/pt8dydr77x/1 ; https://doi.org/10.1111/itor.70059 ; https://github.com/CorinnaKrebs/SolutionValidator ; https://www.ccmta.ca/en/national-safety-code ; https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf

## 5. E4 — 오픈소스와 표준 참조의 사용 범위

### Project Chrono

https://projectchrono.org/ ; https://github.com/projectchrono/chrono ; BSD-3-Clause. C++ 라이브러리와 PyChrono, 강체/유연체 및 접촉 계산 기능. 설치 문서·소스 다운로드 가능. 조사 범위에서 물류 화물 restraint 전용 검증 자료 수, 레포 다운로드 크기, 화물 구속 시험의 공식 gold label: **not found**. NSC와 SMC의 구성 차이 및 접촉 재질은 https://api.projectchrono.org/9.0.0/collisions.html ; https://api.chrono.projectchrono.org/collisions.html 참조.

제안: TAKT의 compact solver를 이 엔진으로 교체하기 전에 수평·경사 판, 직육면체, 제어된 일정가속, 직접 체결 스프링의 독립 작은 모델을 만든다. 입력으로 접촉 재질·정상력·질량·CoG·구속 기하를 명시한다. 동일 입력으로 NSC와 SMC의 접촉 허용오차, 스텝 크기, solver tolerance에 대한 민감도 검사를 한다. 두 엔진이 일치해도 실물 정확도가 독립적으로 검증된 것은 아니며 CCMTA와 HSE 계측값에 대한 비교가 추가로 필요하다. 이 연구에서 실제 Chrono를 실행하거나 성능을 측정하지는 않았다.

### 다른 공개 자료 및 제외 이유

- PackageCargo (2020), *SoftwareX* 12, 100601, “PackageCargo: A decision support tool for the container loading problem with stability,” https://doi.org/10.1016/j.softx.2020.100601 : Unity/PhysX와 수리적 적재 안정성 계산을 결합한 소프트웨어 논문. 이번 조사에서 직접 소스 저장소·정확한 코드 라이선스·설치 패키지 크기까지 확인하지 못함(**not found**). 소프트웨어 논문 공개와 실제 코드의 재사용 허가는 다르므로 우선순위 보류.
- ISO/EN/EUMOS 상용 표준의 원문 및 실행 가능한 인증 체커의 자유 배포권: **not found**. 공개 CTU Code와 NZTA 시험 절차는 시험식/기준 참조로만 사용한다. https://knowledge.bsigroup.com/products/load-restraining-on-road-vehicles-safety-calculation-of-securing-forces ; https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf ; https://www.nzta.govt.nz/driving-skills/learn-to-drive/roadcode/heavy-vehicle-road-code/the-truck-loading-code/appendices/appendix-c-determination-of-load-security-by-calculation-or-by-experimentation
- 기관 공개 실험 아카이브의 추가 후보: CCMTA #9 Billing (1998), “Effect of Cargo Movement on Tension in Tiedowns,” 보고서 PDF https://www.ccmta.ca/web/default/files/PDF/Report_9.pdf ; 서지 https://trid.trb.org/View/504458 . 원 PDF의 텍스트/페이지 이미지 조회 실패로 표 숫자와 입력을 추정하지 않는다. 공개 메타데이터에는 30쪽, transverse tiedown의 하중전달 시험이 기술되어 있다. 오픈 데이터 라이선스 **not found**. 후속 장력-변위 식별 자료로 요청한다.
- 풀스케일 도로 화물 restraint 실험만으로 구성되며, 재질별 static/kinetic 마찰, CoG, 양단 장력, 제동 파형, 화물의 상대 6DOF 변위, 다중 정차 전후 재결박 정보를 모두 포함하는 오픈 데이터셋/경진대회: **not found**.

## 6. 재현 가능한 비교: 독립 입력, baseline, held-out, 반증 조건

### 6.1 비교 A: HSE 각도 변화 — 일정 장력 가정을 직접 시험

이 절의 계산은 HSE RR662 Section 4.2.2의 370 kg 팔레트 견인 실험에서 공개된 개시 힘 세 개를 사용한다. 무구속 1079 N, overstrap 80도 3138 N, 35도 2746 N. 출처: https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf

독립 무구속 실험으로 $\mu_0=1079/(370\times9.81)=0.29727$을 구한다. 80도 시험만 보정 대상으로 놓고, 두 분절의 초기 장력 합을 하나의 유효 값 $T_{\Sigma}$로 나타낸다.

$$F_{\rm threshold}(\alpha)=F_{\rm bare}+\mu_0 T_\Sigma\sin\alpha,\quad
T_\Sigma=(3138-1079)/(\mu_0\sin80^\circ).$$

결과는 $T_\Sigma=7033.22$ N이다. 이것은 직접 측정된 pretension이 아닌 **80도 시험에서 역산된 유효 보정량**이다. 동일 장력 및 동일 접촉을 가정한 baseline B0(무구속 마찰만)과 B1(각도 보정)의 35도 held-out 검산:

| 단계 | 실측 개시력 N | B0 예측 N | B1 예측 N | B1 예측–실측 N |
|---|---:|---:|---:|---:|
| 무구속(마찰 입력) | 1079 | 1079 | 1079 | 0 |
| 80도(보정) | 3138 | 1079 | 3138 | 0(맞춤값) |
| 35도(비보정) | 2746 | 1079 | 2278.21 | -467.79 |

입력은 HSE의 위 원문에서, 예측 및 잔차는 본 보고서 계산으로 얻었다. B1은 B0보다 held-out 오차가 줄지만 상대 잔차 $-467.79/2746=-17.04\%$이다. 이 차이가 어느 한 물리 요소 때문인지는 관측 자료만으로 식별 불가하다. 특히 장력이 양쪽에서 같지 않았을 가능성이 명시되어 있다. 따라서 일정 장력·각도만을 적용하는 단순 모델을 확정하지 않는다. **held-out 이동거리: not found**(이 시험의 결과는 힘 개시 값이다). 이 경우 거리 비교는 다음 시험 B로 분리한다.

### 6.2 비교 B: CCMTA #4 — 정적 판정의 동적 전이 실패와 이동거리

같은 8 ft 목재 한 묶음, Teflon skid, 두 tiedown, medium nominal tension 분류를 사용한다. Appendix 1의 정적 pitch 23도(보고서 $g$ 값 0.39), roll 29도(0.48)를 독립 시험에서 읽고, Table 3의 제동 0.38(63.50 mm 이동)과 선회 0.30(38.10 mm 이동)은 모델을 맞추는 데 사용하지 않는다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf

주의: 원문의 경사 기반 가속도는 $\sin\theta$를 사용한 보고값이다. 경사 시험에서는 정상력도 감소하므로 수평 제동의 동등 가속도와 동일하다고 볼 수 없다. 아래 M0/M1은 의도적으로 이 잘못된 전이를 시험하는 **경험적 baseline**이고 정확한 물리식의 검증이 아니다. 정적 경사 데이터로부터의 무구속 유효 마찰계수는 $\tan\theta$로 따로 계산한다. 이 시험의 정적 결박 장력의 medium 명목 조건과 동적 실제 장력이 일치했다는 근거도 **not found**.

M0: 결박에 의한 방향 차이를 무시하여 제동 기준의 0.39를 모든 방향에 사용.
M1: 정적 방향별 경험 한계 $\hat c^*_{d}$ (pitch 0.39, roll 0.48)를 사용.
정규화된 가상 힘 여유 $\hat R_s/(mg)=\hat c^*_{d}-c_{\rm observed}$; 실제 힘평형이 아니라 임계치 전이 오차라는 이름으로 저장한다.

| 비교 | 실측 이동/판정 | M0의 가상 여유 | M1의 가상 여유 | M1 판정 |
|---|---|---:|---:|---|
| held-out 제동 $c=0.38$ | 63.50 mm 이동 | +0.01 | +0.01 | 잘못된 안정 예측(경계 근접) |
| held-out 선회 $c=0.30$ | 38.10 mm 이동 | +0.09 | +0.18 | 잘못된 안정 예측 |

이는 경사 표의 g 값을 동적 임계치에 직접 대입하는 방식의 반례다. 실제 체결력이 달라졌거나 정상력 변화·충격·접촉 방향이 달랐을 수도 있으므로 정확한 원인과 최적 보정계수는 **not found**. 전진·횡방향 모델에 공통 마찰표를 쓰더라도 진동/지지 상태를 누락해서는 안 된다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf

동적 후보 M2는 Section 2의 접촉/체결 운동 방정식을 사용하되 $\mu_k$, $N(t)$, 장력 파형, slack, 이동 기준점 등 독립 자료가 있는 시험만 평가한다. 이 목재 시험 전체의 동시 원시 파형은 **not found**이므로 M2의 거리 예측은 이번 보고서에서 **not found / not run**. 위 이동거리를 M2의 예측값으로 가져다 쓰지 않는다.

### 6.3 비교 C: 방향 및 재질 변화의 분석 정답 — 합성 단위시험

CCMTA #7 Table 10의 건조 조건 측정 static 값(강철 skid/홈 알루미늄: 평행 0.63, 횡단 0.42), EU 설계계수(측방 0.5)를 조합하여 아래의 단위시험을 만든다. 이 조합으로 실차 실험이 수행된 것은 아니며 라벨은 분석식이 생성한 정답이다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; https://eur-lex.europa.eu/eli/dir/2014/47/oj

질량 1000 kg, 정상력 9810 N, 고정장치 없음, 충분히 낮은 CoG, 0.5g 가속도의 가상 하중 방향을 바꿔 시험한다.

$$R_{\parallel}=(0.63-0.50)9810=1275.3\ {\rm N},\quad R_{\perp}=(0.42-0.50)9810=-784.8\ {\rm N}.$$

트레일러 바닥 방향을 회전시키고 나머지 입력을 그대로 유지할 때 이 부호 변화가 재현되지 않는 구현은 실패다. 양수인 첫 사례도 실제 운행에서 friction alone이 안전하다는 의미는 아니다. 다른 구속 방식과 법적 제약을 별도로 적용한다. 전도 분리 시험(완전 합성): 동일 질량·횡하중, $h=1$ m, $b=0.3$ m, $\mu=0.7$, 결박 없음이면 $R_s=+1962$ N, $R_t=-1962$ N·m. 슬라이딩만 검사하는 구현은 이 전도 실패를 놓친다. 전도 관측이 직접 포함된 완전 독립 실차 dataset(충분한 물성과 구속 제원 포함): **not found**. 분석식의 회귀 정답으로만 분류한다. 물리 정의 근거: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

### 6.4 재현 계산 코드

아래 코드는 외부 패키지 없는 Python 3의 작은 계산 예제로, 문서 안에만 제공한다. GitHub의 다른 파일은 변경하지 않는다. HSE의 역산/예측 수치 및 CCMTA의 단순 임계치 전이 잔차를 동일 식으로 재현한다. 공식 엔진과 실측 적합성을 검증한 실행 패키지는 아니다. 수치 계산은 본 조사 중 JavaScript 산술로 교차검산하였으며, Python 스크립트와 Chrono는 별도로 실행하지 않았다.

    from math import sin, radians, isclose

    g = 9.81
    m = 370.0
    f_bare, f80, f35 = 1079., 3138., 2746.
    mu = f_bare / (m * g)
    t_sum = (f80 - f_bare) / (mu * sin(radians(80)))
    pred35 = f_bare + mu * t_sum * sin(radians(35))
    print("HSE heldout:", mu, t_sum, pred35, pred35 - f35,
          (pred35 - f35) / f35)
    assert isclose(pred35, 2278.21261671075, rel_tol=1e-10)

    for label, lim, c, shift_inch in [
        ("braking", .39, .38, 2.5),
        ("circle", .48, .30, 1.5),
    ]:
        margin = lim - c
        movement_mm = shift_inch * 25.4
        print(label, "static_proxy_margin", margin,
              "observed_movement_mm", movement_mm,
              "false_safe", margin > 0 and movement_mm > 0)

    for mu_d in [.63, .42]:
        print("synthetic direction", mu_d, (mu_d-.50)*1000*g)

입력 원전: https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf

### 6.5 정차마다 바뀌는 기하와 차량 소유권의 합성 테스트

다음 세 케이스는 외부 측정 결과가 아닌 본 보고서 제안의 변형 시험이다. 구조를 차용한 출처는 ROADEF P3/P4 및 axle 식, Krebs validator, CCMTA #19: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf ; https://github.com/CorinnaKrebs/SolutionValidator ; https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf

| case | 변경하는 입력만 | 기대하는 불변성과 변화 |
|---|---|---|
| S1 배송 후 공백 | 앞의 막음 역할 화물 제거 | 뒤 화물 질량/CoG 그대로, 막음 그래프·여유 재계산, stale pass 불가 |
| S2 트레일러 교체 | 동일 화물·위치에 바닥 재질/앵커 변경 | 화물 질량 불변, 접촉쌍/축중/구속능력 재계산 |
| S3 트랙터 교체 | 트레일러·화물·결박 불변, 조합차량 정보/시험 가속도 변경 | 재질 마찰 불변, 축 하중과 실제 관성수요 재계산; 법정 설계계수는 관할 프로파일이 같으면 그대로 |

축하중은 별도의 검증이다. 단순 2지점 지지 트레일러에서 전방 지점 기준 $x_i$[m]에 질량 $m_i$[kg]이 있고 전후 지지점 거리 $L$[m]이면, 정적 후방 반력 $F_R=\sum_i m_i g x_i/L$, 전방 반력 $F_F=\sum_i m_i g-F_R$[N]이다(차체 자체 질량도 같은 합에 포함). 트랙터 자체 축 하중 및 커플링 반력 분배를 이후 계산한다. 이 단순 구현식은 ROADEF 3.3.4의 지지 반력 계산과 교차검증할 대상으로, 실제 조합차량의 동적 축 하중 전체 모델이 아니다. 트레일러의 정적 반력과 화물 전도 모멘트를 별도 채널로 저장한다. 출처: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf ; https://doi.org/10.1007/s00291-021-00645-w

## 7. 실험 설계와 반증 계약

### 7.1 레이블/측정의 계약

정답 자료의 최소 필드(제안):
    
    case_id, source_url, source_version, table_figure_page
    evidence_type, license_status, extract_method, units
    tractor_id, trailer_id, freight_id, stop_id, contact_pair_id
    load_configuration_id, direction, acceleration_profile_id
    mass_kg, cog_xyz_m, support_polygon_m, floor_condition
    mu_static, mu_sliding, pressure_pa, friction_measurement_id
    lashing_id, endpoint_ids, pretension_n, tension_history_id
    slip_label, tip_label, observed_force_n, observed_angle_deg
    observed_displacement_mm, displacement_definition
    censored, measurement_uncertainty, input_available_at_decision
    split, held_out_reason, model_version, solver_version

미관측은 null/not found, 관측상 무이동은 no_motion 또는 측정한계 이하라는 의미를 별도 기록한다. 0으로 보정하지 않는다. 구속 방법이 달라져 비교 불가능한 시험도 별도 상태로 기록한다. 모든 추출 행에 보고서 URL과 표/그림 번호를 두는 이유는 #4의 검열값, #19의 변위 정의, HSE의 초기/추가 저항이 서로 다르기 때문이다. 근거: https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf ; https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf

### 7.2 분할과 지표

보정은 시험 그룹 단위로 나눈다. 같은 재질쌍·같은 시험 장비·같은 팔레트의 반복 행을 양쪽에 무작위로 섞지 않는다. 예: HSE의 각도 변화 비교를 구현 점검에만 사용하고, CCMTA #4의 다른 load configuration과 #19를 외부 확인용으로 고정. #7의 재질쌍 보정값과 #2의 진동 조건을 분리하고 서로 다른 출처의 물성치를 같은 실물의 정확한 계수라고 가정하지 않는다. 이 보고서의 계산 A/B는 이미 공개된 결과를 읽은 뒤 선택했기 때문에 **사후 공개 사례에서의 pseudo-held-out**이고 실제 블라인드 평가가 아니다.

제안 지표(모든 분모를 명시):

$$e_{F,i}=\hat F_{{\rm onset},i}-F_{{\rm onset},i}\quad [\mathrm N],\qquad
RMSE_F=\sqrt{\sum_{i=1}^{n_F}e_{F,i}^2/n_F}.$$

$$MAE_D=\sum_{i=1}^{n_D}|\hat D_i-D_i|/n_D\quad [\mathrm{mm}],$$

$n_F$는 독립 측정된 개시력과 예측이 둘 다 있는 사례 수, $n_D$는 동일 변위 정의·측정축·시험구간의 관측과 예측이 둘 다 있는 사례 수. 분모 0인 경우 not found. 보고서 표에 이동이 있어도 모델 입력이 모자라면 $n_D$에 포함하지 않고 제외 사유를 기록한다.

$$FNR_{\rm unsafe}=\frac{\#(\text{실측 실패 AND 모델 통과})}{\#(\text{실측 실패})},\qquad
FPR_{\rm unsafe}=\frac{\#(\text{실측 통과 AND 모델 실패})}{\#(\text{실측 통과})}.$$

양수 라벨을 unsafe로 정의한 false negative/positive이다. 실측 실패는 미끄럼/전도/부재 한계 위반의 각각을 별도로 집계한다. 물리적 합격 여부와 단순 미끄럼 발생의 차이는 시험 계약에 명시한다. $Coverage=n_{\rm evaluable}/n_{\rm declared}$ (채택 시험 수 대비 평가 가능 사례 수)와 censored 건수를 함께 공개한다. 안전 여유와 수치 잔차를 혼동하지 않도록 direction별 force/moment 결과를 보존한다.

벤치마크 판정은 $Agreement=\#(\mathrm{TAKT\ label=external\ checker\ label})/n_{\rm checked}$로 별도 표기한다. 운영 제약 검증(ROADEF, Krebs, Leloup)과 실측 결과 비교(CCMTA, HSE)를 단일 점수로 평균하지 않는다. 각 지표는 본 보고서의 검증 제안이며 자료별 지표의 정의와 라벨을 혼용하지 않도록 설계했다. 출처: https://github.com/CorinnaKrebs/SolutionValidator ; https://doi.org/10.1111/itor.70059 ; https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf

### 7.3 무엇이 나오면 방법을 기각하는가

1. 입력과 측정 불확도가 적절히 확보된 held-out에서 정적 $R_s$ 또는 $R_t$가 양수인데 해당 방향의 실패가 반복된다면 그 상태의 모델(또는 물성/구속 정보)을 기각한다. 경계에 있는 결과는 측정 오차와 분리한다. 반대로 음수 여유인데 무이동이 충분한 시험시간 동안 반복되면 과도하게 보수적인 물리 모델 또는 계수의 오류를 조사한다.
2. HSE의 비교 A에서 확인되듯 일정 pretension 가정이 독립 힘 관측과 어긋나는 경우 장력 실측 없이 각도 함수의 보편성을 주장하지 않는다. CCMTA #4 비교 B는 정적 임계 가속도 전이 가정을 이미 반증하는 관측 후보이다.
3. 정적 부호는 맞더라도 변위가 같은 정의의 외부 실측과 맞지 않으면 동적 이동 모듈만 따로 기각한다. 측정 한계 없는 보편 합격 이동거리 mm, 모든 재질에 통하는 통계 오차 허용치: **not found**. 제품에서 자체 검증 허용차를 설정할 경우 엔지니어링 계약으로 표시하고 held-out을 보기 전에 정한다.
4. 정차 이후 사라진 지지·앵커가 여전히 사용되거나 동일 입력에서 차량 구성/화물 ID의 분리가 깨지면 운영 모델은 기각한다. 비용 절감으로 물리 실패를 상쇄하지 않는다.
5. 공개 합성 벤치마크에서 동일 제약의 체커와 불일치하면 구현을 수정하되, 체커의 제약 밖에서 불일치하는 상황은 separate constraint로 판정한다. 실측 검증과 코드 간 일치의 등급은 독립이다.

출처: https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf ; https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf ; https://github.com/CorinnaKrebs/SolutionValidator ; https://roadef.org/challenge/2022/en/instances.php

## 8. 전이 가능성, 권리와 우선 수집 계획

| 단계 | 채택할 산출물 | 접근 상태 / 미확인 사항 |
|---|---|---|
| 1 | CCMTA #7/2/4/19에서 독립 측정값과 원문 표 위치, 시험 조건의 색인 | 공개 PDF, 명시적 오픈 데이터 라이선스 not found. 원문 이미지와 수치 교차검증 및 재사용 권리 확인 필요. https://www.ccmta.ca/en/national-safety-code |
| 2 | HSE 별도 힘 개시 사례 | 공개 미러, Crown copyright all rights reserved. 전체 재배포 보류. https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf |
| 3 | Krebs 600개 운영 벤치마크 | CC BY-SA 4.0, 1.51 MB, GPL-3.0 validator의 별도 실행 후보. https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full ; https://github.com/CorinnaKrebs/SolutionValidator |
| 4 | Renault 공식 toy/작은 인스턴스와 checker로 자동차 도크·스택·축중 테스트 | 공개 배포, 명시적 라이선스 not found. https://roadef.org/challenge/2022/en/instances.php |
| 5 | Leloup 분할 수거·시간창 해와 2026 패키지 | CC BY 4.0 확장 버전; 실행 의존성과 원 버전 권리 확인 필요. https://data.mendeley.com/datasets/pt8dydr77x/1 |
| 6 | Mazur 작은 고정 레이아웃으로 지지·전도 회귀 | 저장소 CC BY 4.0, 25.4 GB Zenodo 버전 라이선스 재확인, ADAMS 의존/seed 미고정 결함. https://github.com/uoc-wim/palletizing_stability_benchmark ; https://zenodo.org/records/13925610 |
| 7 | Chrono로 독립 소형 동역학 검산 | BSD-3-Clause; 솔버 검산이며 실제 도로 검증은 따로 필요. https://projectchrono.org/ |

확립: 제한된 조건에서 실제 시험이 물성/변위를 보여 주고, 명시된 벤치마크 규칙은 공개 체커로 검사할 수 있다. 일반 관행: 물성값·접촉 상태·체결력·관할 기준을 버전 관리하고, 실측과 합성 비교를 구분한다. 논쟁적/미확인: 정적 마찰의 동적 전이와 일률적인 진동 저하 보정, 정적 경사와 실제 제동의 동일성, 합성 라벨의 실제 안전성 해석. 해당 전이를 전제로 하지 않는 방식이 더 검증 가능하다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf ; https://doi.org/10.1111/itor.70059

이번 조사에서 얻지 못한 사항: (1) 모든 요구 필드가 동시에 있는 자유 재배포 가능한 실차 raw dataset, (2) 완전히 독립적인 전도 실험 원시 패키지, (3) HSE 결박각 시험의 두 분절 실제 장력 및 이동거리, (4) CCMTA #4 원 파형과 신장·slack 전체, (5) 지역별 자동차 부품 포장/바닥의 장기 마찰 분포, (6) 특정 상용 표준의 합법적 무료 전체 재현 코드, (7) 정차 전후 같은 실차의 계측·재결박 로그. 모두 **not found**. 해당 자료 확보 전에는 물리 모듈의 범용 정확도 또는 실차 안전 인증을 주장하지 않는다.

## 9. 이 시각이 TAKT에 바꾸는 것 — 권고와 원출처 매핑

| 바꿀 것 | 근거 URL |
|---|---|
| 재질별 단일 계수 대신 화물–바닥 쌍, 홈 방향, 오염 및 static/sliding 계수를 저장 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; https://doi.org/10.1002/pts.2655 |
| 진동 시 평균 마찰을 최소 마찰로 오인하지 않고 정상력·접촉 상태를 별도 검증 | https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf ; https://doi.org/10.1002/pts.70012 |
| 각도만으로 장력을 고정하는 모델과 정적 경사→실제 제동 직접 전이를 반증용 회귀 케이스로 등록 | https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_4.pdf |
| 실제 장력·최대/최종 상대 이동·부재 허용한계 및 tractor/trailer/freight ID를 구분 | https://www.ccmta.ca/web/default/files/PDF/Report_19.pdf ; https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf |
| 적재/하역 후 접촉 그래프와 방향별 미끄럼·전도 판정을 다시 수행 | https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf ; https://doi.org/10.1111/itor.70059 ; https://data.mendeley.com/datasets/pt8dydr77x/1 |
| 시간창·순서·축중·기하 검증에 공개 인스턴스와 독립 체커를 붙이고 물리 정답과 분리 | https://github.com/CorinnaKrebs/SolutionValidator ; https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full ; https://roadef.org/challenge/2022/en/instances.php |
| 물리 솔버 비교에는 BSD Chrono와 ADAMS 기반 공개 합성 라벨을 후보로 사용하되 실측 보증으로 승격하지 않음 | https://projectchrono.org/ ; https://zenodo.org/records/13925610 ; https://github.com/uoc-wim/palletizing_stability_benchmark |
| 공개 PDF와 오픈 데이터를 구분하고 원시 시계열·명시적 재사용권이 없으면 not found/unknown으로 유지 | https://www.ccmta.ca/en/national-safety-code ; https://www.lawrencedavid.co.uk/wp-content/uploads/2019/11/rr662.pdf ; https://support.zenodo.org/help/en-gb/2-content/21-can-i-get-permission-to-use-a-specific-record |
