---
id: M109-webgpt
question_id: M109
domain: manufacturing-processes
source: webgpt
title: 4단 압연의 패스별 하중과 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — FOUR_HIGH_ROLLING 행의 공정 모델·실측 연결 한계
---
# M109 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M109 연구 보고서 — 다단 스트립 압연의 두께·압연 하중·패스 간 온도 변화 축약 모델

- 조사 기준일: 2026-11-28
- 대상: 이산시간 제조 시뮬레이터의 금속 평판 압연 공정 어댑터
- 조사 방법: 일반 채팅에서 웹 검색, 원 논문·저자 공개본·학술 저장소·표준기관 자료 확인. Deep Research 미사용.
- 증거 표기: **[확립]** 물리법칙 또는 가정이 명시된 이론, **[관행]** 산업/연구 적용 사례가 있는 모델 또는 계측 방식, **[조건부/논쟁]** 적용 조건 또는 추정법에 민감하거나 상충하는 결과, **[제안]** 이번 조사에서 설계한 구현·시험 규칙. **not found**는 이번에 요청한 수준의 공개 증거를 확인하지 못했다는 뜻이며, 그러한 자료가 세상에 없다는 뜻은 아니다.

## 0. 결론 및 채택 판정

**1차 채택 권고: 압연기 스프링 방정식(gaugemeter) + Sims 평면변형 하중식 + Hitchcock 유효 롤 반경 + 소재별 열간 평균 유동응력(MFS) + 패스 간 열수지.** 마찰·윤활을 독립적으로 바꾸는 레버가 중요하면 Sims의 압력계수를 임의 보정하는 대신, 마찰계수가 명시적으로 들어가는 양쪽 경계 적분형 슬래브 모델을 별도 모드로 구현한다. 두께와 하중은 같은 비선형 방정식의 해여야 하며, 지정 갭을 실제 출측 두께로 간주하면 안 된다.

이 구조는 산업용 압연기 축약 모델의 선행 사례와 부합한다. 근거: R. B. Sims (1954), Proceedings of the Institution of Mechanical Engineers 168, 191–200, https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; K. Prinz, A. Steinboeck, M. Müller, A. Ettl, F. Schausberger, A. Kugi (2019), Journal of Manufacturing Science and Engineering 141, 071005, https://doi.org/10.1115/1.4043575 , 저자 공개본 https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf ; Gaber, Elnaggar, Abdel Fattah (2022), Journal of Engineering and Applied Science 69, 100, https://doi.org/10.1186/s44147-022-00145-w ; R. Colás (1995), Modelling and Simulation in Materials Science and Engineering 3, 437–453, https://doi.org/10.1088/0965-0393/3/4/002 .

| 기능 | 판정 | 근거와 제한 |
|---|---|---|
| 패스별 대표 두께와 총 분리력 | 조건부 채택 | 위의 Prinz/Sims/Gaber 구조. 갭·강성·유동응력에 대한 독립 계측 필요 |
| 마찰이 변화할 때의 하중·슬립 | 조건부 채택 | Orowan 계열의 경계 마찰 모델; 마찰계수는 재료 상수가 아님. https://doi.org/10.1243/PIME_PROC_1943_150_025_02 ; https://doi.org/10.1016/S0924-0136(98)00392-6 |
| 패스 간 평균 온도 | 조건부 채택 | 열수지. 분무·롤 접촉은 개별 경계계수 필요. https://doi.org/10.1088/0965-0393/3/4/002 ; https://doi.org/10.1016/j.applthermaleng.2007.03.009 |
| 크라운, 폭 퍼짐, 잔류응력, 좌굴·파단 | 축약 모델의 출력으로 승인하지 않음 | 폭 방향 유동·롤 스택 변형 및 응력 완화가 필요한 별도 모델. https://doi.org/10.3390/met10111417 ; https://doi.org/10.1016/j.jmatprotec.2020.116838 |
| 검증 완료 여부 | 미완료 | 산업 실측 하중·두께 표는 확보했으나 동일 패스의 독립 입력·계측 불확도·미사용 검증 세트가 모두 갖춰진 공개 기록: **not found** |

[제안] 채택은 구현 후보 채택이지 물리 정확도 승인이나 실제 설비 제어 허가가 아니다. 특히 배터리 전극 캘린더링, 냉간 포일, 고무 코팅 닙, 분말 압밀은 이 모델의 계수를 그대로 공유하지 않는다. 이 조사에서 독립 검증된 범위는 아직 없으며, 일반 금속 열간 스트립을 1차 대상으로 제한한다.

## 1. 공정 경계와 관측량 (질문 a)

### 1.1 범위, 가정 및 상태 전달

[제안] 한 패스의 경계는 소재의 입측 기준 위치에서 작업롤 접촉부를 지나 압연력에서 해방된 출측 기준 위치까지이다. 다음 패스까지 공랭·분무·접촉·이송을 별도 열/이송 구간으로 둔다. 연속 압연기의 경우 같은 소재 좌표의 구간을 스탠드별로 추적한다. 역전 압연기는 스탠드가 동일하더라도 패스 번호와 진행 방향을 새로 부여한다. 프로젝트의 공통 물리 엔진 설계(내부 자료 02-COMMON-ENGINE-BRIEF.md: 물리 시간·단위·상태 소유권·복원·검증)와 연결하기 위한 선택이다. 내부 자료는 공개 실험 근거가 아니다.

기본 가정은 대칭 작업롤, 양쪽 롤 속도 동일, 폭에 비해 두께가 작고 폭 변화가 작음, 정상부의 준정상 소성유동, 고체 상태, 밀도 변화 및 산화 손실 무시(별도 계량 시 보정), 인장력은 평균 종방향 응력으로 처리, 평균 온도·평균 유동응력 사용이다. 평면변형 근사는 크라운 또는 잔류응력의 예측에는 충분하지 않다는 실제 산업 실험과 수치해석의 비교가 있다. Chihuan Yao, Anrui He, Jian Shao, Jianwei Zhao, Guanyu Zhou, Hui Li, Yi Qiang (2020), Metals 10, 1417, §2.1·§4·§5, https://doi.org/10.3390/met10111417 ; Jianwei Zhao et al. (2021), Journal of Materials Processing Technology 288, 116838, https://doi.org/10.1016/j.jmatprotec.2020.116838 .

[제안] 소재 구간 상태를 $X=(m,\ell,w,h,T,a,\mathrm{grade},\mathrm{segmentID},t)$로 저장한다. $m$ 질량[kg], $\ell$ 길이[m], $w$ 폭[m], $h$ 전 두께[m], $T$ 대표 절대온도[K], $a$ 미회복 등가변형률(선택)[1], grade 강종/로트 식별자, $t$ 물리 시간[s]. 설비에는 롤 반경, 갭 영점, 강성, 구동 속도, 냉각기 및 센서 교정 이력을 별도로 저장한다. 구간별 상태는 각 패스에서 한 번만 갱신하고, 패스 간 이송에서는 실제 통과시간에 맞춰 온도를 갱신한다. 전체 제조 게임의 이벤트 시간 간격을 롤 접촉시간으로 사용하지 않는다.

### 1.2 측정 계약

모든 물리식의 내부 단위는 SI로 통일한다. 아래 계측 항목과 센서 배치는 [제안]이며, 산업·실험실 사용 근거는 각 행에 제시한다. 센서의 제품 명목 사양과 특정 실험의 교정 불확도는 다르다.

| 변수 | 기호·단위 | 측정/저장 정의 | 자료 근거 및 불확도 |
|---|---|---|---|
| 입측 두께 | $H_i$ [m], 원자료 mm | 패스 직전 같은 소재 좌표의 두께. X선 두께계, 또는 정지·냉각한 시편의 교정된 접촉/초음파 계측. 냉간 측정이면 온도 기준 명시 | 산업 패스의 정지 후 초음파 계측 사례 Yao et al. §4, https://doi.org/10.3390/met10111417 ; 해당 온라인 X선 교정 성적서 **not found** |
| 출측 두께 | $h_i$ [m] | 언로딩 후 측정 위치, 중심/폭 평균을 명시. 타깃 두께와 실측 두께를 분리 | 같은 논문 Fig.10·§4; Zhao et al. Table 1, https://doi.org/10.1016/j.jmatprotec.2020.116838 |
| 무부하 환산 갭/구동 위치 | $S_i$ [m] | HGC 위치 센서, 무부하 영점 및 강성시험 기준. 명령값 $S_{\rm cmd}$와 실제 위치를 다른 채널로 보관. 하중 아래 실제 롤 닙과 구별 | Prinz et al. Eq. (1), https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf ; 공개 패스별 무부하 갭 교정 이력 **not found** |
| 총 압연 분리력 | $F_i$ [N] | 양측 로드셀 반력 합. 기계 영점, 롤 굽힘력 오프셋, 샘플링·평균 구간 명시. 롤 두 개의 힘을 두 번 더하지 않음 | Munther (1997), PhD, University of Waterloo, Ch.4, https://uwspace.uwaterloo.ca/items/b8d3ab91-eed6-43d6-8722-045e38982d6f/full ; 해당 실험 압연 로드셀의 확장불확도 **not found** |
| 소재 속도 | $v_{\rm in},v_{\rm out}$ [m/s] | 실제 표면 속도(레이저 속도계/독립 계측 권고)와 계산값 구분. 측정 위치·거리·시각 저장 | Prinz et al., https://doi.org/10.1115/1.4043575 ; Munther Ch.4, 위 링크 |
| 롤 속도 및 반경 | $n$ [rpm], $R$ [m] | 엔코더 rpm과 연삭 후 작업롤 실측 반경으로 주변속도 계산. 유효 반경과 구분 | Prinz et al. §2, 위 공개본; Zhao et al. Table 1, 위 DOI |
| 입·출측 종방향 장력 | $\sigma_{\rm in},\sigma_{\rm out}$ [Pa] | 양의 인장 응력. 로퍼 추정값과 실제 장력 계측을 구분; 인장력[N]은 해당 단면적[m²]으로 나눔 | Gaber et al. 장력/로퍼 방정식, https://doi.org/10.1186/s44147-022-00145-w |
| 입·출측 온도 | $T_{\rm in},T_{\rm out}$ [K] | 방사율과 표면 상태가 명시된 적외선 온도계, 실험실 열전대. 표면 온도와 두께 평균 온도를 구분 | Colás (1995), https://doi.org/10.1088/0965-0393/3/4/002 ; Zambrano et al. (2003), https://www.jstage.jst.go.jp/article/isijinternational1989/43/7/43_7_1030/_article |
| 열간 유동응력 | $\sigma_{\rm eq}(\varepsilon,\dot\varepsilon,T,\mathrm{grade},a)$ [Pa] | 압연 하중에서 역산한 값과 별개로 재료 시험에서 확보 | ASTM E209, https://store.astm.org/standards/e209 ; Rao, Prasad, Hawbolt (1996), https://doi.org/10.1016/0924-0136(95)01902-2 ; 공개 압축 데이터 https://data.mendeley.com/datasets/xm85449wg5/1 |
| 냉각/유틸리티 | $\dot V_w$ [m³/s], $T_w$ [K], $p_w$ [Pa], $P_{\rm el}$ [W], $M_j$ [N·m] | 실제 분무 유량·압력·온도, 상하 분배, 접촉·분무 시간, 모터 전력과 토크. 밸브 명령과 실제 유량 분리 | Hadala et al. (2019), https://doi.org/10.1016/j.ijthermalsci.2018.10.026 ; Panjkovic (2007), https://doi.org/10.1016/j.applthermaleng.2007.03.009 |

[제안] 동일 소재 구간의 패스 진입·이탈 시각을 매칭한다. 센서별 시간 지연은 센서 위치와 실제 선속도에서 계산하고, 교정 원장에는 분해능, 반복성, 편향, 온도 영향, 샘플링 주기, 동기 오차, 포화 범위 및 합성 표준불확도를 별도 열로 둔다. 근거: NIST Technical Note 1297, §5–6, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty 및 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

### 1.3 질량·변형률·속도 정의

[확립, 위 가정 아래] 질량유량과 체적유량 보존:

$$
\dot m=\rho wHv_{\rm in}=\rho whv_{\rm out},\qquad
m=\rho wh\ell .
$$

폭이 변하면 각각 $w_{\rm in},w_{\rm out}$를 넣는다. 일정 폭·밀도에서는 $v_{\rm out}/v_{\rm in}=H/h$, $\ell_{\rm out}/\ell_{\rm in}=H/h$. 기준 체적 보존의 근거는 Zhao et al. §2.1 Eq.(1), https://doi.org/10.1016/j.jmatprotec.2020.116838 ; 연속 스탠드 질량흐름 및 장력 모델 Gaber et al., https://doi.org/10.1186/s44147-022-00145-w .

[확립, 정의와 평면변형 운동학]

$$
\Delta h=H-h,\quad r=\frac{H-h}{H},\quad
\varepsilon_h=\ln(H/h),\quad
\Delta\varepsilon_{\rm eq}=\frac{2}{\sqrt3}\ln(H/h).
$$

$\Delta h$ [m]는 압하량, $r$ [1]은 입측 전 두께를 분모로 하는 압하율(백분율은 $100r$), $\varepsilon_h$는 두께 로그 변형률의 크기, $\Delta\varepsilon_{\rm eq}$는 비압축성 von Mises 평면변형 등가변형률(주변형률 $\varepsilon_h,0,-\varepsilon_h$에서 유도). 실제 유동응력 식의 strain이 두께 로그 변형률인지 등가변형률인지 확인하여 변환한다. 기하학의 원호 근사 및 평면변형 응력 모델: Sims (1954), 위 DOI; Yao et al. (2020), Appendix A, https://doi.org/10.3390/met10111417 .

$$
v_R=\frac{2\pi R n}{60},\quad s_f=\frac{v_{\rm out}-v_R}{v_R},\quad
v_{\rm out}=(1+s_f)v_R .
$$

$n$ [rpm], $v_R$ [m/s]는 명목 작업롤 주변속도, $s_f$ [1]은 롤 속도를 분모로 한 선진율. 계산에 사용한 반경과 속도계 위치를 기록한다. 근거: Prinz et al. §2, https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf ; Munther (1997) Ch.4·6, https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/625f4a82-fdd0-4dac-acce-c5785bb43bb3/content .

## 2. 힘·두께·롤 편평화의 연성식 (질문 b)

### 2.1 표준적 이론 계보

| 문헌 | 확인 내용 | 적용에 대한 해석 |
|---|---|---|
| E. Orowan (1943), Proceedings of the Institution of Mechanical Engineers 150, The Calculation of Roll Pressure in Hot and Cold Flat Rolling, https://doi.org/10.1243/PIME_PROC_1943_150_025_02 | 응력평형과 마찰·재료 흐름응력에 의한 압력 계산 | 마찰 변화가 중요한 경우의 이론 기반; 원문 전문 접근은 제한되어 초록 및 후속 원문으로 교차확인 |
| R. B. Sims (1954), Proceedings of the Institution of Mechanical Engineers 168, 191–200, https://doi.org/10.1243/PIME_PROC_1954_168_023_02 | Orowan 계열의 열간 압연 단순화; 하중 및 토크 예측 | 고착마찰 기반 하중식. 마찰계수 독립 변화용 식이 아님 |
| Hitchcock (1935), ASME 연구보고서 Roll Neck Bearings | 원형 유효 반경 모델의 원전 | 원 보고서 원문 직접 확보 **not found**. Bland (1950), https://doi.org/10.1243/PIME_PROC_1950_163_018_02 ; Prinz et al. (2019), https://doi.org/10.1115/1.4043575 에서 전승식을 확인 |
| Prinz et al. (2019), J. Manufacturing Science and Engineering 141, 071005, https://doi.org/10.1115/1.4043575 | 산업용 두께·하중·롤 변형 연성 모델과 피드포워드 | 구현의 주 참조 |
| Gaber et al. (2022), Journal of Engineering and Applied Science 69, 100, https://doi.org/10.1186/s44147-022-00145-w | 하중·장력·스탠드 스프링·동역학의 식 | 공개 수식 구현 교차 확인 |
| Ling Li, Ryo Matsumoto, Hiroshi Utsunomiya (2018), ISIJ International 58, 714–720, https://www.jstage.jst.go.jp/article/isijinternational/58/4/58_ISIJINT-2017-623/_html/-char/en | 롤 접촉 형상 직접 비교 실험 | 원형 Hitchcock 근사의 실패 사례. 냉간 조건이므로 열간의 수치 한계로 전용 금지 |

이들 논문은 모델의 표준적 문헌이지 법적 의미의 압연기 정확도 인증 표준은 아니다. 이 조사의 요구를 모두 규정한 ISO/ASTM 단일 표준: **not found**. 재료 압축시험 표준 참고는 ASTM E209, https://store.astm.org/standards/e209 이다.

### 2.2 압연기 스프링 및 실제 두께

[확립/관행, 선형화 범위] 힘이 증가하면 갭이 열리는 유효 강성 모델:

$$
h=S+\frac{F}{M},
\qquad
h-h_*=(S-S_*)+\frac{F-F_*}{M}.
$$

$h,S,h_*,S_*$ [m], $F,F_*$ [N], $M$ [N/m] 유효 스탠드 강성. 별표는 독립 교정 기준점. $S$는 실제 구동 위치를 갭 좌표로 환산한 값이고, 영점이 확정된 경우에만 첫 식을 사용한다. $M=dF/dh_{\rm elastic}$는 하중–탄성 변위 관계의 기울기. 위치 센서 방향에 따라 원 문헌의 부호가 반대로 나타날 수 있다. Prinz et al. Eq.(1)의 변화량 관계와 Gaber et al. Eq.(29)의 gaugemeter 참조: https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf ; https://doi.org/10.1186/s44147-022-00145-w . 실측 강성에 따른 수정 gaugemeter 논의: Moon & Yi (1997), Journal of Materials Processing Technology 70, 194–197, https://doi.org/10.1016/S0924-0136(97)02917-8 .

[제안] 구동 지연을 넣을 경우 별도 상태로
$$
\dot S=(S_{\rm cmd}-S)/\tau_{\rm HGC}
$$
를 사용하되, 시간상수 $\tau_{\rm HGC}$ [s]는 위치 스텝시험에서 측정한다. 특정 산업 설비의 독립 공개 $\tau_{\rm HGC}$ 범위 **not found**. 근거로 사용할 수 있는 1차 구동 모델은 Gaber et al. Eq.(35), 위 DOI. 속도 제한, 포화, 기계적 백래시가 크면 선형 모델을 벗어난 것으로 표시한다.

### 2.3 Hitchcock 롤 편평화

[관행/조건부] 탄성적으로 편평화된 접촉부를 큰 반경의 원호로 근사한다.

$$
R'=R\left(1+\frac{16(1-\nu_R^2)}{\pi E_R}\frac{F}{w\Delta h}\right).
$$

$R'$ [m] 유효 접촉 반경, $R$ [m] 무부하 작업롤 반경, $\nu_R$ [1] 롤 포아송비, $E_R$ [Pa] 롤 탄성계수, $w$ [m] 유효 폭. $F/w$ [N/m]은 폭 단위당 분리력이며 $\Delta h$ [m]은 압하량. 괄호는 무차원이다. 이 식은 Prinz et al. (2019) §2의 roll flattening 식과 동형이다. https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf ; Li et al. (2018), https://doi.org/10.2355/isijinternational.ISIJINT-2017-623 .

원호의 투영 접촉 길이:
$$
L_{\rm circ}=\sqrt{R'\Delta h-\Delta h^2/4},\qquad
L\simeq\sqrt{R'\Delta h}\quad(\Delta h/R'\ll1).
$$
이는 전체 두께 압하량이 양쪽 롤에 절반씩 배분된 원호 기하에서 유도된다. $L$ [m]는 한 롤의 투영 접촉 길이이며 접촉 면적 근사는 $wL$ [m²]. 근거: Prinz et al.의 원호 단면 및 Gaber et al.의 하중식, 위 URL.

[조건부] $R'$는 접촉 길이·압력 계산에 쓰며, 무부하 위치가 하중 아래 열리는 현상을 나타내는 $F/M$과 같은 물리량이 아니다. 그러나 스탠드 강성 및 별도 롤 변위 모델이 동일 변위를 중복 포함하지 않도록 교정 경계를 정의해야 한다. 별도로 편평화 변위를 갭에 한 번 더 더하는 것은 금지한다. Li 등의 실험은 원호 가정 자체가 크게 벗어날 수 있음을 보여 준다(§4).

### 2.4 Sims 하중식 — 기본 모드

[관행] $F=wL\bar p$로 총 분리력을 계산하며, Sims 계열에서는 $\bar p$를 평균 평면변형 유동응력과 기하학적 압력계수로 표현한다. 아래는 Gaber et al. (2022) Eq.(21)–(28)에 있는 형식을 전 두께와 일관된 기호로 재작성한 것이다. 원래 Sims(1954)는 완전소성·고착 조건을 중심으로 유도했다. 출처 https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; https://doi.org/10.1186/s44147-022-00145-w .

$$
\kappa=\frac{2}{\sqrt3}\bar\sigma_{\rm eq},\qquad
F_{\rm Sims}=wL\left[\kappa Q_p-\frac{\sigma_{\rm in}+\sigma_{\rm out}}2\right].
$$

$\bar\sigma_{\rm eq}$ [Pa] von Mises 등가 평균 유동응력, $\kappa$ [Pa] 평면변형의 응력차, $Q_p$ [1] 압력계수. 문헌 입력이 이미 plane-strain deformation resistance이면 $2/\sqrt3$를 다시 곱하지 않는다. 위 장력 평균항은 해당 단순화에서의 공학적 근사이며 큰 장력·중립점 이동을 정확히 표현하는 일반식은 아니다.

압력계수의 한 구현:

$$
a_g=\sqrt{(1-r)/r},\quad b_g=\sqrt{R'/h},
$$
$$
\phi_n=\frac1{b_g}\tan\left[
\frac{\pi}{8b_g}\ln(1-r)+\frac12\tan^{-1}\sqrt{\frac{r}{1-r}}
\right],\qquad Y=h+R'\phi_n^2,
$$
$$
Q_p=\frac{\pi}{2}a_g\tan^{-1}\sqrt{\frac{r}{1-r}}
-\frac{\pi}{4}
-a_g b_g\ln(Y/h)
+\frac12a_g b_g\ln\left(\frac1{1-r}\right).
$$

$a_g,b_g,Q_p$는 무차원, $\phi_n$는 중립각[rad], $Y$ [m]는 근사 중립점에서의 전 두께. $\ln$은 자연로그. 원호의 소각도 근사와 양의 압하 조건 $0<r<1$에서 사용한다. 참조: Gaber et al. (2022) Eq.(23)–(28), https://link.springer.com/article/10.1186/s44147-022-00145-w ; Yao et al. (2020) Appendix A에서 중립각의 동형 표현, https://doi.org/10.3390/met10111417 .

[제안] 구현 시 이 식의 기하학과 극한값을 단위시험하고, 타 출처의 $Q_p$ 근사식을 다른 유동응력 convention과 혼합하지 않는다. $r$가 0에 접근하면 소성압연 근사의 특이성이 나타나므로 유효 접촉/탄성 모델을 사용하거나 상태를 unsupported로 표시한다. 음의 압력·하중을 0으로 잘라 정상 결과로 저장하지 않는다. 정확한 무압하 전이 수치 기준 **not found**.

### 2.5 마찰을 명시적으로 바꿀 경우 — 슬래브 적분 모드

[확립/조건부] 접촉부 마찰은 압력에 비례하는 미끄럼과 소재 전단강도 한계의 고착을 구분한다. Orowan (1943), https://doi.org/10.1243/PIME_PROC_1943_150_025_02 ; Vode et al. (2023), Materials 16, 2787, https://doi.org/10.3390/ma16072787 ; Yao et al. (2020), §2.2, https://doi.org/10.3390/met10111417 .

[제안: 위 이론에서 유도한 1차원 축약 구현식, 원 Orowan의 모든 항을 재현한 것은 아님] 출구를 $x=0$, 입구를 $x=L$로 정하고 소재는 $-x$ 방향으로 움직인다. $h(x)=h+x^2/R'$는 전 두께, $p(x)$ [Pa]는 압축 접촉압력, $q_x$ [Pa]는 종방향 압축응력(인장은 음), $k=\bar\sigma_{\rm eq}/\sqrt3$ [Pa]는 전단 유동응력, $\kappa=2k$. 마찰전단 크기 $\tau=\min(\mu p,k)$ [Pa], $\mu$ [1]는 유효 Coulomb 마찰계수.

$$
p-q_x=\kappa,\qquad
\frac{d(q_x h)}{dx}=p\frac{dh}{dx}\pm2\tau .
$$

균일한 $\kappa$의 경우:
$$
\frac{dp}{dx}=\kappa\frac{h'}h\pm\frac{2\min(\mu p,k)}h .
$$
출구 측에는 플러스, 입구 측에는 마이너스(각 구간의 소재에 작용하는 마찰 방향을 반영). 각각 $p(0)=\kappa-\sigma_{\rm out}$와 $p(L)=\kappa-\sigma_{\rm in}$ 경계에서 적분하여 $p$가 만나는 중립점 $x_n$을 찾는다. $h'=dh/dx$ [1]. 압력과 마찰의 부호·롤 기하를 고정한 단순화이므로 큰 각도, 두께 방향 응력 변화, $x$에 따라 급격히 변하는 $\kappa$에는 원식을 확장해야 한다.

$$
F_{\rm slab}=w\int_0^L p(x)\,dx,\qquad
s_f\simeq h(x_n)/h-1
$$
두 번째는 일정 폭, 작은 중립각에서 질량보존과 롤/소재의 중립점 속도 일치를 이용한 축약식이다. 중립점이 유효 범위에서 존재하지 않거나 경계 압력이 음이면 적분 결과를 물리적으로 승인하지 않는다. 장력 없는 강체 롤의 초기 물림에 대한 정적 Coulomb 힘평형에서 $\tan\alpha\le\mu$를 얻으며, 작은 각도에서는 $\Delta h\lesssim R\mu^2$이다. 여기서 $\alpha$는 입측 물림각. 이는 기하학적 선별조건이지 장력·동마찰·고착을 포함한 일반적 물림 한계가 아니다. 마찰력과 물림 기하의 기반: Orowan(1943) 및 Yao et al. §2.2 위 URL.

Sims 모드와 슬래브 모드는 대체 관계다. Sims 압력계수에 $\mu$를 임의로 곱하지 않는다. 전체 sliding/sticking 계측값이나 슬립이 없으면 마찰계수와 유동응력의 동시 역산이 식별 불량이 될 수 있다. Munther & Lenard (1999)는 하중·토크·선진율을 함께 맞추어 마찰을 추정했다. https://doi.org/10.1016/S0924-0136(98)00392-6 .

### 2.6 연립 해법과 패스 갱신

[제안] 패스당 미지수 $h,F,R'$와 선택적 $s_f$를 풀기 위해 다음 잔차를 둔다.

$$
g_1=h-S-F/M,\quad
g_2=F-F_{\rm model}(H,h,T,w,v,\sigma_{\rm in},\sigma_{\rm out},R',\mu),\quad
g_3=R'-R\left(1+\frac{16(1-\nu_R^2)}{\pi E_R}\frac{F}{w(H-h)}\right).
$$

비선형 해는 물리적 구간 $0<h<H,\ F>0,\ R'\ge R$에서 구한다. 힘과 길이는 서로 단위가 다르므로 각각 설정한 스케일로 정규화한 잔차를 수렴판정에 사용한다. 초기값은 직전 패스 또는 강체 롤 해. 내측 반복으로 $F,R'$를, 외측 브래킷/이분법으로 $h$를 구하거나 감쇠 Newton을 사용한다. 안정 해가 없으면 nonconverged/unsupported를 기록한다. 알고리즘은 이번 설계 제안이며 성능 숫자는 측정하지 않았다. 산업 선행 모델: Prinz et al. 위 DOI; 다단 간 연립 및 제어 모델 Gaber et al. 위 DOI.

출력 $h_i$를 다음 패스 $H_{i+1}$로 전달한다(동일 소재 좌표·온도 기준). 길이, 속도, 온도, 미회복 상태도 함께 전달한다. 장력 미계측 연속 압연기에서 모든 스탠드 속도를 독립적으로 강제 지정하고 질량유량까지 강제하면 과잉 구속될 수 있다. 장력/루퍼 동역학 또는 속도 조정 모듈을 연결한다. 근거: Gaber et al. (2022), https://doi.org/10.1186/s44147-022-00145-w .

## 3. 열간 유동응력과 소재 이력 (질문 a,b,c)

### 3.1 시험값에서 MFS 구하기

[확립/관행] 열간 압축 시험편의 초기 길이 $l_0$, 초기 단면 $A_0$, 현재 길이 $l$, 시험 힘 $F_c$를 사용한다. 균일 비압축 단축 압축이라는 가정에서:
$$
\varepsilon_c=\ln(l_0/l),\quad A_c=A_0l_0/l,\quad
\sigma_c=F_c/A_c.
$$
길이[m], 면적[m²], 힘[N], 응력[Pa]. 실제 시험에서는 마찰에 의한 배럴링, 변형 발열, 시험편 온도 균일도와 기계 변위를 확인하고 보정해야 한다. ASTM E209의 고온 금속 압축시험 범위 및 장비 조건, https://store.astm.org/standards/e209 ; Rao, Prasad, Hawbolt (1996), Journal of Materials Processing Technology 56, 897–907, https://doi.org/10.1016/0924-0136(95)01902-2 ; Vode et al. (2023), https://doi.org/10.3390/ma16072787 .

[제안] 가장 먼저 특정 강종의 독립 실험 유동곡선을 보간한다. 패스 동안 변형률 이력이 주어질 때 평균 등가 유동응력은
$$
\bar\sigma_{\rm eq}=\frac{1}{\Delta\varepsilon_{\rm eq}}\int_{\varepsilon_0}^{\varepsilon_0+\Delta\varepsilon_{\rm eq}}\sigma_{\rm eq}(\varepsilon,\dot\varepsilon,T,a)\,d\varepsilon .
$$
분모는 그 패스의 등가변형률 증가량[1]이다. 유동응력[Pa]이 변형률에 따라 변화하면 출측 응력 하나로 대신하지 않는다. 근거: Sims (1954) 평균 응력 처리 https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; Siciliano Jr., Minami, Maccagno, Jonas (1996), ISIJ International 36, 1500–1506, https://www.jstage.jst.go.jp/article/isijinternational1989/36/12/36_12_1500/_article .

$$
t_b=\int_0^L\frac{dx}{v(x)}\simeq L/\bar v,\qquad
\dot\varepsilon_{\rm eq}\simeq\Delta\varepsilon_{\rm eq}/t_b .
$$
$t_b$ [s], $\bar v$ [m/s]는 접촉 구간 대표 속도(1차 근사에서 입·출측 평균), 변형률속도 [s⁻¹]. 문헌별 유효 변형률속도의 정의가 다르므로 데이터 피팅 정의를 그대로 유지한다. Prinz et al. (2019) §2 유동응력 모델, 위 공개본; Udofia et al. (2025) Eq.(48), https://doi.org/10.3390/met15121346 .

### 3.2 선택적 축약 유동응력 모델

[관행/조건부] Prinz et al. (2019)의 축약형은
$$
k_{fm}=k_0\exp(m_1T)\,\varphi^{m_2}(\dot\varphi/\dot\varphi_0)^{m_3}.
$$
$k_{fm},k_0$ [Pa], $m_1$ [K⁻¹] (절대온도 convention으로 피팅하는 경우), $m_2,m_3$ [1], $\varphi$는 해당 논문/피팅에서 정의된 변형률, $\dot\varphi_0=1\ {\rm s}^{-1}$는 단위 기준을 명시하기 위한 재표기이다. 원식의 수치 온도/응력 convention을 변환한 뒤 계수를 다시 사용해야 한다. https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf . 각 강종에 공통으로 쓸 수 있는 독립 실측 $k_0,m_1,m_2,m_3$: **not found**.

열간 강재의 Misaka형 식을 예로 들면, A. A. Gorni의 Steel Forming and Heat Treating Handbook에 수록된 전승식은 다음과 같이 단위 정규화하여 표현할 수 있다.
$$
\bar\sigma[\mathrm{MPa}]=9.80665\exp\left[
0.126-1.75C+0.594C^2+\frac{2851+2968C-1120C^2}{T}
\right]\varepsilon^{0.21}(\dot\varepsilon/1\,\mathrm{s}^{-1})^{0.13}.
$$
$C$는 탄소 함량의 질량 백분율 수치(예: 0.1 wt%이면 0.1), $T$ [K], $\varepsilon$ 및 $\dot\varepsilon$는 해당 식 원래 정의를 사용한다. 9.80665는 원래 kgf/mm²를 MPa로 환산하는 계수다. 2차 자료: https://www.gorni.eng.br/e/Gorni_SFHTHandbook.pdf . 이 자료가 보고하는 조건은 탄소 1.2 wt% 이하, 750–1200 °C, 변형률 0.5 이하, 변형률속도 20–200 s⁻¹이다. 단, Misaka의 1967년 원전 전문 및 원시 시험 데이터는 **not found**. 해당 범위와 식은 2차 자료의 전승값이므로 독립 계수 검증으로 인정하지 않는다. 열간 C-Mn 강에 대한 개선·재결정 고려 문헌은 Siciliano Jr. et al. (1996), 위 ISIJ 링크, Nb강은 Minami et al. (1996), ISIJ International 36, 1507–1515, https://www.jstage.jst.go.jp/article/isijinternational1989/36/12/36_12_1507/_article .

[제안] 공통 엔진에서는 먼저 실험곡선 보간을 채택하고, 위 경험식은 강종·단위·보정 조건이 일치할 때만 선택한다. 기존 MFS를 실제 하중에 맞춘 계수로 보정했으면 provenance를 inverse_from_force로 기록하고, 같은 하중으로 독립 검증하지 않는다.

### 3.3 재결정 및 변형 이력

[확립/조건부] 열간 다단 압연에서 패스 간 회복·재결정·변형률 축적은 MFS 모델의 중요한 이력 변수이다. C-Mn강의 실측 공장 자료 기반 분석 Siciliano Jr. et al. (1996), 위 링크; Nb 미합금강의 후속 연구 Minami et al. (1996), 위 링크. 강종과 시간/온도에 따라 반응이 달라지며 같은 온도라도 직전 패스 상태를 무조건 초기화하면 안 된다.

[제안] 자료가 있는 경우 단일 잔류변형률 상태의 최소 모델:
$$
X_{\rm rx}=1-\exp[-\ln(2)(\Delta t/t_{50})^{n_{\rm rx}}],\qquad
a_{i+1}=(1-X_{\rm rx})(a_i+\Delta\varepsilon_{{\rm eq},i}).
$$
$X_{\rm rx}$ [1]은 재결정 분율, $t_{50}$ [s]는 50% 변화 시간, $n_{\rm rx}$ [1]은 실험 적합 지수, $\Delta t$ [s]는 패스 간 시간. 이 식은 구현 제안인 Avrami형 단일 상태 축약이며, 두 논문 전체의 재결정 모델을 재현한 식이 아니다. 온도 변동이 크면 등온 $t_{50}$를 전체 구간에 그대로 사용하지 않는다. 대상 공장 소재의 독립 $t_{50}(T,\varepsilon,\mathrm{grade})$, $n_{\rm rx}$ 및 누적 상태–응력 연결 실험: **not found**. 해당 입력이 없으면 이력 미검증 상태를 내보내고 다단 예측 승인 금지.

### 3.4 독립 재료 실험 범위

| 연구 / 자료 | 조건 및 범위 | 독립성·제한 |
|---|---|---|
| Rao, Prasad, Hawbolt (1996), JMPT 56, 897–907, https://doi.org/10.1016/0924-0136(95)01902-2 | Gleeble 열간 압축: 900–1100 °C, 0.1–8 s⁻¹, 진변형률 최대 0.8 | 문헌의 시험 영역. 고속 finishing 조건에 직접 외삽하지 않음. 이 조사에서 시험별 교정 불확도 **not found** |
| Vode et al. (2023), Materials 16, 2787, https://doi.org/10.3390/ma16072787 ; 공개 데이터 https://data.mendeley.com/datasets/xm85449wg5/1 | 51CrV4 스프링강 압축곡선; 시험편 지름 5 mm, 높이 10 mm, 1000/1050/1100/1150/1200 °C, 0.01/0.1/1/10 s⁻¹ | 공개 진응력–진변형률 파일, 파일명 BS2V1-xxxx-y.yy.asc 형식. 저탄소 강종이나 다른 강종에 재사용 불가 |
| Yao et al. (2020), Metals 10, 1417, §4.1·Fig.12, https://doi.org/10.3390/met10111417 | HP295 저탄소강, Gleeble 3500 기반 유동응력 모델과 산업 7스탠드 프로파일 비교 | 유동응력은 압축시험 보정. 마찰계수는 압연 하중 맞춤. 수치 원시 파일·모든 힘 센서 불확도 **not found** |
| Siciliano Jr. (1999), McGill University 박사논문, https://www.collectionscanada.gc.ca/obj/s4/f2/dsk1/tape8/PQDD_0023/NQ50261.pdf | 다단 비틀림 실험 예: 18패스, 1050→850 °C, 각 변형률 0.4, 5 s⁻¹, 패스 간 3 s | 소재 거동의 이력 증거, 실제 산업 롤 분리력 실측과 다른 시험. 원자료의 모든 숫자와 불확도 **not found** |

## 4. 마찰·롤 강성의 실측 계수와 운영 한계 (질문 c)

### 4.1 마찰의 조건부 범위

주 근거: P. A. Munther (1997), University of Waterloo 박사논문, 공개 원문 Ch.4·6, https://uwspace.uwaterloo.ca/items/b8d3ab91-eed6-43d6-8722-045e38982d6f/full ; 직접 PDF https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/625f4a82-fdd0-4dac-acce-c5785bb43bb3/content . 후속 원 논문 Munther & Lenard (1999), Journal of Materials Processing Technology 88, 105–113, https://doi.org/10.1016/S0924-0136(98)00392-6 ; Munther & Lenard (1995), CIRP Annals 44, 213–216, https://doi.org/10.1016/S0007-8506(07)62310-5 .

| 실험·조건 | 보고값 | 계수 성격 및 적용 제한 |
|---|---|---|
| Munther Ch.4·6, 실험실 STANAT 15 kW, 작업롤 지름 150 mm, D2 롤, Ra 0.8 µm | 전체 연구 조건의 일부 범위: 약 825–1050 °C, 140–699 mm/s, 압하율 12.5–32%, 산화스케일 0.015–1.59 mm | 마찰을 독립 측정한 센서가 아니라 압연력·토크·선진율 매칭으로 역산한 유효값; 산업 고속 공정과 동일하지 않음 |
| Ch.6 Figs.6.1–6.4, AISI 1018, 입측 6.21 mm, 32% 압하, 약 0.175 m/s, 스케일 0.29 mm | 약 820 °C에서 $\mu=0.39$, 1050 °C에서 0.20 | 해당 온도 series의 최대/최소, 위 전체 조건 범위와 반올림 차이 존재 |
| 같은 논문 두꺼운 12.65 mm 시편 온도 series | 836–1006 °C에서 $\mu$ 약 0.33–0.39 | 특정 스케일·속도·변형 조건의 실험. 온도만으로 계수 일의 결정 불가 |
| Ch.6.5 Fig.6.20, 약 25% 압하, 0.17 m/s | 스케일 0.29 mm에서 0.24–0.30, 스케일 1.59 mm에서 0.195–0.215 | 스케일이 다른 경우 계수가 달라짐. 얇은 스케일 조건의 영향도 확인 |
| Yao et al. (2020) §4.1, https://doi.org/10.3390/met10111417 | 문헌 범위 0.15–0.45 안에서 산업 스탠드별 마찰계수를 역산 | 독립 실측 범위 아님. 힘으로 보정한 값 |
| Zhao et al. (2021) Table 1, https://doi.org/10.1016/j.jmatprotec.2020.116838 | F1 0.256, F2 0.264 | Eq.(16) 계산값, 직접 측정값 아님 |

[논쟁/조건부] 온도에 따른 마찰 변화의 방향은 보편 상수로 합의할 수 없다. Munther & Lenard (1995, 1999)는 자신의 조건에서 온도 상승에 따라 낮아지는 마찰을 보고했다(위 DOI). 반면 Gaber et al. (2022) Eq.(34)에 인용된 Roberts의 경험식은 화씨 온도 수치를 사용하여 $\mu=2.7\times10^{-4}T_F-0.08$로 온도에 대해 양의 기울기를 가진다. https://doi.org/10.1186/s44147-022-00145-w . 섭씨 수치로 바꾸면 $\mu=4.86\times10^{-4}T_C-0.07136$. 이는 식의 단위 변환 결과이지 독립 보정 결과가 아니다. 스케일, 윤활, 롤 상태, 속도 및 전단 고착 범위가 다르므로 두 식을 평균내어 사용하지 않는다. Yu & Lenard (2002), JMPT, https://doi.org/10.1016/S0924-0136(01)01176-1 역시 산화스케일 영향의 조건부 근거이다.

[제안] 마찰 데이터 저장 키: 소재/롤 재질, $T$, 롤·소재 상대속도, 압하율, 스케일 두께, 표면 거칠기, 윤활 종류·유량, 측정법, 직접/역산 여부, 불확도, 출처. 위 숫자는 시뮬레이터 탐색의 시나리오 참고만으로 허용한다. 산업 목표 공정의 직접 측정된 $\mu$와 전체 조건별 불확도 **not found**. 속도·윤활 레버를 검증할 때는 동일 재료의 복수 속도와 스케일 조건의 독립 힘·토크·슬립 시험을 확보한다.

### 4.2 롤 및 스탠드 강성

- [관행] 압연기 유효 강성 $M$은 해당 스탠드/구성의 하중–변위 교정으로 구한다. 공개 산업 예: Kong et al. (2026), Processes 14, 1209, Table 6, https://www.mdpi.com/2227-9717/14/8/1209 . 이 연구의 실측 전체 강성 5361 kN/mm, 모델 5915 kN/mm; 두 측 실측 강성 2678/2683 kN/mm. $5361\ {\rm kN/mm}=5.361\times10^9\ {\rm N/m}$. 공개 검색 색인 표 내용으로 확인했으며, 이 조사에서 원 페이지 열람 차단이 있어 원시 교정곡선·불확도 **not found**. 이 수치를 다른 스탠드의 기본 강성으로 사용하지 않는다.
- [조건부] Li, Matsumoto, Utsunomiya (2018), ISIJ International 58, 714–720, https://www.jstage.jst.go.jp/article/isijinternational/58/4/58_ISIJINT-2017-623/_html/-char/en : 1.91 mm 스테인리스강 냉간 압연, 지름 310 mm 작업롤 조건. 실측 롤 곡률과 Hitchcock 계산의 차이, 비원형 접촉, 일부 조건에서 편평부 길이 약 10–12 mm 및 형상 차이 최대 약 30 µm를 보고했다. 원형 편평화 근사의 실패를 입증하는 사례로만 사용하고 열간 한계로 숫자를 전용하지 않는다.
- [제안] 독립적으로 롤 재료의 $E_R,\nu_R$와 실제 사용 온도 범위를 확보한다. 문헌의 스트립 탄성계수와 롤 탄성계수를 혼용하지 않는다. Yao et al. (2020) Eq.(38)–(39)는 저탄소 **스트립**의 온도별 탄성 특성이다(https://doi.org/10.3390/met10111417). 대상 설비 작업롤의 교정된 $E_R,\nu_R$ 범위와 강성 곡선에 대한 동일 자료: **not found**.

## 5. 패스 간 냉각 및 유틸리티 연계 (질문 b,c)

### 5.1 평균온도 열수지

[확립] 제1법칙을 평판의 단위 표면적에 적용하고 모서리 열손실 및 상변태를 무시하면, 패스 사이의 평균온도 식은
$$
\rho c_p h\,\frac{dT}{dt}=-(q''_{\rm top}+q''_{\rm bot}).
$$
$\rho$ [kg/m³], $c_p$ [J/(kg·K)], $h$ [m], $T$ [K], $q''$ [W/m²]는 바깥 방향 양의 열유속. $h$는 전체 두께이고 한쪽 면 면적을 기준으로 한 열용량은 $\rho c_p h$ [J/(m²·K)]. 두 면이 같은 경우에만 우변을 $-2q''$로 쓴다. 공기 대류와 복사의 표면 열유속:
$$
q''_{\rm air}=h_a(T_s-T_a)+\epsilon_s\sigma_{\rm SB}(T_s^4-T_{\rm rad}^4).
$$
$h_a$ [W/(m²·K)], $\epsilon_s$ [1] 표면 방사율, $T_s,T_a,T_{\rm rad}$ [K] 표면·공기·복사 주변 온도, $\sigma_{\rm SB}=5.670374419\times10^{-8}$ W/(m²·K⁴) (NIST CODATA, https://physics.nist.gov/cgi-bin/cuu/Value?sigma ). 복사에 섭씨온도 4제곱을 사용하지 않는다. 근거: R. Colás (1995), Modelling Simul. Mater. Sci. Eng. 3, 437–453, https://doi.org/10.1088/0965-0393/3/4/002 , 저자 공개본 https://www.researchgate.net/publication/231070188_Modelling_heat_transfer_during_hot_rolling_of_steel_strip ; V. Panjkovic (2007), Applied Thermal Engineering 27, 2404–2414, https://doi.org/10.1016/j.applthermaleng.2007.03.009 .

[제안] 분무가 차지하는 면적/시간 분율 $f\in[0,1]$과 해당 영역의 유효 열전달 함수로 합성한다.
$$
q''=(1-f)q''_{\rm air}+f\,q''_w,\qquad
q''_w=h_w(T_s-T_w).
$$
$T_w$ [K] 물온도, $h_w$ [W/(m²·K)]는 단순 상수 또는 $T_s,\dot V_w,p_w,$ 노즐 배치, 스케일 등의 함수. 유량 자체를 열전달계수와 동일시하지 않는다. 비등·재습윤이 변하는 범위에는 직접 열유속 테이블 또는 구간별 상관식을 사용한다. Hadala et al. (2019), https://doi.org/10.1016/j.ijthermalsci.2018.10.026 ; Leocadio & Passos (2021 online), Ironmaking & Steelmaking, https://doi.org/10.1080/03019233.2021.1872467 .

[제안] 패스 간 이동거리 $D$ [m]와 실제 소재 속도에서
$$
D=\int_{t_i}^{t_{i+1}}v(t)\,dt
$$
를 만족하도록 이송시간을 결정한다. 단순 일정속도이면 $\Delta t=D/v$. 물리 시간 적분에서는 이벤트 틱을 그대로 대입하지 않는다. $h,T$ 의존 열용량·열전달계수는 필요한 경우 내부 시간분할. 대류만 있거나 복사 선형화 후 양면이 같은 열저장고 온도 $T_\infty$를 공유하고 계수가 고정이면:
$$
T(t+\Delta t)=T_\infty+[T(t)-T_\infty]
\exp[-2h_{\rm eff}\Delta t/(\rho c_p h)].
$$
$h_{\rm eff}$ [W/(m²·K)]에 복사 선형화 $h_{\rm rad}=\epsilon_s\sigma_{\rm SB}(T+T_{\rm rad})(T^2+T_{\rm rad}^2)$를 포함할 수 있다. 서로 다른 저장고 온도이면 각 유속을 더하여 열수지를 적분한다. 위는 열수지로부터 유도한 이산 갱신식이다.

### 5.2 롤 접촉부의 발열·열손실과 전력

[관행/제안] 한 패스에서 대표 온도 변화의 최소 근사:
$$
\Delta T_{\rm bite}\simeq
\frac{\beta\,\bar\sigma_{\rm eq}\Delta\varepsilon_{\rm eq}
+e_{\rm fric}
-2h_{\rm contact}(\bar T-T_R)t_b/\bar h}{\rho c_p}.
$$
$\beta$ [1] 소성일이 열로 변하는 분율, $e_{\rm fric}$ [J/m³] 소재로 유입된 마찰열, $h_{\rm contact}$ [W/(m²·K)] 롤/소재 접촉 열전달계수, $T_R$ [K] 접촉부 대표 롤 표면 온도, $\bar T,\bar h$ 평균값, $t_b$ [s] 접촉시간. 마찰열을 직접 계산할 경우 두 면에서 $2\tau|v_{\rm slip}|$ [W/m²]를 적분하고 소재 열분배율을 적용하여 체적 에너지로 환산한다. 열분배율, $\beta$의 대상 재료 독립 실측값 **not found**. 여기서는 $\beta$를 0~1 범위의 정의된 분율로만 제약하며 임의의 고정 수치를 물성값으로 지정하지 않는다. 변형 발열 및 롤 접촉 열교환의 문헌 근거: Colás (1995) 및 Panjkovic (2007), 위 DOI; Legrand et al. (2012), 아래 DOI.

[확립/제안] 측정 토크와 각속도를 이용한 구동 기계전력:
$$
P_{\rm mech}=\sum_j M_j\omega_j,\quad \omega_j=2\pi n_j/60,\quad
E_{\rm el}=\int P_{\rm el}\,dt,\quad
e_{\rm el}=E_{\rm el}/m.
$$
$M_j$ [N·m], $\omega_j$ [rad/s], $P$ [W], $E$ [J], $e_{\rm el}$ [J/kg] (분모는 해당 소재 또는 배치의 처리 질량). 모터 계측의 실제 전력을 비용 장부에 넣고, 롤 분리력은 주 운동 방향과 다르므로 $F v_{\rm strip}$을 무조건 구동전력으로 사용하지 않는다. 가역 운전의 회생전력은 별도 부호로 기록한다. 롤 토크·하중 구별: Sims (1954), https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; Munther (1997) Ch.4·6, 위 Waterloo PDF. 냉각수 사용량 $V_w=\int\dot V_w dt$ [m³], 비사용량 $V_w/m$ [m³/kg]을 출력한다. 같은 열발생을 전력 비용과 물리적 열 상태 사이에서 임의로 이중 계상하지 않는다.

### 5.3 열전달계수의 공개 측정 범위

| 항목 | 문헌·측정 조건 | 수치와 제한 |
|---|---|---|
| 압연기 접촉 열전달 | N. Legrand, N. Labbe, D. Weisz-Patrault, A. Ehrlacher, T. Luks, J. Horsky (2012), Key Engineering Materials 504–506, 1043–1048, https://doi.org/10.4028/www.scientific.net/KEM.504-506.1043 ; 기관 원문 정보 https://researchportal.ip-paris.fr/en/publications/analysis-of-roll-gap-heat-transfers-in-hot-steel-strip-rolling-th/ | 파일럿 롤 내 온도 센서 역해석, 접촉 HTC 15–26 kW/(m²·K). 압력·스케일 영향 보고. 대상 노즐 분무의 HTC로 전용 금지. 시험별 원시 기록과 합성불확도 **not found** |
| 분무 냉각 | B. Hadala, Z. Malinowski, T. Telejko, P. Szajding, J. Cebo-Rudnicka (2019), International Journal of Thermal Sciences 136, 200–216, https://doi.org/10.1016/j.ijthermalsci.2018.10.026 | 수직 시편, 공기 보조 60° 노즐, 압력 0.1/0.25/0.4 MPa, 25개 열전대의 실험 기반 국소 피크 HTC 약 3–10 kW/(m²·K). 모델의 보고 적용 범위 0.1–0.9 MPa, 50–1200 °C와 직접 실험 조건을 구분. 특정 스탠드의 면적 평균값이 아님 |
| 물 분사 재습윤 | H. Leocadio, J. C. Passos (2021 online), Ironmaking & Steelmaking, https://doi.org/10.1080/03019233.2021.1872467 | 초기 표면온도 600–900 °C의 제트 냉각 실험. 880 °C 이상에서도 재습윤이 관찰되었다는 보고; 표면온도·유동 조건에 의존. 일정 HTC의 일반화 금지 |
| 표면 방사율 | Colás (1995), https://doi.org/10.1088/0965-0393/3/4/002 | 모델에 사용된 방사율 0.84(선행 실험 기반이라고 보고). 단일 조건값이며 모든 스케일 상태에 대한 독립 범위 아님 |
| 공기 대류 및 냉각수 유량→HTC | 특정 압연기·노즐·스케일에 매칭된 독립 교정자료 | **not found**. 위 열전달계수들을 섞어서 범위를 만들지 않음 |

### 5.4 평균온도 근사의 실패

[제안] 두께 방향 온도 균일성의 사전 스크리닝 지표로 $Bi=h_{\rm eff}(h/2)/k_s$를 사용한다. $k_s$ [W/(m·K)] 열전도율, $h/2$는 넓은 평판의 한 면 기준 특성길이, $Bi$ 무차원. 공기·롤·분무 경계 각각에 대해 평가한다. 두께 방향 구배가 유동응력 또는 품질에 중요한 경우 평균온도 대신 최소 1D 열전도 모듈로 승격한다. 
$$
\rho c_p\frac{\partial T}{\partial t}=k_s\frac{\partial^2T}{\partial z^2}+\dot q_v
$$
$z$ [m] 두께 방향 좌표, $\dot q_v$ [W/m³] 체적 발열. $k_s$가 가변이면 우변의 전도항은 $\partial_z(k_s\partial_zT)$로 사용한다. Colás (1995) 및 Panjkovic (2007)의 열전도 모델이 근거이다. https://doi.org/10.1088/0965-0393/3/4/002 ; https://doi.org/10.1016/j.applthermaleng.2007.03.009 . 일반 열전달에서 쓰는 lumped-capacitance 경험적 Bi 선별 기준을 압연의 보증 한계로 간주하지 않는다. 특정 압연 공정의 Bi별 실제 힘/두께 오차 데이터 및 승인 경계: **not found**. 상변태·잠열, 심한 비등 전이, 두꺼운 판재, 표면과 중심의 큰 온도 차이는 모델 승격 조건으로 둔다.

## 6. 운전 범위와 실패 판정 (질문 c 종합)

다음은 문헌의 측정/분석 범위를 명시하는 표이지 보증된 전 공정 envelope가 아니다. 모든 범위를 합친 외접 상자로 독립 검증 범위를 확대하지 않는다.

| 위험 | 관찰 또는 근거 | 구현 판정 |
|---|---|---|
| 고착마찰 가정이 깨짐 | Sims (1954) https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; Munther & Lenard (1999) https://doi.org/10.1016/S0924-0136(98)00392-6 | 윤활·속도 레버는 슬래브 모드 사용. Sims 원논문의 약 30% 이상 압하에서 토크가 다소 과대 추정된 보고는 토크의 해당 실험 한계이며 힘의 보편 컷오프가 아님 |
| 큰 편평화, 박판, 높은 압력 | Li et al. (2018), https://doi.org/10.2355/isijinternational.ISIJINT-2017-623 | 원형 $R'$ 대신 영향함수/탄성 롤 스택. 열간의 보편 $R'/R$ 컷오프 **not found** |
| 폭 퍼짐·크라운·형상 품질 | Yao et al. (2020) https://doi.org/10.3390/met10111417 ; Zhao et al. (2021) https://doi.org/10.1016/j.jmatprotec.2020.116838 ; Overhagen (2023), International Journal of Advanced Manufacturing Technology, https://doi.org/10.1007/s00170-023-11584-x | 넓은 스트립이라도 폭·형상 요구 시 quasi-3D. Overhagen의 폭/두께비 >25 가정은 해당 모델 조건으로 참고하고 일반 컷오프로 사용 금지 |
| 온도·속도·강종 외삽 | §3.4 시험 영역 | 보간 여부를 별도 표시; 독립 계수의 보정점 밖에서는 unsupported/extrapolated |
| 동적 재결정·미회복 누적 | Siciliano Jr. et al. (1996), https://www.jstage.jst.go.jp/article/isijinternational1989/36/12/36_12_1500/_article ; Minami et al. (1996), https://www.jstage.jst.go.jp/article/isijinternational1989/36/12/36_12_1507/_article | 강종별 이력 모델 없으면 다단 힘 예측의 승인 범위 제한 |
| 빠른 물림/이탈, 장력 충격 | Gaber et al. (2022), https://doi.org/10.1186/s44147-022-00145-w | 정상부 평균 힘과 피크 힘을 분리. 롤 속도·장력의 과도 상태는 별도 모델 |
| 냉간·전극 캘린더링·분말·코팅 | 이 조사에 포함한 열간 강재 데이터는 해당 재료의 독립 검증이 아님 | 재료별 압밀/탄성회복·공극률·코팅 파손 등 다른 관측량과 별도 시험. 공통 계수와 보증범위 **not found** |

[제안] 실제 배포에서는 소재 모델의 $T,\dot\varepsilon,\varepsilon$ 구간, 스탠드 강성 교정 범위, 마찰 실험 조건, 노즐 조건의 동시 충족을 확인한다. 모델 실패, 입력 누락, 외삽, 수치 미수렴, 검증 허용오차 초과를 서로 다른 상태 코드로 둔다. 단일 신뢰 점수로 숨기지 않는다.

## 7. 공개 패스별 하중·두께 관측값 (질문 d)

### 7.1 데이터셋 A: Zhao et al. 산업 열간 2스탠드

Jianwei Zhao, Xiaochen Wang, Quan Yang, Qiuna Wang, Yuyang Wang, Wenpei Li (2021; online 2020), Mechanism of lateral metal flow on residual stress distribution during hot strip rolling, Journal of Materials Processing Technology 288, 116838. DOI https://doi.org/10.1016/j.jmatprotec.2020.116838 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0924013620302521 ; 공개 색인에서 수치 확인한 Table 1 및 Table 2 https://www.sciencedirect.com/science/article/abs/pii/S0924013620302521 .

아래는 Table 1·2에 공개된 공정 입력/실측 집계 수치만 필요한 단위로 정리한 것이다. 원 논문에는 FEM 평가도 있으며 그것과 실제 하중을 분리했다. 전체 원시 시계열의 재배포는 아니다.

| 항목 | F1 | F2 | 증거 종류 |
|---|---:|---:|---|
| 입측 두께 [mm] | 37.383 | 20.271 | Table 1 |
| 출측 두께 [mm] | 20.271 | 10.844 | Table 1, 실제 소재 조건 |
| 작업롤 지름 [mm] | 777.9 | 743.3 | Table 1 |
| 입측 폭 [mm] | 1254.0 | 1257.5 | Table 1 |
| 스트립 온도 [°C] | 1010 | 981 | Table 1 |
| 압연 속도 [m/s] | 1.44 | 2.71 | Table 1, 롤/소재 속도의 상세 센서 정의 **not found** |
| 평균 유동응력 [MPa] | 143.43 | 168.1 | Table 1, 실제 생산 데이터에서 얻은 값, 독립 압축시험 아님 |
| 마찰계수 [1] | 0.256 | 0.264 | Table 1, Eq.(16) 계산값 |
| 출측 장력 [MPa] | 6.12 | 6.80 | Table 1 |
| 실측 평균 압연력 [kN] | 22756 | 22454 | Table 2 |
| 저자 FEM 예측 압연력 [kN] | 22618 | 21920 | Table 2, 다른 모델의 결과 |
| 실측 폭 퍼짐 [mm] | 3.5 | 2.0 | Table 2 |
| 저자 FEM 폭 퍼짐 [mm] | 3.2 | 1.9 | Table 2 |

위 모든 숫자의 출처는 같은 논문의 지정 표이다. 실측 힘에 대한 저자 FEM의 오차는 0.6%, 2.4%로 보고되어 있으나, 이 숫자는 본 축약 모델의 오차도 센서 오차도 아니다. 원시 입력력/하중 시계열 다운로드 **not found**. F1/F2의 무부하 갭, 개별 스탠드 강성, 입측 장력, 독립 유동응력 시험, 두께계/로드셀 교정 불확도, 분무 이력, 패스 간 거리·시간 **not found**. 열간 스트립의 폭 변화도 실제 존재하므로 일정 폭 모델은 이 자료에서 근사임을 기록한다. 출판사 전체 전문 열람 일부 차단으로 검색 색인에 노출된 Table 1·2 및 논문 설명을 확인했으며 PDF 원시 파일을 직접 확보하지 못했다.

**적합성:** 실제 두께가 조건으로 주어지는 하중 재현에는 쓸 수 있으나 두께 예측과 힘 예측의 공동 독립 검증에는 부족하다. 소재 입력도 하중에서 유도됐을 가능성을 배제할 수 없어 조건부 비교용이다.

### 7.2 데이터셋 B: Zambrano et al. 6스탠드 실제 열간 압연

P. C. Zambrano, F. A. Delgado, M. P. Guerrero-Mata, R. Colás, L. A. Leduc (2003), ISIJ International 43, 1030–1035. https://www.jstage.jst.go.jp/article/isijinternational1989/43/7/43_7_1030/_article ; 공개 PDF https://www.jstage.jst.go.jp/article/isijinternational1989/43/7/43_7_1030/_pdf/-char/en .

- 관측 위치: Table 1(소재 성분), Table 2(p.1031, 압연 변수), Fig.2(압하 분포), Fig.3(속도), Fig.6(온도), Fig.9(p.1033, 출측 두께와 하중의 관계).
- 문헌 보고: 입측 약 50 mm, 여섯 스탠드, 최종 1.06–2.68 mm, 앞쪽 3스탠드 작업롤 명목 지름 790 mm, 뒤 3스탠드 500 mm. Fig.9에서 앞 3스탠드 하중은 15 MN보다 크고 뒤쪽은 그보다 작게 나타나는 경향.
- 실제 중간 위치 적외선 온도 계측에 제약이 있어서 모델 온도를 이용한 비교가 있다. 보고된 온도 비교 차이(약 ±5%)는 센서 교정 불확도가 아니다.
- 패스별 정확한 숫자 쌍을 추출할 수 있는 기계판독 원본: **not found**. PDF 텍스트를 열었으나 표·그림 스크린샷 캐시 실패로 해당 숫자를 안전하게 전사하지 못했다. 교정된 힘·두께 불확도 및 정확한 소재 좌표 이력 **not found**.

**적합성:** 연구팀이 원 PDF 그림을 독립 디지타이즈하거나 저자 데이터를 얻는다면 다단 외부 비교에 유용하다. 현재 보고서에서는 읽지 못한 숫자를 임의로 복원하지 않는다.

### 7.3 데이터셋 C: Munther의 힘·토크·선진율 동시 시험

P. A. Munther (1997), University of Waterloo PhD thesis, Ch.4 및 Ch.6 Table 6.1. https://uwspace.uwaterloo.ca/items/b8d3ab91-eed6-43d6-8722-045e38982d6f/full ; https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/625f4a82-fdd0-4dac-acce-c5785bb43bb3/content .

예시 LC1312, 910 °C, 압하 32%, 롤 21 rpm, 스케일 약 0.29 mm의 비교:

| 관측량 | 실측 | 역산 마찰 적용 모델 | 단위 |
|---|---:|---:|---|
| 단위 폭당 힘 | 3.70 | 3.70 | kN/mm |
| 단위 폭당 토크 | 32.0 | 32.29 | N·m/mm |
| 선진율 | 7.35 | 7.32 | % |
| 마찰계수 | not found | 0.31 | 1 |

표 출처: Table 6.1. $1\ {\rm kN/mm}=10^6\ {\rm N/m}$. 힘을 단위 폭당 힘에서 총 분리력으로 환산할 때 실험 폭이 필요하다. 해당 행의 정확한 입·출측 gauge 및 독립 폭/힘 교정 기록을 함께 확보하는 것 **not found**. 논문 내 Instron 압축 시험기의 50 kN 로드셀 ±1% 정보는 압연기 힘 계측의 불확도가 아니다. 이를 혼동하지 않는다. 롤 시험 장비의 최소 샘플링 간격은 1 ms라고 보고되었으나 이것도 정확도가 아니다.

**적합성:** 마찰 역산 방식·토크·슬립의 식별성 조사에 유용. 이 한 행에서 마찰을 맞춘 뒤 같은 하중을 검증으로 사용할 수 없다.

### 7.4 데이터셋 D: 현대 산업 통계 — Udofia et al.

Udofia, Messer, Greivel, Newman, Thomas (2025), Metals 15, 1346. https://doi.org/10.3390/met15121346 ; https://www.mdpi.com/2075-4701/15/12/1346 . §3 및 Tables 1·3에 산업 데이터의 요약이 공개되어 있다. 원 페이지의 직접 열람 제한으로 공개 검색 색인의 표·수식 부분을 확인했다.

저자 보고 표본: 7,797 coils, 38,980 records, 10 grades. 해당 레코드 집합에서 입측 두께 1.87–35.6 mm, 출측 1.51–27.83 mm, 작업롤 반경 295–401 mm, 폭 936–1720 mm, 온도 1091–1306 K, 힘 4.8–38.1 MN. 범위는 공동 조건이 모두 독립적으로 시험되었다는 의미가 아니다. 5스탠드와 코일 수의 단순 곱은 38,985이므로 5개 차이의 사유 또는 결측 처리 세부 기록은 **not found**.

Table 3의 스탠드별 평균 ± 표준편차(공정 분포이지 센서 표준불확도가 아님):

| 스탠드 | 입측 mm | 출측 mm | 힘 MN |
|---|---:|---:|---:|
| F1 | 25.8 ± 2.1 | 18.2 ± 2.0 | 24.2 ± 3.8 |
| F2 | 18.2 ± 2.0 | 12.4 ± 1.8 | 20.5 ± 3.2 |
| F3 | 12.4 ± 1.8 | 8.5 ± 1.5 | 17.1 ± 2.8 |
| F4 | 8.5 ± 1.5 | 5.8 ± 1.2 | 14.2 ± 2.4 |
| F5 | 5.8 ± 1.2 | 4.0 ± 0.9 | 11.8 ± 2.1 |

출처: 같은 논문 Table 3. 이 행들을 한 개 실측 코일의 패스 이력으로 재구성하면 안 된다. 저자 Eq.(47)–(48)의 힘 경험식은 변형률속도, 폭, 접촉길이의 회귀 관계를 사용하고 높은 적합도를 보고하지만, 강종·온도와 스탠드 조건의 상관을 제거한 독립적인 개입 모델은 아니다. 별도 검증 없이 유틸리티 설정 변화의 인과 예측식으로 채택하지 않는다. 실제 개별 코일별 전체 행 CSV 및 각 센서의 교정 불확도는 **not found**. 

### 7.5 데이터셋 E: Yao et al. 7스탠드 정지 후 두께 계측

Chihuan Yao, Anrui He, Jian Shao, Jianwei Zhao, Guanyu Zhou, Hui Li, Yi Qiang (2020), Metals 10(11), 1417, https://doi.org/10.3390/met10111417 ; https://www.mdpi.com/2075-4701/10/11/1417 .

§4의 실제 1580 mm 7스탠드 실험에서는 정지 후 패스 간 스트립 프로파일을 초음파 두께계로 측정하였다. 기기 분해능 0.01 mm, 각 측정점 3회 평균. Fig.10은 측정 위치, Table 1은 HP295 강종 성분, Table 2는 압연 변수이며 초기 소재 두께 42.57 mm, 폭 1158 mm이다. Fig.12는 독립 열간 압축시험으로 보정한 유동응력 비교. 두께계 분해능은 교정 편향·반복성·온도 영향까지 포함한 측정불확도가 아니다. Table 2의 이미지 전체 숫자 및 다운로드 가능한 패스별 원자료, 하중 교정 성적서 **not found**. 저자의 마찰계수는 실제 힘에 맞추어 조정되었으므로 힘 검증에는 정보 누출을 경계한다.

### 7.6 자료 확보 수준 총평

| 데이터 | 실측 gauge | 실측 힘 | 실제 갭·강성 | 독립 MFS | 해당 계측 불확도 | 사용 |
|---|---|---|---|---|---|---|
| A Zhao | 수치 2패스 | 수치 2패스 | not found | not found | not found | 조건부 force replay |
| B Zambrano | 그림/표 위치 | 그림 위치 | not found | 일부 모델 | not found | 후속 원본 수치 확보 |
| C Munther | 조건/압하율 | 단위폭 힘·토크·슬립 | not found | 일부 소재 시험 | 해당 압연 힘 불확도 not found | 마찰 식별 |
| D Udofia | 집계 | 집계 | not found | not found | not found | 범위·통계 비교 |
| E Yao | 패스별 프로파일/분해능 | 하중 보정에 사용 | not found | Gleeble 보정 | 분해능만, 확장불확도 not found | 형상 모델의 후속 검증 |

완전한 공개 페어 데이터(패스별 실제 무부하 갭, 독립 소재곡선, 실측 힘·두께, 실제 속도/온도/냉각 이력 및 각 센서의 교정 불확도를 같은 소재 좌표로 연결): **not found**.

## 8. 미사용 데이터 검증 계약 (질문 e)

### 8.1 먼저 구별할 두 가지 시험

[제안] 시험 A는 공개 사례를 활용한 조건부 힘 재현이고, 시험 B는 실제 갭을 독립 입력으로 주어 두께와 힘을 모두 예측하는 held-out 검증이다. A를 통과해도 B를 통과했다고 기록하지 않는다. 이번 조사에서 B의 완전 공개 데이터는 확보하지 못했으므로 실제 독립 검증 결과는 **not found**.

검증의 불확도 원칙: NIST TN 1297 §5–6, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty . 특정 변수·검증 위치의 실험과 계산 차이를 평가하는 접근의 참조: ASME V&V 20 (CFD 및 열전달용), https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . V&V 20을 압연기 제어 승인 표준으로 주장하는 것은 아니다.

### 8.2 A — Zhao의 2패스 조건부 재현

다음 이력을 사용해 force-only 함수를 실행할 수 있다. 수치는 §7.1의 Zhao et al. Table 1·2, https://doi.org/10.1016/j.jmatprotec.2020.116838 이다.

| 패스 | 독립 입력으로 취급할 기하 | 온도 및 속도 | 조건부로 제공되는 계수 | 예측할 관측량 |
|---|---|---|---|---|
| 1 | H 37.383 mm, 측정된 h 20.271 mm, 폭 1254.0 mm, R 388.95 mm | 1010 °C, 1.44 m/s | MFS 143.43 MPa, 마찰 0.256, 출측 장력 6.12 MPa | F [kN] |
| 2 | H 20.271 mm, 측정된 h 10.844 mm, 폭 1257.5 mm, R 371.65 mm | 981 °C, 2.71 m/s | MFS 168.1 MPa, 마찰 0.264, 출측 장력 6.80 MPa | F [kN] |

반경은 공개 지름의 절반이다. 실제 비교 하중은 각각 22756, 22454 kN. 롤 탄성계수, 입측 장력, 실제 롤/소재 속도 구분 등 누락된 항목은 별도 독립 시험으로 채우거나 가정 민감도를 명시해야 한다. 단일 가정으로 얻은 수치가 실측을 재현하더라도 정확도 승인 불가. 이미 연구 과정에서 비교 목표를 확인했으므로 이 두 행은 본 보고서 작성자의 블라인드 held-out 세트가 아니다. 조건부 예측 계산 결과는 **not found**(이 보고서는 물리식 및 검증 계획을 제시하며 구현을 실행하지 않았다).

### 8.3 B — 전향적 미사용 검증의 구체적인 시험 설계

[제안] 다음은 실제로 수행할 수 있는 실험 계획의 예시이며 실측 데이터가 아니다. 2패스 파일럿 열간 압연을 우선하고 다음에 실제 산업 다단 라인으로 확장한다. 수치 예는 사용자에게 별도 지정되지 않아 설계 편의를 위해 택한 **명목 시험 목표**이며 장비 안전 운전값을 의미하지 않는다. 시험 전 설비 담당자의 허용범위 승인이 필요하다.

| 시점 | 동결할 입력 이력 | 출력(보류할 실측 채널) |
|---|---|---|
| t0 | 소재 로트 B(재료곡선 학습에 사용하지 않은 시편/코일), 초기 H=10.0 mm 및 폭=100 mm를 명목 목표로 선정, 실제 측정치로 입력 파일 작성, 입측 T 목표 1050 °C | 없음 |
| 패스 1 | R 명목 150 mm, 실제 roll radius와 독립 M 및 E_R,ν_R 교정값, 7.5 mm 출측 목표에 대응하는 무부하 갭 명령 및 실제 S(t), 롤 표면속도 목표 0.2 m/s, 실제 rpm·입측 장력·출측 장력·냉각 상태 | F1(t)와 출측 h1의 실제 두께계 신호, 출측 속도와 온도 |
| 패스 사이 | 동일 구간을 공랭 목표 3 s, 실제 입·출측 시각/거리/속도/공기 온도 기록, 물 분무 off 또는 별도 시험 블록으로 사전 고정. 패스 1의 예측 h,T,a를 그대로 전달 | 실제 패스 2 직전 두께·온도는 검증 목적으로 보류 |
| 패스 2 | 명목 출측 목표 6.0 mm에 대응하는 독립 무부하 갭 및 실제 S(t), 롤 속도 목표 0.25 m/s, 독립 장력·온도 경계 이력. 소재의 입측 두께는 패스 1의 예측 결과로 전달 | F2(t), h2(t), 출측 속도·온도 |
| 전체 | 장비 실제 한계, 시험 전 보정한 소재 모델·마찰 모델·냉각계수와 uncertainty budget, 시험자·코일 ID·파일 해시 | 원시 실측 데이터는 모델과 기준 동결 후 공개 |

위 수치는 합성 설계 조건이다. 실제 S는 목표 h와 같지 않으며, 예측과 별개로 측정되어야 한다. 물림 및 토크·온도 안전한계는 실험 책임자가 사전 확인한다. 독립 파라미터의 원천은 §3.1·§4·§5의 시험법이다. 특히 패스 2에서 실제 h1 또는 실제 T2를 예측에 몰래 주입하지 않는다. 보조 시험으로 계측 h/T를 강제한 one-step force replay를 별도로 수행하면 원인 분해가 가능하다.

학습/검증 분할 단위는 센서 행이 아니라 코일/재료 로트 또는 독립 날짜의 전체 압연 이력이다. 학습 세트에서만 강성 교정·마찰·유동응력·열계수 선정 및 모델 수정. 검증 로트의 실제 F/h는 보류하고 다음을 먼저 동결: source checksum, 모델 버전, 파라미터 버전, 단위 convention, 누락값 규칙, 안정부 구간 정의, 센서 동기 규칙, 시험 시나리오, 제외/중단 규칙, 승인 기준. 수정이 필요하면 그 로트는 개발 세트로 전환하고 새 held-out 로트를 사용한다. 이는 이번 연구의 사전등록 제안이다.

### 8.4 오차 정의 및 사전 허용오차 결정

[제안] 패스 $i$에서 동일 안정 구간의 시간 또는 소재 길이 가중 평균을 사전에 정한다. 중량 기준과 길이 기준을 혼용하지 않는다.

$$
e_{h,i}=1000(\hat h_i-h_i^{obs})\ [\mathrm{mm}],\quad
e_{F,i}=(\hat F_i-F_i^{obs})/1000\ [\mathrm{kN}],\quad
e_{T,i}=\hat T_i-T_i^{obs}\ [\mathrm{K}].
$$

$$
PE_{F,i}=100(\hat F_i-F_i^{obs})/F_i^{obs}\ [\%],\qquad
RMSE_y=\sqrt{\frac1N\sum_{i=1}^N e_{y,i}^2},\qquad
MAE_y=\frac1N\sum_{i=1}^N |e_{y,i}|.
$$
$N$은 사전에 정의된 유효한 독립 소재–패스 관측 수(측정 주기 수를 임의로 증폭하지 않음). 힘의 백분율 오차 분모는 관측 힘이며 0에 가까운 공회전에서는 사용하지 않는다. RMSE/MAE는 해당 물리 오차와 같은 단위. 최종 두께 오차와 각 중간 패스 오차를 따로 보고하고 과대/과소 상쇄를 평균만으로 숨기지 않는다. 추가로 최대 절대오차, 부호 편향, 미수렴·외삽률 및 열수지/질량수지 잔차를 기록한다.

사전 승인 허용오차 $B_h$ [mm], $B_F$ [kN], $B_T$ [K]는 실제 용도에서 허용 가능한 모델 오차 예산으로 결정한다. 예를 들어 제품 목표 공차가 ±0.20 mm이고 모델에 그 절반을 할당하기로 미리 합의하면 $B_h=0.10$ mm. 설비의 독립 설계 기준력이 20 MN이고 공정 계획의 모델 오차 예산을 그 5%로 합의하면 $B_F=1000$ kN. 이는 설명용 가상의 계약값이며 특정 규격·공장·논문이 보증한 수치가 아니다. 해당 목표 산업의 고객 공차·설비 오차 예산 **not found**. 실제 승인값은 공개 F1/F2 오차를 본 뒤 정하지 않는다.

측정 모델 $y=f(x)$의 합성 표준불확도:
$$
u_c^2(y)\simeq J\Sigma_xJ^\mathsf{T},\qquad U=k_{\rm cov}u_c .
$$
$J$는 입력에 대한 감도 행렬, $\Sigma_x$는 단위가 보존된 입력 공분산, $u_c$는 관측량과 같은 단위의 표준불확도, $k_{\rm cov}$는 포함인자. 오차의 검증 불확도에는 관측 불확도와 입력 불확도 전파 및 수치오차를 포함한다. 독립이 아닌 경우 공분산 항을 유지한다. $k_{\rm cov}$의 값과 포함 확률은 분포 및 자유도에 근거하여 기록한다. 근거 NIST TN 1297 §5–6, 위 링크.

[제안] 보수적 판정 예:
- 합격: 모든 사전 필수 패스 및 출력에서 $|e|+U_{\rm val}\le B$.
- 불합격: 어느 필수 출력에서 $|e|-U_{\rm val}>B$.
- 그 밖의 경우 또는 $U_{\rm val}$이 미확정: indeterminate(판정 보류). 누락값을 0으로 대체하지 않음.

$U_{\rm val}$은 같은 단위의 검증 차이 확장불확도, $B$는 해당 출력의 사전 오차 예산. 여러 코일에서 각 스탠드·강종별 분포를 별도로 기록하고 표본 단위와 수를 시험 전에 정한다. 이 가드밴드는 제안이며 NIST가 압연에 의무화한 규칙이 아니다. 목표 장비의 센서·계수·입력 불확도가 없으므로 실제 합격/불합격 결과는 **not found**.

### 8.5 수치 검증과 실측 검증 분리

[제안] 코드 검증은 실측 검증 전에 시행한다.

| 단위시험 | 판정 대상 |
|---|---|
| mm↔m, MPa↔Pa, kN/mm↔N/m, rpm↔rad/s, °C↔K | 모든 식의 차원 일치, 열복사 절대온도 |
| 강체 한계 $E_R\to\infty$ | $R'\to R$ |
| 무한 스탠드 강성 $M\to\infty$ | $h\to S$ (별도 접촉 정의 일관성 전제) |
| 정규화 면적 | $F/w$와 $F$의 일관성, 양 롤/양측 로드셀의 중복합산 방지 |
| 동일 폭/밀도 질량유량 | 입출 질량유량 일치, 속도·길이 갱신 |
| 단순 등온 공랭 | §5.1 해석 지수해에 대한 수치 적분 수렴 |
| 입력이 경계 밖 또는 누락 | 명시적 unsupported 상태; NaN/음수 하중 숨김 금지 |
| 저장/복원 | 같은 소재·갭·계수·시간 이력에서 동일 출력 재생 |

각 한계는 본 보고서 방정식의 수학적 귀결 또는 제안한 소프트웨어 시험이다. 테스트를 실행한 결과와 수행시간은 **not found**. 소프트웨어 정답을 맞추는 것과 물리계측에 일치하는 것은 별개다.

## 9. 이산시간 제조 엔진 구현 권고

[제안] 공통 물리 엔진의 재료 변화 어댑터를 다음과 같이 설계한다. 전용 롤링 계산기를 통해 유효 반경–압력–갭 연립 해를 풀고, 기존 공통 열 엔진과 열전달 경계를 공유한다. 외부 solver 사용 여부는 구현 후 수치·계측 검증으로 판단한다. 이 구조는 내부 프로젝트의 물리 시간/상태/복원 요구를 참고한 설계이다.

1. **사전 상태**: 소재 ID, grade, measured/estimated 태그, H/w/T/a, 입측 위치 및 실제 물리 시각; 설비 ID, R, S, M, E_R, ν_R, 속도·장력, 냉각기 이력.
2. **모델 선택**: hot_strip_sims 또는 hot_strip_slab; material_curve_table 또는 별도 보정 식; cooling_lumped 또는 cooling_1d. 지원하지 않는 재료/형상/조건을 억지로 변환하지 않음.
3. **힘·두께 해**: §2.6의 연립 계산; 경계와 수렴을 검증.
4. **열·변형 갱신**: §3·§5의 물리적 접촉시간 적분 및 질량보존 적용. 발열/열손실과 유틸리티 기록.
5. **이송·패스 간 상태**: 길이 및 속도에서 이동시간 계산, 냉각 구간별 열수지, 재결정 이력 갱신.
6. **계측/검증**: 추정값과 계측값 분리, 센서 신호의 재생은 정책 개입값과 분리.
7. **장부와 결과**: 단위가 명확한 F, h, T, 선진율, kg당 전기·냉각수, 모델 한계 상태, 원본 출처 및 calibration/version. 가상 힘을 실제 하중처럼 표시하지 않음.

업그레이드 순서: ① 실제 롤링 시험의 입력 및 관측량 확보 → ② 1차 두께–힘 연립 및 독립 소재 보간 구현 → ③ 마찰 레버와 냉각계수 식별 → ④ 두 패스 미사용 검증 → ⑤ 강종/설비/운전 범위 확대 → ⑥ 폭·형상 모델 승격. 공장 전체 모델의 목표가 생산량/비용 비교이더라도 물리 검증 없이 잘못된 소재 변화가 다음 패스로 전파되는 것을 허용하지 않는다.

## 10. 조사 한계 및 재현성

- 일반 웹으로 출판사, J-STAGE, Springer, 대학 저자 공개본, Waterloo·McGill 저장소, NIST, ASTM 및 공개 데이터 저장소를 폭넓게 확인했다. Prinz, Gaber, Li, Yao 등 공개 전문/본문과 Munther, Zambrano, Siciliano 등의 PDF 텍스트를 확인했다.
- 여러 PDF에 대해 화면 스크린샷 확인을 시도했으나 캐시 오류로 실패하였다. 따라서 표 이미지에만 존재하는 정확한 숫자는 일부 전사하지 못했다. Zhao 및 Udofia의 표 일부는 출판사 색인의 공개 텍스트에서 확인했고, 원 페이지 전문 접근 제한을 별도로 밝혔다. Misaka와 Hitchcock 원전은 **not found**, 전승식의 원 출처 확인 수준과 한계를 명시했다.
- 모든 운전 숫자는 해당 연구·조건에서 얻은 보고값이다. 공개 연구의 범위가 목표 시뮬레이터의 보증범위라는 증거는 **not found**.
- 실제 독립 불확도까지 갖춘 패스별 갭–두께–하중의 공동 공개 원시 데이터, 대상 강종의 마찰/회복/열계수 완전 독립 측정값, 본 축약 모델을 실행한 미사용 검증 결과: **not found**.
- 사용자 지시가 없는 사항에 대해 열간 평판 금속 스트립을 우선 범위로 선택했고, 기본 Sims 모드와 명시적 마찰 모드를 분리했다. §8의 두 패스 명목 시험 이력 및 설명용 허용오차는 설계 예시이며 관측 사실 또는 확정 규격이 아니다.

## 11. 권고사항–근거 URL 대응표 (최종)

| ID | 권고사항 | 증거 수준 | 근거 URL (전체 주소) |
|---|---|---|---|
| R01 | 실제 갭과 출측 두께를 분리하고 스탠드 강성으로 연성 | 확립된 선형 근사·산업 적용 | https://doi.org/10.1115/1.4043575 ; https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf ; https://doi.org/10.1186/s44147-022-00145-w ; https://doi.org/10.1016/S0924-0136(97)02917-8 |
| R02 | Sims 압력계수와 Hitchcock 반경을 기본 하중 모델로 사용 | 조건부 관행 | https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; https://doi.org/10.1243/PIME_PROC_1950_163_018_02 ; https://doi.org/10.1115/1.4043575 ; https://doi.org/10.1186/s44147-022-00145-w |
| R03 | 윤활/속도 레버는 Coulomb–전단한계 슬래브 모델로 분리 | 이론 기반 구현 제안 | https://doi.org/10.1243/PIME_PROC_1943_150_025_02 ; https://doi.org/10.3390/ma16072787 ; https://doi.org/10.3390/met10111417 |
| R04 | 마찰을 강종·스케일·속도·온도별로 식별하고 힘·토크·슬립을 함께 측정 | 독립 입력 및 역산 구별 필요 | https://uwspace.uwaterloo.ca/items/b8d3ab91-eed6-43d6-8722-045e38982d6f/full ; https://doi.org/10.1016/S0924-0136(98)00392-6 ; https://doi.org/10.1016/S0007-8506(07)62310-5 ; https://doi.org/10.1016/S0924-0136(01)01176-1 |
| R05 | 롤/스탠드 계수는 해당 설비의 독립 교정, 비원형 접촉이면 고급 롤 모델 | 실측 실패 사례·조건부 | https://www.mdpi.com/2227-9717/14/8/1209 ; https://www.jstage.jst.go.jp/article/isijinternational/58/4/58_ISIJINT-2017-623/_html/-char/en ; https://doi.org/10.1016/S0924-0136(97)02917-8 |
| R06 | 독립 고온 압축 곡선에서 평균 유동응력을 구함 | 재료 시험 관행 | https://store.astm.org/standards/e209 ; https://doi.org/10.1016/0924-0136(95)01902-2 ; https://data.mendeley.com/datasets/xm85449wg5/1 ; https://doi.org/10.3390/met10111417 |
| R07 | Misaka/Prinz 경험식은 단위·강종·보정범위가 일치할 때만 | 조건부, Misaka 원전 not found | https://www.gorni.eng.br/e/Gorni_SFHTHandbook.pdf ; https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf ; https://www.jstage.jst.go.jp/article/isijinternational1989/36/12/36_12_1500/_article |
| R08 | 재결정 및 잔류 변형률의 패스 이력 전달 | 확립된 현상·축약 상태는 제안 | https://www.jstage.jst.go.jp/article/isijinternational1989/36/12/36_12_1500/_article ; https://www.jstage.jst.go.jp/article/isijinternational1989/36/12/36_12_1507/_article ; https://www.collectionscanada.gc.ca/obj/s4/f2/dsk1/tape8/PQDD_0023/NQ50261.pdf |
| R09 | 질량보존 및 선진율 정의를 모든 스탠드에 일관되게 적용 | 확립된 법칙·정의 | https://doi.org/10.1016/j.jmatprotec.2020.116838 ; https://doi.org/10.1186/s44147-022-00145-w ; https://doi.org/10.1115/1.4043575 |
| R10 | 실제 이송시간을 사용한 양면 열수지 및 복사 모델 | 확립된 법칙·산업 응용 | https://doi.org/10.1088/0965-0393/3/4/002 ; https://doi.org/10.1016/j.applthermaleng.2007.03.009 ; https://physics.nist.gov/cgi-bin/cuu/Value?sigma |
| R11 | 롤 접촉 HTC와 분무 HTC를 별개로 보정 | 조건부 실험값 | https://doi.org/10.4028/www.scientific.net/KEM.504-506.1043 ; https://doi.org/10.1016/j.ijthermalsci.2018.10.026 ; https://doi.org/10.1080/03019233.2021.1872467 |
| R12 | 큰 열구배는 1D 열전도로 승격, 평균온도는 검증 범위에서만 | 물리 기반 제안 | https://doi.org/10.1088/0965-0393/3/4/002 ; https://doi.org/10.1016/j.applthermaleng.2007.03.009 |
| R13 | 전력은 토크·각속도 및 실제 전력계, 냉각수는 실제 유량으로 집계 | 정의·시험 관행 | https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; https://uwspace.uwaterloo.ca/items/b8d3ab91-eed6-43d6-8722-045e38982d6f/full ; https://doi.org/10.1016/j.ijthermalsci.2018.10.026 |
| R14 | Zhao 2패스 수치는 조건부 힘 재현에만 사용 | 실측 집계, 독립 계수/불확도 부족 | https://doi.org/10.1016/j.jmatprotec.2020.116838 ; https://www.sciencedirect.com/science/article/abs/pii/S0924013620302521 |
| R15 | Zambrano, Yao의 다단 실측·계측 위치를 후속 원본 확보 대상으로 사용 | 산업 실험, 원시 파일 부족 | https://www.jstage.jst.go.jp/article/isijinternational1989/43/7/43_7_1030/_article ; https://www.jstage.jst.go.jp/article/isijinternational1989/43/7/43_7_1030/_pdf/-char/en ; https://doi.org/10.3390/met10111417 |
| R16 | Munther의 힘·토크·슬립 동시 시험을 마찰 식별에 활용 | 실험 기반 역산 | https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/625f4a82-fdd0-4dac-acce-c5785bb43bb3/content ; https://doi.org/10.1016/S0924-0136(98)00392-6 |
| R17 | 산업 집계 평균을 개별 코일 이력 또는 계측 불확도로 사용하지 않음 | 데이터의 성격에 따른 제한 | https://doi.org/10.3390/met15121346 ; https://www.mdpi.com/2075-4701/15/12/1346 |
| R18 | 크라운·폭 퍼짐·응력완화는 평면변형 평균 모델과 별개 | 실측 및 고급 모델 근거 | https://doi.org/10.3390/met10111417 ; https://doi.org/10.1016/j.jmatprotec.2020.116838 ; https://doi.org/10.1007/s00170-023-11584-x |
| R19 | 검증 전에 목적 기반 허용오차, 독립 코일, 입력·모델 동결, 불확도 예산 등록 | 사전등록 제안·공인 계측 지침 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| R20 | 미사용 공동 두께·힘 검증 및 원시 불확도가 없으면 승인 보류 | not found 및 연구 판정 제안 | https://doi.org/10.1016/j.jmatprotec.2020.116838 ; https://doi.org/10.3390/met10111417 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
