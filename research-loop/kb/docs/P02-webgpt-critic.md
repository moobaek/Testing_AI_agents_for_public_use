---
id: P02-webgpt-critic
question_id: P02
domain: common-engine
source: webgpt-critic
title: 배관망 — 가까이 붙은 엘보의 상호작용 · 임의 3차원 배관 · 변하는 유체 물성
origin: 공통 엔진 남은 작업 — 미지의 3차원 배관망 · 근접 엘보 상호작용 · 가변 유체 물성
---
# P02 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P02 비판적 연구 보고서 — 임의 3차원 배관을 1차원 물리망으로 축약할 때 무엇이 틀릴 수 있는가

조사일: 2026-11-29. 관점: 반대 증거, 실패 사례, 무효 결과, 숨은 가정, 반례가 성립하는 조건. Deep Research 미사용. 기존 일반 조사 원문을 GitHub에서 읽은 뒤, 그 조사에서 직접 다루지 않은 실험·수치해석·라이브러리 제약을 우선 조사했다.

- 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P02/webgpt.md
- 대상: 공통 물리 엔진의 순환 가열·건조 배관. 기존 구현은 직관·단일 원형 엘보·평면 배관의 섹션 압력손실 및 분기 유량을 고정 총 질량유량 10 g/s에서 계산한 사례에 한정되어 있다는 내부 설명을 전제로 한다. 독립 실험 정확도 승인 없음, 불확실성 및 실측 피드백 4/10, 자체 성숙도 65/100은 프로젝트 내부의 잠정 평가이지 외부 문헌의 측정 결과가 아니다.
- 범위: 주로 단상, 저마하수, 연속체, 원형 관 또는 명시적으로 구분한 덕트 사례. 기체의 압축성, 응축, 다상, 과도 유동은 별도 경계로 다룬다. 물 배관·덕트·원자로의 실험은 실패 기전의 근거이며, 현재 건조기 자체의 보정계수로 무조건 이전하지 않는다.
- 증거 구분: **확립** = 보존법칙 또는 공식 문서로 확인된 명시적 모델 가정; **실험 반례** = 명시된 형상·조건에서 얻은 결과; **조건부/논쟁** = 문헌 사이 방향 차이, 추정 또는 수치모델에 의존하는 결론; **제안** = 이 프로젝트의 구현 및 시험 방침; **not found** = 이번 조사에서 해당 수치 또는 원문을 확인하지 못함. 정식 재현 실패 논문과 단순히 서로 다른 조건의 실험에서 차이가 난 경우는 구별한다.
- 원문 접근: RP-1682 논문, NIST TN 2342, Elhay–Simpson 논문의 저장소 전문, OECD/NEA 보고서 및 여러 공식 모델 문서를 확인했다. 일부 출판사 페이지는 검색에 노출된 본문·초록까지 확인했고 직접 열기는 차단되었다. 여러 PDF의 페이지 이미지 조회가 실패하여 텍스트와 공개 대체본으로 대조했다. 유료 핸드북의 원표와 본문을 직접 확인하지 못한 경우 이를 명시한다. 새 CFD 실행이나 실제 설비 계측은 수행하지 않았다.

## 0. 결론: 가장 위험한 것은 오차가 큰 모델보다 오차가 어느 쪽인지 모르는 모델이다

현재 가정인 독립 손실계수 합산은 언제나 보수적이지 않다. 어떤 연속 엘보에서는 손실을 과대평가하고, 다른 배열에서는 과소평가한다. 또한 표준적인 1차원 연결자와 범용 네트워크 해법을 사용하더라도, 접합부 운동량·혼합·상태 의존 물성의 물리식 자체가 없다면 수치적으로 수렴한 오답을 만들 수 있다.

이 보고서가 추가로 확인한 대표 반증은 다음과 같다.

| 관행 또는 주장 | 반대 증거 | 적용 한계 |
|---|---|---|
| 가까운 엘보를 합하면 항상 안전측 | 동일 305 mm 덕트에서 Z형은 독립합보다 큰 점추정, U형은 작은 점추정. 원문 초록과 본문 방향도 상충 | Salehi 등, 2017, 특정 5-gore 90° 덕트. 불확실성 큼. https://doi.org/10.1080/23744731.2016.1268904 |
| 일정 간격 이상이면 무조건 독립 | 같은 연구의 203 mm 계열은 중심간격 12D 이상에서도 독립합과 차이가 측정 무작위 오차보다 컸다고 보고 | 모든 형상에 적용할 보편 간격은 not found. https://doi.org/10.1080/23744731.2016.1268904 |
| 일정 K 혹은 일정 등가길이는 일반적인 물리법칙 | NIST의 2025년 실험에서 엘보 K는 Re에 따라 감소, 등가길이는 증가, 커플링 K는 거의 일정 | 특정 3/4 inch 황동 push-to-connect fitting. https://doi.org/10.6028/NIST.TN.2342 |
| Modelica 연결자는 물리적으로 완전한 티 모델이다 | 공식 문서가 다중 포트·직경 불일치 연결에서 운동량·에너지식 근사를 명시 | 명시적 fitting 필요. https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Fluid.UsersGuide.Overview.html |
| GGA로 바꾸면 저유량 문제가 사라진다 | Hazen–Williams GGA의 0 유량 실패, Darcy–Weisbach에서도 조건수로 정확도 저하 | Elhay & Simpson, 2011. https://doi.org/10.1061/(ASCE)HY.1943-7900.0000411 |
| Buildings의 습공기 medium을 선택하면 가열에 따른 밀도 피드백이 자동으로 생긴다 | Buildings.Media.Air는 온도와 압력을 분리하며 가열에 따른 비체적 증가를 생략하는 설계 | 사용 중인 실제 FMU의 medium은 확인하지 못함. https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Media_Air.html |
| CFD 손실계수만 맞으면 국소 유동도 맞는다 | RP-1682 속도분포 비교에서 LES도 특정 위치의 경향·크기를 잘못 예측. OECD 맹검에서 스펙트럼 예측 사용자 차이 | 국소 출력별 독립 검증 필요. https://doi.org/10.1080/23744731.2017.1285176 ; https://www.oecd-nea.org/upload/docs/application/pdf/2021-03/csni-r2011-5.pdf |

따라서 현 단계의 제품 명칭은 '임의 3-D 배관 CAD를 인식하여 검증 가능한 범위에서는 1-D 해석하고, 미검증 범위를 명시하는 엔진'이 적절하다. '임의 3-D 배관 정확도 검증 완료'는 현재 근거로 정당화할 수 없다. 이는 제품 판정 제안이며, 위의 실험 반례와 ASME V&V 20의 검증점별 정확도 개념에 근거한다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

## 1. 연속 엘보: 독립합의 오차 부호가 뒤집히는 실험

### 1.1 먼저 손실의 정의를 일치시켜야 한다

저마하수, 일정 밀도, 동일 기준 단면의 경우 동압 $q_v=\rho U^2/2$ [Pa], $U=Q/A$ [m/s], $Q$ [m³/s], $A$ [m²], $\rho$ [kg/m³]이다.

$$
K_{\mathrm{pair}}=\frac{\Delta p_{t,\mathrm{pair}}-\Delta p_{\mathrm{tare}}}{q_v},
\qquad
C_{\mathrm{int}}=\frac{K_{\mathrm{pair}}}{K_1+K_2}.
$$

여기서 $\Delta p_t$는 지정된 측정 기준면의 전압 손실 [Pa], $\Delta p_{\mathrm{tare}}$는 해당 원자료가 정의한 기준 직관 마찰 제거량 [Pa]이다. 이미 마찰을 제거한 K에 다시 tare를 빼면 안 된다. 서로 다른 속도·밀도 기준을 사용하는 두 피팅은 같은 동압으로 환산한 후 합쳐야 한다. 전압의 운동에너지 유속 보정까지 필요한 경우 다음과 같이 기계에너지 유속을 사용하는 편이 정확하다.

$$
p_t^{*}=p+\alpha\frac{\rho U^2}{2}+\rho gz,
\quad
\alpha=\frac{\int_A u_n |\mathbf u|^2\,dA}{A U^3}.
$$

$p$ [Pa]는 단면에 균일하다고 가정한 정압, $g$ [m/s²], $z$ [m], $u_n$ [m/s]는 단면 법선속도, $\mathbf u$ [m/s]는 국소 속도벡터다. $\alpha$는 단방향 유동 단면에서의 무차원 운동에너지 유속 보정계수이며, 국소 역류가 포함된 단면에는 단순 평균식의 한계를 표시해야 한다. 서로 다른 압력 기준면 및 중간 발달구간을 같은 K로 간주하지 않는다. 출처: NIST, Lin 등(2025), TN 2342, §§2, 5, https://doi.org/10.6028/NIST.TN.2342 ; Salehi 등(2017), §Data reduction, https://doi.org/10.1080/23744731.2016.1268904 .

오차는 두 분모를 따로 저장한다.

$$
e_{\rm ind}=\frac{K_1+K_2-K_{\mathrm{pair}}}{K_1+K_2}=1-C_{\rm int},
\qquad
e_{\rm obs}=\frac{K_1+K_2-K_{\mathrm{pair}}}{K_{\mathrm{pair}}}=\frac1{C_{\rm int}}-1.
$$

양수는 독립합 과대, 음수는 과소. 이것은 정의로부터의 계산이며 새로운 실험 결과가 아니다. 압력 오차가 전체 네트워크 압력 오차 또는 유량 오차와 동일하다고 말해서는 안 된다.

### 1.2 핵심 신규 반증: Salehi, Idem, Sleiti (2017), ASHRAE RP-1682

Mohammad Salehi, Stephen Idem, Ahmad Sleiti, “Experimental determination and computational fluid dynamics predictions of pressure loss in close-coupled elbows (RP-1682),” Science and Technology for the Built Environment 23(7), 1132–1141 (2017). DOI https://doi.org/10.1080/23744731.2016.1268904 ; 대학 공개 전문 https://qspace.qu.edu.qa/bitstream/handle/10576/16432/Experimental%20determination%20and%20computational%20fluid%20dynamics%20predictions%20of%20pressure%20loss%20in%20close%20coupled%20elbows%20RP%201682.pdf?sequence=1 .

실험은 공기, 305 mm 원형 아연도금강 5-gore 90° 엘보, $r/D=1.5$, 직관 마찰의 tare 제거, ANSI/ASHRAE Standard 120–2015 방식에 해당한다. 여기서 $r$은 논문의 굽힘 반경이며 $L_{\rm int}$는 두 엘보 중심점 사이 간격이다. 맞붙인 경우에도 $L_{\rm int}/D=2.36$이다. 직관 삽입 길이 0D와 중심간격 0D는 동일하지 않다. 원자료의 단일 엘보 $C=0.115$, 표기된 불확실성 $\Delta C=0.025$, 따라서 동일 엘보의 독립합 점추정은 0.230이다.

Table 3–5에서 직접 확인한 일부 실험 수치와 독립합 대비 계산을 다음과 같이 제시한다. K와 $\Delta K$는 무차원이며 논문의 2C는 두 엘보 조합에 대한 zero-length loss coefficient이다. $C_{\rm int}$와 $e_{\rm obs}$는 본 보고서에서 계산한 값이다.

| 중심간격 Lint/D | Z형 조합 K ± 논문 불확실성 | Z형 Cint | Z형 eobs | U형 조합 K ± 논문 불확실성 | U형 Cint | U형 eobs |
|---:|---:|---:|---:|---:|---:|---:|
| 2.36 | 0.257 ± 0.061 | 1.117 | -10.5% | 0.174 ± 0.059 | 0.757 | +32.2% |
| 6.40 | 0.243 ± 0.062 | 1.057 | -5.3% | 0.198 ± 0.064 | 0.861 | +16.2% |
| 12.40 | 0.222 ± 0.063 | 0.965 | +3.6% | 0.225 ± 0.064 | 0.978 | +2.2% |

출처: 위 논문 Table 3–5, https://doi.org/10.1080/23744731.2016.1268904 . 전체 실험 간격은 2.36, 4.36, 6.40, 8.36, 10.42, 12.40D이다. 논문은 95% 신뢰수준을 사용했으며 위 표의 불확실성은 상당하다. 예컨대 근접 Z형에서 독립합 0.230과 실험값 0.257의 차이 0.027은 조합 K 자체의 보고 불확실성 0.061보다 작다. 따라서 각 점의 편차가 통계적으로 유의하다거나 32.2%를 모든 공장에 적용할 수 있다는 해석은 금지한다. 단일 K와 두 피팅 K의 공분산, 원시 반복 측정값을 반영한 차이의 신뢰구간: not found.

**원문 내부 불일치도 중요한 실패 사례다.** 논문의 초록은 Z형 손실이 간격과 함께 증가하고 U형은 감소한다고 서술하지만, 본문의 Table 4–5 및 식 (15)–(16)은 정반대의 회귀 방향이다. 본문 표와 식을 우선하되, 정오표 또는 저자의 확인은 이번에 찾지 못했다(not found). 일부 본문 문장 역시 간격 12D 미만의 모든 Z형 값이 독립합보다 큰 것처럼 읽히지만 8.36D와 10.42D의 실제 점추정은 각각 0.221, 0.210으로 0.230보다 작다. 이 점이 바로 요약·자동 추출로 상관식을 생성할 때 데이터 대조가 필요한 이유다.

공개 논문의 회귀식 (15)–(18)을 원문의 변수 정의대로 적으면 다음과 같다.

$$
\begin{array}{ll}
D=305\ {\rm mm}: & K_Z=0.282 x^{-0.107},\quad K_U=0.157 x^{0.127},\\
D=203\ {\rm mm}: & K_Z=0.488 x^{-0.121},\quad K_U=0.288 x^{0.083},
\quad x=L_{\rm int}/D.
\end{array}
$$

305 mm의 $R^2$는 Z형 0.800, U형 0.878, 203 mm는 각각 0.990, 0.970이다. 203 mm 계열은 큰 간격에서도 독립합으로의 기대 수렴과 어긋났다고 저자들이 보고했다. 그러나 이 회귀식은 $x\to\infty$에서 각각 0 또는 무한대로 가므로 독립 엘보의 물리적 점근값을 만족하지 못한다. $x=0$에서 Z형은 발산한다. 즉 높은 $R^2$는 외삽 타당성의 증거가 아니다. 305 mm 식은 위 표의 2.36–12.40D 관측 영역에만 후보로 사용한다. 203 mm의 정확한 전 시험 Re 범위·간격 범위와 두 직경 간 스케일 전이 함수: 이번 확인 범위에서 not found. 본 식은 데이터의 실패 양상을 재현하기 위한 회귀 예시이지 생산용 보편 상관식으로 채택하라는 뜻이 아니다.

### 1.3 다른 실험에서는 효과가 작거나 반대였다

| 문헌 | 반례/무효에 가까운 관찰 | 검증 시 해석 |
|---|---|---|
| Mylaram & Idem (2005), HVAC&R Research 11(1), 133–146 | 여섯 종류 엘보 시험. 충분히 떨어진 조합은 대부분 단일 손실의 두 배에 약 10% 이내로 접근. RP-1682의 선행문헌 검토에서는 근접 시 대부분 증가 방향이었으나 효과가 크지 않은 경우도 있다고 설명 | 독립합을 무조건 금지할 필요도 없음. '긴 간격'의 모든 형상 공통 수치 not found. https://doi.org/10.1080/10789669.2005.10391130 |
| Riffat, Shao, Woods (1994), 15th AIVC Conference, Buxton | 두 90° 굽힘의 가까운 배치에서는 K 감소가 당시 ASHRAE/CIBSE 가이드 허용 감소보다 큰 사례를 보고. reducer–enlarger 상호작용도 중요 | 오래된 기준표의 범위를 넘어서는 반례. 현재 가이드가 같은 오차라는 뜻은 아님. https://www.aivc.org/sites/default/files/members_area/medias/pdf/Conf/1994/Riffat.pdf |
| Sami & Cui (2004), HVAC&R Research 10(4), 539–552 | 특정 U/Z/T 및 세 엘보의 RANS 연구에서 20D 미만 조합 K가 독립보다 작고 20D 초과에서는 구별되지 않는 결과 | 20D는 이 조건의 결과이지 모든 곡률/덕트/티에 대한 기준 아님. https://doi.org/10.1080/10789669.2004.10391119 |
| Mumma 연구팀, ASHRAE RP-916 (1997) | 실제 공조기 출구에 가까운 피팅들이 놓인 배치에서 통상적 설계법보다 약 27% 큰 손실. 스케일 모형·현장·CFD를 함께 이용했다고 연구 요약이 보고 | 약 27%는 통상법 기준의 증가율, 관측값 기준으로는 약 21.3% 과소. 특정 배열. 원 연구 보고서 전체는 not found; 공개 LBNL 연구 목록 및 RP-1682 선행연구 기술로 확인. https://escholarship.org/content/qt9f8054ks/qt9f8054ks.pdf ; https://doi.org/10.1080/23744731.2016.1268904 |

핵심: 형상, 기준면, 지름, 조도, 발달조건 및 Re가 다르므로 서로 다른 실험을 정식 재현 실패로 과장하지 않는다. 동일한 CAD 치수와 상류 프로파일, 계측 방법을 독립 기관에서 일치시킨 반복 연구의 종합 오차 분포: not found.

### 1.4 비평면(out-of-plane) 사례: 고 Re 외삽도 실패한다

R. D. Coffield, R. B. Hammond, P. T. McKeown (1999), Bettis Atomic Power Laboratory, WAPD-T-3252, ASME Fluids Engineering Division Summer Meeting, “Irrecoverable pressure loss coefficients for two out-of-plane piping elbows at high Reynolds number.” 공개 정부자료 아카이브 https://digital.library.unt.edu/ark:/67531/metadc715556/ .

해당 보고서는 두 엘보 평면이 서로 90° 회전한 배열에서 Re와 이격거리의 영향을 계측하였다. 당시 단일 엘보 상관식은 원 데이터보다 여러 자릿수 높은 Re 영역으로 외삽된 것이었고, Re 약 $4.0\times10^7$에서 실험 단일 엘보 K가 기존 상관식의 약 절반이었다고 보고한다. 두 엘보에서도 낮은 Re 영역 외삽과 달리 강한 Re 의존성이 확인되었다. 즉 기존 설계가 이 고 Re 영역에서는 과도하게 보수적이었다.

이 결과를 현재 작은 건조 공기 배관에 바로 가져올 수 없다. 두 엘보의 전체 Re 시험범위, 간격별 정량 보정 표와 정확한 간격 기준면은 보고서 PDF 본문 다운로드가 실패하여 not found로 둔다. 아카이브 초록만으로 외삽 수식을 복원하지 않는다. 반대로 고 Re에서 K가 일정하다는 가정이 모든 엘보에서 성립한다는 주장도 이 사례 때문에 배제한다.

### 1.5 핸드북별 허용 범위와 실패 모드 — 기존 조사와 중복되지 않는 판정

기존 원문에서 CIBSE 재현 Rahmeyer, Idelchik/Miller의 공개 2차 구현 및 Crane tee 식을 이미 확보했다. 따라서 이번에는 그 표를 복제하지 않고 적용 실패 조건을 정리한다.

| 자료 | 기존 조사와 이번에 확인 가능한 근거 | 잘못 사용되는 경우 / 미해결 |
|---|---|---|
| Idelchik, Handbook of Hydraulic Resistance, 3rd ed., 1994, 연속 S/U 굽힘 항목 | 공개 HydrauCalc의 3판을 인용한 구현은 R/D≥1, R/D<3이면 Re≥3000, R/D≥3이면 Re≥400, 안정된 상류와 하류 직관 10D 조건을 설명. https://www.hydraucalc.com/HydrauCalc_Help/topics/Sources%20doc/Composants/Coude/Coudes%20en%20S%20(1%20plan)%20-%20Section%20circulaire/IDELCHIK%20-%20EN.htm | 이는 2차 구현의 조건이다. 각도 클램프는 데이터 검증 범위 확대가 아님. 원본 3판 비평면 각도·간격별 수치 표 및 정확한 절 번호 not found. |
| D. S. Miller, Internal Flow Systems, 2nd ed., BHRA 1990, Eq. 10.1 및 Fig. 10.4 (2차 구현이 지목) | U형 구현의 조건 Re≥10⁴, 0.5≤r/d≤10; 일반 굽힘 각도 10°–180°와 별도로 상호작용 계수는 70°–90°를 대상으로 설명. r/d>3에 대해서 r/d=3의 상호작용 계수를 사용하는 구현. https://www.hydraucalc.com/HydrauCalc_Help/topics/Sources%20doc/Composants/Coude/Coudes%20en%20U%20(1%20plan)%20-%20Section%20circulaire/MILLER%20-%20EN.htm | 원문 Fig. 10.4 전체 보정값 not found. 구현에서 클램프되는 영역은 extrapolated 상태로 표시. 다른 형상의 표와 이어 붙이지 않는다. |
| Rennels & Hudson, Pipe Flow: A Practical and Comprehensive Guide, Wiley 2012, Ch.15 Bends, Ch.16 Tees | https://onlinelibrary.wiley.com/doi/book/10.1002/9781118275276 | 연속 엘보의 모든 상대 평면각/간격/Re에 대한 원문 수치, 단일 엘보식의 판별 가능한 공식과 정확한 절별 유효범위 not found. 기존 조사에 기재된 2차 전사식을 아직 승인하지 않는다. |
| Crane TP-410, 2009 및 현재 판매판 | https://tp410.com/ ; 공개 TRANSFORM Crane 함수 설명 https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_runDiverging_Crane.html | 현행 원문 close-coupled elbow 보정표, Re·간격범위 not found. 공개 구현의 예제 통과는 현재 판 실험 전체의 검증이 아니다. |
| ASHRAE Fundamentals 2021, Ch.3 Fluid Flow, Ch.22 Pipe Design; Duct Fitting Database | https://handbook.ashrae.org/handbooks/F21/IP/F21_Ch03/F21_Ch03_ip.aspx ; https://handbook.ashrae.org/Handbooks/F21/SI/F21_Ch22/F21_Ch22_si.aspx ; https://www.ashrae.org/technical-resources/bookstore/duct-fitting-database | 200여 피팅의 개별 데이터베이스 존재와 연속 피팅 문제는 별개. 현재 구독판 원자료의 특정 fitting ID, 테스트 Re, 보정수치 not found. 원문이 없는 숫자를 코드의 확정 상수로 사용하지 않는다. |
| W. J. Rahmeyer (2002), ASHRAE Transactions 108(1), short-radius R/D≈1 | https://iifiir.org/en/fridoc/pressure-loss-coefficients-for-close-coupled-pipe-ells-20111 ; CIBSE Guide C 2007 Table 4.22, https://s3.amazonaws.com/fonteva-customer-media/00D8E0000008w4FUAQ/Guide%20C%202007%20b.pdf | 기존 조사에서 간격 0–20D의 특정 계수 감소값 확보. 다른 배치에서는 증가도 실측됨. 원 시험 Re 및 spacing datum의 정확한 원문 not found. |

**엔진 제안:** 동일한 형상 범주, 기준면, 유동 방향, $\mathrm{Re},R/D,\theta,L_s/D,\phi$가 확인되지 않으면 coefficient registry의 적격 판정을 통과시키지 않는다. 특히 $R/r$에서 분모 $r$이 관 반지름이면 $R/D=(R/r)/2$인 반면 다른 논문에서는 소문자 r이 곡률반경이다. 변수명만 보고 수치를 합치지 말고 단위·정의·원자료 그림을 함께 보존한다.

## 2. 단일 굽힘도 안전한 기준점은 아니다 — 표, Re, 제조 오차

### 2.1 최신 실측의 교훈: 같은 상관식으로 다른 피팅을 설명하지 못한다

NIST Lin, Milesi-Ferretti, Glaeser, Kim (2025), Measurement and Uncertainty Analysis of Pressure Losses in Push-to-Connect Elbows and Couplings, NIST TN 2342, §5.1–5.2, https://doi.org/10.6028/NIST.TN.2342 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959529 .

무연 황동 3/4 inch nominal tube size 피팅, 물, 평균 유속 0.6–4.6 m/s, Re 대략 10⁴–10⁵를 사용한 시험이다. 해당 엘보에 대해서는 식 (29)를 얻었다.

$$
K_L=1+0.275\left(\frac{Re}{10^4}\right)^{-1.88},\qquad
14000<Re<105000 .
$$

이 K는 무차원, Re도 무차원이다. 약 40000 이상에서 K는 1에 가까워진다. 커플링은 조사 범위에서 평균 K=0.007로 Re 의존성이 관찰되지 않았다(불확실성이 지나치게 큰 두 점 제외). 엘보 등가길이는 약 0.8–1.1 m, 커플링은 4.5–7.5 mm, 엘보의 $L_{\rm eq}/D$는 40–55였다. 따라서 같은 피팅에서도

$$
L_{\rm eq}/D=K_L/f_D
$$

가 Re와 함께 변하므로 일정 K와 일정 등가길이를 동시에 상수 취급할 수 없다. 압력탭 위치와 회귀로 산출한 불확실성은 특히 저유량에서 중요했고, 상류 탭을 3곳에서 5곳으로 늘리면 확대불확실성이 최대 75% 감소할 수 있다고 보고했다. 이 75%는 모든 실험의 평균 정확도 개선율이 아니다. 해당 형상 범위를 넘어서는 K의 사용은 정당화되지 않는다.

W. T. M. Al-Tameemi & P. Ricco (2018), Journal of Fluids Engineering 140(6), 061102, https://doi.org/10.1115/1.4038986 ; 대학 기록 https://eprints.whiterose.ac.uk/id/eprint/127660/ . 원형 관의 sharp-angled miter 90° 엘보에서 공기와 물, $500<Re<60000$로 시험하였다. Re가 약 20000에 이르기까지 K가 크게 감소하고 고 Re에서 K≈0.9로 접근했으며 당시 문헌값보다 약 20% 낮았다고 보고했다. NIST push-to-connect 엘보와 유사한 변화 방향이지만 plateau 및 곡선이 다르다. 두 연구에서 나온 20000과 40000을 하나의 보편 난류 임계값으로 사용하지 않는다. 저 Re의 상세 식 원문 전체: 이번 확인에서 not found.

### 2.2 각도와 곡률의 상관식은 무엇을 숨기는가

Crawford, Cunningham, Spence (2007), Proc. IMechE Part E: Journal of Process Mechanical Engineering 221(2), 77–88, https://doi.org/10.1243/0954408JPME84 ; 공개 저자본 https://pureadmin.qub.ac.uk/ws/files/200367751/An_Experimental_Investigation_into_the_Pressure_Drop_for_Turbulent_Flow.pdf . 연구는 박리 기여를 포함하는 composite equation을 제시하며 적용 Re 범위를 $4\times10^3$–$3\times10^5$로 설명했다. 특히 급격한 굽힘 $R/r<2$의 손실 예측을 다루었다. 이때 $r$은 관 반지름. 동일 연구진의 후속 수치연구는 아래 §5.1에 인용한다.

Huang & Kriegel (2026), Science and Technology for the Built Environment 32(3), 378–389, https://doi.org/10.1080/23744731.2026.2613624 . 논문은 Miller, Ito, 다른 핸드북의 Re 의존 곡선이 서로 상당히 다름을 비교한다. 새 실험은 150×75 mm 직사각 단면(수력직경 100 mm), 대기 공기 22–26°C, 1012–1022 hPa, 체적유량 200–500 m³/h, 3종 90° 굽힘 $R/w=0.5,1,2$, 60 수력직경 상류·80 수력직경 하류를 사용했다. 보정 후 반복실험 최대 편차 약 8.2%였다. 이는 원형관과 동일한 상관식을 의미하지 않는다. 연구진이 비교에 도입한 Re 의존 지수 $a$를 본문과 혼동되지 않게 다시 표기하면

$$
K_b(Re)=K_b(200000)\left(\frac{Re}{200000}\right)^{-a},
$$

이며 논문에서 검토하는 근사 범위는 $10^4$–$2\times10^5$이다. 원문의 지수 기호 K는 여기의 손실계수 $K_b$와 다른 값이다. 모든 상대곡률을 포괄한 지수 곡선은 예비적/추측적이라고 명시하며, 조도와 종횡비 변화의 충분한 검증은 후속 연구 사항이다. 모든 각도·곡률·Re의 지수 수치 표: not found.

일반적으로 곡률반경 $R_c$ [m], 각도 $\theta$ [rad], 호길이 $L_{\rm arc}=R_c|\theta|$ [m]에 대해 개념적으로

$$
K_b= f_D\frac{L_{\rm arc}}{D}+K_{\rm sep,secondary}(Re,R_c/D,\theta,\epsilon/D,\mathrm{profile},\ldots)
$$

로 분해할 수 있다. 첫 항은 직관 마찰 기준의 개념적 분해이며 곡관 벽마찰과 박리 손실의 엄밀하고 유일한 분리는 아니다. 어떤 상관식이 이미 곡관 마찰을 포함했다면 호 길이를 직관 길이로 다시 합산하지 않는다. 출처: Crawford 등(2007), 위 DOI; Huang & Kriegel(2026), §Pressure loss coefficient of bends, 위 DOI.

각도 선형 스케일링의 반례는 기존 일반 조사의 Ito/ASHRAE 2021 Ch.3에 있다. $R_c/D$ 약 2.5에서 45° 손실이 90°의 약 63%, 180°는 약 120%라는 예는 각각 단순 50%, 200%가 틀릴 수 있음을 보여 준다. 이 수치를 3-D 연속관의 각도 보간식으로 사용하는 것 역시 근거 부족이다. 출처: H. Ito (1960), Journal of Basic Engineering 82(1), 131–140, https://doi.org/10.1115/1.3662501 ; ASHRAE Fundamentals 2021 Ch.3 https://handbook.ashrae.org/handbooks/F21/IP/F21_Ch03/F21_Ch03_ip.aspx . 독립 검증된 전 각도 3-D 보편 상관식 및 임의 곡률 전이 오차: not found.

### 2.3 제조 형상과 기준 치수의 실패

2024년 “Using Experiments, 3D Scanning, and CFD to Analyze the Variance in Energy Losses Through Pipe Elbows,” Applied Engineering 8(2), https://doi.org/10.11648/j.ae.20240802.12 은 8개 PVC 엘보의 실험에서 같은 공칭치수 short-radius 엘보 사이의 K가 최대 51% 달라질 수 있다고 보고했다. 두 엘보의 CFD는 차이의 경향을 재현했으나 실험 K 자체를 정확히 재현하지 못했으며, 3D 스캔 실형상이 이상화 형상보다 일관되게 더 정확하지도 않았다. 이번 조사에서는 출판사 초록으로 결과를 확인하였고 저자별 정확한 기재·전체 원자료 및 51%의 분모 정의는 not found. 따라서 이 결과는 보조 증거이며 NIST 및 ASHRAE 실험과 같은 증거 가중치로 쓰지 않는다.

Mumma, Mahank, Ke (1998), Applied Energy 61(4), 229–247, “Analytical determination of duct fitting loss-coefficients,” https://doi.org/10.1016/S0306-2619(98)00041-5 는 CFD 비교가 일반적으로 ±15% 이내였으나 동일 r/D=1.5의 일부 smooth 및 five-gore 엘보의 지름 변화에 CFD가 둔감했던 예외를 설명한다. 절대 조도의 차이는 연구진의 추정 원인이지 직접 입증된 유일 원인은 아니다.

**엔진 제안:** nominalDiameter, actualInnerDiameter, materialRoughness, seam/gore count, measuredGeometry, edgeRadius를 서로 다른 필드로 둔다. 매끄러운 CAD에서 얻은 $R_c/D$만으로 주름/용접부/공차 영향을 인증하지 않는다. 식별 불가이면 unknown. 제조사별 조도·공차의 확정 분포와 공장 보유 관의 실측값: not found.

## 3. 티 접합부: 음의 K를 버리면 에너지 보존에 가까워지는 것이 아니다

### 3.1 실험에서 모서리와 면적비의 영향이 확인되었다

N. P. Costa, R. Maia, M. F. Proença, F. T. Pinho (2006), “Edge Effects on the Flow Characteristics in a 90deg Tee Junction,” Journal of Fluids Engineering 128(6), 1204–1217, https://doi.org/10.1115/1.2354524 ; 공개 저자 원고 https://pages.up.pt/~up207414/Artigos/FE-05-1268FullPaper6_5_2006.pdf . Newtonian 유체 분기 티에서 코너 라운딩이 분기측 손실을 변화시켜 총 에너지 손실을 유량비에 따라 약 10–20% 감소시킨 반면, 직진측은 큰 변화가 없었다. Re=31000 및 분기유량비 50%에서 재순환 영역 길이가 약 25% 감소하였다. 이 수치들의 전체 실험 적용 범위 및 코너 반경별 보편 표: 이번 조사에서 not found.

Oka, Nozaki, Ito (1996), JSME International Journal Series B 39(3), 489–498, https://doi.org/10.1299/jsmeb.39.489 . 급격한 모서리를 갖는 합류 티의 면적비 11.44 및 17.72에서 손실·동력손실을 측정하고 기존 자료와 함께 상관식을 구성했다. 접합부 곡률과 면적비를 반영했다. 이 매우 큰 면적비 사례의 수치를 등경 티에 직접 이전하면 안 된다. 정확한 계수표와 Re 범위: not found. 공개 논문 위치: https://www.jstage.jst.go.jp/article/jsmeb1993/39/3/39_3_489/_article .

Yin, Li, Wu, Wen, Li, Guo, Ma (2022), Building and Environment 225, 109635, https://doi.org/10.1016/j.buildenv.2022.109635 . 가이드 베인을 넣은 합류 T-junction에서 직경비 0.8, 유량비 0.2일 때 최대 에너지손실계수 감소율 43.5%를 보고했다. 곡면 베인이 와류 구조를 바꾼 사례이며, 모든 티에서 43.5%를 절약한다는 의미가 아니다. 단순 CAD 포트 반경·각도·개수만으로 내부 형상을 무시하면 놓칠 수 있는 변화의 사례다.

### 3.2 음의 경로 계수는 단일 수동 저항과 다른 개념

Schmandt & Herwig (2015), International Journal of Heat and Fluid Flow, pp.268–275, https://doi.org/10.1016/j.ijheatfluidflow.2015.06.004 및 Schmandt, Iyer, Herwig (2014), Chemical Engineering Science 111, 191–202, https://doi.org/10.1016/j.ces.2014.02.035 는 접합부 경로의 기계에너지 변화가 실제 소산과 유동들 사이 에너지 전달의 합으로 구성되는 문제를 분석했다. 따라서 음의 경로 계수는 반드시 전체 접합부의 음의 소산을 뜻하지 않는다. 단일 두 포트 수동저항으로 이식하면 안 되는 이유다.

Crane 2009를 전사한 공개 TRANSFORM 함수의 예제를 반증용 고정 테스트로 쓸 수 있다. 출처는 구현 문서의 자체 검증 사례이며, 원래 실험의 독립 재현은 아니다.

| 흐름 | 문서 입력 | 계수 K | 기준 |
|---|---|---:|---|
| 분기 직진(run) | D_run=D_branch=0.146 m; Q_run=0.02525, Q_branch=0.01583 m³/s; 45° | -0.0681 | combined inlet 동압; https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_runDiverging_Crane.html |
| 같은 분기 branch | 동일 입력 | +0.464 | 같은 기준; https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_branchDiverging_Crane.html |
| 합류 branch | D_run=D_branch=0.1023 m; Q_run=0.018917, Q_branch=0.00633 m³/s; 90° | -0.0404 | combined outlet 동압; https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_branchConverging_Crane.html |
| 같은 합류 run | 동일 입력 | +0.3258 | 같은 기준; https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_runConverging_Crane.html |

분기에서 $q_r=Q_b/(Q_r+Q_b)$를 branch fraction으로 정의하면 첫 예제에서 약 0.3854이다. 저마하수, 일정 밀도, 수동 접합부에서 분기 전체 동력손실을 계산하면

$$
\dot E_{\rm loss}
=Q_c\,q_v\,[(1-q_r)K_{\rm run}+q_rK_b]\quad [\mathrm W].
$$

$Q_c$는 합산 체적유량 [m³/s], $q_v$는 combined 기준 동압 [Pa]. 위의 예제에서 괄호는 약 0.1369로 양수이다. 합류 예제의 동일한 기준으로 가중평균하면 branch fraction 약 0.2507, 괄호는 약 0.2340으로 역시 양수다. 수치는 문서 예제에서 본 보고서가 계산했으며 실험 추가값이 아니다. 음의 경로 K를 0으로 잘라 버리면 압력 분포뿐 아니라 전체 가중 손실이 달라진다. 일반 기체·열교환·높이 변화가 있는 경우에는 이 식을 그대로 쓰지 말고 운동량·에너지 및 엔트로피 기준을 사용해야 한다.

분기식의 구조는 공개 Crane 구현에서

$$
K_{b,\rm div}=G[1+H(q_r/\beta^2)^2-J(q_r/\beta^2)\cos\theta],\quad
K_{r,\rm div}=M q_r^2,\quad \beta=D_b/D_c
$$

이다. 합류 run의 경우 30/45/60°에서 $F=1.74/1.41/1.0$의 보간을 쓰는 공개 구현에

$$
K_{r,\rm comb}=1-(1-q_r)^2-(F/\beta^2)q_r^2
$$

가 있고 약 90°에는 $K_{r,\rm comb}=1.55q_r-q_r^2$의 별도 형태가 사용된다. 변수와 계수는 무차원, $\theta$는 수학식에서 rad로 변환한다. 정확한 $G,H,J,M$ 전 영역 원표, 각도 전환 근처 실험 검증 범위, 합류 branch 식의 전체 원표 및 2026년 사용판의 동일성: not found. 출처: 위 TRANSFORM 문서들. 기존 조사에 있던 식을 생산용으로 무조건 승인하지 말고 이 음수 예제부터 보존/방향 규약 회귀시험에 사용한다.

### 3.3 Modelica의 표준 연결이 티를 정확히 해석해준다는 오해

Modelica Standard Library 4.0.0, Fluid.UsersGuide.Overview는 단순 연결에서 압력이 같고 질량 유량 합이 0이며 엔탈피와 조성이 질량유량으로 혼합되지만, **운동량·에너지 보존식의 정확한 구현은 같은 직경의 두 포트를 연결하는 경우에 한정**된다고 설명한다. 다중 포트 및 직경 차이가 있으면 kinetic 및 friction effect를 별도 fitting으로 구현해야 한다. 출처 https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Fluid.UsersGuide.Overview.html .

3.2.3의 ComponentDefinition에서는 생략된 운동량 항 오차 스케일이 동압 $\rho U^2/2$ [Pa], 에너지 항 오차 스케일이 $U^2/2$ [J/kg]임을 구체적으로 설명한다. https://doc.modelica.org/Modelica%203.2.3/Resources/helpDymola/Modelica_Fluid_UsersGuide_ComponentDefinition.html . 두 포트 연결에서조차 실제 급확대·축소 형상을 그저 직결하면 압력회복/소산을 누락할 수 있다.

Buildings.Fluid.FixedResistances.Junction은 각 다리에 옵션으로 고정 저항과 혼합 체적을 붙이는 모델이다. $m_{\rm flow,nominal}$과 $dp_{\rm nominal}$을 맞춘 한 운영점은 그 점의 등가 모델이 될 수 있지만, 여러 flow ratio에 대한 티 운동량 결합 모델이 자동으로 생기는 것은 아니다. 공식 문서: https://build.openmodelica.org/Documentation/Buildings%40master.Fluid.FixedResistances.Junction.html .

**제안:** CAD의 tee를 이상 연결자로 내리는 것과 실제 3-port pressure closure를 선택한 것을 구별한다. 흐름이 역전될 때 지정 run/branch 기하학적 ID는 보존하되 합류/분기 상태는 유량 부호에 따라 재분류한다. 가능한 1-in/2-out 및 2-in/1-out의 각각 세 조합을 해당 계수 맵 지원 여부와 별개로 시험한다. 지원되지 않는 방향은 음수 K를 클램프하거나 이전 방향으로 강제하지 말고 UNSUPPORTED_FLOW_REGIME로 표시한다.

## 4. 매니폴드: 수렴하는 해와 맞는 해를 구별

### 4.1 동일 길이·면적 분할의 실패

Bajura & Jones (1976), Journal of Fluids Engineering 98(4), 654–665, https://doi.org/10.1115/1.3448441 은 분기·합류 및 reverse/parallel manifold의 유량과 압력을 운동량·질량식으로 해석하고 실험과 비교한 원 연구이다. 여기서 성공한 것은 보정계수를 갖는 운동량 모델이지 각 tee에 임의 상수 K를 붙인 모델이 아니다.

Li & Hrnjak (2021), “Single-phase flow distribution in plate heat exchangers: Experiments and models,” International Journal of Refrigeration 126, 45–56, https://doi.org/10.1016/j.ijrefrig.2021.01.026 은 4, 10, 50, 100 plate 형상의 헤더 압력 프로파일로 채널 유량을 추론하고, 3-D 헤더 CFD 결합 모델과 1-D 운동량 모델을 비교하였다. 입구 근처 몇 채널에서는 급팽창 때문에 채널 유량이 증가하다가 이후 감소했다. 총유량 변화의 영향은 작았으나 판 수가 늘면 불균등이 심해졌고, 100 plate 예측은 50 plate보다 덜 정확했다. 1-D 모델에 비균일 속도분포, 축방향 운동량의 측면 전달, 입구 근처 프로파일 재조정이 필요하다고 분석했다. 정확한 채널별 오차 수치와 해당 논문의 공개 원시 데이터: not found. 또한 실험의 채널 유량은 직접 독립 유량계가 아니라 압력차와 채널 마찰 상관식으로 추론되었으므로 향후 실험에서는 직접 유량 측정과 교차 검증하는 것을 권한다.

저마하수 일정 밀도에서 한 헤더 세그먼트로 들어가는 $Q_i$, 측면으로 빠지는 $q_i$, 다음 헤더 유량 $Q_{i+1}$ [m³/s]의 관계:

$$
Q_{i+1}=Q_i-q_i.
$$

운동량식의 개념적 축약:

$$
(p_i-p_{i+1})A_h + F_{\rm wall}+F_{\rm geom}
=\rho(\gamma_{i+1}A_hU_{i+1}^2-\gamma_iA_hU_i^2)+\dot P_{\rm lateral,x}.
$$

$A_h$ [m²], $U_i$ [m/s], $\gamma_i=\int_A u_n^2dA/(A_hU_i^2)$ (단방향 직관 축속도의 운동량 보정, 무차원), $F_{\rm wall},F_{\rm geom}$ [N]은 유체에 작용하는 부호 있는 벽력·형상력, $\dot P_{\rm lateral,x}$ [N]은 측면 포트의 순축방향 운동량 유출이다. 이 식은 보존식에 따른 개념식이며 Bajura 계수의 전사가 아니다. $\gamma$ 및 운동량 전달을 모든 지점에서 1 또는 0으로 고정하는 근사가 바로 위 연구의 조건부 실패 대상이다.

반대로 단순 병렬망에서 각 가지가 정말 동일한 저항과 동일한 양끝 압력 및 물성을 갖고 단조 증가 압력–유량 관계를 갖는다면 유량이 동일하다는 결론은 대수적으로 성립한다. 예를 들어 $p_a-p_b=R_iQ_i|Q_i|$이면 정방향에서

$$
\frac{Q_1}{Q_2}=\sqrt{\frac{R_2}{R_1}}.
$$

$R_i$의 단위 Pa·s²/m⁶. 이는 헤더 무시가 합리적일 수 있는 반대 조건도 보여 준다. 1차원화 자체를 폐기할 필요는 없으며 저항이 헤더 효과보다 압도적으로 큰지 출력 민감도 실험으로 확인하면 된다. 보편적인 저항비 임계값: not found. 근거: Bajura & Jones 및 Li & Hrnjak 위 DOI.

### 4.2 Hardy Cross 및 GGA가 틀리는 것이 아니라 전제가 틀린 경우

내부 노드 incidence matrix를 $B$, 고정 압력 노드를 경계로 분리했다고 할 때, 일정 밀도에서 유량 $\mathbf Q$ [m³/s] 및 압력 $\mathbf p$ [Pa]에 대한 잔차를 개념적으로

$$
r_m=B\mathbf Q-\mathbf s,\quad
r_p=\mathbf g(\mathbf Q,\mathbf T,\mathbf W)-B^\top\mathbf p-\mathbf b
$$

로 쓸 수 있다. $\mathbf s$ [m³/s]는 외부 공급·수요, $\mathbf g$ [Pa]는 각 링크/다중 포트 constitutive residual에 해당하는 압력차, $\mathbf b$ [Pa]는 경계·중력·기계적 공급의 부호 규약에 따른 알려진 항이다. 밀도 변동·증발에는 체적 연속식 대신 질량유량으로 작성해야 한다. Hardy Cross는 독립 loop의 유량을 보정하며, 독립 스칼라 저항 $g_i(Q_i)$에서 표준 형태는

$$
\Delta Q_{\rm loop}=
-\frac{\sum_{i\in{\rm loop}}\sigma_i g_i(Q_i)}{\sum_{i\in{\rm loop}} g_i'(Q_i)},\quad \sigma_i=\pm1.
$$

$g_i'$ [Pa/(m³/s)]는 유량 미분이다. 상호작용 손실 또는 티에서 $g_i$가 $Q_j$에도 의존하면 분모의 단일 링크 미분만으로는 전체 Jacobian이 아니다. 이 경우 다중 포트 잔차를 동시에 조립하고 교차미분 $\partial g_i/\partial Q_j$를 포함해야 한다. 이것은 보존식과 Newton 선형화의 직접적 결과이다. Cross(1936), University of Illinois Bulletin 286, https://www.ideals.illinois.edu/items/4876/bitstreams/19082/data.pdf ; EPA EPANET 2.2, Ch.12 https://usepa.github.io/EPANET2.2/12_analysis_algorithms.html .

Elhay & Simpson (2011), Journal of Hydraulic Engineering 137(10), 1216–1224, “Dealing with Zero Flows in Solving the Nonlinear Equations for Water Distribution Systems,” https://doi.org/10.1061/(ASCE)HY.1943-7900.0000411 ; 저자본 https://digital.library.adelaide.edu.au/server/api/core/bitstreams/40178e06-cb74-4d52-a859-a7e02efa3a4d/content .

- Hazen–Williams를 이용한 GGA의 0 유량에서 링크 기울기의 역수를 계산하면 0 나눗셈으로 실패할 수 있다.
- 물의 Darcy–Weisbach 법칙은 0 유량 근처의 층류식을 올바르게 구현하면 그 특정 0 나눗셈 문제는 발생하지 않는다. 따라서 Darcy–Weisbach 자체가 반드시 singular하다는 주장도 틀리다.
- Jacobian 조건수가 나쁘면 계산 정확도는 여전히 떨어질 수 있다. 유량 변화량만을 이용한 종료조건 외에 질량·에너지 잔차를 점검해야 한다는 연구진의 결론이 중요하다.

층류 원형 직관에서 $f_D=64/Re$, $Re=\rho |U|D/\mu$를 Darcy식에 대입하면, 완전 발달·Newtonian·등온·일정 물성 조건에서

$$
\Delta p=\frac{128\mu L}{\pi D^4}Q,
\qquad \frac{\partial\Delta p}{\partial Q}=\frac{128\mu L}{\pi D^4}.
$$

$\mu$ [Pa·s], $L,D$ [m], $Q$ [m³/s]. 물리적인 선형 점성 저항은 0에서도 유한한 미분을 갖는다. 순수 난류식을 0으로 밀어 넣어 수치 실패를 자초하지 않는다. 티의 저 Re 계수가 이러한 직관식과 동일하다는 것은 아니다.

Gorev & Kodzhespirova (2013), Journal of Hydraulic Engineering 139(5), https://doi.org/10.1061/(ASCE)HY.1943-7900.0000569 는 위 정규화에 대해서도 원 Jacobian이 특이한 경우의 한계를 지적한 토론이다. 따라서 regularization 하나를 도입해 전체 topology가 항상 해를 가진다고 보장하지 않는다. 정규화 이후 모든 임의 삼차원 공기망의 유일해 보장, negative path K를 포함한 범용 GGA 수렴 정리: not found.

**수치 구현 제안(표준값 아님).** Reynolds 기반 층류–천이–난류의 유효식을 갖고, 필요한 경우 작은 유량 정규화를 적용한다. 예를 들어 단순 2-port의 난류 형태를 위한 후보 함수는

$$
g_\delta(\dot m)=a\dot m\sqrt{\dot m^2+\delta^2},\quad
g_\delta'(\dot m)=a\frac{2\dot m^2+\delta^2}{\sqrt{\dot m^2+\delta^2}}.
$$

$\dot m,\delta$ [kg/s], $a$ [Pa/(kg/s)²]. 이는 미분 가능하고 $g_\delta'(0)=a\delta$이나 실제 층류 마찰식을 유도한 것이 아니다. $\delta$를 solver 편의로 과도하게 키우면 미세 유량을 바꿀 수 있다. 정규화 크기를 바꾸어도 관심 출력과 역전 임계점이 허용오차 이내인지 확인한다. $Q_c=0$일 때 tee flow ratio의 0/0도 별도로 처리하며, 임의의 작은 분모를 더하여 의미 없는 비율을 만들어 내지 않는다.

### 4.3 Modelica/FMI의 수치 연결 실패

Modelica Standard Library 4.0.0 위 UsersGuide는 유체 체적 요소를 직접 연결할 때 압력의 high-index DAE가 발생할 수 있고, 유동 모델끼리 직접 연결하면 비선형 대수방정식 계통이 될 수 있다고 경고한다. Modelica stream 문법은 방향 전환에서 운반 물성을 처리하기 위한 수단이지, 압력 손실 모델의 존재나 정확도를 보증하지 않는다. https://specification.modelica.org/master/stream-connectors.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Fluid.UsersGuide.Overview.html .

Buildings Fluid UsersGuide는 압력손실 계산에서 nominal mass flow를 기준으로 작은 유량을 근사하고, 압력손실식을 체적유량보다 질량유량으로 두어 밀도·온도 연결 방정식을 줄이는 이유를 설명한다. https://simulationresearch.lbl.gov/modelica/releases/v11.1.0/help/Buildings_Fluid_UsersGuide.html . 빠른 실행을 위한 선택이 물리적으로 항상 옳다는 뜻은 아니다.

고정 질량유량 공급과 팬 곡선의 결합도 구별한다. 제안하는 시험:
- 고정 총유량만 바꾼 경우와 실제 팬 특성곡선 $\Delta p_{\rm fan}(\dot m,N,T)$ [Pa] 및 망 특성의 교점을 다시 계산한 경우를 비교한다. 공급을 동시에 압력과 유량으로 과잉 지정하지 않는다.
- 완전 차단으로 생긴 독립 연결 성분, 기준 압력이 없는 압력망, zero flow bridge, 동일 노드 압력, 역방향 공급, 비단조 팬 특성의 잠재적 복수해를 시험한다. 초기값 변화 및 continuation 방향을 바꾸어 보고 수렴만으로 유일성 판정 금지.
- 허용오차 변경, FMU 통신 간격 변경, 시간 스텝 반감, 상태 저장/복원 직후 유량 부호·엔탈피·수분·압력의 동일성, 질량 및 에너지 수지를 확인한다. 외부 FMU에서 필요한 내부 상태의 저장 가능성은 실제 사용 FMU 및 FMI 버전별 확인 필요(not found).

정상상태 압력 해가 시간 변화에도 유효하다는 주장에 대해서는 체적 저장과 관성의 무시 여부를 검증한다. 개념적 일정밀도 관성식

$$
\Delta p_{\rm inertia}=\rho L A^{-1}\frac{dQ}{dt},
$$

에서 압력은 Pa, $dQ/dt$ [m³/s²]이다. 또 체적 $V$의 질량수지는 $d(\rho V)/dt=\sum \dot m$ [kg/s]이다. 모델이 완전한 동특성 대신 정상상태 열–유동 연산을 순차 수행하면 빠른 공급 변화에서 이 항을 생략한 오차가 드러날 수 있다. 보편 시간간격 또는 FMI의 안정 통신간격: not found. 제안의 근거는 위 Modelica 공식 문서 및 GGA 수치 실패 연구이다.

## 5. 가변 물성: 모델 이름에 moist air가 있다고 충분한 것은 아니다

### 5.1 실제로 확인된 라이브러리의 의도적인 근사

공식 Buildings.Media.Air 문서(v10.0.0) https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Media_Air.html 및 공개 최신 문서 https://build.openmodelica.org/Documentation/Buildings%40master.Media.Air.html 는 불포화 습공기의 계산에서 압력과 온도의 결합을 끊고 비열을 일정하게 두는 가정을 명시한다. 밀도식은

$$
\rho_{\rm B}=\rho_{\rm stp}\frac{p}{p_{\rm stp}}
$$

이며 일반 이상기체식

$$
\rho=\frac{p}{R_{\rm mix} T}
$$

과 다르다. $T$ [K], $p,p_{\rm stp}$ [Pa], $\rho,\rho_{\rm stp}$ [kg/m³], $R_{\rm mix}$ [J/(kg·K)]. 공식 설명상 일정 압력에서 가열만 하면 체적이 증가하지 않고, 그 변화가 연결된 덕트 유량 계산에 전달되지 않는다. 자연대류·밀도 차·건조기 압력손실을 목적으로 할 때는 이 근사가 관심 출력을 바로 없애는지 확인해야 한다. 이는 Buildings가 잘못되었다는 뜻이 아니라 목표가 다를 수 있다는 뜻이다.

**우리 엔진에서 실제로 위 medium을 사용한다는 증거는 not found.** FMU 소스, medium redeclare 및 pressure-drop 구현을 확인하기 전 단정하지 않는다. Buildings 라이브러리 이름을 검증 증거로 대신 사용하지 않는다.

Modelica.Media.Air.MoistAir 공식 설명 https://build.openmodelica.org/Documentation/Modelica.Media.Air.MoistAir.html ; 버전 3.2.3 https://doc.modelica.org/Modelica%203.2.3/Resources/helpDymola/Modelica_Media_Air_MoistAir.html . 이 모델은 190–647 K의 열역학 모델로 제시되지만 이상기체와 액체·고체 물 체적 무시 가정에 기반한다. 대기압 부근에서 사용하도록 설명하고, 물 함량이 매우 높을 때 밀도 부정확성 및 실제 물방울 크기·응축/증발 표면 전달의 정보 부재를 명시한다. 즉 fog 상태를 계산할 수 있다고 배관 벽 응축수 이동이나 드레인 거동까지 해결하지는 않는다.

정밀 기준 선택의 하나로 IAPWS G8-10(2010 계열 가이드), §6, https://iapws.org/technical-guidance/release/SeaAir 는 193–473 K, 0<p≤5 MPa, RH 0–100%의 평형 열역학 계산 적용범위를 제시한다. CoolProp humid-air 공개 구현은 https://coolprop.org/fluid_properties/HumidAir.html 에서 0.01 kPa–10 MPa, -143.15–350°C, humidity ratio 0–10 kg/kg dry air의 구현 범위를 설명한다. 두 자료는 서로의 범위를 자동으로 보증하지 않으며, 구현 범위 전체에서 모든 수송계수가 동일 정확도라는 주장도 not found.

### 5.2 같은 유량 조건이라도 밀도 효과의 부호가 반대

저압 이상 혼합물 조건에서 (ASHRAE Fundamentals 2025 Ch.1 Psychrometrics, https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx )

$$
W=0.621945\,\frac{p_v}{p-p_v},\qquad
X_v=\frac{W}{1+W},
$$

$$
\rho=\frac{p(1+W)}{R_{da}T(1+1.6079W)},\qquad
\dot m_{\rm moist}=(1+W)\dot m_{da}.
$$

$W$ [kg water/kg dry air], $X_v$ [kg water/kg moist air], $p_v$ [Pa]는 수증기 분압, $R_{da}$ [J/(kg·K)] 건공기 기체상수, $T$ [K]. 모델이 물방울을 포함하면 $X_v$와 총 물 질량분율도 구별한다.

$$
\Delta p_{K}=\frac{K\rho Q^2}{2A^2}=
\frac{K\dot m_{\rm moist}^2}{2\rho A^2},\qquad
Re=\frac{\dot m_{\rm moist}D}{A\mu}.
$$

일정 K, 일정 단면에서 같은 $Q$라면 밀도 감소로 손실이 감소하지만, 같은 moist mass flow라면 손실이 증가한다. 기존 엔진의 10 g/s가 건공기 질량유량인지 습공기 총질량유량인지 경계 계약에서 명시해야 한다. 수증기 추가가 있을 때 공급의 dry-air flow는 같아도 총 질량유량은 변한다.

다음은 실제 실험값이 아닌 **정의식에 따른 해석적 반례**다. $T_1=293.15$ K, $T_2=333.15$ K, $p,W$ 동일, 단면·K 동일을 가정하면 $\rho_2/\rho_1=T_1/T_2=0.880$. 일정 체적유량이면 $\Delta p_2/\Delta p_1=0.880$, 일정 습공기 질량유량이면 $\Delta p_2/\Delta p_1=1.136$. 온도 효과를 무시하는 매질은 위 가정의 온도 차를 압력손실에 전달하지 않는다. 실제 건조기에서 13.6%라는 오차가 발생했다는 뜻은 아니다. 팬 곡선, $\mu$ 변화, K의 Re 의존성까지 결합하면 결과는 달라진다. 출처: 위 ASHRAE 및 Buildings 문서; 수치들은 본 보고서의 계산.

직경이 변하는 비교에는 속도수두를 각각 계산해야 한다. 예를 들어 일정 밀도·질량유량에서 $U\propto D^{-2}$, $\Delta p_K\propto K D^{-4}$이고 Darcy 직관항은 f 고정 가정에서 $D^{-5}$에 비례한다. 이는 제작 공차가 실제 손실에 민감할 수 있음을 보여 주는 해석식이며, 직경 오차의 실측 분포는 not found.

### 5.3 열·물질전달계수의 잘못된 상쇄

$$
Pr=\frac{c_p\mu}{k},\quad Sc=\frac{\mu}{\rho D_{va}},\quad
Nu=\frac{hD_h}{k},\quad Sh=\frac{k_mD_h}{D_{va}}.
$$

$c_p$ [J/(kg·K)], $k$ [W/(m·K)], $D_{va}$ [m²/s], $\mu$ [Pa·s], $h$ [W/(m²·K)], $k_m$ [m/s] (농도차 kg/m³를 사용한 전달 정의), $D_h$ [m]. ASHRAE Fundamentals 2025 Ch.1, Tables 4–5는 온습도 상태별 공기–수증기 확산계수, 점도·밀도·열전도 등 물성 데이터를 제공한다. https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx . 기존 조사에서 확보한 대표값 $D_{va}=22.2$ mm²/s (0°C), $29.5$ mm²/s (50°C), 101.325 kPa는 약 32.9% 차이에 해당한다. 같은 Sh라는 추가 가정일 때만 $k_m$이 같은 비율로 변한다. 실제로는 Re, Sc, 유동형태까지 달라질 수 있다.

열과 수분이 동시에 이동하는 계산에서 수분 유속을 단순히

$$
j_v=k_m(c_{v,s}-c_{v,b})\quad [\mathrm{kg/(m^2\,s)}]
$$

로 두는 것은 농도차를 기준으로 하는 희석·선형 전달 폐쇄식의 예이다. 농도차 [kg/m³] 대신 $W_s-W_b$ [kg/kg dry air]를 넣으려면 밀도 기준의 변환을 포함해야 한다. 포화에 가까워지고 실제 응축이 생기거나 건조표면에서 농도가 매우 높아지면 현재 선택된 상관식과 mass-transfer driving force의 가정 자체를 재검토한다. 원래의 10 g/s 사례에서 국소 $T,p,W$ 및 독립 $h,k_m$ 실측 검증 데이터: not found.

벽면이 차가운 경우 bulk RH<100%라도 표면 온도에서 포화 압력을 넘는 상황을 검사한다.

$$
p_v>p_{\rm sat}(T_{\rm wall})
$$

은 이상 혼합물 근사에서 표면 응축 가능성의 선별조건이지 응축률 식은 아니다. 실제 응축수 부피, 막 형성, 배수 및 다상 압력손실은 별도 모델이 필요하다. 예를 들어 Al-Tameemi & Ricco (2018), International Journal of Computational Methods and Experimental Measurements 6(1), 198–207, https://doi.org/10.2495/CMEM-V6-N1-198-207 는 공기–물 sharp mitre elbow의 $Re_w=5600$–12800, 물/공기 질량유량비 10–3800에서 유동 패턴에 따라 교란 길이와 압력손실이 크게 달라졌다고 보고했다. 이는 응축된 현재 건조 덕트와 같은 조건이 아니다. 단상 계수의 다상 외삽이 검증되지 않았음을 보여 주는 경계 반례이다.

### 5.4 일정 물성이 더 합리적인 조건

일정 물성 모델을 없애는 것도 성급하다. 실제 공정에서 상태 변화가 작고, 관심 출력이 bulk thermal response이고, 밀도 변화에 따른 유동 피드백이 중요하지 않은 경우 Buildings의 근사는 빠르고 안정적인 선택일 수 있다(공식 Buildings.Media.Air 문서 위 URL). 하지만 보편적인 ΔT, ΔRH 기준 수치는 not found.

프로젝트의 사전 판정 방침으로 다음 두 구현을 동일 경계조건에서 비교한다.

$$
S_y=\frac{|y_{\rm variable}-y_{\rm frozen}|}
{\max(|y_{\rm variable}|,y_{\rm scale})}.
$$

$y$는 압력손실 [Pa], 가지 질량유량 [kg/s], 전달계수, 잔류 수분 [kg], 제품 온도 [K] 등; $y_{\rm scale}$은 해당 출력과 같은 단위의 사전 정의한 0 근처 비교 스케일. $S_y$는 모델 간 차이이지 실측 정확도가 아니다. 두 모델이 같은 오답일 가능성도 남아 있다. 허용한계 $\tau_y$를 사전 정의하고 모든 관심 출력·운전구간에서 $S_y\le\tau_y$이며 실측 검증도 통과하는 경우에만 일정 물성 모드를 승인하는 것이 이 보고서의 제안이다. $\tau_y$는 사용자 승인·실험 불확실성 없는 상태에서 임의 확정하지 않는다.

## 6. 3-D CFD 또는 ROM 역시 실패할 수 있다

### 6.1 난류 모델 선정이 곧 정확도 보증이 아니라는 실험

- Sami & Cui (2004), HVAC&R Research, https://doi.org/10.1080/10789669.2004.10391119 에서는 SST가 standard k-epsilon보다 박리하는 근접 피팅의 손실 예측에 우수하다고 보고했다.
- Salehi, Idem, Sleiti의 2016년 연구, Science and Technology for the Built Environment, https://doi.org/10.1080/23744731.2016.1204889 및 후속 2017년 RP-1682 https://doi.org/10.1080/23744731.2016.1268904 에서는 203 mm U/Z형에 적용한 여러 2방정식 모델이 잘못된 방향을 주었고, enhanced wall treatment를 사용한 standard k-epsilon 및 RSM의 손실 예측을 상대적으로 양호하다고 기술했다. 2017년 305 mm 사례의 벽 근처 $y^+$ 1–3, 벽 경계층 격자 최소 10점, 손실 K의 일반적인 오차 15% 이내는 해당 계산 조건의 결과이지 새 CFD의 기본 정확도가 아니다.
- Crawford, Spence, Simpson, Cunningham (2009), Proc. IMechE Part E 223(1), 27–44, https://doi.org/10.1243/09544089JPME206 에서는 $R/r=5,20$에서 RSM이 잘 맞았지만 $R/r=1.3$의 급굽힘에서 박리 및 강한 압력구배로 예측이 크게 악화되었다. 여기서 관 반지름 r을 쓰므로 각각 $R/D=2.5,10,0.65$이다.

이 비교는 서로 다른 geometry와 수치 설정의 결과로서 동일 조건에서의 모델 우열 재현 실패라고 단정하지 않는다. 그러나 아무 모델이나 선택한 뒤 mesh independence만 수행하면 정확하다는 관행을 반박한다. 일반적 모든 3-D 배관에서 SST/k-epsilon/RSM/LES의 우열 순위: not found.

### 6.2 적분 손실 K의 정확도와 단면 속도장의 정확도가 다르다

A. Sleiti, M. Salehi, S. Idem (2017), “Detailed velocity profiles in close-coupled elbows—Measurements and computational fluid dynamics predictions (RP-1682),” Science and Technology for the Built Environment 23(8), 1212–1223, https://doi.org/10.1080/23744731.2017.1285176 . 305 mm, $r/D=1.5$, 5-gore 굽힘의 위치별 속도 측정을 CFD와 비교하였다. Z 배열에서 일부 LES 결과는 경향과 크기 예측이 RSM보다 나빴으며, 예컨대 $x/D=7$에서 LES 속도 크기 최대오차 약 16%, RSM은 특정 방향 측정 위치에서 약 6–7% 미만이었다. $x/D=9$에서는 LES 오차가 다시 커졌다. 이 사례는 LES 일반 부정이 아니라 입구·격자·시간 평균·난류 모델과 검증 대상별 불확실성의 문제다.

상류 두 단면에서 평균 $U$와 압력만 같아도 swirl, 속도분포, 난류 응력은 서로 다를 수 있다. 따라서 상태를 $p,Q,T,W$만으로 축약하면 두 이력을 동일 상태로 취급하는 구조적 정보 손실이 발생한다. 그 이력이 downstream K 또는 열전달에 영향을 주는 경우 scalar closure는 두 경우를 동시에 맞출 수 없다. 위 속도분포 실험과 §1의 배치 반례가 이를 확인하기 위한 근거다.

프로젝트가 고려할 측정/ROM 지표의 후보:

$$
S=\frac{\int_A \rho u_n u_\theta r\,dA}{R_{\rm pipe}\int_A \rho u_n^2\,dA},\qquad
I_\perp=\sqrt{\frac{\int_A|\mathbf u_\perp|^2dA}{A U^2}}.
$$

$u_n,u_\theta,\mathbf u_\perp$ [m/s], $r,R_{\rm pipe}$ [m]; $S,I_\perp$는 무차원. 첫 식은 압력 항을 별도로 포함하지 않는 swirl 지표의 한 가지 정의로 이 보고서에서 제안한 convention이다. 다른 정의와 숫자를 혼용하지 않는다. 강한 역류, 매우 작은 평균 U, 원형이 아닌 단면에서는 지표 정규화 자체를 재검토한다. S=0이어도 반대 방향 소용돌이 두 개가 상쇄될 수 있으므로 $I_\perp$ 또는 분포 지표를 별도로 살펴본다. CFD 필요를 구분하는 보편적인 $|S|$, $I_\perp$ 또는 $L/D$ 임계치: not found.

### 6.3 진정한 맹검 비교: OECD/NEA Vattenfall T-junction

B. L. Smith, J. H. Mahaffy, K. Angele, J. Westin (2011), OECD/NEA report NEA/CSNI/R(2011)5, 특히 §§3,5,6, https://www.oecd-nea.org/upload/docs/application/pdf/2021-03/csni-r2011-5.pdf ; B. L. Smith, J. H. Mahaffy, K. Angele (2013), Nuclear Engineering and Design 264, 80–88, https://doi.org/10.1016/j.nucengdes.2013.02.030 .

Vattenfall 실험은 두 물 유입의 온도차 17 K, main 내경 140 mm, branch 내경 100 mm의 티이다. 참가자에게 입구 조건을 주되 하류 측정 결과는 예측 제출 뒤 공개하는 방식으로 진행했다. 목표는 온도/속도 평균만이 아니라 변동과 열피로 관련 스펙트럼까지 검증하는 것이었다. LES는 평균·변동 프로파일에서 대체로 좋았으나 속도 스펙트럼의 peak는 사용자 차이가 남았다고 보고한다. RANS 결과 중 SST-kω도 좋은 사례가 있으나 훨씬 큰 약 11 million control volumes를 쓴 사례였음을 명시한다. 보고서는 near-wall modelling 및 격자 최적화의 후속 검토 필요성도 제기한다.

이 결과는 물 계통이므로 우리 가열공기 배관의 K 숫자를 제공하지 않는다. 다만 '같은 코드 및 더 고급 난류모델'과 '실험에서 독립적으로 확인된 목표 출력'을 분리해야 한다는 강한 사례다. 열피로 연구를 이 프로젝트의 공정 운전기준에 직접 가져오지 않고, 검증 방식만 차용한다.

### 6.4 CFD 기반 lookup/ROM의 숨은 가정

기존 원문의 hybrid 권고를 폐기할 이유는 없지만 다음 문제는 검증해야 한다.

1. CFD의 오차를 loss map이 그대로 학습한다. 학습/검증을 동일한 CFD 데이터로만 하면 3-D 원모델과 surrogate의 일치 여부만 측정한다. 실험에 대한 모델 오차와는 다르다. 근거: 위 RP-1682와 ASME V&V 20.
2. 입력 형상 벡터가 상대 평면각·입구 프로파일·연속 피팅 순서·flow ratio를 잃으면, 고정밀 CFD 값을 가지고도 서로 다른 물리 상황이 같은 feature vector로 들어간다. 근거: §1, §6.2.
3. POD 등 ROM이 보존법칙·안정성을 자동 충족한다는 보장은 없다. Clarence W. Rowley & Scott T. M. Dawson (2017), Annual Review of Fluid Mechanics 49, 387–417, https://doi.org/10.1146/annurev-fluid-010816-060042 는 여러 flow model reduction 방법을 검토한다. 이 프로젝트의 임의 3-D 배관에서 역전과 비정상 과도에 대해 검증된 안정 ROM, 모든 형상에 일반화되는 데이터셋, 물리적 정확도 범위: not found.
4. 겹치는 elbow pair correction을 연쇄 곱하는 관행은 검증되지 않았다. A–B와 B–C 두 조합에 B의 손실·입구 이력이 중복 반영될 수 있다. 실제 3개 이상 클러스터에서 pairwise 상호작용의 중첩 가정이 언제 성립하는지 보편적인 계수표 not found. Sami & Cui의 3엘보 수치 사례 https://doi.org/10.1080/10789669.2004.10391119 는 특정 조건의 예일 뿐이다.

제안하는 hybrid 승격 기준은 geometry 자체가 3-D라는 것이 아니라 관심 출력의 미확인 민감도이다. 관심 출력이 압력·벌크 유량이고 실험 검증된 cluster map이 충분하면 1-D 유지, 지도 입력이 범위를 벗어나거나 동일 bulk state에서 downstream 성능이 달라지면 local CFD 또는 측정, 시간 이력·혼합 분포가 필요하면 상태를 가진 ROM, 그래도 필요한 출력의 오차를 만족하지 못하면 전체 또는 국소 고정밀 모델로 승격한다. 1-D와 3-D 경계면에서 질량, 에너지, 종 성분, 전압/기계에너지 기준을 명시한다. 이 단계는 본 연구의 엔진 설계 제안이며 특정 문헌의 표준 규정이 아니다.

## 7. 검증 설계: 현재 가장 약한 독립 실험 정확도를 먼저 해결해야 한다

### 7.1 보정과 검증을 동일하게 취급하지 않기

ASME V&V 20, Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer, 공식 범위 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 표준은 지정된 실험 조건·변수·검증점에서의 정확도 추론을 다룬다. 다른 점의 보간 및 외삽에는 공학적 판단이 필요하다. 원문 전체 조항의 공개 공식 확인은 not found. 이 보고서는 표준의 목적을 응용하며 인증을 주장하지 않는다.

시뮬레이션 $S_y$, 계측 $D_y$ (동일 단위), 비교오차 $E_y=S_y-D_y$; 독립이라고 가정한 수치·입력·측정 표준불확실성의 결합은

$$
u_{\rm val,y}=\sqrt{u_{\rm num,y}^2+u_{\rm input,y}^2+u_{\rm exp,y}^2}.
$$

상관관계가 있으면 $2\operatorname{Cov}$ 항을 포함하거나 전파/표본화 계산으로 처리한다. 확대불확실성 $U_y=k_cu_{\rm val,y}$, $k_c$는 근거 있는 coverage factor이다. $E_y$가 작아도 불확실성이 크면 그 모델이 충분히 정확하다는 뜻이 아니다. NIST TN 2342의 탭 및 회귀 불확실성 결과(https://doi.org/10.6028/NIST.TN.2342)와 OECD 맹검(https://www.oecd-nea.org/upload/docs/application/pdf/2021-03/csni-r2011-5.pdf)을 참조한다.

우리 프로젝트의 제안 판정은 다음과 같이 사전에 결정한다.

$$
\begin{array}{ll}
\text{ACCEPT}:& |E_y|+U_y\le\tau_y,\\
\text{REJECT}:& |E_y|-U_y>\tau_y,\\
\text{INCONCLUSIVE}:& \text{그 외}.
\end{array}
$$

이는 표준에서 지정한 보편적인 합격식이 아니라 확장불확실성을 고려하는 보수적 프로젝트 의사결정 규칙의 후보이다. $\tau_y$ [해당 변수 단위]는 실제 용도 및 계측 정밀도, 허용 공정 위험을 고려해 사전 등록한다. $U_y$의 통계적 coverage 가정 역시 명시한다. K가 작은 커플링이나 zero-flow의 백분율 오차는 분모가 작아 부적절하므로 Pa·kg/s의 절대 기준도 같이 정한다. 현 단계의 사전 합격 수치: not found/사용자 미승인.

### 7.2 실험 계획 — 실제로 현 구현을 반증할 수 있는 사례만 넣는다

다음 수치들은 논문에서 보편 허용치로 제시된 것이 아니라 재현/변별 테스트의 제안 조건이다. 실제 장치 직경 및 유량 제한에 맞추되, 하나의 조건에서 튜닝하고 같은 조건에서 검증했다고 판정하지 않는다.

| 시험군 | 조작 및 측정량 | 반증할 주장/실패 판정 | 근거 |
|---|---|---|---|
| T01 독립 엘보/직관 | 직관 마찰, 90° 엘보 압력분포; 적어도 2 이상의 Re 구간. 상류/하류 탭 배열 및 실제 내경 | K 또는 등가길이가 항상 일정 | NIST TN 2342, https://doi.org/10.6028/NIST.TN.2342 |
| T02 연속 2 엘보 | U/Z/90° 비평면; 중심간격 또는 접선간격을 구별; 밀착 및 여러 간격; 기준면과 정압·유량 측정 | 단일 감소 보정, 독립합 안전측, 단순 총 회전각 모델 | https://doi.org/10.1080/23744731.2016.1268904 ; https://digital.library.unt.edu/ark:/67531/metadc715556/ |
| T03 연속 3개 및 이종 피팅 | A–B–C의 순서 교체, 회전각 변경 및 별도 단일/쌍 기준시험 | pairwise correction 곱이 항상 맞음 | https://doi.org/10.1080/10789669.2004.10391119 ; https://www.aivc.org/sites/default/files/members_area/medias/pdf/Conf/1994/Riffat.pdf |
| T04 티 분기·합류·역전 | 각 포트 유량과 정압, 분기비 0 근처 및 양 방향, 코너 가공 조건 변경; 기준 전압 | 모든 K≥0, 고정 세 개 저항만으로 모든 비율 재현 | https://doi.org/10.1115/1.2354524 ; https://doi.org/10.1016/j.ijheatfluidflow.2015.06.004 |
| T05 매니폴드 | 동일 말단 저항/서로 다른 말단 저항/헤더 단면 변경, 각 가지 직접 유량과 총압 손실 | 동일 면적이면 동일 유량, 총압만 맞으면 분배도 맞음 | https://doi.org/10.1016/j.ijrefrig.2021.01.026 |
| T06 저유량/역전/차단 | 수학적 대칭 zero flow, 초기 부호·정규화·스텝 변경, Jacobian/DAE 및 노드 잔차 | solver success가 유일하고 정확한 해의 증거 | https://doi.org/10.1061/(ASCE)HY.1943-7900.0000411 ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Fluid.UsersGuide.Overview.html |
| T07 가열/습도 | 동일 질량유량/동일 체적유량/팬 경계의 별도 시험, 입출구·벽 온도 및 이슬점, 밀도·유량·압력 측정 | constant medium 자동 검증, 온도 피드백 무시 | https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Media_Air.html ; https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx |
| T08 3-D 국소 모델 | 국소 속도 분포, mixing 온도 분포, 평균과 RMS; 맹검 예측 | 압력 K 일치=국소 전달 예측 일치 | https://doi.org/10.1080/23744731.2017.1285176 ; https://www.oecd-nea.org/upload/docs/application/pdf/2021-03/csni-r2011-5.pdf |

반복 횟수, 압력 센서 정확도·기기 교정, 측정구간, 공분산, blind 홀드아웃 형상, operating envelope별 판정 허용치는 시험 전 지정한다. 그 구체적 숫자는 공장의 목표·계측 장비가 주어지지 않아 not found. RP-1682 및 NIST에 나오는 불확실성을 그대로 우리 공장 센서의 불확실성으로 설정하지 않는다.

### 7.3 전체 손실이 맞아도 가지 유량이 틀릴 수 있다 — 해석적 테스트

다음은 새 실험이 아니라 두 병렬 저항의 구조적 예이다. 동일 압력차, 고정 총유량 $Q_T=Q_1+Q_2$에서 $R_1=R$, $R_2=4R$이면 $Q_1:Q_2=2:1$이다. 한편 두 가지를 각각 동일한 $R'=16R/9$로 놓으면 $Q_1=Q_2=Q_T/2$이다. 원래의 등가 저항은

$$
R_{\rm eq}=\left(\frac{1}{\sqrt{R_1}}+\frac{1}{\sqrt{R_2}}\right)^{-2}=\frac{4R}{9},
$$

두 번째 모델의 등가 저항도 $R'/4=4R/9$이다. 따라서 **총 압력손실은 모든 양의 총유량에서 정확히 같지만**, 실제 분기는 2/3 대 1/3, 잘못된 모델은 1/2 대 1/2다. 차이는 각 가지 총유량 기준 1/6, 즉 약 16.7%p이다. 이는 비선형 저항망 정의에서 유도한 반례이고 실측 연구 결과는 아니다. 물리적 매니폴드 연구 Li & Hrnjak(2021)의 유량 불균등 문제와 대응한다. https://doi.org/10.1016/j.ijrefrig.2021.01.026 .

이 때문에 회로 총압, 건조기 최종온도 하나, 또는 회귀 적합도만으로 전체 공통 물리 엔진을 승인할 수 없다. 지점별 압력과 가지 유량, 온습도, 에너지 사용량, 수분 결과를 서로 독립적으로 검증할 것을 제안한다.

### 7.4 구현 계약: validity metadata를 결과와 함께 내보내기

다음은 제안하는 필드이며 이미 구현되어 있다는 진술이 아니다.

| 필드/검사 | 의미와 실패 처리 |
|---|---|
| coefficientSource / sourceVersion / equationOrTableId | 원문 및 판·절·도표. 원자료 미확인 계수는 provenance=secondary |
| sectionRole / internalD / Rcenter / angle / edgeRadius / signedPlaneOrientation | CAD 포트·형상 식별. 표와 불일치 또는 unknown이면 source matching 보류 |
| spacingDatum / actualSpacing / adjacency / clusterOwnership | 접선간격과 중심간격 구별; 클러스터 내부 손실 중복 합산 금지 |
| flowReference / pressureReference / includesArcFriction | 기준 동압, 정압/전압, 포함된 마찰 길이 정의 |
| ReMinMax / geometryEnvelope / flowRatioDomain / medium / phase | source별 유효범위, 포함되지 않은 축은 unknown |
| regularizationScale / reversalRegime / pressureReferenceNode | 수치 정규화의 물리 영향·경계 조건·방향 |
| uncertainty / measuredOrFitted / holdoutId | 데이터 출처와 불확실성, 보정과 독립 검증 분리 |
| status | INSIDE_SOURCE_DOMAIN, EXTRAPOLATED, UNSUPPORTED, UNVALIDATED, INCONCLUSIVE 등. INSIDE_SOURCE_DOMAIN은 독립 검증 승인과 동일하지 않음 |

정상 네트워크 질량잔차 [kg/s]의 예:

$$
r_{m,n}=\sum_i \dot m_{i,n}-dM_n/dt,\quad
r_{w,n}=\sum_i \dot m_{i,n} X_{w,i}-dM_{w,n}/dt+\dot m_{w,\rm source}.
$$

포트 유입은 양수, 내부 수분 발생(외부 수분원이 들어오는 경우)은 양수로 정의한다. 모든 질량원은 질량식에도 일치하게 반영한다. $X_w$는 transported mass fraction [kg/kg]. 에너지잔차는 저장 $dE/dt$ [W], 포트 에너지 유속 [W], 벽열·축일 [W]을 일관된 부호로 포함한다. 허용오차는 스케일링 후 물리 목표보다 충분히 작게 사전 설정한다. 모든 잔차가 작더라도 constitutive error는 여전히 남을 수 있다는 것이 이 절의 핵심이다. 근거: Elhay & Simpson(2011), Modelica UsersGuide, ASME V&V 20 위 URL.

## 8. 반증을 적용했을 때의 범위 판정과 조사 한계

**확립:** 질량·운동량·에너지 보존과 올바른 기준면 정의가 필요하며, 저유량에서 완전 발달 층류 관의 압력–유량 관계는 선형이다. 표준 Modelica의 단순 연결 및 Buildings의 매질 근사는 공식 문서에 명시되어 있다. 해당 근사의 존재와 우리 엔진에서 실제 선택되었는지는 구분한다.

**실험에서 확인된 반례:** U/Z 엘보의 서로 다른 방향, 고 Re 외삽 실패, tee 코너 가공 효과, NIST 엘보와 커플링의 서로 다른 Re 거동, 매니폴드 입구 재분배, 난류 모델 및 속도분포의 불일치. 각 반례의 조건과 출처는 앞의 절에 제시했다.

**조건부 혹은 부정 결과:** 충분히 긴 일부 덕트에서 독립합이 실용적인 정확도에 접근, 특정 커플링의 Re 의존성 미검출, CFD 고급화/실형상 반영이 반드시 개선을 만들지 않음, 1-D 헤더 모델의 일부 조건에서의 실험 합치. 이런 반례가 있는 이상 '모든 배관은 반드시 CFD'도 '독립 K 합이면 충분'도 정당화되지 않는다.

**not found 목록:** (i) Idelchik/Miller/Rennels/Crane/현행 ASHRAE DB의 모든 in-plane 및 out-of-plane spacing-Re 원표; (ii) Coffield 보고서 전체 수치표와 기존 Rahmeyer 실험의 정확한 원문 Re·spacing datum; (iii) 임의 각도, 임의 형상, 세 개 이상 근접 피팅 전체에 대한 일반적인 상호작용 상관식; (iv) 모든 tee flow ratio, reversal, 저 Re에 대한 동일 계수맵; (v) 보편적인 상수 물성 허용 ΔT/RH, CFD 이관 L/D 또는 swirl 임계치; (vi) 우리 건조기의 독립 실험 데이터, 실제 medium 설정, 팬 곡선, 공차와 허용오차; (vii) 동일 형상·Re·계측 조건의 정식 다기관 재현 실패 통계; (viii) 임의 공장 3-D 배관의 CFD/ROM 정확도 보장. 이 항목들은 부재 자체가 근사의 오답을 입증하는 것이 아니라 해당 주장에 대한 승인 근거가 없음을 뜻한다.

현재 프로젝트의 우선순위 제안: 먼저 T01–T02의 실측 계수 및 불확실성, T04 음의 경로 계수와 독립 3-port, T06 저유량·역전, T07 매질 확인 및 가열 시험을 수행한다. 이후 형상 범위를 확장하고 T05·T08의 가지 및 국소 검증을 통과시키는 순서가 적합하다. CAD 인식률, solver 수렴률, 상태 복원 성공률은 물리 정확도의 대체 지표로 삼지 않는다. 최종 우선순위와 허용오차는 사용자 결정 사항이며 본 연구는 확정 ADR을 내리지 않았다.

## 9. 우리 사례에 달라지는 결정 — 근거 연결표

| 우리 공통 물리 엔진에 적용할 변경 | 지원 근거(원문 URL) |
|---|---|
| 두 엘보 상호작용은 부호를 포함한 source-specific map으로 취급, 독립합의 과대·과소를 모두 시험 | Salehi 등 2017 https://doi.org/10.1080/23744731.2016.1268904 ; Mylaram & Idem 2005 https://doi.org/10.1080/10789669.2005.10391130 |
| 평면/비평면과 간격 기준을 별도 저장하고 보편 10D/20D 판정 금지 | Coffield 등 1999 https://digital.library.unt.edu/ark:/67531/metadc715556/ ; Sami & Cui 2004 https://doi.org/10.1080/10789669.2004.10391119 |
| 일정 K·등가길이와 각도/곡률 외삽을 조건부로 허용, 원문 미확인 표는 승인 보류 | NIST TN 2342 https://doi.org/10.6028/NIST.TN.2342 ; Huang & Kriegel 2026 https://doi.org/10.1080/23744731.2026.2613624 ; Crawford 등 2007 https://doi.org/10.1243/0954408JPME84 |
| 티는 실제 3-port closure, 음수 경로 K 유지, 접합부 전체 동력손실 검증 | Schmandt & Herwig 2015 https://doi.org/10.1016/j.ijheatfluidflow.2015.06.004 ; TRANSFORM 예제 https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_runDiverging_Crane.html |
| 면적 비례 분기와 고정 저항망의 총압 일치만으로 승인하지 않음 | Li & Hrnjak 2021 https://doi.org/10.1016/j.ijrefrig.2021.01.026 |
| GGA/Modelica의 0 유량·역전·고지수 DAE를 따로 시험, 잔차와 조건수 기록 | Elhay & Simpson 2011 https://doi.org/10.1061/(ASCE)HY.1943-7900.0000411 ; Modelica MSL 4.0.0 https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Fluid.UsersGuide.Overview.html |
| FMU의 실제 매질과 10 g/s 기준을 감사하고 가변 물성·응축 경계 시험 | Buildings.Media.Air https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Media_Air.html ; Modelica.Media.Air.MoistAir https://build.openmodelica.org/Documentation/Modelica.Media.Air.MoistAir.html ; IAPWS https://iapws.org/technical-guidance/release/SeaAir |
| CFD-derived loss map도 실험 검증, 압력 외 속도·온도 분포가 필요하면 별도 ROM/CFD 승격 | Sleiti 등 2017 https://doi.org/10.1080/23744731.2017.1285176 ; OECD/NEA 맹검 2011 https://www.oecd-nea.org/upload/docs/application/pdf/2021-03/csni-r2011-5.pdf |
| 목표 출력별 사전 허용오차와 불확실성, 독립 맹검을 채택하기 전 '정확도 검증 완료' 금지 | ASME V&V 20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; NIST TN 2342 https://doi.org/10.6028/NIST.TN.2342 |
