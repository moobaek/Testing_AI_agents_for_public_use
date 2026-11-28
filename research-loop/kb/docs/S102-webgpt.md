---
id: S102-webgpt
question_id: S102
domain: semiconductor-processes
source: webgpt
title: 회전 도포의 최종 막 두께와 감광액 손실
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — RESIST_COAT 행의 공정 모델·실측 연결 한계
---
# S102 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S102 연구보고서 — 스핀코팅 후 포토레지스트 건조막 두께의 축약 물리 모델

조사 기준일: 2026-11-28. 일반 웹 검색 및 공개 논문·원문 사본·제조사 자료·표준기관 자료 조사. Deep Research 미사용.

## 0. 결론 및 증거 수준

**권고: 1차 구현은 Meyerhofer(1978)의 점성 유출–용매 증발 결합 모델을 비휘발성 성분과 용매의 두 상태변수로 구현한다.** 고정 회전수에서의 최종 두께를 빠르게 구하는 경우에는 Meyerhofer 또는 Danglad-Flores 등의 전이 두께 근사를 사용하고, 특정 레지스트·장비·레시피의 반복 생산에는 검증된 회전수–막 두께 경험식을 선택적으로 사용한다. 반경 방향 불균일, 에지 비드, 농도 구배, 경화 및 잔류 용매는 별도 모델과 별도 검증 항목으로 취급한다. 근거: https://doi.org/10.1063/1.325357 ; https://doi.org/10.1016/j.ces.2018.01.012 ; https://doi.org/10.1063/1.343754 ; https://doi.org/10.1063/1.334049

이 보고서에서 다음 분류를 사용한다.

| 표기 | 의미 |
|---|---|
| 확립 | 명시된 가정 아래 유도된 물리식 또는 공개 원문에서 실험으로 관측된 결과. 모든 재료에 보편적으로 적용된다는 의미는 아니다. |
| 관행 | 장비·재료 공급사 또는 연구시설에서 사용하는 계측·공정 방법. 개별 장비에서 재검증해야 한다. |
| 논쟁/제한 | 단순화의 타당성이 조건에 따라 달라지거나, 원문 간 수치·단위 해석이 일치하지 않거나, 독립 증거가 부족한 사항. |
| 제안 | 시뮬레이터에 적용하기 위해 본 보고서가 선택한 설계·검증 방법. 출처의 직접 주장과 구분한다. |
| not found | 이번 조사에서 요청 조건을 충족하는 공개 증거를 찾지 못했다. 존재하지 않는다는 단정은 아니다. |

핵심 판정:

| 요구 | 판정 | 근거 |
|---|---|---|
| 입력과 출력, 보존식 | 확보 | Meyerhofer 원문, Flack 등의 원문: https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf |
| 회전수에 따른 두께 법칙 | 확보, 조건부 | https://doi.org/10.1063/1.325357 ; https://doi.org/10.1016/j.ces.2018.01.012 |
| 독립 점도 측정 | 일부 확보 | Meyerhofer의 Mark II' 측정 및 제조사 로트 규격: https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf ; https://www.lsu.edu/camd/files/AZSeries.pdf |
| 독립 증발 계수 | 순수 용매는 확보, 실제 상용 레지스트의 전체 농도 범위는 not found | https://doi.org/10.1002/eng2.12390 |
| 다중 회전수별 반경 프로파일 | 공개 그림 확보 | https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf ; https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf |
| 위 그림에 대응하는 기계 판독 원시 표, 개별 장비의 교정 불확도, 모든 입력 이력 | not found | 위 두 실험의 논문 본문·그림·표와 구분 |
| 완전 독립 검증 | 미수행. 사전 등록 가능한 구체적인 새 실험 설계 제공 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |

따라서 구현 가능한 물리식과 완전히 검증된 양산 공정 모델은 구분한다. 현재의 공개 증거만으로 특정 DUV용 상용 레지스트 전체에 대한 수치 정확도를 승인할 수는 없다.

## 1. (a) 공정 경계와 계측

### 1.1 무엇을 모델링하는가

[제안] 공정 시작은 깨끗한 웨이퍼 위에 레지스트를 공급하는 시점, 종료는 지정된 최종 회전 및 감속이 끝나고 지정된 대기시간이 경과한 시점으로 한다. 소프트베이크를 포함시키는 경우에는 별도 열·건조 단계로 분리한다. 모델의 목적은 노광 전 유기막의 물질수지와 막 두께를 예측하는 것이며, 노광·현상·식각은 이 모델의 경계 밖이다.

[관행] EPFL CMI 교육시설은 초기 펼침 회전수 500–1000 rpm, 본 회전 1000–6000 rpm, 수 mL 수준의 레지스트 공급을 소개한다. 같은 자료는 회전 후 용매가 약 20–40 wt% 남을 수 있고, 통상 90–120°C의 소프트베이크 후 3–8 wt% 수준이 될 수 있다고 설명한다. 이는 그 시설의 안내 범위이지 모든 포토레지스트의 규격이 아니다. https://www.epfl.ch/research/facilities/cmi/process/photolithography/introductiontophotolithography/

따라서 다음 출력은 서로 다른 관측량이다.

- $h_{\mathrm{spin}}(r)$: 스핀 종료 및 지정된 대기 직후 실제 막 두께 [m].
- $h_{\mathrm{dry,eq}}(r)$: 잔류 용매가 없다고 가정한 비휘발성 성분의 등가 막 두께 [m].
- $h_{\mathrm{bake}}(r)$: 지정된 소프트베이크와 냉각 후 실제 막 두께 [m].
- $w_{v,\mathrm{end}}$: 종료 시 막 전체 질량 대비 잔류 용매 질량분율 [kg/kg].

[확립] Flack 등은 PMMA/chlorobenzene 막에서 스핀 후 160°C, 1시간 베이크가 두께를 약 10% 줄였다고 보고했다. 이를 모든 레지스트의 공통 수축률로 쓰면 안 된다. Flack, Soong, Bell, Hess (1984), Journal of Applied Physics 56, 1199–1206. https://doi.org/10.1063/1.334049 ; 원문 사본 https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf

### 1.2 최소 입력 및 센서 계약

다음 표는 구현용 계측 계약이다. 수식과 기록 항목은 본 보고서의 제안이며, 방법의 근거를 각 행에 붙였다.

| 입력 | 정의·단위·분모 | 실측 및 기록 방법 | 출처 |
|---|---|---|---|
| 회전수 $N(t)$ | rpm, 분당 회전수 | 설정값이 아니라 엔코더/광학 타코미터의 실제 시계열. 펼침·가속·본 회전·감속을 모두 기록. $\omega=2\pi N/60$ [rad/s] | Gómez-Méndez 등 2020의 회전수 측정 및 Table 1: https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf |
| 점도 $\eta(c,T,\dot\gamma)$ | 동점성이 아닌 동적 점도 [Pa·s], 전단응력/전단률 | 온도와 농도별 회전형 레오미터. 희석 용액은 모세관 방식도 가능. 전단률 의존성을 따로 기록 | Flack 등 1984: https://doi.org/10.1063/1.334049 ; ASTM D2196: https://store.astm.org/standards/d2196 |
| 동점도 $\nu$ | $\eta/\rho$ [m²/s]; 1 cSt = $10^{-6}$ m²/s | 모세관 시간·교정 상수 또는 동적 점도와 밀도 조합. ASTM D445의 직접 적용 범위가 모든 레지스트를 보증하는 것은 아님 | https://store.astm.org/standards/d445 ; https://www.lsu.edu/camd/files/AZSeries.pdf |
| 밀도 $\rho$ | 용액 질량/용액 부피 [kg/m³] | 온도 제어 밀도계, 동일 로트. 순수 용매 및 건조 고형분 밀도 별도 | https://www.lsu.edu/camd/files/AZSeries.pdf ; https://doi.org/10.1016/j.ces.2018.01.012 |
| 고형분 질량분율 $w_s$ | 비휘발성 잔류 질량/초기 용액 질량 [kg/kg] | 용액 질량과 정해진 건조 조건 후 잔류 질량의 차이. 질량이 안정화되는지, 열분해·반응·고형분 손실 여부 확인 | ASTM D2369의 일반 코팅재 휘발분 측정 원리: https://store.astm.org/standards/d2369 |
| 용매 질량분율 $w_v$ | 단일 용매/전체 용액 질량, 이성분계에서 $1-w_s$ | 다성분 용매의 경우 성분별 GC 등의 별도 정량 필요. 개별 상용 제품의 GC 교정 자료: not found | 이성분 모델: https://doi.org/10.1063/1.343754 |
| 고형분 체적분율 $c$ | 고형분 등가 체적/전체 막 체적 [m³/m³] | 질량분율·밀도에서 환산하거나 별도 측정. 질량%와 체적%를 혼용하지 않음 | https://doi.org/10.1063/1.325357 ; https://doi.org/10.1016/j.ces.2018.01.012 |
| 공급량 $V_{\mathrm{disp}}$ | 노즐에서 실제 나온 용액 부피 [m³ 또는 mL/wafer] | 사전 계량한 용기에 분사하여 $\Delta m/\rho(T)$로 계산. 공급 시간, 펌프 유량, 실제 잔류량 분리. ISO 8655-6은 피스톤식 체적계량기용 중량법이며 코터 펌프 인증을 대신하지 않음 | https://www.iso.org/standard/75211.html |
| 초기 젖은 막 $h_0(r)$ | 펼침 완료 후의 액체막 두께 [m] | 광학 간섭 또는 독립적인 잔류 용액량/면적. $V_{\mathrm{disp}}/A$는 전량이 균일하게 잔류한 경우에만 성립 | https://doi.org/10.1063/1.325357 ; https://doi.org/10.1002/eng2.12390 |
| 환경 $T$, RH, 배기, 기상 용매 농도 | K, 상대습도 %, 기체 유량 m³/s 또는 유속 m/s, 농도 kg/m³ | 웨이퍼/용액/공기 온도, 배기량, 덮개 상태, 용매 증기 농도 기록 | https://doi.org/10.1002/eng2.12390 ; https://doi.org/10.1063/1.325357 |
| 형상 $R$, $R_e$ | 웨이퍼 반경 및 유효 평가 반경 [m] | 웨이퍼 지름, 노치·플랫, 에지 제외폭과 측정 좌표 기록. 에지 제외는 사전 결정 | https://doi.org/10.11413/nig1987.34.263 ; https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf |

체적 가산성, 이성분 가정일 때의 환산식:

$$
c=\frac{w_s/\rho_s}{w_s/\rho_s+(1-w_s)/\rho_v},\qquad
w_s=\frac{\rho_s c}{\rho_s c+\rho_v(1-c)}.
$$

$\rho_s$는 비휘발 성분 밀도, $\rho_v$는 액체 용매 밀도 [kg/m³]이다. 첨가제의 부피 변화나 혼합 수축을 무시한 정의 기반 환산이다. 관련 모델의 농도·밀도 가정: https://doi.org/10.1063/1.325357 ; https://doi.org/10.1016/j.ces.2018.01.012

[관행] ASTM D2369의 일반 코팅재 휘발분 시험 조건을 상용 포토레지스트에 그대로 사용해 고형분이 정확하다고 주장하지 않는다. 반응성 레지스트나 광활성 성분에 대해 별도 안전·재료별 질량분석 절차가 필요하다. 해당 표준은 일반 코팅재의 휘발분 방법이다. https://store.astm.org/standards/d2369

### 1.3 막 두께와 불확도

[관행] 얇은 투명·반투명 레지스트는 분광 반사계 또는 엘립소미터로, 단차가 준비된 막은 접촉식 프로필로미터로 비교할 수 있다. 광학 역산에는 막과 기판의 광학상수, 층 구조와 측정 조건이 필요하다. 실제 레지스트 반사계 사례는 Gómez-Méndez 등, 프로필로미터 사례는 Chen과 Cheng, 엘립소미터 사례는 Danglad-Flores 등이다. https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf ; https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf ; https://doi.org/10.1016/j.ces.2018.01.012

[제안] 각 측정에 원시 스펙트럼 또는 단차 트레이스, 피팅 모델, 측정 좌표, 기판, 파장 범위, 측정 시각, 반복 횟수, 교정 이력 및 표준불확도를 기록한다. 장비 반복정밀도, 계측 편향, 웨이퍼 내 균일도, 웨이퍼 간 변동은 서로 다른 양이다. 결합 표준불확도와 확장불확도 정의: NIST TN 1297 §§5–6. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty

## 2. (b) 지배 방정식 및 표준 문헌

### 2.1 문헌의 역할

| 논문 (저자·연도·학술지) | 역할·확인 상태 | URL |
|---|---|---|
| A. G. Emslie, F. T. Bonner, L. G. Peck (1958), Flow of a Viscous Liquid on a Rotating Disk, Journal of Applied Physics 29, 858–862 | 비휘발 Newtonian 점성막 기준해. 원 논문의 공개 초록과 Meyerhofer 원문의 재유도 확인. Emslie 원문 전체의 직접 공개 사본은 이번 조사에서 not found | https://doi.org/10.1063/1.1723300 ; https://cir.nii.ac.jp/crid/1360011146201886976 |
| D. Meyerhofer (1978), Characteristics of Resist Films Produced by Spinning, Journal of Applied Physics 49, 3993–3997 | 점성 유출+용매 증발, 농도 의존 점도, 건조 두께 전이 근사. 원문 사본 Eq. (2)–(13), Figs. 1–4 검토 | https://doi.org/10.1063/1.325357 ; https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf |
| W. W. Flack, D. S. Soong, A. T. Bell, D. W. Hess (1984), A Mathematical Model for Spin Coating of Polymer Resists, Journal of Applied Physics 56, 1199–1206 | 농도·전단률 의존 점도, 물질전달, 시간에 따른 반경 두께. 원문 사본 검토 | https://doi.org/10.1063/1.334049 ; https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf |
| D. E. Bornside, C. W. Macosko, L. E. Scriven (1989), Spin Coating: One-Dimensional Model, Journal of Applied Physics 66, 5185–5193 | 깊이 방향 농도 구배, 확산 제한과 잔류 용매. 원문 공개 사본 검토 | https://doi.org/10.1063/1.343754 ; https://diyhpl.us/~nmz787/pdf/Spin_coating__One-dimensional_model.pdf |
| J. Danglad-Flores, S. Eickelmann, H. Riegler (2018), Chemical Engineering Science 179, 257–264 | 희석·농후 용액 건조막 두께, 전이 근사 및 물성 시험. 공개 원문 검토 | https://doi.org/10.1016/j.ces.2018.01.012 ; https://files.core.ac.uk/download/pdf/210777565.pdf |
| J. Danglad-Flores, S. Eickelmann, H. Riegler (2021), Engineering Reports 3, e12390 | 여러 순수 용매에 대한 증발률의 직접 광학 측정 및 이론 비교. 공개 원문 Appendix B, Table B1 검토 | https://doi.org/10.1002/eng2.12390 ; https://pure.mpg.de/pubman/item/item_3290789_7/component/file_3339639/Article.pdf |

위 논문은 모델의 과학적 기준문헌이지 법적·산업 표준으로 통일된 스핀코팅 디지털 트윈 규격은 아니다. 해당 축약 모델에 대한 포토레지스트 전용 공식 검증 합격 표준은 이번 조사에서 not found. 계측과 검증 절차에는 1절 및 5절의 ASTM·ISO·NIST·ASME 문헌을 별도 참조한다.

### 2.2 Emslie–Bonner–Peck: 증발이 없을 때의 점성 유출

[확립, 가정 조건부] 얇고 축대칭인 비압축성 Newtonian 막, 층류, 기판에서 no-slip, 자유표면 전단 0, 반경 방향 압력 구배 및 관성의 고차항을 무시한 윤활 근사에서:

$$
\eta\frac{\partial^2u_r}{\partial z^2}=-\rho\omega^2r,\qquad
u_r(0)=0,\quad \frac{\partial u_r}{\partial z}(h)=0.
$$

$$
u_r(z)=\frac{\omega^2r}{\nu}(hz-z^2/2),\qquad
q(r)=\int_0^h u_r\,dz=\frac{\omega^2rh^3}{3\nu}.
$$

$$
\frac{\partial h}{\partial t}=-\frac1r\frac{\partial(rq)}{\partial r}.
$$

$u_r$ 반경 유속 [m/s], $z$ 두께 좌표 [m], $r$ 반경 [m], $h$ 액막 두께 [m], $\eta$ 동적 점도 [Pa·s], $\rho$ 밀도 [kg/m³], $\nu$ 동점도 [m²/s], $\omega$ 각속도 [rad/s], $q$ 단위 원주 길이당 체적유량 [m²/s]. 원문 근거: Emslie 등 1958 https://doi.org/10.1063/1.1723300 및 Meyerhofer 1978 Eq. (2)–(6) https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf

균일 막, 공간 일정 점도에서:

$$
\dot h=-\frac{2\omega^2}{3\nu}h^3.
$$

일정 $\omega$, 일정 $\nu$, 초기 $h_0$일 때 정확해:

$$
h(t)=\left(h_0^{-2}+\frac{4\omega^2}{3\nu}t\right)^{-1/2}.
$$

이는 액체막의 유출을 설명할 뿐 용매 증발이나 최종 고형분 두께를 직접 계산하지 않는다. 같은 문헌: https://doi.org/10.1063/1.1723300 ; https://doi.org/10.1063/1.325357

### 2.3 Meyerhofer: 고형분과 용매의 두 상태 모델

[확립, 두께 방향 완전 혼합 가정] 원문 Eq. (7)–(9)의 구조를 시뮬레이터 기호로 다시 쓰면:

$$
h=S+L,\qquad c=\frac{S}{S+L},\qquad F=\frac{2\omega(t)^2 h^3}{3\nu(c,T)}.
$$

$$
\dot S=-cF,\qquad
\dot L=-(1-c)F-E,\qquad
\dot h=-F-E.
$$

$$
\dot c=\frac{cE}{h}.
$$

| 기호 | 의미 | 단위 |
|---|---|---|
| $S$ | 비휘발성 성분의 등가 두께; 그 체적을 막 면적으로 나눈 값 | m |
| $L$ | 용매의 등가 두께; 그 체적을 막 면적으로 나눈 값 | m |
| $F$ | 점성 유출에 의한 막 감소율 | m/s |
| $E$ | 용매가 기상으로 제거되는 등가 두께 감소율 | m/s |
| $c$ | 비휘발성 성분의 체적분율 | 1 |
| $\nu(c,T)$ | 농도·온도 의존 동점도 | m²/s |
| $A$ | 완전히 젖은 평가 영역의 면적 | m² |

유출은 혼합물의 현재 조성에 비례하고, 증발은 용매 상태만 직접 감소시킨다. 마지막 농도식은 앞의 두 보존식에서 유도했다. Meyerhofer (1978), https://doi.org/10.1063/1.325357 ; 원문 https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf

[제안] 이 모델은 재료 상태 전이를 표현하기 적합하다. $S,L$을 저장하고 시각·회전 이력·온도·환경과 함께 복원한다. 한 공정 틱 동안의 유출량과 증발량을 별도 장부로 보존한다. 고형분은 증발하지 않는 것으로 설정하며, 반응 또는 비휘발성 성분의 손실을 다룰 경우 별도 반응 모델이 필요하다.

### 2.4 기상 물질전달과 증발 계수

[확립, 제한 조건부] 회전 원판 위 기상 경계층의 대류 물질전달에 근거한 단일 순수 용매의 대표적인 근사는:

$$
E=a\sqrt{\omega},\qquad
a\simeq0.4\sqrt{D_{v,a}}\frac{P_v^* M_v}{\rho_v R_g T}.
$$

| 기호 | 정의 | 단위 |
|---|---|---|
| $a$ | 각속도 기반 증발 계수 | m·s$^{-1/2}$ (rad를 무차원으로 취급) |
| $D_{v,a}$ | 공기 중 용매 증기의 이성분 확산계수 | m²/s |
| $P_v^*$ | 순수 용매 포화 증기압 | Pa |
| $M_v$ | 용매 몰질량 | kg/mol |
| $\rho_v$ | 액체 용매 밀도 | kg/m³ |
| $R_g$ | 기체상수 | J/(mol·K) |
| $T$ | 절대온도 | K |

Danglad-Flores 등 (2021), Engineering Reports, Eq. (7) 및 증발계수식. https://doi.org/10.1002/eng2.12390 ; https://pure.mpg.de/pubman/item/item_3290789_7/component/file_3339639/Article.pdf

기상 용매 농도가 무시할 수 없거나 비이상 용액인 경우에는 계면 증기압/기상 농도 차이를 반영해야 한다. [제안] 일반화된 질량유속 표현으로

$$
J_v=k_m(C_{v,i}-C_{v,\infty}),\qquad E=J_v/\rho_v
$$

를 쓰고, $J_v$ [kg/(m²·s)], $k_m$ [m/s], $C_{v,i}$와 $C_{v,\infty}$ [kg/m³]를 별도 정의한다. 이상 용액 근사에서 계면 증기압은 용매 몰분율을 이용하며, 질량분율을 그대로 대신 넣지 않는다. 비이상 용액이면 용매 활동도/활동도 계수 측정이 필요하다. 순수 용매 및 기상 조건 근거: https://doi.org/10.1002/eng2.12390

[논쟁/제한] 이 식은 열린 회전체의 공기 유동 조건을 전제로 한다. 회전수가 0일 때 증발이 0이라고 볼 수 없고, 밀폐·배기·용매 축적이 달라지면 계수를 재측정해야 한다. Meyerhofer는 덮개 구조에 따라 유효 증발이 달라졌음을 보고했고, Danglad-Flores 등은 외부 유동 조건의 영향을 명시했다. https://doi.org/10.1063/1.325357 ; https://doi.org/10.1002/eng2.12390

### 2.5 점성 지배에서 증발 지배로의 전이

[확립, 축약 근사] Danglad-Flores 등(2018)의 희석 용액 전이 근사는 유출에 의한 전체 액막 감소율과 증발에 의한 감소율을 같게 두어

$$
h_{\mathrm{tr}}=\left(\frac{3\nu_0 E}{2\omega^2}\right)^{1/3}
$$

를 얻는다. 이후 대부분의 용매가 제거되고 고형분 유출이 무시된다고 가정하면:

$$
h_{\mathrm{dry,eq}}\simeq c_0 h_{\mathrm{tr}}.
$$

질량분율로 입력할 경우 혼합물 밀도 $\rho_0$, 건조막 밀도 $\rho_s$를 사용하여 $c_0=w_{s,0}\rho_0/\rho_s$로 환산한다(체적 가산성 가정). https://doi.org/10.1016/j.ces.2018.01.012 ; https://files.core.ac.uk/download/pdf/210777565.pdf

Meyerhofer(1978)의 Eq. (10)–(11)은 전체 유출 대신 용매 유출 $(1-c_0)F$와 증발률 $E$의 균형으로 표현된다.

$$
h_f\simeq c_0\left[\frac{3\nu_0 E}{2(1-c_0)\omega^2}\right]^{1/3}.
$$

초기 고형분 공급이 충분하고, 전이까지의 농도 변화가 제한적이라는 근사이다. 원문은 초기 고형분 등가 두께가 계산된 최종 두께의 약 두 배 이상인 상황을 조건으로 논의하며, 예시 계산에서는 전이 근사 0.42 µm와 수치해 0.54 µm가 차이 난다. 이 두 숫자는 실제 측정값이 아닌 모델 계산 사례이다. https://doi.org/10.1063/1.325357 ; https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf

$E\propto\omega^b$일 때 위 식에서 다음 스케일링이 유도된다.

$$
h_f\propto\omega^{-(2-b)/3}.
$$

증발률이 회전수의 제곱근에 비례한다면 지수는 $-1/2$이며, 증발률을 일정하다고 가정하면 $-2/3$이다. 두 지수를 동일한 물리 조건의 경쟁 경험식으로 오해하지 않는다. https://doi.org/10.1063/1.325357 ; https://doi.org/10.1016/j.ces.2018.01.012

[관행/제안] 고정된 로트·환경·장비·시간·베이크 조건에서 빠른 평가용 경험식을 다음처럼 별도로 사용할 수 있다.

$$
h_{\mathrm{emp}}=h_{\mathrm{ref}}\left(\frac{N}{N_{\mathrm{ref}}}\right)^{-n}.
$$

$h_{\mathrm{ref}}$는 기준 회전수에서의 실측 두께 [nm], $N,N_{\mathrm{ref}}$는 같은 rpm 단위, $n$은 무차원 보정 지수이다. $n$과 $h_{\mathrm{ref}}$는 두께를 이용해 맞추는 보정 계수이지 독립 측정 물성으로 분류하지 않는다. 공급사 회전 곡선 예: https://www.lsu.edu/camd/files/AZSeries.pdf

### 2.6 농도 구배 및 비Newtonian 확장

[확립] Bornside 등(1989)의 깊이 방향 용매 수송 모델은 농도 구배와 확산 제한을 고려한다. 질량평균 유속 등 상세 가정은 원문을 따르고, 축약 형태는:

$$
\partial_t x_v+u_z\partial_z x_v
=\partial_z\left[D(x_v,T)\partial_z x_v\right].
$$

$x_v$는 용매 농도에 대응하는 무차원 조성 변수(원문 조성 정의와 일치시켜야 함), $u_z$는 깊이 방향 유속 [m/s], $D$는 액막 내 유효 확산계수 [m²/s]. 기판에서는 용매 불투과, 자유표면에서는 기상 물질전달과 연결한다. 깊이별 조성이 달라져 표면 농후층이 형성되거나 잔류 용매가 갇히면 완전 혼합 모델의 예측력이 낮아진다. Bornside, Macosko, Scriven (1989), Journal of Applied Physics 66, 5185–5193. https://doi.org/10.1063/1.343754 ; https://diyhpl.us/~nmz787/pdf/Spin_coating__One-dimensional_model.pdf

[제안] 두께 방향 혼합 시간과 증발 시간의 비를 경고 지표로 사용할 수 있다.

$$
t_{\mathrm{diff}}=h^2/D,\qquad t_{\mathrm{evap}}=L/E,\qquad
\Pi=t_{\mathrm{diff}}/t_{\mathrm{evap}}.
$$

각 시간의 단위는 s, $\Pi$는 무차원이다. $D,E,L>0$에서만 사용한다. $\Pi$가 충분히 작을 때 균일 조성 가정에 유리하다는 시간척도 논리이며, 특정 레지스트에 대해 보편적인 합격 임계값은 not found. 해당 임계값은 모델과 실측을 함께 사용해 등록한다. 물리적 근거: https://doi.org/10.1063/1.343754

Flack 등의 PMMA 연구는 고농도에서 전단률에 따른 점도 변화와 급격한 회전 시작의 영향을 고려했다. 따라서 비Newtonian 효과가 관측된 경우 $\eta(c,T)$만으로 부족하며 전단률 의존 모델이 필요하다. https://doi.org/10.1063/1.334049

## 3. 이산시간 구현 규격 (제안)

### 3.1 상태 전이와 보존

공장 사건 틱의 길이를 곧바로 스핀코팅 수치 적분 간격으로 사용하지 않는다. 입력 레시피의 회전수·가속도·공급·온도 단계가 바뀌는 시점에 내부 물리 적분을 분할한다. 물류판의 시간 단위를 웨이퍼 장비에 강제하지 않는 설계이다.

점도와 각속도를 한 내부 스텝 $\Delta t$ [s] 동안 고정하는 operator splitting을 제안한다. 초기 $h=S+L>0$에서:

$$
h^*=\left[h^{-2}+\frac{4\omega^2\Delta t}{3\nu}\right]^{-1/2},
\quad f=h^*/h.
$$

$$
S^*=fS,\qquad L^*=fL.
$$

$$
S^{k+1}=S^*,\qquad
L^{k+1}=L^*-\min(L^*,E\Delta t).
$$

첫 하위 스텝은 Emslie 기준해, 두 번째는 용매만 제거하는 보존식을 사용한다. 근거: https://doi.org/10.1063/1.1723300 ; https://doi.org/10.1063/1.325357

위 스킴 자체는 본 보고서의 구현 제안이며 원문의 특정 수치 알고리즘을 재현했다는 의미는 아니다. 매 스텝에서 농도·온도·증발 계수를 갱신한다. 급격한 변화, 고형화, 용매 고갈은 스텝 내부 이벤트로 분리한다. 단순 clipping으로 물리 오류를 숨기지 않고, 줄어든 실제 용매량을 장부에 넣는다. $L=0$이고 고형화한 막에는 더 이상 액체 원심유출식을 적용하지 않는다. 흐름 정지 조건은 재료별 레올로지·실측으로 정해야 하며, 일반적인 $c_g$ 또는 $\eta_{\mathrm{arrest}}$ 값은 not found.

질량 장부는 체적 가산성·균일 조성에서:

$$
m_s=A\rho_sS,\quad m_v=A\rho_vL,
$$

$$
\Delta V_{\mathrm{out}}=A[(S-S^*)+(L-L^*)],\quad
\Delta m_{\mathrm{evap}}=A\rho_v(L^*-L^{k+1}).
$$

$m_s,m_v,\Delta m_{\mathrm{evap}}$ [kg], $\Delta V_{\mathrm{out}}$ [m³]. 유출된 고형분·용매도 각각 질량으로 변환해 초기 투입 질량과 비교한다. 초기 공급량 전체와 펼침 후 잔류량 차이는 초기 배출 장부에 기록한다. 유출과 증발을 중복 차감하면 안 된다.

### 3.2 유효 영역의 반경 모델

가장 작은 모델(M0)은 균일 두께를 출력하며 반경별 실측 차이를 예측한다고 표시하지 않는다. 면적 평균 두께:

$$
\overline h_A=\frac{2}{R_e^2}\int_0^{R_e}r h(r)\,dr.
$$

균일 축대칭 막에 대한 정의이며, 노치 또는 일부 면적 제외가 있으면 실제 유효 면적으로 가중한다. 반경 측정 근거: https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf ; https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf

M1로 간단한 경험적 반경 보정을 사용할 경우(본 보고서 제안):

$$
x=r/R_e,\qquad h(r)=\overline h_A[1+b_2(x^2-1/2)].
$$

$b_2$ 무차원, 사전 지정 반경에서 보정하며 $h>0$을 제약한다. $x^2$의 원판 면적 평균이 $1/2$이므로 평균을 보존한다. $b_2$의 독립 물성값 또는 상용 레지스트 공통 범위는 not found. 에지 비드와 국소 파동에는 부적합하다.

M2로 반경 유한체적을 사용하면 각 고리에서 $2\pi r q$ [m³/s]의 경계 플럭스를 계산하고 조성별 유출량과 면적별 증발량을 보존할 수 있다. 단, 모세관 압력, 표면장력, 접촉선, 기판 요철 등을 생략한 원심유출 PDE로 에지 비드까지 재현할 수 있다고 주장하지 않는다. Flack 등(1984)의 반경 실험과 Chen·Cheng(2001)의 두꺼운 SU-8 사례가 확장 필요성을 보여준다. https://doi.org/10.1063/1.334049 ; https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf

### 3.3 엔진에 저장할 최소 계약

| 종류 | 제안 필드 |
|---|---|
| 입력 이력 | recipe_id, resist_lot, substrate, radius_m, dispense_volume_m3, dispense_history, omega_history_rad_s, temperature_history_K, exhaust_history, RH_history, time_after_spin_s |
| 재료 | rho_s, rho_v, initial_solids_mass_fraction, viscosity_model_id, viscosity_valid_domain, evaporation_model_id, evaporation_valid_domain, optional_diffusion_model_id |
| 상태 | t, S_m, L_m, flow_arrested, retained_mass_s_kg, retained_mass_v_kg, drained_mass_s_kg, drained_mass_v_kg, evaporated_mass_kg |
| 출력 | h_spin_nm, h_dry_eq_nm, residual_solvent_mass_fraction, h_bake_nm(베이크 모델이 있을 때만), radial_profile_nm(유효한 공간 모델이 있을 때만) |
| 검증 | dataset_id, parameter_source_url, calibration_partition, validation_partition, model_hash, numerical_tolerance, uncertainty, validity_flags |

단위 강제, 저장/복원, 시간 경계 보존, 파라미터 출처 추적은 프로젝트의 공통 물리 엔진에 맞춘 설계 선택이다. 실제 레지스트 물성의 범위는 다음 절에서 별도 제한한다.

## 4. (c) 출판 계수·실측 조건·적용 한계

### 4.1 실제 레지스트의 점도와 Meyerhofer 계수

Meyerhofer (1978), 원문 Eq. (9), Eq. (12), Eq. (13), Figs. 1–4. 원문: https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf ; DOI https://doi.org/10.1063/1.325357

| 수치·관계 | 조건·측정 방법 | 증거 성격 |
|---|---|---|
| $\nu(c)=1.18\times10^{-6}+1.00\times10^{-4}c^2$ m²/s | Mark II' 레지스트, methyl cellosolve acetate 희석, 25°C, 초기 조성 범위 $c=0.025$–0.20(체적분율) | 원문의 점도 실측 기반 상관식. 최종 두께에 맞춰 추정한 점도와 다름 |
| $\nu=1.2425\times10^{-6}$–$5.18\times10^{-6}$ m²/s | 위 구간 끝점에서 산출 | 실측 원식의 계산 범위; 별도 독립 관측값은 아님 |
| $E=6.32\times10^{-9}\sqrt{N}$ m/s | 위 레지스트 실험, $N$은 rpm 숫자 | 최종 두께의 한 점을 이용한 역추정. **독립 증발 측정값으로 등록 금지** |
| $a=1.953\times10^{-8}$ m·s$^{-1/2}$ | $E=a\sqrt{\omega}$, $\omega=2\pi N/60$로 단위 환산 | 위 역추정값의 환산 |
| $E\approx0.200$ µm/s (1000 rpm), $0.424$ µm/s (4500 rpm) | 같은 식의 예시 계산 | 실측 범위라는 의미 아님 |
| 덮개/유동 조건 변경에 따른 유효 증발률 변화 약 2–3배 | 장비 구조의 비교 | 같은 계수의 장비 간 이식 위험을 보여주는 결과. 다른 장비의 범용 보정 배수는 아님 |
| 분광 두께 판독 정밀도 약 ±2 nm | 해당 실험의 광학 두께 측정 | 원문에 보고된 정밀도. 신뢰수준·교정·전체 확장불확도는 not found |

실험 기판은 5 cm × 5 cm 유리이며 초기에는 충분히 덮이는 액량(약 1 mm 이상 두께)을 사용했다. Mark II'와 AZ1350을 조사했고, 조성 및 회전수에 따른 두께 변화를 비교하였다. 급격한 회전수 상승 과정은 장비 및 초기 액막 상태에 민감하다. 원문의 특정 기판·용매·환경 결과를 300 mm 웨이퍼 또는 PGMEA 기반 DUV 레지스트의 기본값으로 가져오지 않는다. https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf

### 4.2 제조사 데이터: AZ 1500 계열

AZ 1500 Series 제조사 기술자료(LSU CAMD 공개 미러, p.1–2). https://www.lsu.edu/camd/files/AZSeries.pdf

| 제품 | 25°C 동점도 [cSt] | 고형분 표 기재값 [%] | 비고 |
|---|---:|---:|---|
| AZ 1512 | 18.7 ± 1.0 | 26.0 ± 0.9 | PGMEA 용매 계열 |
| AZ 1512 SFD | 18.8 ± 1.0 | 26.2 ± 0.9 | 같은 기술자료 |
| AZ 1518 | 34.2 ± 1.5 | 29.9 ± 1.0 | 같은 기술자료 |
| AZ 1518 SFD | 34.5 ± 1.5 | 30.1 ± 1.0 | 같은 기술자료 |

자료의 고형분 %는 해당 표에서 분모가 충분히 명시되어 있지 않으므로, 질량%로 사용할 때는 로트별 공급사 확인 또는 중량법 실측을 요구한다. 표의 ±는 제품 규격이며 독립 계측의 확장불확도가 아니다. 같은 자료의 25°C specific gravity는 1512 계열 약 1.040 ± 0.010, 1518 계열 약 1.055 ± 0.010이다. 초기 동점도 사양만으로 농후화 곡선을 만들 수 없다. https://www.lsu.edu/camd/files/AZSeries.pdf

제조사 스핀 곡선에서 90°C, 30분 베이크 조건으로 기재된 두께:

| 회전수 [rpm] | AZ 1512 [µm] | AZ 1518 [µm] |
|---:|---:|---:|
| 3000 | 1.42 | 2.05 |
| 4000 | 1.22 | 1.76 |
| 5000 | 1.09 | 1.57 |
| 6000 | 0.99 | 1.43 |
| 7000 | 0.91 | 1.32 |

출처: 동일 제조사 자료의 스핀 곡선 표. https://www.lsu.edu/camd/files/AZSeries.pdf

이 두께 곡선에는 잔류 용매 변화와 베이크가 포함될 수 있으므로 순수 스핀 종료 모델의 독립 검증 데이터로 사용하면 안 된다. 제조사 곡선의 개별 웨이퍼 원시 프로파일, 정확한 가속 이력, 모든 분사 조건, 계측기 불확도는 not found.

### 4.3 제조사 데이터: ma-P 1200 계열

micro resist technology의 ma-P 1200 series 제품 페이지는 25°C, 전단률 1000 s$^{-1}$에서의 점도와 3000 rpm 기준 막 두께 등급을 제공한다. https://microresist.de/en/produkt/ma-p-1200-series-ma-p-1275-hv/

| 제품 | 동적 점도 [mPa·s] | 출처·조건 |
|---|---:|---|
| ma-P 1205 | 5 | 25°C, 1000 s$^{-1}$ |
| ma-P 1210 | 12 | 동일 |
| ma-P 1215 | 22 | 동일 |
| ma-P 1225 | 50 | 동일 |
| ma-P 1240 | 125 | 동일 |
| ma-P 1275 | 460 | 동일 |
| ma-P 1275 HV | 1100 | 동일 |

전체 범위 5–1100 mPa·s는 서로 다른 제품 등급의 초기 점도 범위이다. 하나의 제품이 건조하면서 그 범위를 지나간다는 의미가 아니다. 정확한 농도별 점도 곡선, 증발 계수, 제조사 측정 불확도: not found. 제조사의 권장 소프트베이크 온도 100–105°C는 해당 제품군에 관한 안내이다. https://microresist.de/en/produkt/ma-p-1200-series-ma-p-1275-hv/

### 4.4 PMMA 모델의 추가 물성 실험

Flack, Soong, Bell, Hess (1984), Journal of Applied Physics 56, 1199–1206. https://doi.org/10.1063/1.334049 ; https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf

| 항목 | 보고된 조건 |
|---|---|
| 용액 | PMMA/chlorobenzene, 2, 4, 6, 9 wt% |
| 기판 | 2인치 및 3인치 Si |
| 공급량 | 약 2 mL |
| 최종 회전수 | 500–4000 rpm |
| 표준적인 가속 시간 | 약 1 s |
| 건조 시간 | 약 20 s부터 120 s 초과까지 |
| 점도 측정 | 2·4·6 wt%는 모세관, 9 wt%는 낙구법(낮은 Re 조건), 고농도 40·60 wt%는 회전형 측정으로 전단률 영향 조사 |
| 막 두께 | IBM 7840 간섭계, 굴절률 1.49 사용 |
| 두께 계측 불확도 | not found |
| 확산계수 독립성 | 논문에서 일부 확산 관련 물성을 타 용매계 자료 또는 상관식을 이용함. 해당 PMMA/chlorobenzene의 전 농도 범위 독립 확산 측정으로 인정하지 않음 |

모든 수치는 위 논문의 실험·모델 조건이다. 실제 DUV용 화학증폭형 포토레지스트와 동일한 물성으로 간주하지 않는다. 논문 Fig. 4의 평균 두께 비교에서 희석 2 wt%에 대한 모델 성능 한계가 나타나고, 전단 박화 무시는 두께를 과대 예측할 수 있다. Fig. 9–10에서 반경 불균일 및 가속 이력의 중요성을 확인할 수 있다. https://doi.org/10.1063/1.334049

### 4.5 직접 측정된 순수 용매 증발 계수

Danglad-Flores, Eickelmann, Riegler (2021), Engineering Reports 3, e12390. 원문 Appendix B Table B1에 제시된 $E=a\sqrt{\omega}$ 계수의 실험값과 이론값. 논문은 회전 중 광학 간섭 측정으로 막 두께의 말기 선형 감소 기울기를 직접 얻었다. 실험 장치는 2 cm × 2 cm 기판, 약 3 cm 척, 26°C의 일반 실험실 대기, 지향성 송풍이 없는 조건, 동적 공급 약 0.2 mL, 445 nm 광원 및 고속 촬영을 사용했다. https://doi.org/10.1002/eng2.12390 ; https://pure.mpg.de/pubman/item/item_3290789_7/component/file_3339639/Article.pdf

아래 계수는 Table B1의 기재값을 원문 표기 기준으로 인용한다(표 단위: $10^{-6}$ m·s$^{-1/2}$, 아래 단위 감사 주의).

| 순수 용매 | 실험 $a$ | 이론 $a$ |
|---|---:|---:|
| Water | 0.07 | 0.05 |
| Toluene | 0.18 | 0.19 |
| Ethyl acetate | 0.61 | 0.58 |
| Chloroform | 1.11 | 1.01 |
| THF | 0.68 | 0.80 |
| DMF | 0.01 | 0.02 |
| Heptane | 0.37 | 0.39 |
| Octane | 0.12 | 0.12 |
| Nonane | 0.04 | 0.04 |
| Decane | 0.01 | 0.02 |
| Methylcyclohexane | 0.29 | 0.35 |

물 실험의 상대습도는 40 ± 1%로 명시되었다. 위 실험 기재값의 범위 0.01–1.11은 위 단위와 용매 집합에서만 성립하며 상용 레지스트의 증발 계수 범위로 간주하지 않는다. https://pure.mpg.de/pubman/item/item_3290789_7/component/file_3339639/Article.pdf

**단위·일관성 감사(중요).** 이 원문의 Appendix B 설명에는 1000 rpm과 16.7 s$^{-1}$의 연결이 보이는데 이는 회전 빈도(rev/s)이며 각속도(rad/s)라면 104.72 rad/s이다. 또한 본문에 표시된 일부 toluene/nonane 증발률 숫자와 표 계수의 연결에는 일관성 확인이 필요한 부분이 있다. 따라서 위 표를 출판 기재 범위로 보존하되, SI 구현 계수의 확정값으로 바로 채택하지 않는다. 원시 시간–두께·회전수 데이터로 $-\dot h/\sqrt{\omega}$를 재계산하거나 저자 정의와 단위의 명확한 확인이 선행되어야 한다. 공개 다운로드 가능한 해당 원시 시계열 표와 계수별 교정 불확도: not found. 원문 출처: https://doi.org/10.1002/eng2.12390 ; https://pure.mpg.de/pubman/item/item_3290789_7/component/file_3339639/Article.pdf

PGMEA 등 실제 생산용 레지스트 용매 및 혼합 용매에 대한 동일 장비·동일 배기 조건의 독립 $E(c,T,\omega)$ 측정 범위: not found. 위 Table B1로 PGMEA 값을 대체하지 않는다.

[제안] 다음 독립 계측을 우선한다. 기판 위 충분히 젖은 순수 용매 막의 시간별 두께를 측정하고 유출 항이 작아지는 구간의 기울기를 얻는다. 기판 온도·기상 조건을 기록하고 서로 다른 회전수로 $E$ 대 $\sqrt{\omega}$의 잔차를 확인한다. 상용 레지스트에는 별도의 농도별 용매 활동도 또는 유효 증발률·확산 측정을 사용한다. 최종 두께를 이용해 $a$를 맞춘 데이터는 calibration이지 independent property measurement가 아니다.

### 4.6 적용 범위 및 실패 조건

| 조건 | 관측된 증거 또는 제한 | 구현 판정·출처 |
|---|---|---|
| 희석 용액과 농후 용액 | Danglad-Flores 등 2018의 희석 조건(약 0.02 질량분율)에서는 단순 근사가 유용하지만 0.15 질량분율에서 순수 용매 점도에 기반한 영차 근사가 3배 이상 낮게 예측되는 사례가 있다. 해당 연구는 25°C에서 농도별 점도를 측정했다 | 초기 물성 고정 근사와 농도 의존 모델을 분리. https://doi.org/10.1016/j.ces.2018.01.012 ; https://files.core.ac.uk/download/pdf/210777565.pdf |
| 기상 조건 | 2021 연구의 적용 논의는 대략 1–10 cm급 기판, 500–3000 rpm 수준의 일반 조건과 작은 외부 유동(약 0.1–0.2 m/s 이하 수준)을 전제로 한다. 장비별 경계와 단위 확인 필요 | 덮개·배기·주변 용매 농도 변경 시 $E$ 재계측. https://doi.org/10.1002/eng2.12390 |
| 웨이퍼 크기 | Yada, Maejima, Aoki (1997), Journal of Japanese Society of Printing Science and Technology 34(4), 263–271: 회전 초반과 후반의 막 두께에 기판 지름의 영향이 달라지는 관측 | 50 mm에서 보정한 모델을 200/300 mm에 무검증 이식하지 않음. https://doi.org/10.11413/nig1987.34.263 ; https://www.jstage.jst.go.jp/article/nig1987/34/4/34_4_263/_article/-char/en |
| 급격한 가속·반경 파동 | Flack 등 1984의 가속시간 변경 실험은 반경 불균일과 모델 한계를 보여준다 | 실제 $\omega(t)$를 사용. 평균 모델은 파동 예측 제외. https://doi.org/10.1063/1.334049 |
| 고농도·비Newtonian 유동 | Flack 등 고농도 PMMA의 전단률 의존성 | $\eta(c,T,\dot\gamma)$가 필요. https://doi.org/10.1063/1.334049 |
| 용매 확산 제한·표면 농후화 | Bornside 등 1989의 깊이 방향 모델 | 깊이 방향 확산 모델 승격, 잔류 용매 별도 검증. https://doi.org/10.1063/1.343754 |
| 두꺼운 SU-8, 낮은 회전수 | Chen·Cheng 2001, 500 rpm 미만의 표면 불균일 및 외곽부 반경 형상 변화 관측 | 에지 및 두꺼운 막 별도 모델. https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf |
| 젖음 실패·공급 부족·미도포 | 초기 완전 젖음 가정을 위반하는 경우 | 계산 시작 조건을 만족하지 않으면 out_of_domain. 모든 상용 PR의 최소 공급량 범위는 not found. 모델 가정: https://doi.org/10.1063/1.325357 |
| 베이크 및 반응 | 베이크에 따라 실제 두께가 달라짐. PMMA 사례는 약 10% 변화 | 베이크 별도 상태 전이 및 계측. https://doi.org/10.1063/1.334049 ; https://www.epfl.ch/research/facilities/cmi/process/photolithography/introductiontophotolithography/ |

운영 창은 단일 rpm 범위가 아니라 재료 로트, 조성, 점도, 온도, 회전수 및 가속 이력, 기판 크기, 배기, 두께, 잔류 용매의 교집합으로 등록한다. 이 범위를 넘는 경우 예측을 숫자만으로 제시하지 않고 validity flag를 함께 출력한다. 이는 본 보고서의 구현 제안이다. 특히 특정 300 mm DUV 레지스트의 독립 측정 계수 및 합격 운전 범위: not found.

## 5. (d) 공개 반경별 두께 프로파일과 원시 데이터

### 5.1 우선 데이터셋 D1: 실제 얇은 포토레지스트 다중 회전수

E. Gómez-Méndez, C. M. Posada, J. M. Jaramillo-Ocampo (2020), Journal of Applied Research and Technology 18(1), 14–20. DOI https://doi.org/10.22201/icat.24486736e.2020.18.1.928 ; 공개 원문 https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf

| 항목 | 원문 확인 내용 |
|---|---|
| 재료 | ma-P 1205 positive photoresist |
| 기판 | 약 50 mm Si 웨이퍼 |
| 반경 프로파일 | 본문 인쇄 p.18 Fig. 5, 여러 회전수별 반경 위치에 따른 두께 |
| 평균 두께와 회전수 | 인쇄 p.19 Fig. 6 |
| 회전수 실측 | Table 1, 회전수 평균 및 변동 |
| 반경 곡선의 회전수 | 1000, 2000, 3000, 4000 rpm |
| 본 회전 시간 | 30 s |
| 두께 계측기 | Filmetrics F3 분광 반사 계측기, 논문 실험 방법 |
| 평균 두께 예시 | 3000 rpm에서 논문 보고값 약 0.42 ± 0.02 µm |
| ±0.02 µm의 계측학적 의미 | 계측기 자체의 교정 확장불확도로 볼 수 없음. 명확한 불확도 예산·포함계수: not found |
| 정확한 공급량, 가속·감속 이력, 베이크·대기 이력, 배기·온습도 이력 | 완전한 수치 이력: not found |
| 원시 반경–두께 좌표의 CSV 또는 표 | not found. 공개 그림이 원시 측정 수치표를 대신하지 않음 |
| 개별 웨이퍼와 측정 반복의 식별자 | not found |

출처는 위 원문의 실험 방법, Table 1, Fig. 5–6이다. 이 조사에서 PDF 본문과 그림 위치는 확인했지만 그림의 화면 렌더링을 통한 독립 좌표 판독은 성공하지 못했다. 따라서 곡선의 반경 좌표별 숫자를 추측하거나 정확한 원시값으로 옮기지 않았다.

Table 1의 실제 회전수 통계는 다음과 같다(두께 불확도와 별개).

| 명목 설정 [rpm] | 실측 평균 ± 표준편차 [rpm] |
|---:|---:|
| 1000 | 1000.1 ± 2.4 |
| 2000 | 2000.2 ± 2.2 |
| 3000 | 3000.5 ± 3.1 |
| 4000 | 4000.4 ± 1.7 |

출처: https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf

**계측기 자료의 한계:** F3-CS 계열의 공개 제품 자료(다른 모델/구성일 수 있음)는 2 nm 또는 0.2% 중 큰 값의 정확도와 500 nm SiO₂/Si 표준 조건의 반복정밀도 0.02 nm(100회 반복, 1σ)를 제시한다. 그러나 Gómez-Méndez 등의 실제 F3 장비와 정확히 일치하는 구성·광학 모델·교정 증명은 not found. 이 수치를 그 논문의 측정 불확도로 대입하지 않는다. 공급사 데이터시트 미러: https://www.gambetti.it/wp-content/uploads/2019/04/Filmetrics-Datasheet-F3-CS-s4d.pdf

이 논문은 다중 회전수 반경 프로파일의 존재와 측정 절차를 입증하는 최우선 자료이지만, 엄격한 독립 물성 기반 수치 검증에 필요한 이력이 완전하지 않다. 평균 두께 추세와 반경 모형의 후보 비교에는 적합하며, 물성-물리 완전 검증에는 조건부 증거이다.

### 5.2 D2: 두꺼운 SU-8 반경 프로파일 및 적용 한계

R.-H. Chen, C.-M. Cheng (2001), Proceedings of SPIE, Vol. 4345, Advances in Resist Technology and Processing XVIII, p.494 이하. 공개 원문: https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf

| 항목 | 원문 확인 내용 |
|---|---|
| 재료 | SU-8-10, 약 59 wt% GBL 용매, 약 41 wt% 고형 성분 |
| 장비 | Karl Suss RC8, Gyrset 구성 |
| 회전 이력 | Table 1: 300 rpm에서 10 s 펼침, 100 rpm/s 가속, 목표 회전수 유지 25 s |
| 베이크 | 40→95°C로 약 15분 상승, 95°C 유지. 각 샘플의 정확한 유지시간: not found |
| 반경 프로파일 | Fig. 1의 여러 회전수별 반경 두께 |
| 방위각 불균일 | Fig. 2, $r/R=0.5$에서 비교 |
| 불균일도 비교 | Fig. 4 |
| 계측 | Form Talysurf 등 표면·두께 계측 논의 |
| 관측 | 낮은 회전수의 불균일, 외곽부 두께가 감소했다 증가하는 형상 |
| 정확한 원시 수치표, 개별 계측기의 교정 불확도, Fig. 1의 각 곡선 원시 좌표 | not found |

모든 행 출처: https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf

D2는 M0의 반경 균일 가정이 실패하는 사례를 확인하는 스트레스 테스트 후보이다. 얇은 positive resist의 수치 계수를 보정할 데이터로 섞지 않는다. 원문 그림의 렌더링을 통한 개별 좌표 검증은 수행하지 못했다.

### 5.3 D3: Flack 등의 가속 이력 실험

Flack 등(1984) 원문의 Fig. 10은 1000 rpm 고정 목표에서 가속시간 1, 10, 20 s의 반경별 두께 비교를 제공한다. Fig. 9는 모델의 비균일 예측, Fig. 4는 여러 회전수에서 평균 두께 비교이다. 이는 다중 가속시간 프로파일이지 D1의 다중 회전수 반경 프로파일을 대신할 데이터가 아니다. IBM 7840 간섭계의 굴절률 가정은 확인되나 해당 측정의 확장불확도와 원시 반경 표는 not found. https://doi.org/10.1063/1.334049 ; https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf

### 5.4 자료 등급 및 재현 가능한 추출 규칙

| 데이터셋 | 사용 가능한 관측량 | 독립 검증 적합성 |
|---|---|---|
| D1 Gómez-Méndez 2020 | 다중 회전수 반경 곡선, 평균 두께, 회전수 변동 | 부분 검증. 원시 수치·물성·이력·계측 불확도 결손. https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf |
| D2 Chen·Cheng 2001 | 두꺼운 SU-8 반경/방위각 불균일 | 실패 영역 확인. 다른 재료계. https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf |
| D3 Flack 1984 | 가속 시간별 프로파일, 평균 두께, 점도 실험 | 부분 검증 및 모델 구조 확인. https://doi.org/10.1063/1.334049 |
| D4 AZ 1500 기술자료 | 평균 두께 스핀 곡선 | 공급사 곡선 재현 시험, 독립 실험 판정 아님. https://www.lsu.edu/camd/files/AZSeries.pdf |
| D5 Danglad-Flores 2021 | 순수 용매 증발률 및 계수 | 별도 증발 서브모델 시험. 단위 감사 필수. https://doi.org/10.1002/eng2.12390 |

[제안] 공개 그림을 수치화할 때는 PDF 버전/해시, 인쇄 페이지, 그림 번호, 곡선 범례, 축 보정점, 판독 픽셀 오차, 판독자 및 변환 단위를 기록한다. 그래프 판독값은 digitized_from_figure로 표시하고 원시 장비 측정값(raw)과 구분한다. 원시 데이터와 실제 장비 불확도가 없으면 각각 not found로 남긴다. 그림 좌표를 사후에 여러 번 골라 모델에 유리한 지점만 평가하지 않는다.

반경별 오차 검증에는 최소한 동일한 재료, 두께 기준 시점, 동일 좌표, 회전수 및 레시피의 일치가 필요하다. D1의 그림과 공개 조건을 활용한 그림 재현은 가능하지만, 공개 정보만으로 엄격한 무보정 예측 정확도를 주장하지 않는다.

## 6. (e) 독립 검증 계약: 예측 전 입력과 허용오차를 동결

검증은 모델 구현이 수학적으로 정확한지 확인하는 verification과 실제 세계에 대한 오차를 평가하는 validation을 구별한다. 참고: ASME V&V 20, Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer, https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; NIST TN 1297 §§5–6, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty

### 6.1 V0: 해석해로 코드 검증(실험 검증 아님)

아래 수치는 본 보고서가 정한 합성 테스트 값이며 공정 실측 범위를 주장하지 않는다.

- $N=1000$ rpm 일정, $\nu=10^{-5}$ m²/s, $h_0=100$ µm, $E=0$, $t=1$ s.
- 예상값은 Emslie 정확해로 계산. $\omega=104.719755$ rad/s, $h(1)\simeq25.30$ µm.
- $\Delta t$를 바꿔도 일정 점도·각속도에 대한 정확 유출 업데이트는 부동소수점 오차 범위에서 일치해야 한다.
- $E=0$이면 $c$가 유지되어야 하고, $\omega=0$에서 순수 증발만 적용하면 $S$는 변하지 않아야 한다.
- 중간 상태 저장 및 복원 후 동일 이력을 재생한 결과는 같은 수치 설정에서 일치해야 한다.
- 물질수지 잔차를 절대 kg와 초기 질량으로 나눈 상대값으로 보고한다.

근거 방정식: https://doi.org/10.1063/1.1723300 ; https://doi.org/10.1063/1.325357

### 6.2 V1: 공개 제조사 곡선을 이용한 예시(진짜 blind 아님)

AZ 1512의 제조사 곡선에서 3000 rpm의 1.42 µm를 기준값으로 사용하고 Meyerhofer에서 유도한 $n=1/2$를 고정한다.

$$
\widehat h_{6000}=1.42(6000/3000)^{-1/2}=1.00409\ \mathrm{\mu m}.
$$

제조사 표의 6000 rpm 값은 0.99 µm이므로 오차는 +14.09 nm, 기준 실측에 대한 상대오차는 약 +1.42%이다. 입력 및 비교값 출처: https://www.lsu.edu/camd/files/AZSeries.pdf ; 지수 근거 https://doi.org/10.1063/1.325357

이것은 공개 데이터를 이미 열어본 이후 계산한 사후 예시이며, 검증용 데이터를 실제로 가렸다는 의미의 held-out 실험이 아니다. 전체 회전·공급 이력과 두께 계측 불확도가 not found이므로 합격 판정도 하지 않는다. 또한 제조사 값은 지정된 베이크 후 두께이다.

### 6.3 V2: 제안하는 실제 held-out 실험(아직 수행하지 않음)

**목표:** 동일 레지스트 계열에서 독립 계측된 물성으로 특정하지 않았던 새 회전 이력의 스핀 종료 두께와 잔류 용매를 예측한다. 반경별 출력도 가설로 등록하되 M0는 균일 예측으로 명확히 표시한다.

**보정과 검증의 분리.** 아래 수치는 사전 등록을 위한 본 보고서의 설계 선택이다. 장비가 안전하게 구현할 수 있는지 먼저 공정 적격성을 확인한다. ma-P 1205 선택의 근거는 D1 공개 실험 및 공급사 자료이며, 아래 제안 레시피가 그 논문의 정확한 재현이라는 의미는 아니다. https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf ; https://microresist.de/en/produkt/ma-p-1200-series-ma-p-1275-hv/

| 항목 | calibration partition C | held-out partition H |
|---|---|---|
| 재료 | 동일 종류의 ma-P 1205, 물성 측정 aliquot 및 보정 웨이퍼 | 보정에 사용하지 않은 웨이퍼, 로트는 사전 지정. 로트 일반화가 목표라면 새 로트로 별도 실험 |
| 기판 | 50 mm 평탄 Si | 동일, 새 웨이퍼 |
| 회전수 | 1000, 2000, 4000 rpm의 일정 본 회전 | 3500 rpm의 미사용 본 회전 |
| 점도·밀도·고형분 | 온도·농도별 별도 물성 측정 | 두께 측정 전에 등록·동결된 물성만 사용 |
| 증발 | 순수 용매 및 조성별 별도 증발 실험, 동일 배기 | 동결 계수 사용 |
| 평균/반경 보정 | 필요한 경우 C에서만 $h_{\mathrm{ref}},n,b_2$ 보정 | H에서 재보정 금지 |
| 반복 수 | 각 조건 5장 제안 | 5장 제안. 동일 웨이퍼 반복 계측은 별개 |
| 기준 두께 | 동일 시점·방법 | 동일. H 결과는 모델 작성자에게 예측 동결 전 비공개 |

H의 입력 이력(예정, 실측 로그를 최종 입력으로 사용):

| 시간 구간 [s] | 설정 및 상태 |
|---|---|
| -2~0 | 정지 상태에서 1.00 mL 정적 분사. 이 공급량은 실험 설계값이며 재료 적격성 확인 필요 |
| 0~5 | 500 rpm 펼침. 실제 초기 가속은 엔코더 기록 |
| 5 | 잔류 젖은 막 $h_0$를 독립 계측 또는 별도 짝 웨이퍼의 보정된 측정으로 제공. 이 시점부터 축약 물리 해석 시작 |
| 5~6 | 500→3500 rpm 선형 목표 램프 |
| 6~36 | 3500 rpm 본 회전 |
| 36~37 | 3500→0 rpm 감속 |
| 37~42 | 정지, 지정 대기 |
| 42 | 스핀 종료 두께·잔류 용매 관측 시점. 장비의 계측 지연은 실제 기록 및 사전 정의된 처리 |
| 별도 선택 | 100°C, 60 s 베이크 후 25°C 환경 냉각 300 s에 두께 비교. 베이크 관측은 별도 모델 평가 |

환경: 25°C, RH 40% 목표, 배기와 덮개 구성 고정. 이 숫자와 시간은 제안 조건이지 공개 논문의 정확한 실험 이력이나 공급사의 전체 권장 레시피가 아니다. 실제 모든 온도, 회전수, 대기 이력과 배기 상태는 저장한다. 정지 구간의 증발률이 측정되지 않았다면 37–42 s 예측은 out_of_domain으로 처리하고 별도 정지 증발 시험 전까지 해당 출력 검증을 보류한다.

고형분 농도, 실제 초기 젖은 막, 농도별 동점도, 동일 코터의 증발 계수 등의 수치: 현재 not found(실험 미수행). 공급사 초기 점도나 타 용매 숫자로 빈칸을 임의 채우지 않는다. 초기 젖은 막이 최종 두께를 보고 역산되면 독립 검증이 아니므로 금지한다.

예측 관측량:

1. $h_{\mathrm{spin}}(r,t=42)$ [nm] 및 면적 평균 [nm].
2. $h_{\mathrm{dry,eq}}$ [nm]와 별도로 $w_{v,\mathrm{end}}$ [kg/kg]. 질량 분석으로 용매 잔류량을 검증할 수 있는 독립 계측 방법을 선정하고, 측정 불가 시 not found 및 판정 보류.
3. 베이크 시험을 채택했다면 $h_{\mathrm{bake}}$ [nm]. 스핀-only 모델의 합격 여부와 분리.

좌표는 예시로 $r/R=0,0.2,0.4,0.6,0.8,0.9$에서 4개 방위각을 사전 지정하고, 중심은 중복 계측하지 않는다. 평가 제외폭과 사용 가중치는 사전에 동결한다. 외곽 결함은 별도 품질 항목으로 기록한다. 수치는 본 보고서의 샘플링 설계이며 원문 계측 좌표를 재현했다는 뜻이 아니다.

### 6.4 오차 정의와 분모

측정값 $y_{ij}$ [nm], 예측값 $\hat y_{ij}$ [nm]에서 $i$는 웨이퍼, $j$는 동일 웨이퍼 내 사전 지정된 좌표이다.

$$
e_{ij}=\hat y_{ij}-y_{ij}\quad [\mathrm{nm}].
$$

평균 두께의 signed error와 bias는 웨이퍼별 면적 평균을 비교한다.

$$
e_i=\widehat{\overline h}_{A,i}-\overline h_{A,i},\qquad
\mathrm{Bias}=\frac1{n_w}\sum_{i=1}^{n_w}e_i.
$$

$$
\mathrm{RMSE}_{\mathrm{mean}}=
\sqrt{\frac1{n_w}\sum_{i=1}^{n_w}e_i^2}.
$$

반경 또는 공간 분포 RMSE:

$$
\mathrm{RMSE}_{\mathrm{rad}}=
\sqrt{\frac{\sum_i\sum_j A_{ij}e_{ij}^2}{\sum_i\sum_j A_{ij}}}.
$$

$A_{ij}$는 사전 정의한 대표 면적 [m²], $n_w$는 평가 웨이퍼 수. 균등한 반경 간격은 균등 면적이 아니므로 단순 좌표 개수의 평균을 면적 평균으로 오인하지 않는다. 면적 평균을 계산할 수 없는 데이터에는 pointwise RMSE로 별도 표시한다.

$$
\mathrm{RelativeError}_i=100e_i/\overline h_{A,i}\quad[\%].
$$

$$
\mathrm{NU}_{\mathrm{p-p}}=100(h_{\max}-h_{\min})/(2\overline h_A)\quad[\%].
$$

마지막 식은 본 연구에서 선택하는 half-range/mean 정의이다. 공급사의 다른 균일도 정의와 자동으로 동등하다고 가정하지 않는다. 원시 두께 단위 nm, 잔류 용매 오차는 질량분율 차이 또는 percentage point로 보고한다. 좌표가 다른 프로파일끼리는 같은 반경 위치에 맞추되, 보간 방법을 사전 등록한다. 정의 자체는 본 보고서의 검증 계약이다. 일반 검증 체계 근거 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

### 6.5 허용오차를 결과 전에 결정하는 방법

공정 모델의 보편적 합격 허용오차가 20 nm 또는 5%라는 증거는 not found. 목적별 downstream 오차 예산과 계측 역량에서 설정해야 한다.

[제안] 목표 두께 $h_{\mathrm{target}}$와 이후 노광·현상의 공정 창을 기반으로 모델 오차에 허용할 절대 오차 $T_h$ [nm], 공간 오차 $T_r$ [nm], 잔류 용매 오차 $T_v$ [kg/kg]를 책임자가 사전 승인한다. 예컨대 공정 요구가 허용한다는 조건에서 평균 두께 20 nm, 반경 RMSE 20 nm를 가상의 수치 예시로 등록할 수 있다. 이는 합격을 주장하는 수치가 아니고 실제 제품의 적격성·오차 예산이 승인되기 전에는 provisional이다.

계측과 입력의 불확도는 분리한다. 서로 독립인 표준불확도 성분 $u_k$와 민감도 $g_k=\partial y/\partial x_k$에 대해서:

$$
u_c=\sqrt{\sum_k g_k^2u_k^2},\qquad U=k u_c.
$$

상관된 입력은 공분산 항을 포함한다. $U$는 확장불확도, $k$는 포함계수. 두께로 전파된 각 성분과 $u_c,U$ 단위는 nm이다. NIST TN 1297 §§5–6: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty

단일 오차에 대한 보수적 guard-band 판정의 제안:

- $|e|+U_e\le T$이면 합격.
- $|e|-U_e>T$이면 불합격.
- 나머지는 불확도 때문에 판정 유보.

$U_e$는 관측·입력 전파·수치 오차 등 비교량에 적절한 불확도를 구성한 값이며 독립성이 없으면 단순 제곱합을 적용하지 않는다. RMSE 같은 집계량에는 그 집계량의 불확도/신뢰구간을 별도 산정해야 한다. 위 규칙을 NIST나 ASME의 특정 의무 규정으로 주장하지 않는다. 승인 기준이 계측 불확도보다 작거나 비슷하면 적절한 계측 개선 또는 명시적 indeterminate 판정이 필요하다.

동결 순서:

1. 데이터 소유자는 H 측정값을 격리한다.
2. 모델 코드·물성·보정 데이터·유효 범위·입력 파일·측정 계획·오차 정의·합격 계약을 해시와 함께 등록한다.
3. H 입력만으로 예측을 저장하고 예측 파일의 해시를 남긴다.
4. H 실제 관측을 공개하고 이미 동결된 판정 코드를 실행한다.
5. 실패 후 모델을 변경하면 같은 H는 개발 데이터로 재분류한다. 다음 독립 실험을 새로 보류한다.

이는 ASME/NIST 방법론을 활용한 프로젝트의 구체적인 검증 설계이며, 현재 새 웨이퍼 실험 및 사전 동결 실행은 수행되지 않았다.

## 7. 연구 판정, 도입 순서 및 미해결 항목

### 7.1 무엇을 채택할 것인가

| 후보 | 비용/복잡도(정성적 설계 판단) | 독립 물성/예측 대상 | 권고 |
|---|---|---|---|
| 고정 회전수 경험식 | 가장 낮음 | 평균 두께, 재료·레시피 보정에 종속 | 빠른 생산 기준선, 공정 변경 물리 설명에는 부적합 |
| Emslie 유출만 | 낮음 | $\nu,\omega,h_0$; 젖은 막 | 수치 시험·초기 펼침 후 유출 모델 |
| Meyerhofer 2-state | 낮음 | $\nu(c,T),E,\rho,w_s$; 평균 두께·고형분·잔류 용매 | 기본 축약 모델. 유효한 농도 범위와 유동 정지 필요 |
| 전이 두께 근사 | 매우 낮음 | 초기 농도·점도·증발률; 최종 고형분 등가 두께 | 미리 검증된 조건의 빠른 계산 |
| 반경 보정 또는 고리 모델 | 증가 | 반경 프로파일 및 별도 경계 조건 | D1·D2 실험으로 단계적으로 확장 |
| 깊이 방향 확산·비Newtonian | 증가 | 고농도·잔류 용매·전단률 효과 | 완전 혼합 가정이 실패할 때 적용 |

모델별 근거: https://doi.org/10.1063/1.1723300 ; https://doi.org/10.1063/1.325357 ; https://doi.org/10.1016/j.ces.2018.01.012 ; https://doi.org/10.1063/1.334049 ; https://doi.org/10.1063/1.343754

### 7.2 증거의 결손

다음은 이번 조사에서 not found 또는 미수행으로 명시해야 하는 항목이다.

| 항목 | 상태 및 다음 조치 |
|---|---|
| 실제 사용할 상용 레지스트의 고농도까지의 독립 $\nu(c,T,\dot\gamma)$ | not found. 로트별 희석·농후화 레오미터 계측 |
| PGMEA 및 혼합 용매의 동일 코터·배기 하 $E(c,T,\omega)$ | not found. 광학 기울기 및 질량 측정 |
| 농도별 $D(c,T)$ 및 유동 정지 조건 | 생산 대상 제품에 대해 not found. 두께·잔류 용매 동시 시험 |
| 완전한 반경 원시 데이터 파일 | D1/D2 공개 그림만 확인, raw table not found |
| D1/D2 장비의 실제 교정 불확도 | not found. 장비 데이터시트 또는 논문의 산포값과 구분 |
| 공정 입력 이력·두께·반경·독립 계수가 모두 포함된 공개 blind 검증 자료 | not found |
| 보편적 합격 허용오차 | not found. downstream 품질·계측 요구에서 사전 결정 |
| V2 신규 독립 검증 결과 | 미수행. 이 보고서는 실험 계획만 제공 |

원문의 PDF 일부는 공개 텍스트와 그림·표 위치를 확인했으나 렌더링 또는 접근이 제한된 경우가 있었다. 특히 D1/D2 그래프를 수동으로 좌표화하지 않았고, Emslie 원문의 전체 직접 사본은 확인하지 못했다. 공개 제조사 사양과 실측 연구의 수치를 구분했다. 출판 계수의 단위 일관성 의문을 숨기지 않았다.

본 연구의 결정은 구현 기본 모델을 Meyerhofer 2-state로 선정하고, 베이크를 분리하며, 반경 프로파일이 없는 모델의 공간 검증을 승인하지 않고, 미확인 물성을 임의의 상용 기본값으로 채우지 않는 것이다. 현재 증거 수준은 모델 선정 및 구현 시작을 지지하지만 생산 레지스트의 독립 정확도 승인을 지지하지 않는다.

## 8. 최종 권고–근거 URL 매핑

| ID | 권고 | 직접 근거 URL 및 역할 |
|---|---|---|
| R01 | 실제 스핀 종료, 무용매 등가 두께, 베이크 후 두께를 분리 | https://www.epfl.ch/research/facilities/cmi/process/photolithography/introductiontophotolithography/ — 공정 관행과 잔류 용매; https://doi.org/10.1063/1.334049 — 베이크에 따른 두께 변화 |
| R02 | 실제 회전수 이력을 로그로 수집 | https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf — Table 1 회전수 측정; https://doi.org/10.1063/1.334049 — 가속 이력 영향 |
| R03 | 점도·밀도·질량분율·체적분율·공급량을 별개로 측정 | https://store.astm.org/standards/d445 ; https://store.astm.org/standards/d2196 ; https://store.astm.org/standards/d2369 ; https://www.iso.org/standard/75211.html ; https://www.lsu.edu/camd/files/AZSeries.pdf — 계측 원리 및 제조사 물성 |
| R04 | 점성 유출의 기준해로 Emslie 모델 채택 | https://doi.org/10.1063/1.1723300 ; https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf — 지배식 및 재유도 |
| R05 | 비휘발성 성분·용매 2-state의 Meyerhofer 결합 모델 구현 | https://doi.org/10.1063/1.325357 ; https://www.uni-muenster.de/imperia/md/content/physikalische_chemie/praktikum/scriptsc_neu.pdf — Eq. (7)–(13) |
| R06 | 희석 및 충분한 초기 공급에서 전이 근사를 빠른 계산용으로 사용 | https://doi.org/10.1016/j.ces.2018.01.012 ; https://files.core.ac.uk/download/pdf/210777565.pdf ; https://doi.org/10.1063/1.325357 — 전이 두께와 근사 한계 |
| R07 | 증발 계수는 두께 맞춤과 독립 계측을 분리하고 각속도 단위 감사 | https://doi.org/10.1002/eng2.12390 ; https://pure.mpg.de/pubman/item/item_3290789_7/component/file_3339639/Article.pdf — 직접 증발 계측, Table B1; https://doi.org/10.1063/1.325357 — 역추정과 배기 영향 |
| R08 | 제품별 제조사 물성은 초기 사양 및 보정 기준으로만 사용 | https://www.lsu.edu/camd/files/AZSeries.pdf ; https://microresist.de/en/produkt/ma-p-1200-series-ma-p-1275-hv/ — 제품별 점도·스핀 곡선 |
| R09 | 고농도·확산 제한에서 깊이 및 전단률 모델로 승격 | https://doi.org/10.1063/1.334049 ; https://doi.org/10.1063/1.343754 ; https://diyhpl.us/~nmz787/pdf/Spin_coating__One-dimensional_model.pdf — 비Newtonian·농도 구배 |
| R10 | 기판 크기와 에지 효과의 유효 영역을 별도 설정 | https://doi.org/10.11413/nig1987.34.263 ; https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf — 크기 및 반경 불균일 |
| R11 | 다중 회전수별 얇은 막의 공개 반경 벤치마크로 D1 Fig. 5 우선 검토 | https://doi.org/10.22201/icat.24486736e.2020.18.1.928 ; https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf — p.18 Fig. 5, p.19 Fig. 6, Table 1 |
| R12 | 두꺼운 막과 가속 시간에 대한 실패 사례를 D2/D3로 별도 평가 | https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf — Fig. 1, Table 1; https://doi.org/10.1063/1.334049 — Fig. 9–10 |
| R13 | 그림 좌표·기기 사양·실측 불확도를 분리하고 실제 교정 자료를 요구 | https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf ; https://www.gambetti.it/wp-content/uploads/2019/04/Filmetrics-Datasheet-F3-CS-s4d.pdf ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty — 실제 실험, 다른 계측기 사양, 불확도 원리 |
| R14 | 물리 시간 내부 적분, 두 성분 질량수지, 해석해·재현 시험을 수행 | https://doi.org/10.1063/1.1723300 ; https://doi.org/10.1063/1.325357 — 보존식 기반 구현; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer — 검증 방법론 |
| R15 | 새 웨이퍼 held-out 시험을 사전 등록하고 허용오차를 관측 전에 고정 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty — 검증 및 불확도; https://microresist.de/en/produkt/ma-p-1200-series-ma-p-1275-hv/ — 후보 재료 |
