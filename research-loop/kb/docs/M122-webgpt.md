---
id: M122-webgpt
question_id: M122
domain: manufacturing-processes
source: webgpt
title: 다단 신선의 단면 감소와 다이별 동력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROD_BREAKDOWN_DRAWING 행의 공정 모델·실측 연결 한계
---
# M122 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M122 연구 보고서 — 와이어 브레이크다운 다단 신선 공정의 다이별 일·장력·전력 축약 모델

- 조사일: 2026-11-28
- 대상: 금속 원형 선재의 냉간 다단 신선(wire drawing, rod breakdown). 전기 구동 캡스턴과 고정된 원추형 다이를 사용하는 제조 라인.
- 목적: TAKT 제조 시뮬레이터의 각 패스에 대해 실측 가능한 입력에서 단면적·길이·가공 이력과 힘·에너지로 이어지는 계산 모듈을 정의하고, 독립 검증의 조건을 마련한다.
- 판정 표기: **[확립]** 보존법칙·정의 또는 명시된 시험에서 직접 관측된 사실; **[관행]** 널리 쓰이는 공학적 근사 또는 측정 방법; **[논쟁/조건부]** 근사식의 정확도·전이 가능성이 조건에 의존하거나 견해가 다른 경우; **[제안]** 본 연구의 구현·검증 설계로서 출판된 보편 규격이 아님.
- 검색 범위: ASM Handbook, Wistreich의 고전 논문, Avitzur 상계 해석, Wright의 신선 교재, 구리·강·니켈·알루미늄·ZnAl 실험 논문, 마찰 시험 논문, NIST·ISO·BIPM·NASA 계측/검증 지침. 일반 웹 검색 및 공개 원문·표·그림 위치를 조사했다. 일부 출판사 직접 열람은 403/429 또는 브라우저 확인 화면에 막혀 검색 색인에 노출된 원문을 이용했다. 두 대학 저장소 PDF는 텍스트를 직접 열람했으나 페이지 이미지 확인 요청은 실패했다. 본문에서 이를 완전한 원자료 확보로 취급하지 않는다. 아래의 not found는 이번 조사에서 찾거나 확인하지 못했다는 뜻이며 존재하지 않는다는 뜻이 아니다.

## 0. 결론 및 도입 판정

**권고: 물질 보존 + 재료 유동응력 적분 + Siebel–Kobitzsch의 균질변형/잉여변형/마찰 3항 + 별도 입출구 장력 경계 및 베어링 보정 + 캡스턴 에너지 장부**를 기본 축약 모델로 채택 후보에 올린다. Avitzur 상계식과 장력 전달 모델을 비교 기준 또는 2단계 확장으로 둔다. 기본 모델은 상수 시간간격에서도 계산량이 적지만, 수치적으로 간단하다는 사실이 재료별 실측 정확도를 보증하지는 않는다.

- [확립] 다이 내 단면 감소로 물질이 길어지며, 인발력은 출구 단면적과 출구 축방향 인발응력의 곱으로 정의된다. 이상 변형일, 불균질 변형일, 마찰일을 구분하는 해석 체계가 있다. 출처: Roger N. Wright (2016), *Wire Technology*, 2판, Butterworth-Heinemann, Ch. 4–5, https://doi.org/10.1016/B978-0-12-802650-2.00005-4 ; ASM Handbook 14A (2005), pp.448–458, https://doi.org/10.31399/asm.hb.v14a.a0004008 .
- [관행] 각 패스 평균 유동응력으로 가공경화를 반영한다. 단순 Siebel 식은 베어링 마찰과 장력 상호작용을 직접 반영하지 않으므로 기본 비교식이다. Larsson, Pettersson, Korin (2024), *Heliyon* 10, e39867, Eq. (1)–(6), (21), https://doi.org/10.1016/j.heliyon.2024.e39867 ; Di Donato, Donati, Negozio (2022), *Key Engineering Materials* 926, 499–510, Eq. (4)–(7), https://doi.org/10.4028/p-g4wbpz .
- [논쟁/조건부] 마찰계수는 재료만의 상수가 아니며 윤활·표면·압력·속도·온도와 계수 식별 방법에 종속된다. 다이별 동일 계수 가정이나 베어링 보정의 보편 정확도는 not found. Felder, Levrau, Mantel, Truong Dinh (2012), *Wear* 286–287, 27–34, https://doi.org/10.1016/j.wear.2011.05.029 ; Santana Martínez et al. (2022), *International Journal of Advanced Manufacturing Technology* 118, 3749–3760, https://doi.org/10.1007/s00170-021-08172-2 .
- [제안] 모델 상태는 **문헌 모델 확보 / 공개 표 재현 가능 / 독립 현장 검증 미완료**. 직경과 질량의 보존을 먼저 검증하고, 인발력 및 기계일을 다음 검증 대상으로 삼으며, 전기 전력 및 파단 예측은 별도 검증이 끝날 때까지 미인증으로 표시한다. NASA-STD-7009B (2024), https://standards.nasa.gov/node/263 ; JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E .

## 1. (a) 공정 경계와 측정 정의

### 1.1 물질·기계·전기 경계를 세 층으로 분리

[제안] 한 패스의 물질 경계는 다이의 원추 감소부 직전에서 베어링(치수 결정부) 직후까지로 정한다. 입구의 소성변형 이력, 직경, 온도, 표면/윤활 상태를 받아 출력 직경, 길이, 누적변형률, 출구 유동응력 또는 경도 대용 지표, 온도(선택)를 넘긴다. 다이 전후 자유 구간과 캡스턴은 장력/구동 모듈 소유로 분리한다. 세척, 산세, 코팅, 소둔, 스풀 교체는 별도 단계로 둔다. 다이 형상과 신선에 따른 재료 변화의 문헌 근거: ASM (2005), https://doi.org/10.31399/asm.hb.v14a.a0004008 ; Larsson et al. (2024), Sec. 1–2, https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ ; Di Donato et al. (2022), Fig. 3–4, https://cris.unibo.it/retrieve/7aec24a1-1fcc-4c3b-a959-606677547452/KEM.926.499.pdf .

[가정] 기본 계산에서 원형의 치밀한 선재, 체적 보존 소성변형, 정렬된 원추 고정 다이, 준정상 연속 통과, 밀도 변화·탄성 체적변화·관성·손상 및 상변화 무시를 둔다. 출력 치수는 실측된 자유 상태 직경 또는 보정된 다이 출구 목표치이며, 단순 기하식은 실제 스프링백·다이 탄성 팽창·마모를 예측하지 않는다. 이러한 가정은 해석의 범위를 정의하는 것이지 모든 재료가 이를 만족한다는 주장이 아니다. 축대칭·탄소성 가정의 비교 예: https://doi.org/10.1016/j.heliyon.2024.e39867 ; ETP 구리 탄성 영역 연구, *Materials* 14 (2021), 4713, https://doi.org/10.3390/ma14164713 .

### 1.2 측정과 단위

| 항목 | 정의/계측 권고 | 단위 및 주의 | 근거 URL |
|---|---|---|---|
| 입·출구 직경 $d_0,d_1$ | 교정된 레이저 직경계 또는 마이크로미터; 같은 소재 구간의 여러 방향 측정. 타원도는 최대·최소 직경 별도 저장 | m(현장 mm); 다이 명목 직경과 선재 실측 구분 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ ; https://doi.org/10.1007/s00170-021-08172-2 |
| 면적 $A_0,A_1$ | 원형이면 $\pi d^2/4$; 타원형 근사면 $\pi d_{\max}d_{\min}/4$; 비원형은 별도 모델 | m²; 분모는 입구 면적 | https://doi.org/10.31399/asm.hb.v14a.a0004008 ; https://doi.org/10.1007/s00170-021-08172-2 |
| 다이 반각 $\alpha$, 베어링 길이 $L_b$ | 윤곽 측정기/형상 측정기로 원추부 각과 원통부 길이 확인. CAD 명목치와 실제 프로파일 구분 | rad(식 내부), m; 전체각 $2\alpha$를 입력하면 반드시 절반으로 변환 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ ; https://doi.org/10.1007/s00170-021-08172-2 |
| 출·입구 속도 $v_1,v_0$ | 선재 선속도를 비접촉 센서 또는 보정된 롤 엔코더로 측정, 캡스턴 RPM도 별도 기록 | m/s; 드럼 표면 속도를 선재 속도로 무조건 대체하지 않음 | https://doi.org/10.3390/machines11020252 ; https://doi.org/10.4028/p-g4wbpz |
| 인발력 $F_d$와 입구 역장력 $F_b$ | 입·출구 장력계 또는 교정된 로드셀; 다이 홀더 반력은 별도 채널로 표시; 동기 취득 | N; 장력은 양의 인장력 크기 | https://doi.org/10.1016/j.heliyon.2024.e39867 ; https://doi.org/10.4028/p-g4wbpz |
| 다이 마찰 $\mu$ | Coulomb 마찰 $\tau=\mu p$의 유효 계수; 분할 다이, 가압 활주 시험, 또는 독립 보정용 인발력 역산 | 무차원; 전단 마찰계수 $m_f$와 혼용 금지 | https://doi.org/10.1243/PIME_PROC_1955_169_070_02 ; https://doi.org/10.1016/S0043-1648(97)00080-X ; https://doi.org/10.1016/j.wear.2011.05.029 |
| 재료 유동응력 $\sigma_y$ | 초기 소재 및 패스 사이 채취 시편의 인장시험, 필요시 실제 온도·변형률속도에서 보정 | Pa(현장 MPa); 공칭 UTS와 진응력/유동응력 구별 | https://www.iso.org/standard/78322.html ; https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.1016/j.wear.2011.05.029 |
| 전력 $P_{\rm el}$ | [제안] 드라이브 입력의 유효 전력, 축 토크/회전수, 무부하 전력, 냉각/윤활 보조기기 전력을 경계별 동기 취득 | W, kWh; 정격 kW, 전류, 부하율만으로 실측 전력 대체 금지 | 산업 계측 예 https://doi.org/10.3390/ma16051940 ; 계측 불확도 원칙 https://doi.org/10.59161/JCGM100-2008E |

[확립/정의] 다이마다 다음 식을 적용한다. 아래 기하·보존식은 해당 가정에서 유도되며 면적감소율은 길이 감소율이 아니다.

$$
A_j=\frac{\pi d_j^2}{4},\qquad r=1-\frac{A_1}{A_0}
=1-\left(\frac{d_1}{d_0}\right)^2,\qquad r_{\%}=100r.
$$

$$
\lambda=\frac{A_0}{A_1}=\frac1{1-r},\qquad
\varepsilon=\ln\lambda=2\ln(d_0/d_1).
$$

$$
Q_V=A_0v_0=A_1v_1,\qquad
\dot m=\rho Q_V,\qquad
\ell_1=\lambda\ell_0,\qquad v_1=\lambda v_0.
$$

$Q_V$는 금속 체적유량(m³/s), $\rho$는 밀도(kg/m³), $\dot m$는 질량유량(kg/s), $\ell$은 동일 물질 구간의 길이(m), $\varepsilon$은 이상 축방향 진소성변형률(무차원)이다. 연신율(기하학적)은 $100(\lambda-1)$%, 감소율과 다르다. 출처: Di Donato et al. (2022), Eq. (2)–(3), https://doi.org/10.4028/p-g4wbpz ; Radionova et al. (2023), Sec. 3.2, https://doi.org/10.3390/machines11020252 ; Santana Martínez et al. (2022), Eq. (2), https://doi.org/10.1007/s00170-021-08172-2 .

원추 축방향 길이 $L_z=(d_0-d_1)/(2\tan\alpha)$, 원추 모선 길이 $L_s=(d_0-d_1)/(2\sin\alpha)$, 평균 직경 $\bar d=(d_0+d_1)/2$. 두 길이를 동일시하지 않는다. 이 보고서의 변형구역 형상계수는

$$
\Delta_z=\frac{\bar d}{L_z}
=\frac{d_0+d_1}{d_0-d_1}\tan\alpha
=\frac{\tan\alpha}{r}(1+\sqrt{1-r})^2.
$$

작은 각에서 $\tan\alpha\simeq\alpha$이며 문헌의 $\Delta$ 근사식과 비교할 수 있다. 모선 길이를 분모로 쓰면 $\sin\alpha$가 된다. 각도·길이 정의가 다른 계수를 섞지 말 것. 출처: Wright (2016), Ch. 4, https://doi.org/10.1016/B978-0-12-802650-2.00004-2 ; Santana Martínez et al. (2022), Eq. (1), (3), (5), https://doi.org/10.1007/s00170-021-08172-2 . 위 등식은 원추 기하의 유도이다.

### 1.3 마찰을 독립적으로 식별하는 방법

[확립/실험] Wistreich (1955), *Proceedings of the Institution of Mechanical Engineers* 169, 실험에서 느린 속도·역장력 없는 원추 다이 신선의 인발력과 다이 압력, 평균 마찰계수를 측정했다. 원래 이론들에 한계가 있음을 보고하였다. https://doi.org/10.1243/PIME_PROC_1955_169_070_02 .

Felder et al. (2012)의 서론에 재현된 분할 다이 식(역장력 없고 원 논문의 반쪽 다이 분리력 정의를 따르는 경우):

$$
\mu=\frac{F_d/\pi-F_s\tan\alpha}{F_d\tan\alpha/\pi+F_s}.
$$

$F_s$는 반쪽 다이 분리력(N), $F_d$는 축 인발력(N), $\alpha$는 원추 반각(rad). 분할 다이 정렬과 하중 전달의 영향을 관리해야 한다. 동일 로드셀 하나에서 $F_d$만 얻는 것과는 달리 별도의 힘 성분이 있어 식별성이 높지만, 범용 다이에 바로 설치할 수 있는 방법은 아니다. Felder et al. (2012), https://doi.org/10.1016/j.wear.2011.05.029 .

Lazzarotto, Dubar, Dubois, Ravassard, Oudin (1997), *Wear* 211, 54–63은 실제 소재 표면에 압축/활주 시험을 적용하여 정상력과 접선력으로 Coulomb 계수를 구했다. 별도 시험의 접촉 압력 및 변형 조건을 신선과 일치시키는 것이 핵심이다. https://doi.org/10.1016/S0043-1648(97)00080-X . 이번 조사에서 해당 논문의 전체 조건별 수치 표 및 불확도: **not found**.

Felder et al.은 또 다이 온도와 인발력을 동시에 측정하여 소성일과 마찰 전단응력을 분리하는 열-기계 역해석을 제시했다. AISI 304-Cu 계열 스테인리스에 대한 재료 시험 온도 범위는 20–150 °C였으며, 신선 속도 단계 변경의 한 예는 0.5–3.3 m/s이다. 온도 측정까지 쓰더라도 열물성·열접촉 모델이 필요하다. https://doi.org/10.1016/j.wear.2011.05.029 .

[제안] 우선순위는 (1) 독립 마찰시험/압력-전단력, (2) 별도의 보정 패스에서 역산한 $\mu$, (3) 문헌 조건 일치 시의 초기 범위, (4) 미확인 기본값 순이다. 4는 탐색용이며 검증 완료로 표시하지 않는다. 동일 테스트의 힘을 역산에 사용한 뒤 다시 힘을 맞추는 것은 독립 예측이 아니다.

## 2. (b) 지배식: 이상 변형일 + 잉여변형 + 마찰 + 역장력

### 2.1 표준 참고문헌의 역할

| 문헌 | 역할 및 접근 상태 |
|---|---|
| ASM Handbook, Vol.14A, S. L. Semiatin 편 (2005), *Wire, Rod, and Tube Drawing*, 448–458 | 제조기술 권위 참고서, 공개 초록 확인. https://doi.org/10.31399/asm.hb.v14a.a0004008 |
| J. G. Wistreich (1955), *Investigation of the Mechanics of Wire Drawing*, Proc. IMechE 169 | 분할 다이 계측과 고전 모델 검토; 초록 확인, 완전한 원 실험표 not found. https://doi.org/10.1243/PIME_PROC_1955_169_070_02 |
| J. G. Wistreich (1958), *The Fundamentals of Wire Drawing*, Metallurgical Reviews 3, 97–142 | 역사적 종합 참고서; 출판사 초록/서지, 전문 not found. https://doi.org/10.1179/mtlr.1958.3.1.97 |
| B. Avitzur, C. Narayan, Y. T. Chou (1982), *International Journal of Machine Tool Design and Research* 22, 197–214 | 원추 수렴 소성유동 상계해석; 저자 정부 연구보고서(1980)도 검색 확인. https://doi.org/10.1016/0020-7357(82)90026-9 ; https://digital.library.unt.edu/ark%3A/67531/metadc1189756/m2/1/high_res_d/6687221.pdf |
| R. N. Wright (2016), *Wire Technology*, 2nd ed., Ch. 4–5 | 변수 정의, 일·형상계수, 장력 영향. https://doi.org/10.1016/B978-0-12-802650-2.00004-2 ; https://doi.org/10.1016/B978-0-12-802650-2.00005-4 |
| Larsson, Pettersson, Korin (2024), Heliyon 10, e39867 | Siebel, Persson, Avitzur 비교 및 베어링 보정, 공개 표 1/3/5. https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ |
| Di Donato, Donati, Negozio (2022), Key Engineering Materials 926, 499–510 | 다단 Cu의 Avitzur + 캡스턴 결합 및 소재 시험; 공개 PDF. https://cris.unibo.it/retrieve/7aec24a1-1fcc-4c3b-a959-606677547452/KEM.926.499.pdf |
| ISO 6892-1:2019, Metallic materials — Tensile testing — Part 1 | 상온 인장시험의 공인 방법. 신선 일 자체의 예측 정확도 규격은 아님. https://www.iso.org/standard/78322.html |
| ASTM E4-24; NIST force transducer calibration | 시험기 힘 검증 및 로드셀 교정의 참고. 실제 설치 시스템의 불확도는 별도. https://store.astm.org/standards/e4 ; https://www.nist.gov/programs-projects/calibration-force-transducers |

다이별 일과 전력 계산을 특정 국제표준으로 단일화하고 보편적인 허용오차를 지정하는 공개 표준: **not found**. 위 해석 참고문헌과 계측 표준은 역할이 다르다.

### 2.2 재료 상태와 이상 변형일

[확립/정의] 재료의 유동응력 함수 $\sigma_y(\kappa,T,\dot\kappa)$는 유효 소성변형률 $\kappa$에서의 유동응력(Pa), 온도 $T$(K 또는 °C, 물성표에 맞춤), 변형률속도 $\dot\kappa$(s⁻¹)의 함수이다. 기본 모델은 동일 질량 구간의 입구 누적변형률 $\kappa_0$와 이상 변형률 증분 $\varepsilon$에 대해:

$$
w_{\rm id}=\int_{\kappa_0}^{\kappa_0+\varepsilon}\sigma_y(\kappa,T,\dot\kappa)d\kappa,\qquad
\bar Y=\frac{w_{\rm id}}{\varepsilon},\qquad
\kappa_1=\kappa_0+\varepsilon .
$$

$w_{\rm id}$는 이상 변형일 밀도(J/m³=Pa), $\bar Y$는 해당 패스 평균 유동응력(Pa). 마지막 $\kappa$ 갱신은 균질 소성변형률 대용 상태이며 다이 반경 방향의 실제 국소 변형률이나 불균질 변형률과 같지 않다. 소재 모델을 독립 시험에서 식별했다면 실제 누적 유효변형률로 별도 갱신하도록 확장할 수 있지만 잉여일 보정과 가공경화 보정을 무조건 두 번 적용하지 않는다. 근거: Di Donato et al. (2022), Eq. (5), https://doi.org/10.4028/p-g4wbpz ; Wright (2016), Ch.5, https://doi.org/10.1016/B978-0-12-802650-2.00005-4 .

[관행/근사] 등온, 고정 변형률속도에서 Hollomon형 $\sigma_y=K\kappa^n$ (강도계수 $K$ Pa, 경화지수 $n$ 무차원, $n>-1$)이면:

$$
w_{\rm id}=\frac{K}{n+1}\left[(\kappa_0+\varepsilon)^{n+1}-\kappa_0^{n+1}\right].
$$

또는 $\bar Y\simeq(Y_0+Y_1)/2$ (입·출구에서 별도 인장시험으로 얻은 항복/유동응력 평균). 이것은 경화곡선이 패스 내에서 거의 선형일 때의 사다리꼴 적분이다. 소둔 후 항복응력이 0이 아닌 재료는 오프셋/표형 곡선 등으로 초기 부근을 적합하고, 단순 Hollomon을 무조건 $\kappa=0$까지 외삽하지 않는다. 근거: https://doi.org/10.4028/p-g4wbpz Eq. (5),(8); https://doi.org/10.1016/j.heliyon.2024.e39867 Eq. (1)–(4).

### 2.3 M0 — Siebel–Kobitzsch 기본 3항

[관행] Larsson et al. (2024), Eq. (1)–(4)에서 확인된 식을 기본 무역장력 비교식으로 구현한다.

$$
\sigma_{d,0}=\bar Y\left[\varepsilon+\frac{2\alpha}{3}
+\frac{\mu}{\alpha}\varepsilon\right],\qquad F_{d,0}=A_1\sigma_{d,0}.
$$

$$
w_{\rm id}=\bar Y\varepsilon,\quad
w_{\rm red}=\bar Y\frac{2\alpha}{3},\quad
w_{\rm fr,c}=\bar Y\frac{\mu}{\alpha}\varepsilon.
$$

$\sigma_{d,0}$는 입구 장력 0을 전제로 한 출구 인발응력(Pa); $w_{\rm red}$는 잉여 변형일 밀도, $w_{\rm fr,c}$는 원추부 마찰일 밀도(J/m³). $\mu$는 유효 Coulomb 계수, $\alpha$는 rad. 세 항은 독립 현상이지만 각각의 수치가 직접 실험으로 분리된 값이라고 주장하지 않는다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ .

[논쟁/조건부] 잉여 변형일의 $2\alpha/3$ 근사는 $r\rightarrow0$에서 유한한 값을 남기므로 무변형 패스까지 연속적인 물리적 법칙으로 외삽할 수 없다. $r=0$이면 이 모델을 호출하지 않고 바이패스/접촉 저항으로 전환한다. $\alpha\rightarrow0$ 또한 $\mu/\alpha$ 발산으로 실제 형상/윤활의 한계를 드러낸다. 이 두 진술은 식 자체로부터 유도한 한계이다. 두 항의 경쟁 때문에 M0에서 작은 각 근사의 정지점은 $\alpha_{\rm opt}=\sqrt{3\mu\varepsilon/2}$ (rad)로 계산된다. 이것은 마모, 온도, 장력, 품질의 최적각이 아니라 고정 $\mu,\bar Y,r$에서의 인발력 근사 최소점이다. Wistreich의 고전 연구와 각도별 실험에 의한 질적 근거: https://doi.org/10.1243/PIME_PROC_1955_169_070_02 ; Kajino et al. (2024), https://doi.org/10.1016/j.jmapro.2024.06.061 .

### 2.4 베어링 보정과 잉여일의 대안

[논쟁/조건부] Larsson et al.의 Eq. (21)은 다음의 강선 실험 기반 베어링 보정식을 제시한다.

$$
\sigma_{d,L}=\bar Y\left[\varepsilon+\frac{2\alpha}{3}
+\frac{\mu\varepsilon}{\alpha}+\frac{\mu B_\%}{250}\right],
\quad B_\%=100\frac{L_b}{d_1}.
$$

즉 마지막 항은 $0.4\bar Y\mu L_b/d_1$. 반면 Persson–Enghag의 보정은 $\pi d_1 L_b Y_1\mu$를 힘에 더하며, 단면적으로 나누면 $4\mu Y_1 L_b/d_1$이다. 두 식의 차이는 매우 크고, 모든 다이에 같은 베어링 접촉압력을 가정할 수 없음을 드러낸다. Larsson et al.은 동일 강선 계열에서 새 보정의 역산 계수가 더 일정함을 보고했으나, 보정에 쓴 동일 데이터와 FE를 비교한 결과이므로 보편 독립 검증은 아니다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ .

[제안] 물리적 선택지로 베어링 마찰일 밀도 $w_{\rm fr,b}=4\tau_b L_b/d_1$ 또는 $\tau_b=\mu_b p_b$를 둔다. $\tau_b$는 평균 베어링 전단응력, $p_b$는 평균 정상 압력(Pa), $\mu_b$는 베어링 유효 마찰계수. 원통 접촉 면적 $\pi d_1L_b$에서 유도된다. $p_b$를 별도 측정/식별하지 못하면 Larsson의 조건부 보정을 사용할 수 있으나 동시에 두 보정을 더하면 안 된다. 실제 접촉 여부 및 잔류응력에 따라 달라진다. 근거: Felder et al. (2012)의 $\sigma=W_{\rm pl}+\tau(\ln\lambda\cot\alpha+2L_b/R_1)$, https://doi.org/10.1016/j.wear.2011.05.029 ; Larsson et al. (2024) https://doi.org/10.1016/j.heliyon.2024.e39867 .

또 다른 경험식은 Wright 계열의 $\Phi\simeq0.8+\Delta/4.4$와
$$
\sigma_d/\bar Y\simeq (3.2/\Delta+0.9)(\alpha+\mu).
$$
여기서 $\Phi$는 소성일의 비균질 보정계수, $\Delta$는 해당 문헌의 변형구역 형상계수이다. 작은 $\Delta$에서 $\Phi<1$이 나올 수 있으므로 범위 밖으로 간주하고, 이상 소성일보다 작은 소성일을 허용하지 않는다. 원문별 형상계수의 정의를 통일 후 적용해야 하며 Siebel의 $2\alpha/3$과 Wright의 $\Phi$를 동시에 적용하지 않는다. 출처: Wright, *Basic Drawing Mechanics* https://doi.org/10.1016/B978-0-12-802650-2.00005-4 ; del Rey et al. (2026), Eq. (15), https://doi.org/10.1016/j.cirpj.2026.02.014 ; Wright 식 발췌 https://www.sciencedirect.com/topics/engineering/draw-stress .

전단마찰계수 모델의 대안으로 Felder et al. (2012)은
$$
\sigma_d=\bar Y\ln\lambda\left[\Psi+\frac{m_f}{\sqrt3}\cot\alpha\right],
\quad
\Psi=\max\left(1,0.88+0.19\frac{\sqrt\lambda+1}{\sqrt\lambda-1}\tan\alpha\right)
$$
형태를 제시/인용한다(원문의 $\sigma_0$는 인장 항복응력으로, 경화재에 평균값을 넣는 것은 별도 근사). $m_f=\tau/k_s$, $k_s=\bar Y/\sqrt3$를 사용하는 전단마찰 법칙과 $\mu=\tau/p$를 구분한다. $\Psi$식 자체의 적용 보편성도 저자들이 문제로 지적하였다. 두 계수를 하나의 숫자로 서로 대입하거나 중복 적용하지 않는다. https://doi.org/10.1016/j.wear.2011.05.029 .

### 2.5 M1 — 역장력이 있는 경우의 단순 slab 근사

[제안/유도] M0에 단순히 입구 힘을 더하는 것보다, 축방향 응력 균형에 입구 역장력 응력을 경계값으로 주고 원추부 압력을 함께 바꾸는 계산이 낫다. 다음 식은 소각의 축대칭 slab, 일정 평균 유동응력, Coulomb 마찰, 압력 $p\simeq\bar Y-\sigma$라는 단순 소성조건으로 유도한 구현용 근사이다. 문헌상 완전한 Avitzur 상계식과 동일한 식이라고 주장하지 않는다.

입구로부터 누적된 기하 변형률 $e=\ln(A_0/A)$, $B=\mu\cot\alpha$에 대해

$$
\frac{d\sigma}{de}=(1+B)\bar Y-B\sigma,\qquad \sigma(0)=\sigma_b=\frac{F_b}{A_0}.
$$

$$
\sigma_{\rm slab}
=\sigma_b e^{-B\varepsilon}+\frac{(1+B)\bar Y}{B}(1-e^{-B\varepsilon}),
\quad B>0 .
$$

$$
\lim_{B\to0}\sigma_{\rm slab}=\sigma_b+\bar Y\varepsilon.
$$

축방향 힘 평형의 압력항에서 $B$가 생기므로 역장력에 따른 압력·마찰 감소를 대략 반영한다. 잉여변형과 베어링을 다음처럼 분리 추가하는 것은 **새로운 제안인 근사 합성**이다.

$$
\sigma_{d,1}=\sigma_{\rm slab}+\bar Y\,2\alpha/3+w_{\rm fr,b},\quad F_d=A_1\sigma_{d,1}.
$$

원추부 마찰일 밀도에 해당하는 잔차는 $w_{\rm fr,c}=\sigma_{\rm slab}-\sigma_b-w_{\rm id}$이다. 기본 모델에서 이 값이 음수이거나 $p<0$이면 가정이 깨졌음을 알리는 오류로 처리하고 조용히 0으로 잘라내지 않는다. 수치적으로 $1-e^{-x}=-\operatorname{expm1}(-x)$를 사용하거나 작은 $B$ 극한을 쓴다.

문헌 근거(역장력 증가와 다이 압력 감소, slab와 상계 접근, 그리고 별도 3항 근사): Wright (2016) https://doi.org/10.1016/B978-0-12-802650-2.00005-4 ; Wistreich (1958) https://doi.org/10.1179/mtlr.1958.3.1.97 ; Di Donato et al. (2022), https://doi.org/10.4028/p-g4wbpz ; Larsson et al. (2024), https://doi.org/10.1016/j.heliyon.2024.e39867 . 이 합성식 전체에 대한 공개 독립 검증: **not found**. M0와 M1을 서로 동일한 정확도로 취급하지 않으며, M1의 재료별 보정·검증을 따로 실시한다.

### 2.6 M2 — Avitzur와 다단 캡스턴 결합 (비교식)

[관행/조건부] Di Donato et al. (2022), Eq. (4)–(6)은 Coulomb형 Avitzur 상계 모델에 후방 장력, 내부 소성변형, 전단 손실, 마찰, 베어링을 넣었다. 출처 원문: https://cris.unibo.it/retrieve/7aec24a1-1fcc-4c3b-a959-606677547452/KEM.926.499.pdf ; 관련 원추 상계 이론 Avitzur, Narayan, Chou (1982) https://doi.org/10.1016/0020-7357(82)90026-9 .

재기호화하면 $h=\ln(R_0/R_1)=\varepsilon/2$, $b=\sigma_b/\bar Y$, $g=L_b/R_1$ ($R_j=d_j/2$는 반경 m), $c=\sqrt{11/12}$에 대하여

$$
f(\alpha)=\frac{1-\cos\alpha\sqrt{1-c^2\sin^2\alpha}
+\frac{1}{\sqrt{132}}\ln\left(\frac{1+c}{c\cos\alpha+\sqrt{1-c^2\sin^2\alpha}}\right)}{\sin^2\alpha}.
$$

$$
\frac{\sigma_{d,2}}{\bar Y}
=\frac{b+2f(\alpha)h+\frac{2}{\sqrt3}\left(\frac{\alpha}{\sin^2\alpha}-\cot\alpha\right)
+2\mu[\cot\alpha(1-b-h)h+g]}{1+2\mu g}.
$$

$h,b,g,f,\mu$는 무차원이고 응력 단위는 서로 통일한다. 위 식은 2022 논문 재현용으로 명시적으로 버전 관리한다. 상계 이론의 입력 가정과 사용한 속도장이 현실의 재료·윤활에 적합해야 하며, 서로 다른 Avitzur 마찰 모델(상수 전단형/압력 종속 Coulomb형)을 섞지 않는다. 원 논문은 캡스턴 상대 슬립과 변형률속도를 향후 고려할 사항으로 남겼다. 이 모델로 바꾼다고 다단 동적 검증이 자동으로 끝나지 않는다. https://doi.org/10.4028/p-g4wbpz .

### 2.7 다이 사이 장력과 캡스턴

[확립/정의] $F_{d,i}$는 다이 i 출구 선재 인장력, $F_{b,i}$는 다이 i 입구 선재 인장력, 각각 해당 단면적으로 나눠 $\sigma_{d,i}=F_{d,i}/A_i$, $\sigma_{b,i}=F_{b,i}/A_{i-1}$를 계산한다. 다이 홀더가 받는 축방향 반력의 크기는 준정상·정렬·기타 힘 무시 조건에서 $F_{d,i}-F_{b,i}$이며, 출구 힘 자체가 아니다. 물질 및 외력 경계의 힘 평형으로 유도된다. 문헌의 다단 장력 배치도: Di Donato et al. (2022) Fig.3–4, https://doi.org/10.4028/p-g4wbpz .

[관행/조건부] 같은 단면의 선재가 캡스턴을 감싸고 Coulomb형 한계 마찰 상태일 때 Eytelwein 관계를 쓸 수 있다. $\theta=2\pi N_{\rm wrap}$ (rad), $\mu_c$는 선재–캡스턴 마찰계수로 다이 마찰 $\mu$와 별개이다.

$$
F_{\rm high}/F_{\rm low}=\exp(\mu_c\theta)
$$

정지마찰로 미끄러지지 않는 경우에는 한계비 이하라는 제약이고 반드시 등식이 아니다. 당기는 방향과 실제 슬립 방향을 확인하고, 2022 논문의 감는 방향과 같은 경우의 단순 전달식:

$$
\sigma_{b,i+1}=\sigma_{d,i}\exp(-2\pi N_{{\rm wrap},i}\mu_{c,i}).
$$

이 식은 인접 구간 단면이 같을 때 힘비와 응력비가 같다. 무구동 통과, 댄서 장력 제어, 저장 루프가 있는 설비에서 같은 전달식을 강제하지 않는다. 출처: Di Donato et al. (2022), Eq. (7), https://cris.unibo.it/retrieve/7aec24a1-1fcc-4c3b-a959-606677547452/KEM.926.499.pdf .

[실험/조건부] A. Skołyszewski, M. Paćko (1998), *Journal of Materials Processing Technology* 80–81, 380–387은 6종 고합금강의 임계 역장력과 다단 슬립 신선의 산업 시험을 보고했다. 조사 재료에서 임계 역장력 응력/탄성계수 비 $\sigma_{b,\rm crit}/E$는 $(4.0–5.2)\times10^{-4}$였다. $E$는 Young률(Pa); 보편적인 안전 장력 비율이 아니다. 구리 및 알루미늄의 대응 검증 범위: **not found**. https://doi.org/10.1016/S0924-0136(98)00116-2 .

[제안] 시간변화가 필요하면 다이 사이 자유 경간 길이 $L_{\rm span}$, 단면 $A$, 탄성계수 $E$, 상류 공급 속도 $v_{\rm feed}$, 하류 인출 속도 $v_{\rm take}$로 작은 탄성변형의 1상태 모델을 구성할 수 있다.

$$
\frac{dF_{\rm span}}{dt}\simeq \frac{EA}{L_{\rm span}}(v_{\rm take}-v_{\rm feed}).
$$

부호는 당김 속도가 공급보다 빠를 때 인장 증가이다. 슬랙, 재료 수송에 따른 기존 변형률 유출입, 댄서 위치, 캡스턴 슬립, 점탄성, 소성화, 구동 관성은 생략한 단시간 근사로서 정적 장력 데이터가 우선이다. 장시간 속도차를 계속 적분하지 말고 실제 제어기/저장량/슬립 상태를 연결한다. 이 ODE의 wire breakdown 독립 동특성 데이터 및 보편 $L_{\rm span}$, 감쇠값: **not found**. 정적 장력 및 캡스턴 경계에 관한 근거 https://doi.org/10.4028/p-g4wbpz ; 동적 모델은 Hooke 법칙과 길이 변화의 본 보고서 유도이다.

## 3. 다이별 일·전력: 보존과 장부의 핵심

[확립/유도] 정상상태에서 외력이 소재에 전달하는 순기계 전력은 입·출구 경계의 힘과 각 지점 속도를 곱한 차이다.

$$
P_{\rm pull}=F_dv_1=\sigma_d Q_V,\qquad
P_{\rm back}=F_bv_0=\sigma_b Q_V,
$$

$$
P_{\rm die,net}=P_{\rm pull}-P_{\rm back}
=Q_V(\sigma_d-\sigma_b).
$$

단위는 W=N·m/s이다. $F_b$는 양의 인장력의 크기로 정의되어 소재의 움직임과 반대 방향 일을 한다. $P_{\rm die,net}$는 관성, 탄성저장 변화, 다른 외력 등을 무시한 다이 내 소성일+마찰일의 합이며, 0 역장력에서만 단순 $F_d v_1$과 같다. 반력에 출구 속도를 곱한 $(F_d-F_b)v_1$는 입출구 속도가 다르므로 일반적으로 순기계 전력과 같지 않다. 문헌의 네 일항 및 상계식 근거: Vega, Haddi, Imad (2009), *Materials & Design* 30, 3308–3312, https://doi.org/10.1016/j.matdes.2008.12.006 ; Di Donato et al. (2022), https://doi.org/10.4028/p-g4wbpz ; Wright (2016), https://doi.org/10.1016/B978-0-12-802650-2.00005-4 .

시간스텝 $\Delta t$마다 실제 통과량을 $\Delta V=Q_V\Delta t$로 두고 일(J) 및 질량 기준 비에너지를 계산한다.

$$
\Delta W_{\rm die,net}=(\sigma_d-\sigma_b)\Delta V,\qquad
e_{\rm die,m}=\frac{\sigma_d-\sigma_b}{\rho}\quad[\mathrm{J/kg}].
$$

길이 기준은 출구 길이 1 m당 $\Delta W/\Delta\ell_1=A_1(\sigma_d-\sigma_b)$ (J/m), 또는 입력 길이 기준 $A_0(\sigma_d-\sigma_b)$ (J/m)이다. 서로 다른 패스를 비교할 때 기준 길이가 바뀌므로 kg 기준을 권고한다. J/kg를 kWh/t(미터톤)로 바꾸면 3600으로 나눈다(1 kWh=3.6 MJ, 1 t=1000 kg). 이는 단위 정의와 위 식으로부터의 유도이다.

[제안] 캡스턴의 정상상태 축 토크는 단순 접선 힘평형에서 $\mathcal T_i\simeq R_{c,i}(F_{d,i}-F_{b,i+1})+\mathcal T_{\rm loss}$, $P_{\rm shaft}=\mathcal T_i\omega_i$, 드럼 표면 속도 $v_c=R_c\omega_i$. 관성이 크면 $I_i\,d\omega_i/dt$를 토크에 추가한다. $R_c$ m, $\omega$ rad/s, $\mathcal T$ N·m, $I$ kg·m²이다. 선재와 드럼의 상대 슬립이 있을 때는 축의 기계전력과 선재 전달전력의 차가 접촉 손실 등에 해당하며, 실제 상태에 맞춰 계산해야 한다. 양의 구동 전력에 한해 단순 전기 입력 모델:

$$
P_{\rm el,i}=P_{\rm shaft,i}/\eta_i(\omega_i,\mathcal T_i)+P_{\rm idle,extra,i}+P_{\rm aux,i}.
$$

$\eta_i$는 경계를 명시한 모터/인버터/감속기의 효율(무차원), $P_{\rm idle,extra}$는 효율·토크 손실 모델에 아직 포함하지 않은 손실, $P_{\rm aux}$는 별도 윤활·냉각 등의 보조 전력. 이미 손실을 포함한 효율 곡선에 같은 무부하 손실을 다시 넣지 않는다. 회생/제동은 별도 모드로 둔다. 캡스턴 장력과 산업 전력 계측의 근거: https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.3390/ma16051940 . 장비별 효율 맵 및 패스별 실제 유효 전력의 교정 불확도: **not found**.

라인 전체에서 모든 캡스턴의 기계전력(이상 미끄럼 없음, 일정한 선속도, 정상 운전, 공통 경계)을 합치면 내부 장력 전달 항은 상쇄되며, 양끝 외력과 다이들의 순일·손실만 남는다. 이것은 위 경계의 대수적 에너지 합산 결과이다. 따라서 회계상 $\sum_i F_{d,i}v_i$와 $\sum_i P_{\rm die,net,i}$를 동시에 사용량으로 청구하지 않는다. 실제 전기 계량기 장부는 후자와 동일하지 않다. 개별 캡스턴의 출구 인발력만으로 모터 부하를 추정하면 뒤쪽 경간의 장력을 중복 계상할 수 있다.

## 4. (c) 출판 계수, 측정 조건 및 적용 범위

### 4.1 계수의 증거 수준

아래 숫자는 각각 재료/윤활/속도/형상 및 식별법의 조건에 묶인다. 범위를 합쳐 모든 신선 공정의 공통 기본값으로 삼지 않는다.

| 출처와 계수 | 측정/식별 조건 | 해석 및 증거 수준 | URL |
|---|---|---|---|
| Santana Martínez, Rodríguez-Alabanda, Prisco, Tintelecan, Kabayama (2022), Cu-ETP, $\mu$ 약 0.10–0.15 | 순도 99.94%, 0.50→0.45 mm; 전체각 14°/18°, 베어링 20/35/50% 출구 직경; 실험 1–21 m/s; 7% 수용성 오일. 유리한 조건 전체각 14°, 약 17–18 m/s; 최저값 예 0.103 및 0.145 | 인발력+재료 데이터+Avitzur 역산/곡선 적합, 직접 $\tau/p$ 측정 아님. 최적점의 범위이지 전체 실험 범위 아님 | https://doi.org/10.1007/s00170-021-08172-2 |
| Radionova, Gromov, Lisovskiy, Erdakov (2023), NP2 니켈 $f=0.05$ | 4.94→1.80 mm, 7패스, 반각 4°, 단일 다이 실험, 해당 윤활제 문헌값 | 저자 사용 가정; 실험 힘보다 예측이 높은 편. 독립 직접 계측값 아님 | https://doi.org/10.3390/machines11020252 |
| Larsson et al. (2024), VDSiCr 강선; 본 보고서 역산 $\mu$ 약 0.050–0.051 (Eq.21, 아래 5개 실험) | 4.15→약 3.8 mm; 전체각 11.7–12.3°, 베어링 9.3–60.7%, 0.3 m/s, 칼슘계 건식 비누분말. $\bar Y=1110$ MPa | 본 보고서가 공개 표로 계산한 값, 논문이 직접 계측한 마찰계수 아님; 식 선택을 바꾸면 값도 바뀜 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ |
| Suliga, Wartacz, Kostrzewa, Hawryluk (2023), 강선 $\mu=0.07$ 일반 다이, 0.03 유체윤활 다이 | 5.5→2.2 mm, 7패스, 최종 선속도 5/10/15/20 m/s, 반각 3–7° 비교 | 이론 계산에 사용한 가정. 일반/유체윤활 차이를 나타내는 시나리오 값이지 독립 측정 범위 아님 | https://doi.org/10.3390/ma16051940 |
| del Rey, Guerrero-Vacas, Comino, Taboas, Artímez, Rodríguez-Alabanda (2026), ZnAl15%, $\mu=0.29\pm0.03$ | 별도 보정: 열처리한 2.50→2.00 mm, 5회 약 8% 감소, WC 다이 반각 15°, 0.003 m/s, 거의 건조 상태, 인발력과 인장시험으로 Wright 역산 | 보정 실험에서 식별한 값. ±0.03의 계측 확장불확도로의 해석 근거는 not found; 실제 습식 고속에 바로 적용 불가 | https://doi.org/10.1016/j.cirpj.2026.02.014 |
| 같은 ZnAl15% 연구, 실제 6패스 역산 $\mu=0.12–0.20$ (Table 13), 논문 요약/모델 범위 약 0.18–0.29 | 열처리 후 3.170→1.940 mm, 전체각 약 0.11 rad, 표 6 출구속도 0.140–0.276 m/s | 1패스 값 0.12까지 포함. 본 생산조건의 힘으로 다시 역산한 값과 별도 건조 보정값을 구분. 보편 계수 아님 | https://helvia.uco.es/xmlui/bitstream/handle/10396/35695/1-s2.0-S1755581726000350-main.pdf?isAllowed=y&sequence=1 |
| Di Donato et al. (2022), ETP 구리 $K=359$ MPa, $n=0.149$ | 문헌 유동곡선을 채택, 일부 신선 후 시편 길이 200 mm, Instron 4301, 0.1 mm/s의 시험 최대 진응력으로 비교, Fig.5 | 재료 곡선의 조건부 근사. 초기 연질 상태/다른 합금/고속 직접 검증 아님 | https://doi.org/10.4028/p-g4wbpz |
| Larsson et al. (2024), VDSiCr 입구/출구 항복응력 1050/1170 MPa; FE 접선탄성계수 1.5 GPa | 같은 시험 소재 인장시험, 직경 4.15→3.8 mm | 특정 소재의 경화/평균응력 데이터. UTS 1275/1365 MPa를 유동응력과 혼동하지 않음 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ |
| Skołyszewski & Paćko (1998), $\sigma_{b,\rm crit}/E=(4.0–5.2)10^{-4}$ | 고합금강 6종, 미세 신선 및 산업 다단 슬립 시험 | 연구 대상 범위에서의 임계 역장력 관계, 일반 rod breakdown 허용치가 아님 | https://doi.org/10.1016/S0924-0136(98)00116-2 |
| ZnAl15% 연구 (2026), 변형률속도 민감도 지수 0.0225, 강도계수 246.99 MPa | 저자 열처리/동적 회복을 포함한 자체 구성모델 | 특수 합금의 계수. 구리용 Hollomon의 $n$ 또는 전단 마찰계수와 혼용 금지 | https://doi.org/10.1016/j.cirpj.2026.02.014 |

구리 rod breakdown의 모든 패스에서 동시에 측정한 다이 Coulomb $\mu$, 캡스턴 $\mu_c$, 압력, 윤활유 온도, 인발력 및 독립 계측 불확도가 포함된 공개 표: **not found**. 다이 베어링의 보편적인 $p_b$ 범위, 공통 잉여일 계수의 통계적 신뢰구간, 장비별 효율 곡선: **not found**.

### 4.2 언제 축약 모델을 제한하거나 중단할 것인가

| 조건 | 확인된 증거 또는 수학적 한계 | 구현 판정 권고 |
|---|---|---|
| 큰 각도/특이한 감소율 | Kajino, Tanai, Shioda, Hasegawa, Kubota (2024), *Journal of Manufacturing Processes* 124, 1449–1458: 알루미늄 합금에서 반각 ≥7° 구역의 큰 계산 오차에 대해 잉여일에 쓴 항복조건 재검토 제안. 원형 곡면 다이의 반경 2.5 mm에서 힘 급증, 10 mm 초과에서 큰 변화 없음(해당 시험 한정). https://doi.org/10.1016/j.jmapro.2024.06.061 | 다른 형상/재료로 전이 금지. 각도 7°가 모든 소재의 파괴 경계라는 뜻이 아님. |
| 베어링 길이 변화 | Larsson et al.의 실측 힘은 약 4.16–4.31 kN, 베어링 길이는 직경 9.3–60.7%. 각도·직경도 미세하게 달랐으며 베어링 길이에 완전히 단조롭지 않음. https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ | 명목각 대신 실측 형상; 베어링 포함/미포함 모델 비교. |
| 윤활 레짐 또는 속도 변경 | 구리 실험에서 10 m/s 이상 구간에서 인발력 감소 경향과 최저 마찰 속도 조합 보고. https://doi.org/10.1007/s00170-021-08172-2 ; Haddi, Imad, Vega (2011), *Materials & Design* 32, 4310–4315, 다단 구리에서 온도와 선속도 변화에 따른 응력 변화 연구. https://doi.org/10.1016/j.matdes.2011.04.010 | $\mu(v,T,\text{윤활, 표면})$ 표의 보정 영역으로 제한. 미측정 영역은 외삽 경고/검증 불가. |
| 열·회복·연화 | del Rey et al. (2026) ZnAl15% 6패스에서 미세경도 약 62→52.2 HV0.3 및 항복·인장강도 감소 보고. 동적 회복 포함 모델 필요. https://doi.org/10.1016/j.cirpj.2026.02.014 | 양의 경화지수만 있는 기본 모델 적용 중단, 별도 재료 법칙 사용. |
| 출구 응력이 소재 항복 한계에 근접 | 출구 인장응력과 가공경화된 소재 항복응력 비교가 단순 신선 가능성 검사로 이용됨. https://doi.org/10.4028/p-g4wbpz | $\sigma_d\ge Y_{\rm exit}$이면 경고/정지 후보; 국부 중심 균열·실제 파단확률을 이 기준으로 보증하지 않음. |
| 내부 손상·잔류응력·타원/마모/편심 | Wistreich의 고전 모델 비교 및 Larsson의 FE 잔류응력 비교; Kajino의 형상 효과. https://doi.org/10.1243/PIME_PROC_1955_169_070_02 ; https://doi.org/10.1016/j.heliyon.2024.e39867 ; https://doi.org/10.1016/j.jmapro.2024.06.061 | 단일 스칼라 힘 모델로 내부 결함/표면 품질을 인증하지 않음. FEM/실측/손상모델 별도. |
| 시작·정지, 스풀 전환, 슬립, 단선 | Di Donato et al.의 다단 정적 모델은 속도/슬립 영향을 향후 작업으로 명시. Larsson 실험은 정상상태 확보에 주의. https://doi.org/10.4028/p-g4wbpz ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ | 준정상 모드 분리, 장력/속도 제어와 별도 동적 상태 사용. |
| $r\le0$, $r\to1$, $\alpha\to0$ | 앞의 기하·로그·마찰식으로부터 유도되는 특이점 또는 무변형 문제. https://doi.org/10.1016/j.heliyon.2024.e39867 | $0<r<1$, $\alpha>0$, 양의 실측 치수 및 보정영역을 먼저 검사. 범위 안이어도 정확도 미보증. |

유효성 경계를 보편 숫자 하나로 표현할 수 있는 근거는 **not found**. 초기 등록 영역은 문헌 표와 현장 검증의 교집합으로 좁게 두고, 측정 범위를 넓힐 때 버전을 바꾼다. 예컨대 Ni 시험 경로, 강선 1패스 베어링 길이 시험, 고속 구리 미세선 시험은 서로 독립된 영역이며 이 세 범위를 합친 직육면체 전체가 검증된 것이 아니다.

## 5. (d) 공개 실측 데이터와 계측 불확도

### 5.1 니켈 7패스 — 공개 패스별 힘의 가장 직접적인 후보

Liudmila V. Radionova, Dmitry V. Gromov, Roman A. Lisovskiy, Ivan N. Erdakov (2023), *Machines* 11(2), 252, **Experimental Determination and Calculation of the Wire Drawing Force in Monolithic Dies on Straight-Line Drawing Machines**. 원문 https://www.mdpi.com/2075-1702/11/2/252 ; DOI https://doi.org/10.3390/machines11020252 .

- 원자료 위치: Table 2 경로, Table 4 이론 계산 힘/속도/전력, Table 5 실험 힘 최소·최대·평균·표준편차. Fig.8의 3패스 시간-힘 곡선, Fig.9의 계산/실험 비교. 아래는 필요한 수치의 발췌/재배열이다.
- 니켈 NP2 Ø4.94 mm에서 Ø1.80 mm까지 7단계. 반각 4°; 저자 계산에서 마찰계수 0.05. 실험은 센서 부착 실험실 신선기, 400 mm 구동 드럼, 2.2 kW 모터, 감속비 25.23, 링형 로드셀 측정 한계 9800 N. 3패스의 취득 데이터는 초당 600점 초과라고 보고.
- 아래 속도와 동력은 Table 4의 **계산 경로/계산 전력**이고, 각 패스 실험 중의 동기 실측 모터 전력으로 표시하지 않는다. 논문이 모든 패스 힘을 연속 산업 동시 신선에서 측정한 것으로 확대 해석하지 않는다.

| 패스 | 직경 입구→출구 mm | 계산 경로 속도 m/min | 계산 힘 N | 실측 평균 N | 실측 표준편차 N | 실측 최소–최대 N | 계산 전력 kW |
|---:|---|---:|---:|---:|---:|---|---:|
| 1 | 4.94→4.30 | 20 | 2730 | 2484 | 129 | 2453–2816 | 0.91 |
| 2 | 4.30→3.70 | 27 | 3802 | 3573 | 150 | 3499–3956 | 1.71 |
| 3 | 3.70→3.20 | 36 | 3333 | 3050 | 139 | 2750–3650 | 2.01 |
| 4 | 3.20→2.80 | 47 | 2541 | 2414 | 116 | 2293–2786 | 2.00 |
| 5 | 2.80→2.40 | 64 | 2185 | 2065 | 89 | 1918–2274 | 2.34 |
| 6 | 2.40→2.10 | 84 | 1476 | 1410 | 62 | 1358–1536 | 2.06 |
| 7 | 2.10→1.80 | 114 | 1232 | 1182 | 57 | 1152–1285 | 2.34 |

표의 모든 숫자 출처: Radionova et al. (2023), Table 2,4,5, https://www.mdpi.com/2075-1702/11/2/252 .

계측 판정: 힘 표준편차는 공정 시간 변동/측정 변동을 포함할 수 있지만 로드셀 정확도 또는 평균의 확장불확도가 아니다. 9800 N은 용량이다. 로드셀 교정 성적서, 오차 %의 기준, 반복별 유효 독립 표본수, 원시 CSV, 패스별 실제 속도 기록 및 역장력 기록, 전력계 교정: **not found**. 공개 표의 실험과 계산 경로를 매칭할 수 있지만, 모든 입력 시간 이력이 완전하지 않다. 논문은 별도의 공개 원자료 제공을 명시하지 않았다(데이터 제공 선언: not applicable). 본 조사 중 MDPI 직접 열기는 제한되어 검색 색인 원문의 표를 사용했다.

### 5.2 VDSiCr 강선 — 계측기 사양과 베어링 검증

Joakim Larsson, Rachel Pettersson, Christer Korin (2024), *Heliyon* 10(22), e39867. https://doi.org/10.1016/j.heliyon.2024.e39867 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ .

원자료 위치: Table 1 인장시험, Table 3 다이 실측, Table 5 인발력 평균; Fig.4/8 역산 마찰, Fig.10 모델 비교. 단일 산업용 블록 신선기, 0.3 m/s, 실험당 약 30 m, 동일 강선 배치, WC 10% Co 계열 다이, 칼슘 비누분말. 아래 5개는 **같은 패스의 다이 조건 반복/변형 시험이며 5연속 패스가 아니다**.

| 시험 | 출구 다이 직경 mm | 전체각 ° | 베어링 mm | 베어링/다이 직경 % | 실측 평균 힘 N |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.80 | 12.2 | 0.35 | 9.3 | 4176 |
| 2 | 3.81 | 12.3 | 0.85 | 22.4 | 4159 |
| 3 | 3.80 | 12.2 | 1.28 | 33.8 | 4260 |
| 4 | 3.81 | 11.7 | 1.64 | 43.2 | 4201 |
| 5 | 3.80 | 12.0 | 2.30 | 60.7 | 4310 |

출처: Larsson et al. (2024), Table 3/5, https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ .

계측 명시: KIS-2 센서 2개, 0–30 kN 범위, 오차 <1%, 취득 800 Hz, 1 Hz 평균 저장; Mitutoyo Contracer CV-1000 형상 측정 오차 <3%; 다이 직경 광학 마이크로미터 정확도 2 µm. 1%가 full scale인지 reading인지 및 신뢰수준, 두 센서 합산의 교정·반복 오차, 평균력 확장불확도, 원시 CSV: **not found**. 따라서 1%를 자동으로 42 N의 95% 오차 또는 300 N의 확장불확도로 정하지 않는다. 출처: 동 논문 Sec.2.1.1–2.1.2. NIST의 설치 계측체인 교정 원칙: https://www.nist.gov/programs-projects/calibration-force-transducers .

저자 결과는 베어링이 통상 범위(저자 표현 약 30–40%)일 때 일부 고전식의 FE 대비 오차가 5% 미만, 새 보정은 약 2%였다고 보고했다. 하지만 실험 힘으로 각 식의 마찰계수를 구한 뒤 FE와 비교했으므로 이 수치를 독립 예측 허용오차로 채택할 수 없다. 근거: 동 논문 Sec.2.4,3.2, Fig.10.

### 5.3 ZnAl15% 6패스 — 별도 마찰 보정과 실제 패스 힘

J. C. del Rey, G. Guerrero-Vacas, F. Comino, F. Taboas, José Manuel Artímez, O. Rodríguez-Alabanda (2026), *CIRP Journal of Manufacturing Science and Technology* 67, 29–47, **Advances on the optimization of the thermal treatment and modelization on the multi-stage wire drawing process with ZnAl15% alloy wires**. https://doi.org/10.1016/j.cirpj.2026.02.014 ; 공개 대학 저장소 원문 https://helvia.uco.es/xmlui/bitstream/handle/10396/35695/1-s2.0-S1755581726000350-main.pdf?isAllowed=y&sequence=1 .

Table 6 (인쇄 p.35)의 순차 직경/속도, Table 7의 별도 저속 보정, Table 13 (p.41)의 실측 힘/항복강도 및 역산 마찰, Sec.3.5의 힘·응력·전력 비교. Fig.3–4 장치. 세 개의 열처리된 3 m 시편으로 반복. Lorenz K-14 로드셀 및 LCV 신호 조건화 장치, 온도 센서 사용. 아래 값은 표 6/13의 선택 열이며 속도는 표에 기재된 값이다.

| 패스 | 입→출구 mm | 출구속도 m/s | 감소율 % | 실측 인발력 N | 역산 $\mu$ |
|---:|---|---:|---:|---:|---:|
| 1 | 3.170→2.929 | 0.140 | 14.63 | 611.7 | 0.12 |
| 2 | 2.929→2.692 | 0.166 | 15.53 | 620.4 | 0.19 |
| 3 | 2.692→2.474 | 0.197 | 15.54 | 501.5 | 0.18 |
| 4 | 2.474→2.274 | 0.214 | 15.51 | 432.2 | 0.19 |
| 5 | 2.274→2.090 | 0.233 | 15.53 | 367.9 | 0.20 |
| 6 | 2.090→1.940 | 0.276 | 13.84 | 282.4 | 0.19 |

출처: del Rey et al. (2026) Table 6/13, 위 공개 PDF 및 https://doi.org/10.1016/j.cirpj.2026.02.014 .

저자 보고 별도 보정에서는 거의 건조한 0.003 m/s에서 $\mu=0.29\pm0.03$을 얻었다. 실제 6패스에는 윤활된 조건의 힘에서 역산한 약 0.18을 대표로 삼은 모델도 비교하였다. 보고된 6% 미만 편차가 모든 패스/독립 조건에서 달성된다고 해석하지 않는다(첫 패스의 차이 및 재료 연화에 대한 저자 논의 존재). 속도 열은 측정 시점·실제 인출 여부를 추가 확인해야 하며, 표의 속도와 유량을 그대로 결합해 연속 라인으로 강제하면 안 된다. 로드셀 특정 사용 범위에서의 교정 불확도, 원시 시계열 파일, 장력 기록, 전기 전력계: **not found**. 소재 연화 검증에는 좋은 후보지만 구리 breakdown의 직접 검증 자료는 아니다.

### 5.4 구리 미세선 — 속도/윤활/베어링 영향을 비교하는 그림

G. A. Santana Martínez, O. Rodríguez-Alabanda, U. Prisco, M. Tintelecan, L. K. Kabayama (온라인 2021/권호 2022), *The International Journal of Advanced Manufacturing Technology* 118, 3749–3760, https://doi.org/10.1007/s00170-021-08172-2 ; 공개 전문 https://link.springer.com/article/10.1007/s00170-021-08172-2 .

원문 Sec.2.1/Fig.2에서 4 kN 로드셀 및 감도 10 mV/VDC, 두 열전대 설치, 정상상태 도달 후 약 30 s 동안 10 Hz 평균 사용을 확인. Table 1 다이 형상, Fig.3 재료 곡선(초기 0.5 mm Cu-ETP, 상온), Table 5 실험 및 FEM의 힘/응력 비교. Fig.8의 힘 곡선은 FEM 출력이고 실측 시계열이 아니다. 유효 마찰계수는 실측 힘으로 역산했으므로 단독 독립 마찰 시험이 아니다. 원시 데이터·로드셀 교정 오차·속도계 오차·반복별 평균 불확도 및 Table 5 수치 전체를 이번 조사에서 추가 추출하지 못함: **not found**. DOI와 공개 표 위치는 검증 데이터 수집 담당자가 이용할 수 있다.

### 5.5 산업 라인의 모터 전력 — 측정과 계산을 구별

Maciej Suliga, Radosław Wartacz, Joanna Kostrzewa, Marek Hawryluk (2023), *Materials* 16(5), 1940, **Assessment of the Possibility of Reducing Energy Consumption and Environmental Pollution in the Steel Wire Manufacturing Process**. https://doi.org/10.3390/ma16051940 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10004244/ .

저자는 Mario Frigerio 산업 신선기에서 전체 순간 전력을 기계의 표시부로 읽고 각 단계의 모터 부하율을 기록했다. Fig.10은 최종 선속도 20 m/s에서 다이 각도별 이론/실제 총전력, Fig.11은 유체윤활 다이에서 속도별 이론/실제 총전력의 비교 위치이다. Table 1은 직경 5.5→2.2 mm의 여러 각도/속도 조합에 대한 총전력 표(예: 5 m/s, 5° 일반/유체윤활 74.1/73.4 kW; 20 m/s, 5° 일반/유체윤활 259.7/253.1 kW)이며 실제 공장 계측의 구체적인 시계열이나 패스별 유효 전력 kW로 대체하지 않는다. 저자 방법의 이론/실제 구별은 Fig.10–11과 본문을 함께 봐야 한다. 원문 직접 열기 제한으로 해당 그림의 개별 실제 점은 디지타이징하지 않았다. 출처: https://www.mdpi.com/1996-1944/16/5/1940 .

각 패스별로 동시에 측정된 유효 전력(kW) 숫자 표, 전력 분석기 형식/교정·변류기·효율 불확도, 무부하 보정, 시간 이력 다운로드: **not found**. 부하율을 명판 정격 kW와 곱해 실제 전기 입력값이라고 간주하지 않는다.

### 5.6 기타 후보 자료

D. J. Celentano, M. A. Palacios, E. L. Rojas, M. A. Cruchaga, A. A. Artigas, A. E. Monsalve (2009), *Finite Elements in Analysis and Design* 45, 163–180, *Simulation and experimental validation of multiple-step wire drawing processes*는 강선 다단의 재료 인장시험과 여러 속도에서 인발력 계측을 수행한 연구이다. 출판사 공개 초록 https://www.sciencedirect.com/science/article/pii/S0168874X08001364 . 공개 수치 표, 독립 마찰계수, 계측 불확도 전문: **not found**.

Di Donato et al. (2022)의 Table 1에는 두 산업 다단 구리 신선기의 패스별 직경과 연신율, Fig.5에는 인장시험 비교, Fig.6 이후는 계산된 장력/항복응력 곡선이 있다. 계산 곡선을 실측 패스 힘으로 취급하지 않는다. 실제 다이별 로드셀/전력의 공개 숫자 표 및 불확도: **not found**. https://doi.org/10.4028/p-g4wbpz .

## 6. (e) 독립 검증 계획 및 공개 데이터 재현 예

### 6.1 허용오차의 사전 결정 원칙

[확립/권위 지침] 검증은 의도한 사용과 입력 범위에 대해 실측과 예측을 정량 비교해야 하며, 프로그램이 허용 기준을 정해야 한다. NASA-STD-7009B (2024), https://standards.nasa.gov/node/263 ; NASA의 computational materials VVUQ 지침은 보정용 데이터와 검증용 데이터의 분리를 명시한다: https://ntrs.nasa.gov/api/citations/20260001729/downloads/NASA-TM-20260001729.pdf . 계측 불확도의 평가/전파는 JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E .

[제안] 사전 등록 파일을 실험 결과 공개 전 승인한다. 입력 버전, 재료 물성표, 모델과 코드 hash, 마찰 식별 데이터 목록, 관측값 경계, 정상 구간 선정 규칙, 허용오차, 제외 규칙 및 결과 공개 담당자를 봉인한다. 다음 세 개 판정을 분리한다.

1. 코드 검증(수식 구현): 단위/체적 보존, 이상 무마찰 무역장력 극한, 전력 장부 항등식, 시간스텝/저장 복구 재현성.
2. 물리 모델 검증: 보정 데이터와 겹치지 않는 배치/형상/속도에서 힘, 순기계일 및 필요시 전기 전력 예측.
3. 의사결정 적합성: 실제 모터 용량·에너지 원가의 결정에 필요한 오차 한도와 안전 여유를 사용자가 승인. 정확도와 안전성은 별개이다.

측정 불확도와 모델 오차를 동일한 숫자로 정의하지 않는다. 측정량 $z=f(x_1,\ldots,x_n)$의 1차 불확도 전파:

$$
u_z^2\simeq \mathbf J\,\mathbf C_x\,\mathbf J^\top,\qquad J_j=\partial f/\partial x_j,
\quad U_z=k u_z .
$$

$u_z$는 표준불확도, $U_z$는 확장불확도, $k$는 포함인자, $\mathbf C_x$는 입력의 공분산 행렬. 특정 $k$에서의 포함확률은 분포/자유도 가정을 확인한다. 직경을 mm로, 응력을 MPa로 쓰면 N 결과에 적절하지만 W에는 반드시 m/s를 사용한다. 예를 들어 독립 직경 오차일 때:

$$
u_r^2\simeq (2d_1/d_0^2)^2u_{d_1}^2+(2d_1^2/d_0^3)^2u_{d_0}^2.
$$

같은 교정계통이면 공분산을 추가한다. 시간 평균의 표준편차를 독립 표본수로 단순 나누지 않는다(자기상관/교정의 공통 오차 고려). NIST 교정 개요 https://www.nist.gov/programs-projects/calibration-force-transducers ; JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; 위 편미분은 감소율 정의의 유도.

### 6.2 공개 표 기반 재현용 사례 A — 강선 다이 변경

**상태: retrospective replay, 진짜 블라인드 검증 아님.** 출판 시 이미 모든 힘이 알려져 있고 이 보고서 작성 중에도 이를 확인했다. 아래의 분할은 재현 코드의 학습/테스트 인터페이스 예시일 뿐, 사전 봉인된 실제 검증 성공이라고 부르지 않는다.

- 입력 이력: VDSiCr 같은 초기 배치, 4.15 mm 입구, 0.3 m/s, WC 다이, 건식 칼슘 비누분말, Table 1의 1050/1170 MPa로 $\bar Y=1110$ MPa 가정; Table 3의 다이 1~5 형상. 각 시험은 별도의 초기 소재를 쓰므로 누적 경화 상태를 다섯 번 이어 붙이지 않는다. 입구 역장력 기록은 확보하지 못했으므로 재현에서 0으로 가정한다(검증 시 실제 측정 필요). 출처: Larsson et al. (2024) https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ .
- 모델: Eq. (21)의 M0-L, 다이 1/2만 이용해 일정 $\mu$를 최소제곱 적합, 다이 3/4/5에는 고정. $a_i=A_{1,i}\bar Y(\varepsilon_i+2\alpha_i/3)$, $s_i=A_{1,i}\bar Y(\varepsilon_i/\alpha_i+0.4L_{b,i}/d_{1,i})$; $F_i=a_i+s_i\mu$. 따라서

$$
\hat\mu=\frac{\sum_{i=1}^{2}s_i(F_i^{\rm obs}-a_i)}{\sum_{i=1}^{2}s_i^2}.
$$

본 보고서의 재계산 $\hat\mu=0.0505842$, N/mm²=MPa, 기하 실측 mm를 사용. 논문 표의 반올림된 B% 대신 mm 길이/직경 비를 사용했다. 보정 집합(1,2)의 예측 N은 4189.2/4145.7이다. 나머지 예측값:

| 평가 조건 | 실측 N | 재계산 예측 N | 예측−실측 N |
|---|---:|---:|---:|
| 다이 3 | 4260 | 4251.6 | −8.4 |
| 다이 4 | 4201 | 4207.0 | +6.0 |
| 다이 5 | 4310 | 4322.9 | +12.9 |

관측값 근거 https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ Table 3/5, 계산은 본 보고서의 유도/재현. 결과가 작더라도 입력 물성과 마찰 식별이 같은 소재 배치에 종속되고, 원 논문의 보정식 자체가 이 실험에 기반한다는 데이터 누출이 존재한다. 따라서 독립적 수용 판정은 **미실시**. 공개 센서 오차 표현도 충분한 확장불확도가 아니다.

### 6.3 사례 B — 니켈 7패스의 순차 이력 확인

**상태: 공개 hold-out 후보, 완전한 독립 시험으로는 부족.** Table 2 경로 4.94→4.30→3.70→3.20→2.80→2.40→2.10→1.80 mm, 반각 4°, 계산 경로 속도 Table 4의 20→27→36→47→64→84→114 m/min. 같은 소재의 사전 인장 곡선과 패스별 재료 시험을 구한 뒤 1~4패스는 별도 개발용, 5~7패스의 실측 평균력을 검증용으로 가리는 프로토콜을 설계할 수 있다. 다만 앞 패스와 뒤 패스의 재료 상태가 이어지므로 단순 랜덤 행 분할이 아니라 순서와 이력 전체를 보존한다. 마찰을 관측 힘에서 추정할 경우 개발용 패스만 사용한다. 검증 패스 힘으로 경화법칙이나 마찰을 다시 적합하지 않는다. 비교 힘은 Table 5에서 5~7패스 평균 N이며, 실제 시험 속도/장력/베어링 길이와 계측 불확도를 추가 확인하기 전에는 완전한 정량 독립 판정 불가. 출처: https://doi.org/10.3390/machines11020252 . 이 사례의 독립 물성 및 장력 시간 이력 전체: **not found**.

### 6.4 사례 C — 실제 held-out 시험의 사전 명세 (권고)

**시험 ID M122-H01, 신규 블라인드 실험이며 아래 수치들은 제안된 입력 설계이지 출판 데이터나 실제 장비의 안전 권고가 아니다.** 출판된 구리 실험에서 속도/윤활·형상에 따라 계수가 변하고, 다단 모델에는 역장력이 필요하다는 근거에 따라 시험을 구성한다. https://doi.org/10.1007/s00170-021-08172-2 ; https://doi.org/10.4028/p-g4wbpz . 실제 설비에서는 승인된 안전 운전표 안에서만 진행한다.

- 대상: 동일 재료·윤활계의 별도 검증 Cu-ETP 배치. 개발/보정 배치와 다른 coil/lot ID; 생산용 breakdown 설비의 승인된 직경/속도에 맞게 아래 예시를 대체 가능하되 시험 전 봉인한다.
- 명목 입력 이력 예시: 8.0→7.0→6.1→5.3 mm, 각 다이 반각 6°(전체각 12°), 베어링 길이 $0.35d_1$; 최종 선속도 1 m/s를 기준으로 각 속도는 체적유량 보존으로 설정. 즉 $v_3=1$, $v_2=(5.3/6.1)^2$, $v_1=(5.3/7.0)^2$, $v_0=(5.3/8.0)^2$ m/s. 이 직경과 속도 조합의 검증된 안전 운전영역: **not found**; 해당 숫자는 입력 파일 형태를 명시하는 가상 설계이며 실기 설정 지시가 아니다.
- 시험 프로토콜: 정상 안정화 구간 확인 후, 사전에 정한 30 s 정상 구간을 기록하고, 장비의 승인 속도·장력 내에서 두 번째 속도/윤활 조건을 별도 시험으로 실시한다. 각 정상 구간마다 교정된 시간축으로 입출구 실측 직경, 실제 선속도, 다이 반력, 입출구 장력, 재료/윤활/다이/온도, 캡스턴 감김 및 RPM/토크, 유효 전력, 실제 통과 질량을 기록한다. 30 s는 여기의 제안값이며 정상상태를 자동 보증하지 않는다. 문헌 계측 예: https://doi.org/10.1007/s00170-021-08172-2 .
- 독립 물성: 검증 배치와 동일 사양에서 별도 시편의 인장시험/유동곡선, 밀도, 윤활별 독립 마찰시험 및 캡스턴 마찰시험. 검증 힘 채널은 봉인. 실측 장력을 입력으로 사용하는 1단계 검증과, 장력까지 예측하는 2단계 검증을 분리한다. 1단계는 장력 예측을 검증하지 않는다. https://www.iso.org/standard/78322.html ; https://doi.org/10.1016/S0043-1648(97)00080-X .
- 예측값: $F_{d,i}$ N, $F_{d,i}-F_{b,i}$ N, $P_{{\rm die,net},i}$ W, 각 패스 및 질량 전체의 $W_i$ J/kg 또는 kWh/t. 정해진 시간 구간의 평균 출구힘을 1차 검증량으로 사용한다. 다이 반력 센서밖에 없으면 1차 비교값을 반력으로 사전 변경하고 출구힘으로 이름만 바꾸지 않는다. 실제 전력 채널이 갖추어졌을 때만 $P_{\rm el}$을 추가 검증한다.
- 온도/직경은 독립 입력과 출력의 역할을 분리한다. 출구 실측 직경을 입력으로 사용한 힘 시험은 치수 예측 검증이 아니다. 목표 다이 치수만 제공하고 실제 직경을 가려 둔 별도 시험을 해야 출구 치수의 예측 검증이 된다.
- 블라인드: 별도 사람이 검증 힘/전력 채널을 유지하고 모델 담당자는 입력만 받아 예측 파일을 commit/hash로 봉인한다. 이후 관측 파일을 공개하고 미리 정한 스크립트로 오차를 산출한다. 결측과 비정상 구간 제외는 관측 힘의 크기를 보고 정하지 않는다.

### 6.5 오차 정의 및 결과 공개 전 합격선 결정

[제안] $N$은 사전 지정된 유효 패스×시험 구간 수이며, 샘플 수(수백 Hz)와 동일하지 않다. 각 $y_i$는 구간 평균 실측 힘(N), $\hat y_i$는 같은 경계의 예측 힘(N). 검증량이 에너지라면 같은 정의에 J/kg, 전력이면 W를 사용한다.

$$
e_i=\hat y_i-y_i,\quad
\operatorname{Bias}=\frac1N\sum e_i,\quad
\operatorname{MAE}=\frac1N\sum|e_i|,\quad
\operatorname{RMSE}=\sqrt{\frac1N\sum e_i^2}.
$$

$$
E_{{\rm rel},i}=100e_i/y_i,\qquad
\operatorname{MAPE}=\frac{100}{N}\sum_i|e_i/y_i|.
$$

후자의 분모가 0 또는 계측 해상도 수준이면 평가하지 않고 N 절대오차를 보고한다. 에너지 전체 상대오차는 $100(\sum_i\hat W_i-\sum_i W_i)/\sum_i W_i$로 정의하고 각 패스 MAE와 함께 보고해 양/음 오차 상쇄를 숨기지 않는다.

합격선의 설정 방법: (i) 모터 여유 및 경제 판단에서 허용되는 힘/전력 오차를 N 또는 W로 역산, (ii) 계측 불확도 및 입력 불확도 예산 확인, (iii) 물리오차 허용치와 상대·절대오차 정책을 사전 승인. 예를 들어 오직 공정 계획용 데모에서 $T_i=\max(100\ {\rm N},0.10F_{\rm scale,i})$를 후보로 사용할 수 있다. $F_{\rm scale,i}$는 시험 관측값이 아니라 사전 지정된 명목 하중이며, 100 N/10%는 본 보고서의 예시일 뿐 규격 또는 검증된 허용치가 아니다. 전기 에너지 허용치도 제품 단위 원가 오차 예산으로부터 별도 결정한다. 정격에 가까운 설비의 보호는 이 합격선 대신 설비 안전 요구와 별도 검증을 적용해야 한다. NASA-STD-7009B https://standards.nasa.gov/node/263 ; GUM https://doi.org/10.59161/JCGM100-2008E .

비교 불확도 $u_{\rm comp}^2=u_{\rm exp}^2+u_{\rm pred,input}^2+u_{\rm num}^2$는 서로 독립일 때의 예이다. 공통 교정 및 상관은 포함한다. 알려지지 않은 모델 구조 오차를 임의의 큰 불확도에 넣어 통과시키지 않는다. 승인한 포함인자에서 $U_{\rm comp}=k u_{\rm comp}$.

- PASS 후보: 모든 필수 관측에 $|e_i|+U_{{\rm comp},i}\le T_i$ 및 사전 정한 MAE/Bias, 장부 불변조건 만족.
- FAIL 후보: $|e_i|-U_{{\rm comp},i}>T_i$인 필수 관측 또는 보존·운전 제약 실패.
- 그 사이 또는 계측 불확도 미확인: INCONCLUSIVE. 검증 오차의 신뢰 수준을 다시 평가하되 허용오차를 결과에 맞춰 바꾸지 않는다.

이는 GUM의 불확도 평가에 기반한 보수적인 프로젝트 판정 제안이며, NASA나 ISO의 해당 공정 합격식을 인용하는 것이 아니다. 관련 권위 출처: https://doi.org/10.59161/JCGM100-2008E ; https://standards.nasa.gov/node/263 . 본 조사에서 사례 C의 신규 실측 결과, 사전 승인 합격선, 검증 결과는 **not found / 미실시**.

## 7. 이산시간 제조 시뮬레이터 구현 계약 (제안)

### 7.1 입력, 상태, 출력 스키마

| 구분 | 필드 | 단위/소유 |
|---|---|---|
| material lot | material_id, lot_id, density, flow_curve_id, initial_strain, temperature, surface_state | kg/m³, Pa 표, 무차원, K; 동일 소재 구간 |
| die | die_id, d_in, d_out_nominal, semi_angle_rad, bearing_length, actual_profile_id | m, rad; 다이 고정/마모 상태 |
| tribology | die_mu_model_id, lubricant_id, temperature, validity_domain, calibration_data_ids, capstan_mu_id | 무차원 또는 Pa의 마찰법칙 구분 |
| mechanical boundary | inlet_tension_N, outlet_speed_m_s, capstan_wrap_rad, capstan_rpm, motor_mode | N, m/s, rad, rpm; 다이-경간 결합 |
| workpiece state | mass_kg, current_area_m2, length_m, cumulative_strain, material_temperature_K, work_history | 물질 상태 및 시간 |
| prediction output | ideal_work_J, redundant_work_J, friction_work_J, back_power_W, pull_power_W, net_die_work_J, shaft_power_W, electrical_energy_J | 경계별 장부, 단위 필수 |
| verdict | in_domain, calibrated, independently_validated, uncertainties, flags, model_version | 조건 및 근거 추적 |

스키마는 본 보고서의 선택이며 문헌의 표준 스키마는 아니다. 설계 근거 https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.1016/j.heliyon.2024.e39867 ; https://standards.nasa.gov/node/263 .

### 7.2 한 시간스텝 계산 절차

1. 시간스텝과 작업물 질량/유량, 다이 실제 형상, 속도 및 장력의 측정/설정 값을 가져온다. 통과하지 않은 작업물의 변형일을 부과하지 않는다.
2. 면적 감소율과 진변형률을 계산하고 재료/윤활 모델의 보정 영역을 확인한다. 영역 밖은 별도 표시한다.
3. 독립 유동응력 곡선으로 이상일을 계산한다. 선택 모델(M0, M0-L, M1 또는 M2) 하나로 출구 힘과 순기계일을 계산한다.
4. 출구 응력과 항복응력, 모터·다이·장력의 설비 허용치를 비교하고 중단/경고를 결정한다. 미확인 값으로 안전 인증하지 않는다.
5. 통과 체적은 공급·이송·실제 속도·남은 질량으로 제한한다. 공정 중인 물질과 완료된 구간을 나누고 질량·길이·누적변형률 및 일 장부를 갱신한다. 연속 라인에서 선속도와 통과 유량은 연결 조건으로 함께 풀어야 한다.
6. 캡스턴/구동 전력은 별도 장부에 기록한다. 시간 평균 전력 곱하기 실제 작동 시간으로 에너지 적분. 대기/윤활/냉각 전력은 구동 중 변형일과 분리한다.
7. 작업물 이동과 물질 상태 저장/복원 시 가공경화, 장력 상태, 열 상태, 시간, 다이 마모 이력을 함께 저장한다. 재시작할 때 같은 재료 구간에 일을 중복 부과하지 않는다.

검증용 불변조건: $\Delta m_{\rm in}-\Delta m_{\rm out}=\Delta m_{\rm buffer}$; 정상 무재고 경계에서 $A_0v_0=A_1v_1$; $P_{\rm die,net}=P_{\rm pull}-P_{\rm back}$; 이상 극한 $\sigma_d=\sigma_b+w_{\rm id}$ (잉여·마찰 없는 별도 이상 모드); 정지 $Q_V=0$이면 변형일 0(보조/대기 전력은 별도). 모델 검증 구조의 근거: https://standards.nasa.gov/node/263 ; 물질/힘/일 경계의 근거 https://doi.org/10.3390/machines11020252 ; https://doi.org/10.4028/p-g4wbpz . 이 절차와 상태 설계는 프로젝트 적용 제안이며 직접 출판된 구현 계약이 아니다.

### 7.3 도입 단계

- Phase 0: M0와 M0-L 구현 및 단위/극한/공개 표 재현. 실제 장력 0을 확인하지 않은 설비는 M0의 확정 예측 불가로 표시.
- Phase 1: 재료별 독립 $\bar Y$와 $\mu$ 측정, 실측 $\sigma_b$를 경계로 하는 M1 또는 M2 비교, 홀더 반력과 출구 인발력 구별. 블라인드 힘 검증.
- Phase 2: 캡스턴 장력 동역학, 속도 의존 윤활, 열·회복, 구동 효율 및 실제 전기 전력 검증. 별도 검증 영역 확장.
- Phase 3: 실제 운전 레버(속도, 윤활, 장력, 다이 설계)와 에너지/품질/비용의 최적화. 힘 모델의 적합 영역에서만 권고, 안전/결함 한계의 별도 확인.

## 8. 남은 증거 공백과 의사결정 사항

1. 산업 Cu rod breakdown에서 독립 마찰·패스별 인발력·입출구 장력·속도·모터 유효 전력이 동기 취득된 공개 원시 파일: **not found**.
2. 고전 Siebel/Avitzur 원 논문의 모든 수치 표 및 전체 실험 조건을 공개 원문으로 대조: **not found**. 후속 공개 논문에 재현된 식을 명시적으로 채택했다.
3. 각 연구의 완전한 측정 불확도 예산 및 로드셀/전력계 교정 성적서: **not found**. Larsson의 센서 사양과 Ni의 분산을 보유하나 확장불확도로 대체할 수 없음.
4. 범용 구리/알루미늄/강/ZnAl에서 동일 계수, 동일 허용오차, 동일 최대 면적감소율이 성립한다는 검증: **not found**.
5. 본 보고서의 M1 합성식·탄성 경간 ODE·모터 효율 장부·실제 시간스텝 구현을 신규 생산 데이터에서 독립 검증: **not found / 미실시**.
6. 저자가 명시하지 않은 디폴트 의사결정: 기본은 축대칭 냉간 정상 모델, 단면적 보존, 다이-캡스턴-전기 경계를 분리했다. 공개 표 재현은 강선과 니켈을 우선했다. 사례 C 숫자와 허용오차 후보는 예시 제안이며 현장 승인 전 사용하지 않는다. 이번 조사에서 별도 GitHub 코드 구현이나 실기 시험을 하지 않았다.
7. 원문 접근 장애: Springer의 2022 논문과 두 대학 저장소 PDF 텍스트 등은 직접 열었고, MDPI/PMC 일부는 검색 색인 원문으로 표/본문을 확인했다. PDF 페이지 스크린샷 실패, 유료 원문·원시 파일 부재 때문에 계측 정보 및 일부 그림 수치는 독립 재확인 필요.

## 9. 최종 권고–근거 URL 매핑

| 권고 ID | 적용 권고 | 근거 출처 URL (직접 기재) | 상태 |
|---|---|---|---|
| M122-R01 | 다이당 원형 단면·진변형률·질량/길이/유량 보존 | https://doi.org/10.31399/asm.hb.v14a.a0004008 ; https://doi.org/10.3390/machines11020252 ; https://doi.org/10.4028/p-g4wbpz | 확립된 정의/가정 내 보존 |
| M122-R02 | 다이 반각과 실제 베어링 길이 실측, 전체각 변환 및 형상계수 정의 통일 | https://doi.org/10.1007/s00170-021-08172-2 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ ; https://doi.org/10.1016/B978-0-12-802650-2.00004-2 | 관행/계측 |
| M122-R03 | 독립 재료 곡선 적분으로 이상일과 패스 평균 유동응력 계산 | https://www.iso.org/standard/78322.html ; https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.1016/j.heliyon.2024.e39867 | 관행, 재료별 검증 |
| M122-R04 | M0 Siebel 3항을 기준 모델, M0-L은 강선 조건의 베어링 보정 후보로 구현 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ ; https://doi.org/10.1016/j.matdes.2008.12.006 | 조건부 |
| M122-R05 | 마찰계수와 전단마찰계수 분리, 독립 보정 및 속도/온도/윤활별 범위 | https://doi.org/10.1243/PIME_PROC_1955_169_070_02 ; https://doi.org/10.1016/S0043-1648(97)00080-X ; https://doi.org/10.1016/j.wear.2011.05.029 ; https://doi.org/10.1007/s00170-021-08172-2 | 독립 시험 우선 |
| M122-R06 | 역장력 있는 경우 M1 slab 비교 및 Avitzur M2, 장력의 압력/마찰 결합 고려 | https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.1016/0020-7357(82)90026-9 ; https://doi.org/10.1016/B978-0-12-802650-2.00005-4 | M1 합성은 신규 제안, M2 문헌식 |
| M122-R07 | 캡스턴 마찰 별도, 감김 및 슬립/장력 경계; 출구 항복 대비 장력 감시 | https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.1016/S0924-0136(98)00116-2 | 조건부, 동특성 미검증 |
| M122-R08 | 순다이 기계일과 캡스턴 축전력 및 전기 유틸리티 장부 분리 | https://doi.org/10.1016/j.matdes.2008.12.006 ; https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.3390/ma16051940 | 보존식+구동 모델 제안 |
| M122-R09 | Ni Table 5, 강선 Table 5, ZnAl Table 13을 공개 힘 재현 데이터로 등록 | https://www.mdpi.com/2075-1702/11/2/252 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ ; https://helvia.uco.es/xmlui/bitstream/handle/10396/35695/1-s2.0-S1755581726000350-main.pdf?isAllowed=y&sequence=1 | 표 확보, 원시 및 완전 불확도 not found |
| M122-R10 | 모터 측정은 Suliga Fig.10–11 위치를 참조하고 새 전력계 실측 확보 | https://doi.org/10.3390/ma16051940 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10004244/ | 패스별 직접 kW·교정 not found |
| M122-R11 | 각도/베어링/재료/열 및 윤활 영역 제한, 내부 결함 별도 모델 | https://doi.org/10.1016/j.jmapro.2024.06.061 ; https://doi.org/10.1016/j.matdes.2011.04.010 ; https://doi.org/10.1016/j.cirpj.2026.02.014 ; https://doi.org/10.1016/j.heliyon.2024.e39867 | 근사 한계, 범용 숫자 없음 |
| M122-R12 | 계측 불확도와 공정 분산/모델 오차 구분, 교정 및 공분산 전파 | https://www.nist.gov/programs-projects/calibration-force-transducers ; https://store.astm.org/standards/e4 ; https://doi.org/10.59161/JCGM100-2008E | 권위 지침 기반 |
| M122-R13 | 보정 배치와 신규 검증 배치 분리, 허용오차 사전 승인, 예측 해시 봉인, 독립 결과 확인 | https://standards.nasa.gov/node/263 ; https://ntrs.nasa.gov/api/citations/20260001729/downloads/NASA-TM-20260001729.pdf ; https://doi.org/10.59161/JCGM100-2008E | 검증 설계, 신규 시험 미실시 |
| M122-R14 | 이산시간 통과 체적/에너지/상태 저장, 경계별 보존 테스트 및 미검증 범위 표시 | https://doi.org/10.3390/machines11020252 ; https://doi.org/10.4028/p-g4wbpz ; https://standards.nasa.gov/node/263 | 구현 계약 제안 |
