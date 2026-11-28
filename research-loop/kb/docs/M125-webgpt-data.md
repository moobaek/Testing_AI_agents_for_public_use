---
id: M125-webgpt-data
question_id: M125
domain: manufacturing-processes
source: webgpt-data
title: 분사 도장의 층별 전착 효율과 습도막 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SPRAY_PAINTING,SENSOR_PAINT_A,SENSOR_PAINT_B,SENSOR_PAINT_C 행의 공정 모델·실측 연결 한계
---
# M125 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 순차 프라이머·색상·클리어 습도막 모델 — 공개 실측, 벤치마크, 재현 코드의 증거 사다리

조사일: 2026-11-29. 대상: 액상 분무 도장, 단계별 물질 변화가 있는 공장 시뮬레이터. 기존 종합보고서 M125를 GitHub master에서 직접 읽었다(조회한 blob SHA 30a8efdbb203a97a195cbb2e9e7704b263706ff4). 기존 보고서가 정리한 ASTM/ISO, EPA ETV 2004, Tan–Flynn, Arıkan–Balkan, Mark 등 rotary bell, Su 등 THz, Ketelsen 등, 2023 가변 속도 연구를 다시 나열하는 대신, 미시간주 환경당국에 공개된 실제 자동차 도장 TE/CE 시험 보고서, 공개 데이터 및 코드의 재사용성, 별도 공간 모델과 광학 시험 자료를 조사했다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M125/webgpt.md

## 0. 결론 — 어떤 증거를 추가로 확보했는가

**권고: 층별 고형분·잔류 휘발분 재고와 공간 분배 커널을 유지하되, 검증 자료를 계량·공간·광학·시간 이력의 서로 독립된 세트로 관리한다.** 모든 구성 요소를 동시에 인증하는 공개 자료는 확보하지 못했다. 그러나 기존 조사에서 발견하지 못한 실제 차체의 도료 사용량과 중량 증가, 그리고 도료별 시편의 중량 원장을 새로 찾았다.

| 새 증거 | 실제로 확인 가능한 것 | 확인 불가능한 것 | 출처 |
|---|---|---|---|
| Ford Flat Rock 2016 3-Wet | 프라이머/베이스/클리어 투입량, 도료 물성, 실제 차체 중량 차 및 전체 TE, 개별 단층 쿠폰 중량, 평균 건조막 | 같은 차체의 층별 TE, 동일 쿠폰의 삼층 습·건 지도 및 시간 이력 | https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf |
| Ford Michigan Assembly 2019 | 다른 차종·라인의 3-Wet 총질량과 소비량, 외부 검증 후보 | 층별 부착량 및 상세 TCP 궤적 | https://www.egle.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20190311.pdf |
| FCA Jefferson North 2023 | 도료별 실제 차체 TE 및 플래시·경화 전후 쿠폰 중량 | 순차 삼층 동일 쿠폰의 2D 지도 | https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf |
| Tan 등 2025 | 압력별 정지 분사 도막 히트맵·피팅 계수·다른 압력 검증 | 자동차 세 층에 대한 계수 이전, 원시 CSV | https://doi.org/10.3390/coatings15050581 |
| PaintNet / MaskPlanner | 산업 형상·로봇 경로 데이터와 기하 피복 실험 | 실측 도료 질량·층별 두께·광학 은폐 | https://gabrieletiboni.github.io/paintnet/ ; https://zenodo.org/records/14967945 |
| painting_tools | 실제 분광 반사율과 K–M 계수 추정 코드 | 차량용 프라이머·베이스·클리어 광학 물성 | https://github.com/rubenwiersma/painting_tools |

판정 용어:
- **확립:** 보존식, 계측법의 정의, 특정 자료에서 관측된 수치.
- **일반 실무/조건부:** 시험판을 사용한 분사 분포 보정, 지정된 레시피의 효율 재사용, 유효 증발률 추정.
- **미확립/논쟁적 외삽:** 일정 TE의 다른 차종 이전, 좌표별 피복률과 광학 은폐율 동일시, 단일 정지 분사 커널의 이동·모서리·wet-on-wet 확장, 미술용 안료의 광학 계수를 자동차 도료에 대입.
- **not found:** 이번 검색에서 확인 가능한 원자료 또는 명시적 권리를 찾지 못함. 존재하지 않는다는 단정이 아니다.

라이선스 판정에서 공개 열람, 다운로드 가능, 재배포 가능, 상업적 이용 가능, 소프트웨어 오픈소스를 구분한다. 공개된 환경 시험 보고서는 특히 민간 계약업체가 작성한 것으로, 환경청 사이트에 있다는 이유로 CC0 또는 공공저작물로 취급하지 않는다. 법적 권리 및 전체 파일 바이트 수를 확인하지 못한 경우 not found로 둔다. 데이터 파일을 실제 다운로드하거나 코드 설치·학습·시험을 수행한 것은 아니다.

## 1. (a) 시험 경계와 공개 자료를 엔진 입력으로 변환하는 계약

가정: P=프라이머, B=색상 베이스, C=클리어. 전착층 및 실러는 초기 상태, 노즐 분사 이후의 부품 표면과 손실을 모델 경계로 한다. 3-Wet이 세 층 사이의 독립 경화를 뜻하지는 않는다. Ford Flat Rock 자료는 초기 전착·실러 상태의 차체에 세 도료를 적용하는 실제 사례이다. https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf

공식 정의의 근거는 ASTM D5066(차량 생산 도장), ASTM D5286(분사 전사효율), EPA 자동차 도장 배출 프로토콜, ISO 3251(비휘발분), ISO 3233-1(체적 고형분/건조막 밀도), ISO 2808(도막 두께)이다. 전문을 전부 구매·검토한 것은 아니다.
https://store.astm.org/d5066-91r23.html
https://store.astm.org/standards/d5286
https://www.epa.gov/system/files/documents/2021-11/aldt-2008-protocol.pdf
https://www.iso.org/standard/73848.html
https://www.iso.org/standard/77255.html
https://www.iso.org/standard/71583.html

| 입력/관측 | 정의·단위 | 공개 자료에서 읽는 위치 | 추가 계측 또는 미확보 |
|---|---|---|---|
| \(Q_l\), \(q_l\) | 실제 노즐 체적 유량 m³/s, 질량 유량 kg/s; \(q_l=\rho_lQ_l\) | Ford 2016 Tables 2–3, FCA 2023 Tables 1–3의 차량당 분사 체적 | 시간별 유량·ON 신호 not found |
| \(\rho_l,w_l\) | 혼합된 습도료 kg/m³, kg 시험 비휘발분/kg 습도료 | 같은 표의 density, weight solids; 해당 보고서 분석 절차 | 샘플별 시험 온도·시간 및 물성 공분산 보존 |
| \(\phi_l,\rho_{d,l}\) | 건조부피/습부피, 건조막 kg/m³ | Ford 2016 Tables 7–9 | 체적 고형분·밀도의 측정 독립성 확인 |
| \(M_{s,l}\) | 해당 층에 남은 시험 기준 고형분 kg | Ford 2016 Tables 4–9의 단층 witness panel | 같은 차체의 각 층 절대 부착량 not found |
| \(\eta_l\) | 대상에 남은 고형분 / 해당 대상으로 분사한 고형분 | FCA 2023 Tables 1–3; Ford는 삼층 가중합 | 분사기별·위치별 TE not found |
| \(W_l,p_l,v_l,z_l,\theta_l\) | 폭, 패스 간격, 속도, 이격 m 또는 m/s, 각도 rad | PaintNet 형상/자세, Ford 2016 Table 10 장비 조건, Tan 2025 Fig.7·12 분포 | 실제 Ford/FCA 전체 경로 및 패스 피치 not found |
| \(h_{w,l},h_{d,l}\) | 지정 시각의 층별 습막/건막 두께 m | Ford 2016 평균 build; Tan 2025 정지 분사 지도 | 동일 삼층 습·건 지도 not found |
| \(Y_{b,l},Y_{w,l},R_l(\lambda)\) | 흑백 차트의 반사 Y, 분광반사율 | 별도 광학 데이터(6절) | 차량용 동일 레시피 P/B/C 광학 두께 짝 not found |

위 Ford, FCA 및 Tan, PaintNet의 원본 URL:
https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf
https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf
https://doi.org/10.3390/coatings15050581
https://gabrieletiboni.github.io/paintnet/

독립 계측 제안: 분사기 공급 총량에서 리턴·퍼지·세정·비분사량을 제외하고, 시편/차체 중량은 동일 열이력을 받은 무도장 대조군으로 보정한다. 패스 폭은 FWHM(최대치의 절반 폭) 또는 선언한 유효 폭 중 하나를 사용하고, 센터라인 간격 \(p\)를 직접 기록한다. 명목 겹침 \(O=1-p/W\)는 정의이며 효율 보정 계수가 아니다. 실측 분포 없이 50% 겹침을 고정한다고 균일한 막이 보장되지 않는다. 근거: Ford/FCA 실제 대조군 계량과 Tan 등의 압력 의존 분포. 위 세 원본 URL 및 https://store.astm.org/d5066-91r23.html

시간별 장비 전력, 압축공기, 전압·회전·부스 풍량을 유틸리티 입력에 기록할 수 있다. 하지만 해당 장비 소비 에너지와 삼층 부착량을 동일 시계열로 공개한 자료는 not found. 유틸리티 사용량이 곧 도막 증가량은 아니므로 독립된 원가/에너지 계정으로 설계한다.

## 2. (b) 재사용 데이터를 비교할 수 있는 최소 지배식

이 절은 기존 보고서의 전반적 유도를 반복하지 않고 새 자료를 어떤 관측식으로 검증할지 정의한다. 수식은 보존식에서 유도하거나 명시적으로 제안한 것이다.

### 2.1 공급/부착/과분사

층 \(l\), 시간 틱 \(k\), 실제 분사 구간 \(\Delta t\) [s]:
$$D_{l,k}=\int_{t_k}^{t_{k+1}}q_l(t)w_l(t)dt,\qquad M_{s,l,k}=\int_{t_k}^{t_{k+1}}\eta_l(t)q_l(t)w_l(t)dt.$$
$$M_{miss,l,k}=D_{l,k}-M_{s,l,k},\qquad \eta_l=M_{s,l}/D_l.$$

모두 kg, \(\eta_l\) 무차원. TE[%]=100η. 분모가 0인 경우 TE 정의 불가. 과분사 고형분은 대상 밖에 간 양으로, 모두 대기 배출량이라고 간주하지 않는다. 차량 전체의 계량식은
$$A=\overline{(m_{after}-m_{before})}_{painted}-\overline{(m_{after}-m_{before})}_{control},\quad
D=\sum_l V_l\rho_l w_l,\quad TE_{system}=100 A/D.$$
\(V_l\) m³, \(A,D\) kg. 실제 차체의 여러 도료에서
$$\eta_{system}=\frac{\sum_l \eta_l D_l}{\sum_lD_l}.$$
따라서 합계 TE와 세 공급량을 알아도 세 층 η를 각각 구할 수 없다. 예를 들어 각 층이 0–1로 제한된다고 할 때
$$\max(0,(A-\sum_{r\ne l}D_r)/D_l)\leq \eta_l\leq\min(1,A/D_l)$$
는 가능한 범위일 뿐 추정치가 아니다. 정의 근거와 사례: https://store.astm.org/d5066-91r23.html ; https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf ; https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf

### 2.2 공간 분포와 겹침

면적 패치 \(A_j\) [m²]에 대한 질량 분율 \(f_j(t)=\int_{A_j}G(x;r(t),u(t))dA\), \(G\) [m⁻²]는 정규화 분사 커널. 가림·입사각·좌표 투영이 적용된 적중 분율의 합은 1 이하이어야 한다. 기준 대형판 효율 \(\eta_{ref}\)일 경우
$$\Delta S_{j,l}=\int q_lw_l\eta_{ref,l} f_jdt,\quad
h_{d,j,l}=S_{j,l}/(\rho_{d,l}A_j).$$
반면 차체 전체에서 계량한 \(\eta_{part}\)를 사용할 때는 \(f_j/\sum_j f_j\)로 상대 분포만 배정하고, 적중 손실을 다시 곱하지 않는다. 보존식으로부터 얻은 두 가지 대안이지 물리적으로 동일한 보정 계수가 아니다.

새 공간 자료에 맞는 선택적 커널: Tan, Wang, Zhang, Mo (2025), Coatings 15(5), 581, Eq.(1)–(2) 기반 이중 β 타원 모양:
$$B(x,y)=\left(1-\frac{x^2}{a^2}\right)^{\beta_1-1}
\left(1-\frac{y^2}{b^2(1-x^2/a^2)}\right)^{\beta_2-1}$$
타원 내부 \(x^2/a^2+y^2/b^2<1\)에서 계산하고 외부 0, \(a,b\) m, \(\beta_1,\beta_2\) 무차원. 경계에서 0/0은 극한/셀 적분으로 처리한다. 해당 논문은 정지 분사 두께에 최대값 \(F_{max}\)를 곱한다. 우리 제안은 \(G=B/\int B dA\)로 모양만 정규화하여 질량원장과 결합하는 것이다. 논문의 \(F_{max}\)와 \(q_mw_s\eta\)를 둘 다 진폭으로 곱하지 않는다. https://doi.org/10.3390/coatings15050581

일정 속도 \(v\)와 피치 \(p\)의 충분히 긴 평행 패스에서 내부 평균의 차원 검증:
$$\bar h_d=\frac{q_lw_l\eta_{ref,l}}{\rho_{d,l}vp}.$$
이는 단위 면적당 공급량의 유도식이다. 피치/속도 변화에 따라 비례하는지 확인하는 코드 fixture로 사용한다. 실제 선단·곡면·정전기·액막 재유동은 이 식의 검증 범위 밖이다. 형상/경로 근거 https://gabrieletiboni.github.io/paintnet/ ; 정지 커널 조건 https://doi.org/10.3390/coatings15050581

### 2.3 쿠폰 질량으로 분리하는 잔류 휘발분

쿠폰의 도포 전 질량 \(m_0\), 도포 후 \(m_1\), 플래시 후 \(m_2\), 지정 경화 후 \(m_3\), 모두 kg. 대조군 효과가 무시 가능하거나 보정됐을 때
$$S=m_3-m_0,\qquad V_i=m_i-m_3,\quad i=1,2.$$
\(S\)는 해당 경화 기준 잔류량이며, \(V_i\)는 그 기준 대비 추가 질량이다. 이를 화학적으로 모든 VOC 또는 물만으로 해석하지 않는다. 규제 보고서가 정의한 CE(포집효율)와 잔류량은 도료 TE와 다른 개념이다.

제안하는 compact 상태식:
$$\dot S=J_s,\quad \dot V=J_v-k_eV,\quad h_w=(S/\rho_d+V/\rho_v)/A.$$
\(J_s,J_v\) kg/s, \(\rho_v\) kg/m³ 유효 휘발분 밀도, \(k_e\) s⁻¹. 습막 부피 가산성은 가정이며 혼합물 밀도/공극/경화 수축의 추가 검증이 필요하다. \(J_v\)를 고형분 TE와 동일한 분율로 둘 수 있는지는 비행 증발에 따라 다르다. 일정 \(J_v,k_e\)의 정확 이산 갱신:
$$V_{k+1}=V_ke^{-k_e\Delta t}+(J_v/k_e)(1-e^{-k_e\Delta t})$$
이며 \(k_e=0\)에서는 \(V_k+J_v\Delta t\). 추가 분사가 없는 구간에서 \(r=V_2/V_1\)이고 \(k_e=-\ln(r)/\Delta t\). 데이터에 시간 간격이 없으면 \(r\)만 비교한다. CE 단계별 실제 질량 자료와 휘발 성분 모델 근거: https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf ; https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf ; https://pubmed.ncbi.nlm.nih.gov/11800405/

### 2.4 광학 관측 분리

제안하는 기하 면적 기준 \(C_l^{geom}=\sum_j A_j\mathbf1(h_{d,j,l}\ge h_{min,l})/\sum_jA_j\)와 광학 대비비 \(CR_l=Y_{black,l}/Y_{white,l}\)는 분모가 다르다. \(Y\)는 동일 조명·관측 조건의 반사 자극값이며 분모 0이면 정의 불가. 흑/백 차트는 지정 두께로 별도 도포한다. ISO 6504-1/ASTM D2805의 범위는 불투명 계열이고 반사/은폐의 특정 측정법이다. https://www.iso.org/standard/70902.html ; https://store.astm.org/d2805-11r23.html

균질 확산 불투명층의 Kubelka–Munk(K–M) 두 유속 근사:
$$K/S_c=(1-R_\infty)^2/(2R_\infty),\quad
R_\infty=1+K/S_c-\sqrt{(K/S_c)^2+2K/S_c}.$$
\(K,S_c\) m⁻¹ 흡수 및 산란 계수(\(S_c\)는 고형분 질량 \(S\)와 다른 기호), \(R_\infty\) 충분히 두꺼운 층의 분광 확산반사율 0–1. 유한 두께 \(h\) 및 하층 확산 반사율 \(R_g\)에 대해서 \(a=1+K/S_c,b=\sqrt{a^2-1}\):
$$R(h,R_g)=\frac{1-R_g[a-b\coth(bS_ch)]}{a-R_g+b\coth(bS_ch)}.$$
\(h\) m; \(h\to0\)일 때 \(R\to R_g\), \(h\to\infty\)에서 \(R_\infty\). 극한 및 \(S_c=0\)은 별도 처리. 출처: Kubelka (1948), JOSA 38, 448–457, https://doi.org/10.1364/JOSA.38.000448 ; 공개 구현 및 반사율 자료 https://github.com/rubenwiersma/painting_tools

P와 일반 불투명 B는 차트 측정에서 K,S_c 또는 직접 두께–대비비 회귀를 교정한다. 한 \(R_\infty\)만으로 K와 S_c 각각은 식별되지 않는다. C는 불투명 은폐를 목표로 하지 않고 하층 가시성, 투과/흡수 및 광택을 분리한다. 얇은 비산란층의 흡수만 모사할 때 \(T(\lambda)=\exp[-\alpha(\lambda)h]\)는 조건부 근사(\(\alpha\) m⁻¹, 계면반사 별도). 금속성 베이스·펄·광택·정반사·각도 의존색·혼합 계면의 모델은 단순 확산 K–M 범위로 승인하지 않는다. 우리 공정의 파장별 K,S_c,α 공개 물성 및 두께별 광택 실측: not found. https://www.iso.org/standard/70902.html ; https://doi.org/10.1364/JOSA.38.000448 ; https://github.com/rubenwiersma/painting_tools

## 3. (c,d) 우선순위 A — 공장 실측 공개 보고서: 계량 원장과 시험 조건

### A1. Ford Flat Rock Assembly Plant, 2016년 3-Wet

JLB Industries (2016), Ford Flat Rock Assembly Plant, 2016-10-24 주간 TE/CE 규제 시험 보고서, Michigan EGLE 공개 PDF.
원문 전체: https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf
획득: 링크로 PDF 열람/저장. 공개 다운로드 확인, 파일 재배포/상업적 권리와 파일 바이트 수 not found. 학술 논문이 아닌 실제 제조라인 규제 시험.

Tables 2–3(인쇄 p.6–7): Lincoln Continental, 전착·실러 완료 초기 차체, 두 색상 레시피 각각 도장 차체 3대 및 무도장 대조군. 수치는 시험별 집계로 공개되어 있어 총질량 재현에 충분하다. 아래 표는 전체 자료를 복제하는 대신 입력 분모와 모델 검증에 필요한 선택 항목을 SI로 변환하기 전 원 단위로 기록한 것이다.

| 레시피 | 도료 | 분사량 US gal/차체 | 습도료 밀도 lb/US gal | 질량 고형분 |
|---|---|---:|---:|---:|
| Absolute Black | P dark gray | 0.175 | 9.22 | 0.5810 |
| Absolute Black | B | 0.518 | 7.83 | 0.4377 |
| Absolute Black | C 내부 | 0.118 | 8.35 | 0.5196 |
| Absolute Black | C 외부 | 0.458 | 8.56 | 0.5538 |
| Burgandy Velvet | P medium gray | 0.175 | 9.49 | 0.6041 |
| Burgandy Velvet | B | 0.429 | 7.92 | 0.3887 |
| Burgandy Velvet | C 내부 | 0.118 | 8.35 | 0.5196 |
| Burgandy Velvet | C 외부 tinted | 0.457 | 8.38 | 0.5222 |

원표 Tables 2–3: https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf
단위는 Table 2 및 계산 일관성에 따라 lb/gal로 정리. Table 3 텍스트 추출에 g/gal로 보이는 부분은 확인 필요. SI 변환은 정의(1 lb=0.45359237 kg, 1 US gal=0.003785411784 m³, 1 mil=25.4 µm)로 적용한다. https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors

| 레시피 | 차체 중량 증가 3개 [lb] | 무도장 대조 [lb] | 보정 증가 A [lb] | 분출 고형분 D [lb] | 보고 TE [%] |
|---|---|---:|---:|---:|---:|
| Absolute Black | 3.25, 3.19, 3.24 | -1.17 | 4.39 | 5.39 | 81.4 |
| Burgandy Velvet | 3.82, 3.27, 3.73 | -0.04 | 3.65 | 4.83 | 75.5 |

원표 Tables 2–3, 보고서 요약의 시스템 TE 78.5%. https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf

예제 계산(공개된 반올림 수치의 재계산):
- Absolute Black \(D_P=0.175\times9.22\times0.5810=0.9374\) lb, \(D_B\simeq1.7753\) lb, \(D_{C,int}\simeq0.5120\) lb, \(D_{C,ext}\simeq2.1711\) lb, 합 약 5.396 lb. 인쇄된 5.39 lb와 작은 반올림 차이가 있다. \(A/D\)는 약 81.4%.
- 고형분 대상 외 손실 \(D-A=1.00\) lb(약 0.454 kg). 이것은 제어 설비 후 배출량이 아니다.
- \(D_C\simeq2.683\) lb. 합계 제약만으로 \(\eta_C\)의 하한은 약 \((4.39-0.9374-1.7753)/2.683=0.625\), 상한 1. 프라이머는 거의 0까지도 합계가 허용한다. 임의로 각 층에 81.4%를 대입하면 합계를 맞출 수는 있어도 층별 정확도 증거가 없다.

**새로운 핵심: 개별 중량 시편.** Tables 4–6(인쇄 p.8–10)에는 세 도료 유형별로 4개 witness panel의 단계별 질량이 제시된다. Tables 7–9(p.11–13)는 같은 도료 유형의 물성/중량 계산 및 평균 film build를 정리한다. 서로 다른 단층 시험군으로 취급해야 하며, P/B/C가 한 쿠폰에 순차 축적된 원시 이력이라는 의미는 아니다.

선택한 각 시험 첫 번째 panel의 중량 [g] 및 재계산:
| 단층 종류 | P0 도포 전 | P1 부스 제어 구역 출구 | P2 오븐 입구 | P3 경화 후 | S=P3−P0 | V1=P1−P3 | V2=P2−P3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| primer | 186.466 | 187.560 | 187.540 | 187.453 | 0.987 | 0.107 | 0.087 |
| base | 187.219 | 188.330 | 188.248 | 188.070 | 0.851 | 0.260 | 0.178 |
| clear | 186.385 | 188.938 | 188.938 | 188.246 | 1.861 | 0.692 | 0.692 |

원시 표의 위치 Tables 4–6, 계산 비교 Tables 7–9. https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf

\(r_P=0.087/0.107=0.813\), \(r_B=0.178/0.260=0.685\), \(r_C=1\) (반올림 수치 기준). clear 두 측정값의 일치가 동일 시간 또는 증발 부재를 입증하지 않는다. 단계 실제 시각 not found. 평균 잔류 고형분/오븐 입구 추가 질량 [g]는 P 0.993/0.092, B 0.823/0.169, C 1.884/0.688(Tables 7–9). 원표의 부스·오븐 경계는 규제 CE 관측용이므로 엔진 플래시 타이밍과 맞추어야 한다.

| 도료 | 질량 고형분 | 체적 고형분 | 평균 build [mil] | 변환 [µm] | 건조막 밀도 [lb/gal] |
|---|---:|---:|---:|---:|---:|
| P | 0.5810 | 0.4716 | 0.75 | 19.05 | 11.36 |
| B | 0.4377 | 0.4079 | 0.86 | 21.84 | 8.40 |
| C 외부 | 0.5538 | 0.5320 | 1.98 | 50.29 | 8.91 |

출처 Tables 7–9: https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf
주의: 이 밀도 값이 완전히 독립적인 계측인지, 예를 들어 \(\rho_dw \)가 아닌 \(\rho_d=\rho_l w/\phi\)로 유도된 값인지 데이터 사전에서 확인해야 한다. 실제 숫자는 위 관계와 거의 일치한다. 세 평균값을 합하면 약 91.19 µm이나 동일 위치의 적층 실측값이 아니다. 개별 panel 중량과 해당 panel의 같은 좌표별 두께·면적을 연결하는 표 not found.

장비 경계: Table 10에 Fanuc Versa Bell II 외부 프라이머 예시(1.2 mm, 80 kV, 50,000 rpm, 10 in), 내부 베이스 예시(0.9 mm, 40 kV, 30,000 rpm, 10 in), 외부 베이스 예시(0.9 mm, 80 kV, 45,000 rpm, 10 in). 해당 시험 장비 설정일 뿐 보편적인 최적 범위가 아니다. https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf

**계측·결함:** 보고서 §5 및 QA 절의 차체 저울 정확도 better than 0.05 lb, 600 lb Class F 추 및 2 lb 확인; panel 계량 0.001 g 수준, 300 g 교정 및 여러 확인추; 무도장 blank, 분사량 확인 절차. 중량계 고장으로 장비를 교체하고 차량군을 재선정한 이력이 기재되어 있다. 두께는 Elcometer로 생산 규격을 확인했으나 점별 수치/불확도 배열은 not found. 기기 성능·읽기 분해능은 전체 측정의 확장불확도 U가 아니다. 원문에는 날짜 푸터(2013/2016), 차체 식별 번호, base 명칭(Silver BC 표기와 black 설명), 계산 열 제목(P 번호) 사이 불일치로 보이는 부분도 있다. PDF 검색 텍스트와 표 산술을 대조했으나 페이지 이미지 재조회에서 오류가 있어 원본 오기인지 OCR 문제인지 판정하지 못했다. 원본 PDF를 사람이 대조하고 확정하기 전 해당 메타데이터를 격리한다. https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf

### A2. Ford Michigan Assembly Plant, 2019년 외부 판

JLB Industries (2019), Michigan Assembly Plant Enamel 2, 2019-03-11 주간 시험, Michigan EGLE 공개 규제 보고서. https://www.egle.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20190311.pdf
획득 PDF 직접 링크. 크기: 도장 차량 3대, 무도장 대조 2대, 한 3-Wet 색상 조합의 소비량 및 물성. 파일 바이트, 명시적 재배포 라이선스 not found.

Table 2(인쇄 p.6), Ranger, gray primer/Shadow Black/clear:

| P/B/C | 사용 체적 gal | 밀도 lb/gal | 질량 고형분 |
|---|---:|---:|---:|
| P | 0.427 | 9.67 | 0.5618 |
| B | 0.700 | 8.53 | 0.4638 |
| C | 0.635 | 8.32 | 0.5339 |

차체 세 중량 증가 4.98, 4.98, 4.74 lb; 보정된 증가 5.68 lb, 분출 고형분 7.91 lb, TE 71.9%. 출처 Table 2: https://www.egle.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20190311.pdf

유사 색상이어도 차체/라인/도료가 달라지는 조건에서 총효율 외삽을 평가할 수 있다. 초기 전착/실러·차체 형상·실제 패스 시간·단층 질량·전체 점별 지도 및 결합 불확도 미확보. 이 자료를 실제 세 층 모델의 오차 검증으로 확대하지 않는다. 8절에서 공개 응답을 이미 본 외부 점검 예제를 제시한다.

### A3. FCA Jefferson North Assembly Plant 2023 — 도료별 TE와 단계별 질량

RWDI/JLB Industries (2023), FCA Jefferson North Assembly Plant, RWDI #2302204, 2023-04-16 보고서, 2023-02-21 시험, Michigan EGLE. https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf
획득 PDF. 규모: 백색 베이스, 검정 metallic 베이스, 클리어 각 3대 도장 차체/대조군 시험, 도료 유형별 쿠폰 3개. 명시적 공개 데이터 라이선스 및 파일 바이트 not found. 조건별 자료이며 한 차량의 3층 원장으로 병합 금지.

Tables 1–3:

| 도료 | 분사 체적 gal | 밀도 lb/gal | w | D lb | 보정 A lb | TE [%] |
|---|---:|---:|---:|---:|---:|---:|
| white base | 0.616 | 10.41 | 0.6257 | 4.01 | 2.99 | 74.4 |
| black metallic base | 0.510 | 8.13 | 0.5025 | 2.09 | 1.56 | 75.0 |
| clear | 0.560 | 8.64 | 0.5579 | 2.70 | 2.19 | 81.3 |

공개 차체 중량 차 예: white 2.71, 2.83, 2.85 lb, control -0.19 lb; metallic 1.54, 1.57, 1.58 lb, control 0 lb; clear 2.02, 2.16, 1.87 lb, control -0.18 lb. 원본 반올림 및 내부 정밀도 차이를 허용하되 원표 TE를 재계산값으로 덮어쓰지 않는다. https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf

Tables 5, 8, 11: CE 단계별 쿠폰 중량. 예시로 white base 세 시편(전착된 panel)의 질량 원장 일부를 읽었다. P 번호는 Ford와 다른 현장 단계 정의이므로 숫자 대신 semantic stage로 매핑한다.

| 시편 | 도포 전 [g] | 플래시 전 [g] | 플래시 후 [g] | 경화 후 [g] | 경화 잔류 [g] | V전→V후 [g] |
|---|---:|---:|---:|---:|---:|---|
| white 1 | 187.908 | 188.956 | 188.922 | 188.866 | 0.958 | 0.090→0.056 |
| white 2 | 189.185 | 190.340 | 190.275 | 190.219 | 1.034 | 0.121→0.056 |
| white 3 | 189.159 | 190.315 | 190.248 | 190.197 | 1.038 | 0.118→0.051 |

white 1의 잔류비 \(r=0.056/0.090=0.6222\). clear 1(Table 11) 도포 전 188.046 g, 경화 전 190.292 g, 후 189.661 g, 경화 잔류 1.615 g, 차 0.631 g. 해당 데이터와 나머지 시편은 원표 위치로 조회 가능. https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf

QA 절에는 panel 계량 0.001 g 수준, 300 g 교정, 100/50/10/1 g 확인추와 blank. Table 2.1-1 분사기 조건, Tables 2.3-1/2 부스·오븐 조건. 부록 B 도료 분석, C 교정, D applicator 확인, E 현장 기록, G 공정 데이터가 목차에 있다. 이번 접근에서 전체 부록의 시간 이력 및 모든 원시 교정기록의 추출은 not found. 불확도 전파에 사용할 개별 센서 상관·환경별 반복성 not found. 규제 CE 계산에 사용된 VOC 정의와 습도막의 총 잔류 휘발분을 구분한다. https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf

### A4. 다른 FCA 라인의 반례와 선택 편향

RWDI/JLB (2023), Sterling Heights Assembly Plant North Paint Shop, Michigan EGLE 공개 시험(보고 2023-11-20). white base 69.8%, black metallic base 74.5%, clear 75.7%. JNAP A3의 대응 도료 유형 74.4%,75.0%,81.3%와 다르다. 비교 대상은 다른 생산 라인이지 동일 장비/동일 차체의 엄격한 대조실험이 아니다. 세 도료별 집계가 확보되며, 전체 기계 판독 배열/라이선스/파일 크기는 not found.
https://www.egle.state.mi.us/aps/downloads/SRN/B7248/B7248_TEST_20231003.pdf

2018년 Sterling Heights 시험의 clear 69.1% 집계(Table 5)에는 TE2를 절차상 평균 대비 10% 초과 차이로 제외했다는 기록이 있다. 제외한 시험을 삭제한 데이터로 학습하면 라인 변동을 과소 표현할 수 있으므로, 포함·제외 원자료 및 사유를 별도 저장하도록 권고한다. 구체 시험의 배제 규칙을 모든 도장 데이터에 일반화하지 않는다. https://www.egle.state.mi.us/aps/downloads/srn/B7248/B7248_TEST_20181015.pdf

**조건부 범위 정리(위 공개 시험 집합의 관측 최소/최대일 뿐 모집단 신뢰구간 아님):**

| 계수 | 관측된 예시 범위 | 적용 조건 및 근거 |
|---|---|---|
| 3-Wet 합계 TE | 71.9–81.4% | Ford Flat Rock 두 색상 및 MAP 한 색상, 차종/공장 다름. https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf ; https://www.egle.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20190311.pdf |
| 베이스 도료별 TE | 69.8–75.0% | 위 2023 FCA 두 라인·두 색상, 개별 시험. https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf ; https://www.egle.state.mi.us/aps/downloads/SRN/B7248/B7248_TEST_20231003.pdf |
| 클리어 도료별 TE | 69.1–81.3% | 2018·2023 FCA, 2018 배제 규칙 주의. https://www.egle.state.mi.us/aps/downloads/srn/B7248/B7248_TEST_20181015.pdf ; https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf ; https://www.egle.state.mi.us/aps/downloads/SRN/B7248/B7248_TEST_20231003.pdf |
| P/B/C 질량 고형분 | P .5618–.6041; B .3887–.6257; C .5196–.5579 | Ford/FCA 해당 공급 도료 배치의 원표 범위; 상·하한 조합이 실재 배치를 뜻하지 않는다. 위 A1–A3 URL |
| P 단독 실차 TE | not found | A1은 합계; 별도 단층 실제 차체 시험 필요 |
| \(k_e\) [s⁻¹], 광학 K/S_c [m⁻¹], 습막 밀도 | not found | 단계 질량은 있으나 경과 시간, 분광 계수, wet density 연계 없음 |
| 온습도·풍속·점도별 전체 operating envelope | not found | 제한된 레시피/장비의 관측점이 지원 영역을 인증하지 않음 |

## 4. (d) 우선순위 B — 공개 실측 지도와 별도 건조 계측

### B1. 정지 분사 이중 β 압력 벤치마크

Yajie Tan, Zhuo Wang, Zichao Zhang, Sundong Mo (2025), Optimization of Elliptical Double-Beta Spray Gun Model Under the Control of Fan Air Pressure, Coatings 15(5), 581, DOI https://doi.org/10.3390/coatings15050581 ; 본문 https://www.mdpi.com/2079-6412/15/5/581

공개 원문 열람(논문 OA, 데이터는 reasonable request; 별도 CSV 및 코드 라이선스 not found). 규모: 6개 보정 압력과 1개 별도 압력 조건, Fig.7 및 Fig.12 히트맵, Fig.5 샘플링 위치, Table 2의 6개 파라미터 행, Table 5 비교. 목재 소나무 판 정지 분사이며 단층 도막이다. 원시 히트맵 셀 수 및 파일 크기 not found.

Table 2의 보정 조건 \(0.10\)–\(0.20\) MPa 성형 공기 압력에서 관측된 파라미터 범위(극값):
- 최대 두께 \(F_{max}\) 206.09–309.18 µm; 타원 반축 \(a\) 93.41–136.72 mm, \(b\) 46.15–58.25 mm.
- \(\beta_1\) 1.8887–2.5610, \(\beta_2\) 1.1598–1.2018.
- 해당 피팅 \(R^2\) 0.97920–0.99274. 높은 \(R^2\)는 독립 예측 오차가 아니다.
- 별도 0.30 MPa 시험: 판 450×250×1.5 mm, 이격 220 mm, Keyence VHX-5000 현미경 사용. Fig.12 및 Table 5. 예측 \(F_{max}=162.36\) µm, 관측 기반 피팅 158.39 µm, 차 3.97 µm; \(a,b\) 차 2.86, -2.60 mm(예측−피팅). 논문에서 채택한 가구 관련 ±5 µm, ±5 mm 기준을 자동차 모델 허용치로 이전하지 않는다.
- Table 1 및 4의 95% 피팅 신뢰구간은 현미경 전체 불확도가 아니다. 시험별 실제 교정 U와 각 셀 원시 데이터 not found.
모든 수치와 그림 위치: https://www.mdpi.com/2079-6412/15/5/581

이 데이터로 압력 변화에 따른 폭/진폭/모양 식의 한 조건 외삽을 점검할 수 있다. 원시 질량, 분사 고형분, TE, 습막·건막 시간 이력 및 순차 프라이머/베이스/클리어별 지도 not found. 시뮬레이터 기본 커널을 정규화할 때 형상 검증 자료로 쓰되, 목재의 도막 측정값을 금속 차체의 절대 예측치로 적용하지 않는다. 동일 논문의 추가 확인 조건도 완전히 블라인드였는지는 not found.

### B2. 자동차 다층 지도 공개 그림과 계측 벤치마크

University of Cambridge THz 그룹의 자동차 도막 연구 소개: https://thz.ceb.cam.ac.uk/research/coatings/automotive
기존 M125의 Su, Shen & Zeitler (2014), IEEE Transactions on Terahertz Science and Technology 4(4), 432–439, https://doi.org/10.1109/TTHZ.2014.2325393 와 관련된 다층 측정의 시각 자료를 보조로 확인. B-scan 및 공간 측정 그림은 센서가 층을 구분하는지를 검토할 수 있는 자료이다. 전체 층별 XY 수치 배열, 각 패스 시간/질량, 측정 불확도 원장 및 다운로드 라이선스 not found. 기존 연구와 독립적인 추가 검증 횟수로 세지 않는다. 논문과 연구실 사이트의 시각 자료는 정량 원시 데이터가 아니다.

### B3. 수성 도료 쿠폰의 건조 질량 — 별도 교차 확인

Hong Diep Bui (2017), The Effects of Temperature and Air Humidity on Drying of Waterborne Paint Products, 학위 프로젝트/Theseus 공개 원문, 52+1쪽.
https://www.theseus.fi/bitstream/handle/10024/140491/THE%20EFFECTS%20OF%20TEMPERATURE%20AND%20AIR%20HUMIDITY%20ON%20DRYING%20OF%20WATERBORNE%20PAINT%20PRODUCTS.pdf?sequence=1
Table 6, 인쇄 p.42: 유리 기판 쿠폰, 면적 0.01 m², RH 30%, flash 4 min, 30/45°C 건조 조건의 시험 기록. 예: 120.89→121.90→121.40 g, 부착 직후 순증 1.01 g, 건조 후 0.51 g, 감소 0.50 g, 초기 부착액 질량의 49.50%. 다른 두 개의 행 120.08→121.08→120.59, 121.38→122.37→121.88 g. 원표 평균 감소율 49.33%. 분모가 노즐 분출량이 아닌 순수 부착 직후 질량임에 주의. 실제 고형분 시험값과 경화 잔류량을 구분한다.

공개 PDF 직접 다운로드, 데이터 재배포 라이선스 및 실제 파일 크기 not found. 저울 숫자의 0.01 g 표시를 전체 계측 U로 쓰지 않는다. 시간별 질량 곡선, 노즐 유량, 실제 분무 TE, 자동차 삼층 도료는 not found. 별도 물 기반 건조 모델의 끝점 비교에는 유용하지만 단일 시점으로 \(k_e\)와 평형 잔류량을 함께 보정하지 않는다. 원문 이미지 조회 오류로 표 추출 기반 값은 확인용 후보이며 도입 시 PDF 시각 대조 필요.

### B4. 공개 그림의 숫자 추출 규약

연구자가 그래프만 게시한 경우 축 종류/단위, 이미지 크기, 측정 vs 모사 곡선, 컬러바, 원 그림 URL, digitizer 버전, 판독자, 좌표 변환, 픽셀 오차를 함께 저장한다. 좌표별 수치가 원시 CSV로 확보되면 그 파일을 우선한다. 그림의 반복 픽셀은 독립 측정 표본이 아니다. 그림 추출로 얻은 값은 reconstructed, 원시값은 measured로 구분한다. 예시 출처: https://www.mdpi.com/2079-6412/15/5/581 ; https://thz.ceb.cam.ac.uk/research/coatings/automotive
실험 전체 불확도를 알 수 없으면 그림의 해상도 오차만 따로 기록하고 실험 U를 0으로 놓지 않는다. 수치 불확도 합성: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty

## 5. 공개 로봇 형상·경로 데이터, 재현 코드, 벤치마크

### C1. PaintNet — 첫 번째 추천 다운로드

Gabriele Tiboni, Raffaello Camoriano, Tatiana Tommasi (2023), PaintNet: Unstructured Multi-Path Learning from 3D Point Clouds for Robotic Spray Painting, IEEE/RSJ IROS, 프리프린트 DOI https://doi.org/10.48550/arXiv.2211.06930
프로젝트 https://gabrieletiboni.github.io/paintnet/
데이터 https://zenodo.org/records/10105273
코드 https://github.com/gabrieletiboni/paintnet

획득: Zenodo 범주별 ZIP 다운로드 후 압축 해제; PAINTNET_ROOT 환경변수 설정. README의 환경 및 학습/평가 명령을 따르고 Git commit과 설정·seed를 고정한다. 공개 데이터 약 2.3 GB, 845 형상(프로젝트 페이지는 800 이상), cuboids/windows/shelves/containers 네 분류. 데이터 CC BY 4.0, 코드 MIT(각 원문 기록 확인). 해시와 파일명은 Zenodo 원문에서 확보 가능. 실제 다운로드와 재현 실행은 미실행.

입력: watertight smoothing 처리된 mesh, 순서 없는 stroke 집합, 6D 자세 시퀀스. 위치는 노즐 자체가 아니라 노즐에서 12 cm 떨어진 이상적 도료 도달 위치, 자세 Euler angles, 오프라인 운동학을 4 ms 간격으로 샘플링한 자료다. 따라서 nozzle pose로 바꿀 때 축 방향/단위/좌표계 확인이 필수다. 각 stroke 내부 상대 시간은 복원할 수 있어도 stroke 집합 사이 순서 및 플래시·분사 OFF·유량을 자동 복원할 수 없다. 원 저자 실험의 최고 약 95% 표면 피복 결과는 독점 분사 시뮬레이터 기반이라는 제한이 있다.
출처 https://gabrieletiboni.github.io/paintnet/ ; https://arxiv.org/abs/2211.06930 ; https://zenodo.org/records/10105273

가능: CAD→mesh→패치, 좌표 변환, 경로 재생, 가시 영역, 겹침/누락 면적, 처리 성능 비교. 불가능: 실제 분사 고형분, kg/차량, TE, µm 단층/다층, 광택/광학 은폐, 공기 사용량. smoothing된 표면의 기하 성능을 날카로운 모서리·공극·차폐 부품에 일반화하지 않는다. 실제 물리 검증의 불확도 not found. 정규화 커널 입력을 우리가 추가하여 합성 검증으로 활용하되 이를 실측 라벨이라고 부르지 않는다.

### C2. MaskPlanner — 더 큰 공간 외삽 시험

Tiboni, Camoriano, Tommasi, MaskPlanner: Learning-Based Object-Centric Motion Generation from 3D Point Clouds, 2025 preprint https://doi.org/10.48550/arXiv.2502.18745 ; 2026 IEEE Transactions on Robotics 42, 2576–2595 https://doi.org/10.1109/TRO.2026.3699455
프로젝트 https://gabrieletiboni.github.io/MaskPlanner/
데이터 https://zenodo.org/records/14967945
코드 https://github.com/vandal-lab/MaskPlanner

데이터 Zenodo version 1.0.0, 2025, 9.5 GB, 4개 ZIP(472.8 MB containers, 3.1 GB cuboids, 3.5 GB shelves, 2.5 GB windows). 확장 데이터셋의 형상 약 3,088개(논문/프로젝트). 각 ZIP에 MD5가 게시되어 있어 다운로드 일치 확인 가능. Zenodo에서 명시 라이선스 값이 이번 열람 결과에 표시되지 않았고 코드의 별도 LICENSE도 확인하지 못했다: **라이선스 not found**, 사용 전 실제 파일 및 허가 확인. 코드 공개와 오픈소스 권리는 별개. 위 URL 참조.

지원 범위: 형상 기반 경로 생성·경로 묶음·일반화 및 기하 coverage. 보고된 99% 이상 수치는 해당 시뮬레이션 평가 범위에서의 coverage이며 물리적 습도막 품질의 99% 합격률이 아니다. 실기 실험은 분체 도장 사례이므로 액체 용제 증발이나 wet-on-wet을 검증하지 않는다. 기존 PaintNet 확장형이므로 중복 객체/유사 형상 여부 확인 없이 둘을 훈련/검증으로 나누면 안 된다. 코드 의존성·학습 가중치·시뮬레이터 공개 상태를 확인하고 실행 검증 필요. 구 저장소 사용자 이슈에는 모델 체크포인트/링크 접근 문제 보고가 있다. 현재도 재현되는 버그인지는 미실행으로 not found. https://github.com/gabrieletiboni/MaskPlanner/issues ; https://github.com/vandal-lab/MaskPlanner

### C3. PaintRL — 경로 기준선 재사용 후보

PaintRL 프로젝트 (2019년 RSS workshop 공개 자료), https://translearn.github.io/PaintRL/ ; 코드 https://github.com/translearn/PaintRL
저자·정확한 workshop 서지 및 명시적 코드 라이선스/설치 크기 not found. README의 환경과 예제를 확인하고 별도 권리 검토 후 사용한다. PyBullet 기반의 표면 적중 및 가상 칠해진 영역, zigzag/spiral 등 경로 비교, 평면 및 자동차 문 형태의 예제. 프로젝트 시연에는 물리적 도료 대신 투영 방식의 로봇 평가도 있다. 따라서 실제 도료량·젖은 액막 두께·TE·광학 물성을 계측한 benchmark로 평가하지 않는다. 실제 독립 실행 결과 및 하드웨어 설정별 재현성 not found. 우리 mesh 모델의 저비용 경로 기준선 후보에 한정한다. 위 두 원문 URL.

### C4. 코드·데이터 선택 요약

| 리소스 | 데이터 권리 / 코드 권리 | 규모 | 채택 등급 |
|---|---|---|---|
| PaintNet | CC BY 4.0 / MIT | 약 2.3 GB | 경로 fixture 우선 |
| MaskPlanner | not found / not found | 9.5 GB | 권리 확인 후 확장 fixture |
| PaintRL | not found / not found | not found | 기준선 아이디어만 우선 |
| 단일 삼층 wet coating 전문 오픈소스 solver + 원시 실측 검증 패키지 | not found | not found | 별도 compact adapter 구현 |

출처 https://zenodo.org/records/10105273 ; https://github.com/gabrieletiboni/paintnet ; https://zenodo.org/records/14967945 ; https://github.com/vandal-lab/MaskPlanner ; https://github.com/translearn/PaintRL
대회: 로봇 도장 경로/피복 연구 벤치마크는 확인했으나 P/B/C 입력 역사와 실측 질량·두께 지도·은폐력·불확도를 공식 공개하며 순위 경쟁하는 공개 competition 및 고정 test split은 **not found**. 기존 제조 스케줄·일반 로봇 대회를 억지로 포함하지 않는다.

## 6. 광학 및 물성 모듈에 재사용할 별도 공개 자료

### D1. painting_tools — K–M 코드 및 실제 분광 자료

Ruben Wiersma 등 TU Delft CGV 연구 협업, Painting Tools and Dataset, 데이터/코드 저장소(정식 논문 venue/year not found; 공개 연구 저장소). https://github.com/rubenwiersma/painting_tools
README의 다운로드 링크로 raw 13.1 GB, processed 7.6 GB, Milkmaid 여러 단계 별도 약 1.2 GB 자료. 역사적 재현 그림 9개, 유화 안료 10종, Specim IQ hyperspectral scan. 코드 MIT, 데이터 CC BY-NC-SA(버전은 원문 링크 확인). 비상업 조건으로 상용 시뮬레이터의 데이터 포함·배포는 바로 허용된다고 볼 수 없다. 코드와 데이터 권리를 별도로 관리한다.

사용: paintout 반사율, 혼합비에 따른 K–M 추정 notebook, calibration/stitching, spectral unmixing 예제를 확인하고 원시·처리 데이터 분리. README에서 역사적 안료, 린시드오일 기반 혼합을 설명한다. 동일 처리 코드를 독립 구현과 대조하여 수치 연산·반사율 범위·파장 배열 처리를 시험할 수 있다. 특정 작업에 모델 타당성을 보증하는 패키지가 아니므로 저자 설명 범위를 넘어 차량용 수성 base·금속 안료·clear의 K/S로 사용할 수 없다. 도막의 절대 두께, 자동차용 광학 차트, TE, 시편 계측 U 및 실제 순차 도장 이력 not found. https://github.com/rubenwiersma/painting_tools

### D2. Bath 공개 안료 반사 스펙트럼

Pallipurath, Skelton, Ricciardi (2016), University of Bath Research Data Archive, DOI https://doi.org/10.15125/BATH-00183 ; https://researchdata.bath.ac.uk/183/
획득: 아카이브 파일 다운로드, spectra 약 2 MB, 계산 자료 약 589 kB, CC BY 4.0. 개별 샘플 수 및 자동차 대응 안료 자료 not found. 역사적 안료/혼합/층의 광학 분류를 위한 스펙트럼으로 파장 배열 및 광학 회귀 파이프라인 fixture를 만들 수 있다. 해당 데이터로 실제 자동차 층의 두께별 CR, 금속 flakes의 각도 반사, clear gloss 또는 TE를 입증하지 못한다. 원자료 스펙트럼과 추정 스펙트럼을 구분한다. 위 원문.

### D3. 고전 직접 대비–두께 자료

H. D. Bruce (1926), NBS Technologic Paper T306, National Bureau of Standards, 공개 PDF https://nvlpubs.nist.gov/nistpubs/nbstechnologic/nbstechnologicpaperT306.pdf
Table 2 인쇄 p.182–183 대비비와 건조 두께 수치, p.180 근처 대비비 변화의 두께 민감도 설명. 예를 들어 대비 변화 0.005에 대한 두께 민감도가 대비 0.70 근처 약 0.001 mm, 0.96 근처 약 0.004 mm라고 설명하는 부분은 측정 분해능/감도에 관한 사례이지 현대 계측기의 전체 불확도 값이 아니다. 흑백 판을 사용하는 고전 시험의 측정 개념 및 비선형 역추정을 이해할 수 있다. 회전판 시험이며 실제 자동차 분사 패스가 아니다. PDF 열람, 데이터 파일 수·명시 라이선스 not found. 원표 OCR 배열이 불완전하고 이미지 확인도 실패했으므로 개별 표 숫자 대량 전사는 하지 않았다. 이 자료는 채택 전 원표 검수가 필요한 후보이며 K–M 식의 현대 차량용 물성 보정 데이터로 승인하지 않는다.

### D4. 새 연구 재현 패키지 탐색 결과(보류)

Adesiji 등 (2026), Digital Discovery, https://pubs.rsc.org/en/content/articlelanding/2026/dd/d6dd00146g ; 코드/자료 후보 https://doi.org/10.5281/zenodo.18812450
고분자 박막 자동화 관련 보조자료 PDF 약 1031 KB 및 동영상 약 78848 KB로 표시, 논문 CC BY 3.0. Zenodo 접근은 이번 검색에서 실패하여 데이터/코드 라이선스·실제 원시 배열·소프트웨어 실행 환경 not found. nm급 단일 박막 연구와 차량 µm급 세 층의 분무·경화는 다른 검증 대상이므로 채택 우선순위에서 제외한다. 기사 원문 일부와 메타데이터까지만 확인했으며 정량 수치의 모델 입력 채택은 하지 않는다.

## 7. 데이터가 말하는 모델 실패 조건 및 품질 검사

| 조건 | 증거·판정 | 모델 변경 |
|---|---|---|
| 차종/도료/분사기 바뀜 | Ford A1/A2 전체 TE 차이, FCA A3/A4 단일 도료 TE 차이. 원인의 개별 인과 추정은 불가. https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf ; https://www.egle.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20190311.pdf ; https://www.egle.state.mi.us/aps/downloads/SRN/B7248/B7248_TEST_20231003.pdf | 레시피·형상별 적용 영역 분리 |
| 정지 분사→곡면 이동 분사 | Tan 2025의 압력별 정지 타원 및 본문 적용 제한. https://doi.org/10.3390/coatings15050581 | 표면법선/경로 이격/가림, 필요 시 실측 커널 재보정 |
| 프라이머와 베이스 사이의 젖은 계면 혼합·유동 | 실제 3-Wet 계량은 합계이며 국소 혼합 원시 자료 not found. https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf | 독립층 가정이 시험되지 않았음을 표시; sag/redistribution 모듈은 실측 후 |
| 부스·오븐 경계/시간 변경 | 실제 쿠폰 단계별 잔류질량 변화. https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf | 시간 이력 없는 r과 시간율 k_e 분리 |
| 금속성/효과 안료·정반사·clear | ISO 6504-1의 범위, FCA metallic 시험은 질량 TE일 뿐 광학. https://www.iso.org/standard/70902.html ; https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf | 다른 광학 모델 또는 미지원 |
| smoothing mesh의 고품질 피복 | PaintNet의 mesh 전처리·독점 simulator. https://gabrieletiboni.github.io/paintnet/ | 실제 모서리/구멍을 별도 holdout, 기하 coverage와 도막 QC 구분 |
| 보고된 중량/단위 불일치 또는 선택 배제 | Ford A1, FCA 2018 A4. https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf ; https://www.egle.state.mi.us/aps/downloads/srn/B7248/B7248_TEST_20181015.pdf | 원자료 보존, 오류·배제 플래그와 분모 저장 |

모델 지원 영역은 각 재료 batch, 기판, 장비, 분사 자세·거리·압력·유량·속도, 온습도·플래시·경화의 보정 데이터 조합으로 명시한다. 각 변수의 독립 최소/최대만으로 직육면체 범위 전체를 승인하지 않는다. 현재 정량적인 모든 조합의 지원 envelope와 경계 실험은 not found. 위 자료는 특정 관측점 또는 연구자가 선택한 좁은 조건을 검증하는 데만 사용한다.

## 8. (e) 독립 검증 계획: 수치 fixture, 공개 외부 점검, 진짜 held-out의 구분

### 8.1 A1→A2 외부 차체 예측 점검 (공개 결과를 이미 보았음)

아래는 실제 측정된 Ford 자료를 이용해 잘못된 TE 이전을 찾아내는 구체적인 재현 예제다. 보고서 작성자가 정답을 읽었으므로 블라인드 결과로 보고하지 않는다. 가정: A1 Absolute Black의 전체 TE 0.814를 레시피 변경에도 유지하는 단순 기준 정책. A2 Ranger는 그 계수를 변경하지 않는다. 레시피 입력 순서 P→B→C, 실제 차량당 투입량은 A2 Table 2의 0.427, 0.700, 0.635 gal, 밀도 9.67, 8.53, 8.32 lb/gal, 고형분 0.5618, 0.4638, 0.5339. 시간 기반 유량 로그 not found; 이 사례에서는 이벤트 종료별 적분 공급량만 주며, 임의의 분사 초를 만들지 않는다.

동결한 예측:
$$\hat A=0.814(7.91)=6.43874\ {\rm lb},\qquad
\hat M_{miss}=7.91-\hat A=1.47126\ {\rm lb}.$$
관측: 보정 실제 차량 증가 \(A=5.68\) lb, 따라서 \(e_A=\hat A-A=+0.75874\) lb(약 +344 g), 관측 TE 71.9%에 비해 +9.5 percentage points. 입력 고형분 분모로 나눈 질량오차 약 9.6%; 부착량 관측값 분모로 나눈 상대오차 약 13.4%. 서로 다른 지표다.
두 원자료: https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf ; https://www.egle.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20190311.pdf

가상의 사전 규격으로 질량오차 예산을 투입 고형분의 5%로 정하면 \(T=0.3955\) lb이다. 관측 차이는 이를 넘지만 실제 공장의 승인 기준 및 결합 U not found. 이미 본 응답 이후 선택한 예시이므로 정식 합불에 이용하지 않는다. 이 계산은 공장/차종 이전에서의 실패 위험을 설명한다. 새로운 검증에서는 아래 사전 계약을 이용한다.

### 8.2 공개 공간 holdout 후보

Tan 등 (2025) Table 2의 0.10–0.20 MPa 데이터로 압력→커널 파라미터의 함수를 먼저 적합하고 동결한다. 검증 관리자는 Fig.12와 Table 5의 0.30 MPa 관측을 구현 담당자에게 숨긴 상태로 입력(판 450×250×1.5 mm, 높이 220 mm, 정지 분사, 나머지 조건 논문 §5)을 전달한다. 출력 \(a,b\) [mm], \(F_{max}\) [µm], 정규화 공간 분포, 패치별 측정 두께 [µm]. 원시 데이터와 정확한 분사 트리거 이력 또는 측정 U가 확보되지 않으면 원문 그림/피팅 파라미터 수준의 조건부 재현만 수행한다. 저자의 ±5 µm 기준은 자체 용도 기준이 아님. 실험 응답이 이미 공개된 후보이므로 검증자/구현자 역할 분리 또는 새로운 실험이 필요하다. https://www.mdpi.com/2079-6412/15/5/581

### 8.3 독립 시편의 신규 삼층 holdout 계약 (제안, 실험 미실시)

다음은 공개 데이터 공백을 메우기 위해 구체적인 미래 실험과 코드를 설계한 것이며 실제 제조사 레시피나 안전 운전 범위가 아니다. 실제 장비의 승인된 조건으로 치환해야 한다.

예시 기판: 0.50×0.20 m 평판(노출 0.10 m²), 초기 전착 표준판. P/B/C는 각각 한 쌍 이상의 평행 분사 스트로크. 입력 기록은 실제 초 단위. 아래는 **합성 fixture**의 두 패스/층과 총량을 명확히 정해 두는 예시:

| 층 | ON 구간 [s] | \(q_m\) [g/s] | 총 습도료 [g] | \(w_s\) | \(\eta_{part}\) | \(\rho_d\) [kg/m³] |
|---|---|---:|---:|---:|---:|---:|
| P | [0,8),[10,18) | 1 | 16 | .58 | .75 | 1400 |
| B | [30,38),[40,48) | 1 | 16 | .44 | .72 | 1050 |
| C | [60,68),[70,78) | 1 | 16 | .55 | .80 | 1100 |

나머지 분사는 OFF; [18,30),[48,60),[78,90) flash; 90 s 이후 지정 경화(실측 시 실제 온도 이력·시간 지정). 합성 위치 규약: 각 패스의 중심선 y=0.05,0.15 m, x=-0.05→0.55 m 및 역방향, 각 8 s 동안 일정 속도 0.075 m/s, 표면에 수직, 가상의 폭 W=0.20 m, 피치 0.10 m, 명목 50% overlap. 이 숫자는 실제 도장 지침이 아니라 기하 재생 검증을 위한 임의 조건이다.

예상 평균 고형분과 건막(위 2절 평균식, 모든 물성 및 η는 합성):
| 층 | \(D\) [g] | \(S\) [g] | 손실 [g] | 평균 DFT [µm] |
|---|---:|---:|---:|---:|
| P | 9.28 | 6.96 | 2.32 | 49.71 |
| B | 7.04 | 5.0688 | 1.9712 | 48.27 |
| C | 8.80 | 7.04 | 1.76 | 64.00 |
| 합 | 25.12 | 19.0688 | 6.0512 | 161.99 |

합성 평균 모델에는 위치별 η나 커널 실측이 없으므로 실제 지도 합격을 판정하지 않는다. \(k_e,\eta_v,\rho_v\)나 광학 계수가 없으므로 WFT, 잔류 용제, CR 수치 예측 not found; 합성 시험에서 추후 선언한 계수를 입력받아 별도 해석해와 대조한다.

실제 신규 시험에서 사전에 준비할 사항:
1. 승인 레시피·재료 배치별 w_s, 밀도, 단일 패스 커널, 별도 대형판 TE 및 플래시오프 시간–중량 데이터를 교정 세트로 수집.
2. 별도 검증 부품/배치, 패스 순서, 자세, 실제 노즐 ON/OFF와 유량, 압력/회전수, 플래시 T/RH/풍량, 각 층의 도포/경화 시각을 동결. 한 시편의 일부 좌표가 학습과 검증에 동시에 들어가지 않도록 부품 ID 단위 분리.
3. 층별 증량과 WFT 시각·좌표, 동일 하층의 무도장 대조 열이력, DFT 단면 또는 단계별 비파괴 센서 지도, P/B 흑백 CR, C 투과/광택을 별도 witness panel과 함께 측정. 층간 경화 없을 경우 제거 가능한 witness panel 및 대조 열이력으로 분리한다.
4. 모델 revision, 입력 이력, 사전 허용오차 및 지표를 해시로 잠근 뒤 별도 담당자가 측정 응답 개봉. 실패 후 다시 교정하는 경우 새 holdout 필요.
5. 측정의 숫자 보고서와 시간 원시 로그, 교정서/불확도 원장, 실패·배제 기록까지 공개 가능한 패키지로 저장.

방법 근거: 실제 차체/쿠폰 경계 및 무도장 대조 https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf ; https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf ; https://store.astm.org/d5066-91r23.html ; 두께 https://www.iso.org/standard/71583.html ; 광학 https://store.astm.org/d2805-11r23.html . 다섯 단계는 이번 엔진에 대한 실험 설계 제안이며 표준의 전 조항이 이를 명령하는 것은 아니다.

### 8.4 오차·허용치·불확도

동일 관측 시각/층/좌표의 예측 \(\hat y_i\), 실측 \(y_i\), 오차 \(e_i=\hat y_i-y_i\), N은 사전 정의된 유효 측정점 수.
$$Bias=N^{-1}\sum_i e_i,\quad MAE=N^{-1}\sum_i|e_i|,\quad
RMSE=\sqrt{N^{-1}\sum_i e_i^2}.$$
패치 면적 가중치는 \(RMSE_A=\sqrt{\sum A_i e_i^2/\sum A_i}\). kg/g, µm, TE percentage points, CR 무차원, 지도 위치 오차 mm를 각각 분리. 배치 간 반복과 공간 내 상관을 구분하고 0 부근 상대오차는 사용하지 않는다. 총 두께 합격으로 층별 상쇄 오차를 승인하지 않는다.

쿠폰 질량 차의 표준불확도:
$$u^2(m_3-m_0)=u^2(m_3)+u^2(m_0)-2\,Cov(m_3,m_0).$$
일반적인 결합 \(u_c^2=J\Sigma J^\top\), 확장 U=k u_c. \(J\)는 계측식 입력 감도, \(\Sigma\)는 공분산. 저울/두께계 교정, 표면 정합, blank 변동, 시편 반복, 밀도 및 온도, 시간 동기화, digitization 오차를 기록한다. Taylor & Kuyatt (1994), NIST TN 1297 §§5–6:
https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty
https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty

사전 허용오차 선택(프로젝트 제안): 생산 규격/비용 목적에 따른 총 허용 반폭과 모델 오차 예산을 분리한다. 예를 들어 제품 두께 허용 반폭 10 µm 중 5 µm를 모델 오차에 배정하는 수치는 설명용 가정이며 표준값 아님. 도료 비용/폐기물 의사결정은 g/차량 기준, 위치별 품질은 µm, 광학은 ΔCR로 따로 설정. 가드밴드 예시 \(|e|+U_e\le T_{model}\)일 때 합격, \(|e|-U_e>T_{model}\) 불합격, 그 사이 불확정. 미확보 U를 0으로 입력하거나 측정 결과 확인 후 허용치를 확대하지 않는다. 실제 생산 규격, 승인된 모델 허용치, 전체 검증 응답 및 결과: not found. 위 NIST는 불확도 합성의 근거이고 가드밴드 선택은 프로젝트 정책이다.

## 9. 구현할 공개 증거 카탈로그와 도입 순서

공통 엔진에 권고하는 증거 등급(이번 설계 선택):
- E0 수식/합성: 질량보존, η=0/1, 노즐 OFF, 면적 밖 경로, 시간 분할, 상태 저장/복원 및 재생; 물리 합격 아님.
- E1 geometry: PaintNet, 권리 확인 후 MaskPlanner; 좌표/패스/기하 coverage 검증.
- E2 measured aggregate: Ford/FCA 각 시험의 kg, TE, 평균 두께; 층별 TE와 지도 합격 아님.
- E3 measured component: Ford/FCA 쿠폰 잔류 질량, Tan 정지 분사 지도, 독립 광학 데이터; 각 검증 모듈 및 재료에 한정.
- E4 integrated held-out: 신규 동일 시편/계열의 시간 이력 및 층별 습·건 지도/광학/불확도까지 갖춘 검증. 현재 not found, 합격 주장 금지.

권고 데이터 스키마:
dataset_id, source_url, retrieved_on, source_file_hash, source_table_figure, source_page, original_units, si_conversion, licence_code, licence_data, sample_id, run_id, factory_id, equipment_id, coating_layer, material_batch, substrate, control_id, mass_stage, stage_time_s, m_raw, blank_adjustment, paint_volume, rho_wet, w_s, phi_s, rho_dry, te_boundary, application_settings, trajectory_revision, coordinate_frame, area, thickness_type, optical_geometry, wavelength, uncertainty_type, uncertainty_value, coverage_factor, quality_flag, exclusion_reason, evidence_grade, split_id, calibration_revision, validity_domain. 원본과 파생 값을 분리한다. source_table_figure는 PDF 인쇄 페이지와 PDF 페이지 인덱스가 다르면 둘 다 기록한다.

수치와 그림의 라이선스 미확인 자료는 사내 검토용 링크와 필요한 사실 요약을 우선 저장하고 대량 원자료 재배포를 보류한다. 공개 접근은 상업적 데이터 사용 허가가 아니다. 데이터 버전·체크섬 및 코드 커밋을 동결한 뒤 같은 실행을 재현할 수 있는지 실제 설치 시험을 별도 수행한다. 출처: https://zenodo.org/records/10105273 ; https://zenodo.org/records/14967945 ; https://github.com/rubenwiersma/painting_tools

조사 한계: 일반 검색으로 영어 자료 중심, 정부 PDF 및 연구소·논문·저장소를 열어 원표·부록·라이선스·설치 설명을 확인했다. 일부 PDF 페이지 이미지 요청은 캐시 오류, MDPI 직접 접속 제한, 일부 Zenodo 접근 실패, OCR 표 헤더 오류 가능성이 있다. 따라서 위에서 해당 원시 표/그림의 직접 시각 검수 여부와 자료 접근 범위를 밝혔고, 확인 실패를 not found로 남겼다. 공개 데이터 다운로드·설치 실행·새 실험은 수행하지 않았다. 기존 보고서가 사용한 핵심 표준과 수식 정의는 불가피하게 일부 재사용하되 새 실차 계량 및 데이터·코드 확보에 집중했다. 모든 수치는 특정 공개 시험 또는 명시된 계산/합성 조건이며 사용자 공장의 보증 수치가 아니다.

## 10. 최종 권고 — 이 시각이 우리 공통 엔진에서 바꾸는 것

| 바뀌는 결정 | 직접 근거 URL |
|---|---|
| 삼층 전체 고형분 장부를 실제 차량 계량으로 부분 검증; 전체 TE를 층별 상수로 잘못 추정하지 않기 | https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf ; https://www.egle.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20190311.pdf |
| 도료별 단층 쿠폰 원장을 새 검증 자료로 등록; 부착 고형분·플래시 잔류량과 CE 분리 | https://www.egle.state.mi.us/aps/downloads/srn/N0929/N0929_TEST_20161024.pdf ; https://www.egle.state.mi.us/aps/downloads/srn/N2155/N2155_TEST_20230221.pdf |
| 실제 TE의 공장 간 이전을 실패 시험으로 추가, 배제된 차량 및 control 기록 보존 | https://www.egle.state.mi.us/aps/downloads/SRN/B7248/B7248_TEST_20231003.pdf ; https://www.egle.state.mi.us/aps/downloads/srn/B7248/B7248_TEST_20181015.pdf |
| 정규화 커널을 교체형으로 만들고 압력별 실제 히트맵으로 별도 공간 검증 | https://doi.org/10.3390/coatings15050581 |
| PaintNet을 경로 benchmark로 우선 채택; MaskPlanner 권리 확인 후 확대, 실제 도막 검증 점수와 분리 | https://zenodo.org/records/10105273 ; https://github.com/gabrieletiboni/paintnet ; https://zenodo.org/records/14967945 |
| K–M 계산·분광 입출력의 재현 코드 활용, 안료 계수는 자동차용 독립 계측으로 대체; 데이터 NC 권리 준수 | https://github.com/rubenwiersma/painting_tools ; https://doi.org/10.15125/BATH-00183 ; https://www.iso.org/standard/70902.html |
| 질량·지도·광학의 사전 오차 계약과 별도 불확도; 실제 삼층 시간 이력·지도 통합 검증은 새 시험 전까지 not found | https://www.iso.org/standard/71583.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
