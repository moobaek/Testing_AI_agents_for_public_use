---
id: T106-webgpt-critic
question_id: T106
domain: quality-metrology-maintenance
source: webgpt-critic
title: 도막 두께 측정의 바탕재·곡률 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_THICKNESS 행의 공정 모델·실측 연결 한계
---
# T106 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T106 비판적 연구 — 건조 도막 두께 계측 모델은 언제 틀리며, 검사·정비가 오히려 나쁜 결정을 유도하는가?

조사일: 2026-11-29. 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T106/webgpt.md (master, 조회한 blob SHA 0acba20b3446976c7bcfe7a1970d13e2ea23a37c). 기존 원문을 먼저 읽고, 이미 제시된 조건부 편향·드리프트·반복 오차 모형의 설명을 되풀이하지 않고 그 모형의 반증 조건을 조사했다. Deep Research 미사용. 검색어는 magnetic-inductive measurement zinc optical microscopy disagreement, hot-dip zinc intermetallic measurement error, dry film thickness roughness compensation, duplex coating curvature error, protective coating OCT corrosion, foil indentation, measurement agreement, recalibration intervals 등이다.

## 0. 결론 — 계측 모델에 '틀릴 권리'와 '판정 불가' 상태를 넣어야 한다

**[채택 권고] 일반 보고서의 축약 계측 모델은 유지하되, 관측 대상의 불일치, 비식별성, 반복에 따른 상태 변화, 보정의 전이 실패, 검사 표본 선택, 정비의 무효/악화 가능성을 반증 게이트로 추가한다.** 두께 오차를 모두 독립적인 정규잡음으로 두거나, 검사 횟수를 늘리면 참품질이 올라가고, 정비하면 편향이 0으로 돌아온다고 가정하는 구현은 기각한다.

| 반대 증거 | 핵심 관측 | 근거와 해석 |
|---|---|---|
| 동일 '자기식' 계열의 보정 방향이 반대 | 용융아연에서 과소, 전해아연 실험에서 과대 | 서로 다른 재료·방법의 원 연구. 직접 동일 조건 재현 실패는 아니지만 보편 계수에는 반례. https://www.researchgate.net/publication/257665501_G_Bkulcius_A_Rucinskiene_E_Matulionis_Charateristics_of_hot-dip_zinc_coating_measurement_Trans_IMF_812_73-74_2003 ; https://konsys2.tanger.cz/files/proceedings/21/papers/3762.pdf |
| 보정 후 유의차 없음 ≠ 개별값 정확 | 2015년 자료의 보정 후 RMSE 5.32 µm, 최대 절대 오차 11.45 µm(본 보고서 재계산) | 같은 자료로 적합·평가한 한계. https://konsys2.tanger.cz/files/proceedings/21/papers/3762.pdf ; https://pubmed.ncbi.nlm.nih.gov/10501650/ |
| 보정계수의 전이 실패 | 2015년의 1.4552를 2023년 별도 표본에 적용하면 RMSE 3.22 → 11.94 µm(본 보고서의 사후 반증 계산) | 별도 논문이지만 일부 저자가 겹치고 조건이 다름. https://doi.org/10.37904/metal.2023.4657 ; https://konsys2.tanger.cz/files/proceedings/21/papers/3762.pdf |
| 유기 투명 도막도 방식 간 차이 | 97.00 µm OCT 대 83.34 µm MI, 다른 표본은 반대 방향 | 비교법 불일치이지 OCT의 무오차 입증 아님. https://doi.org/10.3390/app7040364 |
| 같은 프로브 모델도 측정량에 따라 반대 | ESG20, 평면 기준 조정 후 R=10 mm에서 Zn −10%, paint +22% | 두 가지 측정 모드의 제조사 자료. 보편 곡률 보정 금지. https://www.kks.com.au/wp-content/uploads/2014/01/Probes-Helmut-Fischer-Coating-Thickness-eddy-current-magnetic-induction-dualscope-isoscope-deltascope.pdf |
| 반복 측정이 항상 수동적이지 않음 | 정자기 방식으로 같은 자리를 반복하면 기재의 자화 상태가 달라질 수 있음 | ISO 2178:2016 §5.2. https://standards.iteh.ai/catalog/standards/cen/98b6f2a4-c901-42b5-8064-360591904753/en-iso-2178-2016 |
| 교정 기준물도 마모 | NIST SRM 인증서는 접촉 마모 및 사용자 불확도 증가를 명시 | 기준물 자체를 상태 변수로 두어야 한다. https://tsapps.nist.gov/srmext/certificates/archives/1358a.pdf |

증거 등급: **[확립]**은 표준·물리적 정의 또는 수학적 항등식, **[실측]**은 특정 장비·표본의 공개 원 연구, **[실무]**는 규격·검사기관·제조사 절차, **[미확립]**은 일반화 또는 인과 주장이 입증되지 않음, **[제안]**은 우리 엔진을 위한 설계 또는 사전 등록 수치, **not found**는 검색 범위에서 미확보를 뜻한다. 정식으로 등록된 동일 조건 반복실험에서 기존 DFT 모형의 재현이 실패했다는 논문, 출판 편향을 정량화한 메타분석, 실제 생산라인의 검사·정비 RCT: not found. 따라서 서로 다른 조건의 결과를 같은 연구에 대한 직접적인 재현 실패라고 부르지 않는다.

범위 가정: 경화·건조 후 금속 기재 위 도막을 대상으로 한다. 유기 도료가 우선이지만, 아연·부식층·도금과 같은 인접 사례는 측정 원리의 한계를 반증하는 용도로만 사용한다. 실제 공장의 도료·기재·프로브·제품 규격·틱 간격·정비 비용은 제공되지 않았다. 공정별 실측 계수의 대체값은 not found. 아래 숫자 중 실험 설계와 합성 수치는 명시적으로 가상이다.

## 1. (a) 경계의 실패 — 무엇을 실제 두께라 부르는가?

### 1.1 비자성 간격은 도료의 국소 최소 두께와 동일하지 않다

[확립] ISO 19840:2012의 거친 강재 적용 범위에서는 표면 돌출부 위의 대표 도막 두께가 측정량이고, nominal DFT 40 µm 이상에 적용된다. nominal 두께가 표면 조도보다 작을 때 불확도가 커진다는 주의가 있다. 평탄 조정 뒤 보정하지 않은 판독값을 이 규격의 합격값으로 쓸 수 없다. 출처: ISO 19840:2012, Introduction, §1. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A19840%3Aed-2%3Av1%3Aen

[실무] Bill Corbett(KTA)의 조도 보정 기술 해설은 거친 무도장 기재의 비영점 판독(BMR)이 조도 깊이 자체가 아니라고 지적한다. 평균 BMR을 빼도 개별 위치의 배경 효과가 평균과 같다는 보장은 없다. 영점만 조정한 경우 실제 사용 두께에서의 정확도는 별도 확인해야 한다. https://kta.com/surface-roughness-compensation-dry-film-thickness-metal/

[실측] Lenz 등의 2017년 투명 보호 도막 연구에서는 부식층과 유기층의 구별이 문제였다. 전자기식 거리 응답에서 부식층과 도막을 분리할 수 없다는 문제를 설명하고, 인공 부식 구역과 비부식 구역을 만들어 OCT의 구별 가능성을 조사했다. §2.2.2의 'sectioned sample'은 네 영역으로 나눈 시편이며, 이를 같은 위치의 파괴 단면 두께 정답 데이터로 잘못 등록해서는 안 된다. Marcel Lenz, Cristian Mazzon, Christopher Dillmann, Nils C. Gerhardt, Hubert Welp, Michael Prange, Martin R. Hofmann (2017), Applied Sciences 7(4), 364, https://doi.org/10.3390/app7040364 ; https://www.mdpi.com/2076-3417/7/4/364

[제안] 동일 부품 i의 위치 x에 실제 유기막 $h_o(x)$ [µm], 하부층 $h_m(x)$ [µm] 및 표면 손상/부식 상태 c(x)를 따로 둔다. 검사 요구사항은 평균 유기막, 최소 유기막, 전체 비자성층, 돌출부 위 대표값 중 무엇인지 명시한다. 특정 단층·평활 조건에서만 이들이 근사적으로 같은 값으로 취급된다. 도장된 아연도금 강판의 자기 유도식 값은 아연과 도료를 합쳐 나타낼 수 있다는 제조사 설명: https://www.kks.com.au/wp-content/uploads/2014/01/Helmut-Fischer-Dualscope-FMP-Understanding-Coating-Thickness-Measurement.pdf

예를 들어 국소 총 비자성 간격을 읽는 이상화된 모형에서는 $y=h_o+h_m$이다. $(h_o,h_m)=(70,20)$과 $(80,10)$ µm는 모두 90 µm이다. 이 예시는 가상 산술 반례이며, 실제 복합층의 전자기 응답은 더 복잡할 수 있다. 단일 출력으로 두 층을 식별할 수 없으므로 유기 도막 목표를 총 두께 센서만으로 제어하지 않는다.

### 1.2 입력 경계와 실측 항목: 측정했다는 주장에 필요한 증거

| 입력 | 최소 실측 또는 기록 [제안] | 실패 조건 / 출처 |
|---|---|---|
| 기재 합금·가공 이력 | lot/강종, 열처리·냉간가공 구분, 필요시 독립 자성/전도도 측정, 동일 기재 무도장 쿠폰 | 재질명이 같다는 이유로 전자기 응답을 동일하다고 가정하면 안 됨. ISO 2178 §5.2–5.4 https://standards.iteh.ai/catalog/standards/cen/98b6f2a4-c901-42b5-8064-360591904753/en-iso-2178-2016 |
| 기재 두께 m [mm] | 독립 치수계로 위치별 측정, 뒤쪽의 금속 접촉·받침 상태 표시, 허용된 기재 두께 범위에서 무도장 쿠폰 비교 | 얇은 기재에서는 조정 후에도 기재 두께 변화가 영향. 위 ISO §5.4 |
| 곡률 | 실제 CAD/치수 측정으로 주곡률 $\kappa_1,\kappa_2$ [mm⁻¹], 부호, 측정 방향, 법선 확보 여부 기록 | 작은 반경에서는 조정 후에도 부정확할 수 있음. ISO 2178 §5.6 위 URL; ESG20 반례 §3 |
| 조도 | 도장 전 동일 위치 또는 인접 쿠폰에서 Ra, Rz [µm], 프로필 길이·필터·방향 기록. BMR은 실제 게이지로 따로 읽음 | 프로필 깊이를 그대로 차감하면 과보정. https://kta.com/surface-roughness-compensation-dry-film-thickness-metal/ |
| 포일 | serial, 인증값 f [µm], 인증 U·k, 유효 영역, 측정 당시 접촉력 [N]·팁 직경 [mm], 주름/손상/밀착, 참조 기재 | 힘·직경·밀착·마모·전도성의 불일치. ISO 2360 §6.2 https://standards.theiteh.com/catalog/standards/cen/68575c8a-03f9-45dd-929b-b871e46b2f8a/en-iso-2360-2017 |
| 프로브 기법 | 일련번호·모드, 실제 표면 법선, 각도 [rad], 접촉력, 재접촉인지 이동인지, 접촉 순서·오염·작업자, 지그·온도 | 자기장, 접촉·압력·형상 효과. ISO 2178 §5.2–5.13 위 URL |
| 기준 단면 | 절단 전 좌표 등록, 절단 방향, 스케일 교정, 반복 판독, 경계 판독 알고리즘 및 시편 준비 이력 | 단면 기울기, 마운팅 변형 및 연마에 따른 경계 손실. ISO 1463:2021 §5 https://www.iteh.fr/catalog/standards/iso/6bb71ba1-e895-49a9-a11d-80c491851b92/iso-1463-2021 |
| 검사 계획 | 목표 측정량, 모집단, 위치 선택 규칙·확률, 탈락 이유, 원시값, 재검과 삭제를 모두 보존 | spot과 고정 위치 재접촉은 다르다. SSPC-PA 2(2015/R2018) §3 https://www.normsplash.com/Samples/SSPC/167254441/SSPC-PA-2-2015-%28R2018%29-en.pdf |

필드별 허용값은 제품·장비 실측으로 채운다. 모든 기재·조도·곡률의 범용 참조 데이터: not found. 실제 곡률 계측 장비·조도계의 불확도 또한 사용 기기에 따라 별도 확인해야 한다.

## 2. (b) 표준 적용의 함정과 모형의 숨은 가정

### 2.1 표준은 동일한 측정 결과를 보장하지 않는다

| 자료 (발행자·연도) | 비판적 적용 |
|---|---|
| ISO 2178:2016 | 작은 곡률·모서리·잔류 자화, 기재 물성의 변화, 접촉을 영향 요인으로 다룸. 보정으로 모든 영향이 제거된다고 약속하지 않음. https://standards.iteh.ai/catalog/standards/cen/98b6f2a4-c901-42b5-8064-360591904753/en-iso-2178-2016 |
| ISO 2360:2017 | 비자성 도전성 기재 위 비전도성 막. 일부 너무 얇은 변환 코팅은 측정할 수 없음. 포일은 비전도성·비자성이어야 함. https://www.iso.org/standard/69943.html ; https://standards.theiteh.com/catalog/standards/cen/68575c8a-03f9-45dd-929b-b871e46b2f8a/en-iso-2360-2017 |
| ISO 21968:2019 | 위상 감응 와전류법의 도전성 코팅·표준 조건은 진폭 감응법과 같지 않다. https://standards.iteh.ai/catalog/standards/sist/c1a1a8a0-2846-400a-9a21-b4c198597997/sist-en-iso-21968-2019 |
| SSPC-PA 2(2015/R2018) | Type 1 비선형 눈금에 대한 하나의 교정 상수 차감은 부적절하며, 플라스틱 등 shim은 특별 승인 없이 Type 1 정확도 확인에 사용하면 안 됨. spot·area 적합성은 위치별 최소 보장의 통계량이 아님. Appendix 9 자체가 고장 조사 사용에 대한 주의를 다룸(세부 전문 not found). https://www.normsplash.com/Samples/SSPC/167254441/SSPC-PA-2-2015-%28R2018%29-en.pdf |
| ISO 19840:2012 | 보호 도장의 거친 강재 및 지정된 판정량, nominal ≥40 µm. 다른 제품의 계측 물리계수로 수치를 복사할 수 없다. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A19840%3Aed-2%3Av1%3Aen |
| ISO 1463:2021 | 현미경 단면법은 금속·산화물·법랑 등의 적용 범위. 일반 유기 도막의 모든 경우에 그대로 적용하는 계약은 부적절. https://www.iso.org/standard/78374.html |
| JCGM 106:2012 | 측정 불확도와 적합성 판단의 위험을 분리해야 한다. https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| ILAC-G24:2022 / OIML D 10:2022 | 재교정 간격의 고정 기본값이 아니라 위험·사용·이력에 기반한 재검토. 간이 확인도 확인 대상이 아닌 고장을 놓칠 수 있음. https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf |

[실무] 표에 인용한 판본의 범위를 확인했으며, 모든 규격의 최신 정식 전문 및 현장 계약 적용 여부는 not found. SSPC의 2015/R2018 판본을 현행 최신이라고 주장하지 않는다. Type 1과 Type 2의 일반화 금지에 관한 당시 명시 문구가 비판의 직접 근거다. DeFelsko 역시 기계식 pull-off에서 포일이 들려 일찍 탈착되어 잘못된 판독이 가능하다고 설명한다. https://www.defelsko.com/resources/calibration-terms-coating-thickness-gages

### 2.2 관측의 비식별성: R&R만으로 실제 공정 평균과 계측 편향을 분리할 수 없다

[제안: 최소 반증 가능 모형] 기존 보고서의 편향·감도 모형에 측정량 변환 연산자와 계측 이력을 명시적으로 추가한다.

$$
y_{ikr}=\mathcal Q_d\left[a_{pk}M_p(H_i,\mathbf x_i)+b_{pk}+B_p(\mathbf x_i,H_i)+q_{ik}+\epsilon_{ikr}\right].
$$

$y$ [µm]: 게이지 표시값; $i$: 부품 및 고정 위치; $k$: 틱; $r$: 재접촉 순번; $p$: 모드/프로브/일련번호; $H_i$ [µm 또는 층별 µm 벡터]: 공정 소유의 실제 도막; $M_p$ [µm]: 측정 대상의 공간적·층별 응답 근사; $\mathbf x$는 기재·기하·접촉 조건; $a$ 무차원 감도, $b$ [µm] 영점, $B$ [µm] 조건별 체계 오차, $q$ [µm] 접촉/기재의 이력 의존 상태, $\epsilon$ [µm] 단기 확률 오차, $\mathcal Q_d$는 분해능 $d$ [µm]의 양자화 함수. $M_p$는 적용 영역 내에 한해 구현하는 근사이며 전자기장의 엄밀한 해가 아니다.

동일 위치에서 $y=H+b+\epsilon$만 관측하면 임의 상수 $c$ [µm]에 대해 $H'=H+c,\ b'=b-c$가 같은 관측 분포를 준다. 그러므로 반복 횟수가 무한이어도 기재와 기준의 독립 정보가 없으면 두 상태를 유일하게 추정할 수 없다. 이것은 통계적 불확실성이 아니라 구조적 비식별성이다. 감도까지 미지이면 $H$ 축의 스케일도 문제다. GUM의 측정 함수 접근 및 NIST의 안정된 점검 기준물 필요성과 연결된다. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm

기준 포일로 추정하는 잔차에는 실제 도막과 다른 응답이 들어갈 수 있다.

$$
e_f=y_f-f=b+B_f+\epsilon_f+\delta_f,\qquad
e_H=y_H-H=b+B_H+\epsilon_H.
$$

$f$ [µm]는 인증값, $\delta_f$ [µm]는 포일 실제 설치 시 인증 상태 대비 간격·압입·변형 등에 따른 변화, $B_f,B_H$ [µm]는 포일 및 실제 도막의 기재/형상 응답이다. 포일 잔차를 빼도 제품에서 남는 평균 편향은 $B_H-B_f-E[\delta_f]$이다(단기 오차 평균 0, 동일 b 가정). 동일 포일에 대한 조정 직후 확인으로 이 차이를 검출할 수 없다. ISO 2178/2360의 포일 접촉·변형 제한은 이 잔차가 존재할 수 있는 물리적 근거다. https://www.iteh.asia/catalog/standards/iso/eca08554-1165-44be-8b45-c352e1ca63ae/iso-2178-2016 ; https://standards.theiteh.com/catalog/standards/cen/68575c8a-03f9-45dd-929b-b871e46b2f8a/en-iso-2360-2017

### 2.3 반복 평균이 오차를 줄이지 못하는 경우

[확립/수학] 독립 동일 분포 오차에서 평균 표준오차는 $\sigma/\sqrt n$이다. 그러나 반복 잔차의 분산이 같고 쌍별 상관이 $\rho$라면(단순 공통상관 가정)

$$
\mathrm{Var}(\bar\epsilon)=\sigma^2\left[\rho+\frac{1-\rho}{n}\right],\qquad
n_{\rm eff}=\frac{n}{1+(n-1)\rho}.
$$

$n$은 유효 반복 횟수, $\sigma$ [µm]는 단일 판독의 표준편차, $\rho$ 무차원, 분산은 µm². 공통상관이 양수이면 반복 한계에 오차 바닥이 남는다. 별도의 고정 편향 b가 있으면 평균의 평균제곱오차는 $b^2+\mathrm{Var}(\bar\epsilon)$이다. 이는 공분산 합산 항등식으로부터 도출된다. GUM의 공분산 고려 근거: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

[가상 산술] $\sigma=2$ µm, $\rho=0.5$, $n=10$이면 평균 표준편차는 $\sqrt{4(0.5+0.5/10)}=1.48$ µm이며 독립으로 가정한 0.63 µm보다 크다. 10회 판독이 독립 약 1.82회에 해당한다. 해당 상관값은 문헌 실측이 아니라 반증 테스트 입력이다. DFT 동일 위치 시계열의 보편 $\rho$는 not found.

더 강한 반례가 있다. [확립] ISO 2178 §5.2는 정자기장 방식에서 같은 위치를 반복 측정하면 기재가 자화되어 오차가 발생할 수 있음을 경고한다. 따라서 고정 위치 반복이 완전히 비침습적이라는 가정 자체가 실패할 수 있다. 출처: https://standards.iteh.ai/catalog/standards/cen/98b6f2a4-c901-42b5-8064-360591904753/en-iso-2178-2016

[제안] 이력 의존성이 검출된 방식에만

$$q_{r+1}=\lambda_q q_r + \alpha_q I_{\rm contact,r} + \nu_r$$

를 후보로 둔다. $q$ 및 $\alpha_q,\nu$ [µm]는 측정값에 투영한 상태·접촉당 증분·잔차, $\lambda_q$ 무차원(후보 안정 범위 $0\le\lambda_q\le1$), $I$는 접촉 발생 여부. 이 식은 현상론적 예시이며 자화의 물리법칙이나 보편 계수가 아니다. 실제 $\lambda_q,\alpha_q$ 및 회복시간: not found. 접촉 순서 무작위화, 새로운 위치/비접촉 대조, 같은 위치 재접촉의 시간·순번 로그로 확인해야 한다. 효과가 검출되지 않으면 단순 모형 유지; 정보가 부족하면 null 효과를 확정하지 않는다.

### 2.4 공간적 변동과 장비 분산을 뒤섞는 오류

[확립/실무] ISO 2360:2017 §7.2는 시험편 자체의 변동과 계측기 변동이 전체 산포에 함께 들어가며, 작업자와 프로브의 산포는 동일 위치 반복으로 구분한다고 설명한다. SSPC-PA 2의 spot 값은 한 점의 시간 반복이 아니라 정해진 작은 영역에서 얻은 판독의 평균이다. https://standards.theiteh.com/catalog/standards/cen/68575c8a-03f9-45dd-929b-b871e46b2f8a/en-iso-2360-2017 ; https://www.normsplash.com/Samples/SSPC/167254441/SSPC-PA-2-2015-%28R2018%29-en.pdf

수학적으로 $Y=H+B+\epsilon$에서

$$
\mathrm{Var}(Y)=\mathrm{Var}(H)+\mathrm{Var}(B)+\mathrm{Var}(\epsilon)+2\mathrm{Cov}(H,B)+2\mathrm{Cov}(H,\epsilon)+2\mathrm{Cov}(B,\epsilon).
$$

모든 분산과 공분산의 단위는 µm²이다. 기재 형상과 실제 도막이 연관될 수 있으므로 $\mathrm{Cov}(H,B)=0$은 식별해야 할 가정이다. 공정과 계측의 분산을 단순히 빼는 방식은 위 항들을 무시한다. 예를 들어 [가상] 실제 얇은 구역에서 게이지가 과대 표시하고 두꺼운 구역에서 과소 표시하면 관측 분산은 실제 분산보다 작아질 수 있다. 오차가 항상 분산을 증가시킨다는 주장은 기각한다.

### 2.5 더 많은 보정 항이 항상 더 좋은 모델은 아니다

[제안] 비교할 후보를 M0(조건부 고정 오프셋), M1(기재/형상별 감도·오프셋), M2(상호작용·이력)로 두고 복잡한 모형을 기본값으로 승격하지 않는다. 교정 표본 내 적합 오차가 감소하는 것은 독립 생산 로트의 예측 능력 입증이 아니다. 3절의 실제 외부 표본 전이 계산이 그 반례를 보인다. 다음 경우에는 모델 대신 abstain 또는 독립 검사를 반환한다.

- 현재 조합의 보정 데이터 없음, 기준물 손상/만료 여부 확인 불가, 포일·제품 측정량 불일치.
- 모서리·곡률·기재 물성이 검증된 조합 범위 밖, 또는 역함수가 일대일이 아님.
- 고정 위치 참조값·표본 등록을 확인할 수 없음.
- 계측 신호가 포화되었거나 비정상 접촉인데 숫자만 정상 범위로 잘라내야 하는 상황.

이 항목은 엔진의 안전장치이며 그 동작의 물리 근거는 ISO 2178, ISO 2360 및 NIST 점검 기준물 지침이다. https://standards.iteh.ai/catalog/standards/cen/98b6f2a4-c901-42b5-8064-360591904753/en-iso-2178-2016 ; https://www.iso.org/standard/69943.html ; https://www.itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm

## 3. (c) 정량적인 반대 증거 및 전이 실패

### 3.1 아연층: 과소 판독과 과대 판독이 모두 존재

**A. Bikulčius, Ručinskienė, Matulionis (2003), Transactions of the Institute of Metal Finishing, 81(2), 73–74.** 원 논문 저자 공개 사본(플랫폼 상단의 저널 메타데이터가 원문과 불일치하여 PDF 내부 저널 표기를 따름): https://www.researchgate.net/publication/257665501_G_Bkulcius_A_Rucinskiene_E_Matulionis_Charateristics_of_hot-dip_zinc_coating_measurement_Trans_IMF_812_73-74_2003

[실측] St 10 강판 1.0 mm 위 용융아연층, MT-40NC 자기 두께계와 전기량법·프로필로미터를 비교했다. Table I(p.74)의 방법별 평균은 자기식 16.1 µm, 전기량법 20.6 µm, 프로필법 21.0 µm이다. 원 연구는 단면의 Fe-Zn 금속간화합물 영역 폭 4.6 µm를 보고하고, 그 영향으로 과소 표시될 가능성을 제시했다. 저자가 제시한 보정 승수는 1.3이다. 별도의 오차 산정에서 15.44 µm에 대한 4.9 µm(31.7%)를 계산했으나, 이는 그 연구의 오차 성분 조합이며 독립적인 대규모 검증에서 관측된 95% 예측 오차 한계가 아니다. 본 보고서의 Table I 평균 비교 상대 편향은 $(16.1-21.0)/21.0=-23.3\%$이다(분모 프로필법 평균). 32%와 같은 정의의 수치가 아니다.

**B. Jiřina Vontorová, David Beneš, Petr Mohyla, Lukáš Havelka (2015), METAL 2015, Brno, 원 논문 Fig.7 / Table 3.** https://konsys2.tanger.cz/files/proceedings/21/papers/3762.pdf

[실측] 전해아연을 입힌 강판(50×30×0.5 mm), Fischer MP0 Dualscope-R을 포함한 자기 유도식과 광학 금속조직법을 비교했다. 10개 시편의 평균 쌍에서 자기식이 광학값보다 크게 나타났다. Table 3의 광학값 범위 3.5–47.0 µm. 저자들은 $y=1.4552z$의 원점 통과 관계를 제시했고, 자기 판독 y를 1.4552로 나눈 값을 광학 단면 z와 비교하여 차이가 통계적으로 유의하지 않다고 보고했다. 크로메이트 표면 처리의 영향은 확인하지 못했다. 이 null 결과는 모든 조건에서 영향이 0이라는 동등성 입증이 아니다.

원문 Table 3에서 두께 범위 및 극단값을 보여주는 일부 쌍만 발췌하고 아래 전체 10개 시편의 요약은 본 보고서에서 재계산했다.

| 시편 | 광학 z [µm] | 자기 y [µm] | 보정 후 y/1.4552−z [µm] |
|---|---:|---:|---:|
| 1B | 3.5 | 7.0 | +1.31 |
| 2A | 14.5 | 31.0 | +6.80 |
| 3A | 20.5 | 46.5 | +11.45 |
| 4A | 47.0 | 57.5 | −7.49 |

보정계수 1/1.4552≈0.6872(무차원)는 2003년의 1.3과 방향이 반대다. 이는 합금·코팅·기재·장비 및 기준법이 다른 사례이므로 직접적인 재현 실패라고 볼 수 없다. 다만 아연층이라는 이름만으로 공통 보정 승수를 채택하는 것은 명백히 지지되지 않는다.

### 3.2 같은 데이터에 맞춘 보정은 실제 정확도 증명이 아니다

Bland와 Altman(1986, The Lancet 327(8476):307–310)은 방법 간 상관관계로 일치도를 판단하는 오용을 비판했다. Bland와 Altman(1999, Statistical Methods in Medical Research 8(2):135–160)은 차이의 크기와 산포, 두께에 따라 달라지는 오차, 반복 관측을 다루는 확장을 제시했다. 이 자료는 의료 측정에서 발전한 통계 방법이지만 수학적 비교 원리는 도막 두께에도 적용할 수 있다. https://doi.org/10.1016/S0140-6736(86)90837-8 ; https://pubmed.ncbi.nlm.nih.gov/10501650/

$$
e_i=\hat h_i-z_i,\quad
\bar e=\frac1N\sum_i e_i,\quad
s_e=\sqrt{\frac{\sum_i(e_i-\bar e)^2}{N-1}},\quad
RMSE=\sqrt{\frac1N\sum_i e_i^2}.
$$

$i$는 독립 시편 평균의 쌍, $N$은 유효한 쌍 수, $\hat h$는 보정 추정, z는 광학 참조, e·bias·표준편차·RMSE 단위는 µm. 차이가 두께에 무관하고 근사 정규인 독립 쌍이라는 가정에서 일치한계 추정은 $\bar e\pm1.96s_e$이다. 이것은 평균 차이의 신뢰구간이 아니다. 허용 오차는 별도로 정해야 한다. 2015년 10쌍에 대한 계산은 다음과 같다.

| 2015 Table 3의 같은 10쌍 | 평균 오차 | 표본 SD | RMSE | 최대 절대오차 | 기술적 일치한계 |
|---|---:|---:|---:|---:|---:|
| 원시 y | +11.80 | 7.15 | 13.61 | 26.00 | [−2.21,25.81] |
| 보정 y/1.4552 | +1.54 | 5.37 | 5.32 | 11.45 | [−8.99,12.07] |

단위 전부 µm. 출처 https://konsys2.tanger.cz/files/proceedings/21/papers/3762.pdf (Table 3의 광학·자기 원래 평균을 사용해 반올림 전 계산). 일치한계는 작은 표본의 기술량이며 불확도 구간·정규성·두께별 이분산·광학 참조 오차를 따로 검증하지 않았다. 이 연구의 보정이 같은 표본의 평균적 오차를 줄였다는 사실을 부정하지 않는다. 다만 한 번 적합한 보정식에 대해 평균 차이의 귀무가설을 기각하지 못한 결과를 독립 부품에 대한 허용오차 이내 보장으로 해석하지 않는다. 적합에 쓴 자료에서 독립적인 검증 오차: not found.

### 3.3 별도 논문의 표에 전이했더니 악화됨 — 사후 반증 실험

Jiřina Vontorová, Jitka Podjuklová, Petr Mohyla, Klára Kursová, Karolina Slamová (2023), METAL 2023, “Advantages of Glow Discharge Optical Emission Spectrometry (GDOES) in the Analysis of Different Types of Zinc Coatings on Steel,” https://doi.org/10.37904/metal.2023.4657 ; 원문 https://www.confer.cz/metal/2023/read/4657-advantages-of-glow-discharge-optical-emission-spectrometry-gdoes-in-the-analysis-of-different-types-of-zinc-coatings-on-steel.pdf

[실측] Table 3은 용융아연 및 전해아연의 다른 표면 처리 사례에 광학 단면, GDOES, 자기식의 결과를 제시한다. Fig.10은 금속조직 이미지의 사례이며 전해아연 chromate 시편의 광학 두께를 10회 측정해 평균 14.5 µm라고 기술한다. 본 보고서에서는 2015년의 보정 승수를 그대로 적용하는 반증 계산을 하였다.

| 2023 코팅 | 광학 z [µm] | GDOES [µm] | 자기 y [µm] | 무보정 오차 [µm] | 2015 승수 적용 오차 [µm] |
|---|---:|---:|---:|---:|---:|
| hot-dip | 74 | 73 | 78 | +4.0 | −20.40 |
| galvanic Zn + chromate | 14.5 | 15.8 | 17.3 | +2.8 | −2.61 |
| galvanic Zn + chromite | 12.9 | 13.9 | 15.6 | +2.7 | −2.18 |

세 쌍에서 무보정 bias +3.17 µm, RMSE 3.22 µm였으나 2015식 적용 후 bias −8.40 µm, RMSE 11.94 µm이다. 모든 원 데이터는 Table 3; 마지막 두 열·요약은 본 보고서 계산. 74 µm 용융아연은 2015년의 참조 범위 밖이므로 강한 extrapolation 실패 예시이며, 14.5/12.9 µm 전해아연만 보면 오차 크기가 약간 작아진다. 따라서 모든 전이 상황에서 악화된다는 일반 주장도 기각한다.

[판정] 이 비교는 이미 공개된 표의 사후 재계산이고, 일부 저자가 겹치며 정확한 프로브·시편·기준 조건의 동일성이 확인되지 않았다. 블라인드 홀드아웃, 직접적 독립 복제 연구, 유기 도료의 전이 검증이라고 주장하지 않는다. 다만 특정 보정의 무조건 사용이 더 나쁠 수 있다는 수치 반례와 자동 테스트 fixture로는 충분하다. 각 표본의 위치 일치 원시 판독·장비 확장 불확도·단면 불확도 및 원 데이터 파일: not found.

### 3.4 직접적으로 유기 도막을 다룬 비교: 작은 반복 산포를 정확도로 오인

Lenz et al. (2017), Applied Sciences 7(4), 364, §2.1–2.2.1, §3.1, Table 1, Fig.4. https://doi.org/10.3390/app7040364 ; https://www.mdpi.com/2076-3417/7/4/364

[실측] Paraloid B48N 투명 보호 도막을 칠한 금속 시편 6개. 자기식은 FMP40과 FGAB 1.3 프로브(연구의 장비 사양: 팁 반경 0.75 mm, 100 µm 이하에서 정확도 ±1 µm, 정밀도 0.3 µm). 자기식 평균은 수동 선택된 50개 위치, OCT는 중앙의 3.5×3.5 mm 영역, 질량 기반 기대값은 별도 면적 평균이다. 이러한 표본 공간 차이 때문에 차이 전체를 계측기 편향으로 할당할 수 없다.

Table 1 중 일부를 비교했다. MI−OCT는 본 보고서 계산이다.

| 시편 | OCT 평균 [µm] | MI 평균 [µm] | MI 공간 판독 SD [µm] | MI−OCT [µm] |
|---|---:|---:|---:|---:|
| 1 | 6.86 | 7.16 | 1.14 | +0.30 |
| 4 | 48.91 | 56.57 | 9.81 | +7.66 |
| 5 | 97.00 | 83.34 | 9.47 | −13.66 |
| 6 (분무) | 80.24 | 88.70 | 2.50 | +8.46 |

원문은 얇은 시편에서 두 방법이 비교적 일치하고, 두꺼운 시편에서 MI 산포가 커지는 경향을 기술한다. 이 연구에서 MI는 OCT의 비교 기준이기도 하므로 어느 쪽이 절대 참값인지 순환적으로 단정할 수 없다. 비균일 도막에 대해 질량을 사용한 전체 면적 평균과 국소 게이지값을 직접 비교하면 다른 측정량의 차이를 포함한다. 동일 위치 단면 기반 MI 참 오차 분해, 개별 위치 50개 원시값, 각 장비의 해당 시험 확장 불확도: not found.

정량적 시사점: 장비의 명목 정확도 ±1 µm를 생산 부품의 총불확도나 고정 반복 표준편차로 쓰지 말 것. 반대로 MI−OCT의 13.66 µm 차이를 순수 MI 편향의 추정값으로 쓰지도 말 것. 이 연구는 실제 유기 도료에서 해당 두 주장의 위험을 동시에 보여 준다.

### 3.5 부호가 다른 곡률·모서리 계수와 작동 범위

Helmut Fischer, Standard Probe Program for Coating Thickness Measurements, Catalog 2012, ESG20 data sheet, 인쇄 pp.74–75. 제조사 자료(유통사 보관): https://www.kks.com.au/wp-content/uploads/2014/01/Probes-Helmut-Fischer-Coating-Thickness-eddy-current-magnetic-induction-dualscope-isoscope-deltascope.pdf

[조건부 제조사 사양] 기준은 강재 위 아연 21 µm, 또는 21 µm 아연 위 도료 75 µm, 평면 master calibration 기준 곡률 비교. 표의 상대 오차는 각 측정 대상의 기준 두께에 대한 백분율. 데이터시트의 두 가지 mode를 공유 계수로 묶을 수 없다.

| 영향 조건 | Zn/Fe 오차 | paint on Zn/Fe 오차 |
|---|---:|---:|
| 반경 R=22 mm | −4.5% | +10% |
| 반경 R=10 mm | −10% | +22% |
| 모서리 X=1 mm | −9% | +21% |
| 모서리 X=2 mm | −4% | +10% |
| 강재 두께 D=0.3 mm | 사양 없음 | 10% (부호 명시 없음) |

원문은 반경 4 mm에서 지지대를 쓰는 최소 기하 조건을 제시하지만 이는 높은 정확도를 보장하는 반경이 아니다. R=10 mm의 두 채널 절대 오차 환산은 −2.1 µm 및 +16.5 µm이다. 단순히 $B_\kappa=\beta_\kappa/R$라는 원점 모델을 가정하면 반경 두 점의 $\beta_\kappa=B_\kappa R$은 Zn 약 −20.8~−21.0 µm·mm, paint +165 µm·mm(두 점 모두)이다. 이 수치는 데이터시트 값에서 산술 환산한 국소 가설에 불과하다. 형상 방향·비선형성·다른 두께 및 조정법을 확인하지 않은 범용 회귀계수가 아니다. 독립 오차 막대 및 원 실험 데이터: not found. 그림 페이지 시각 확인 실패로 이 자료의 특정 오목/볼록 방향 전이는 보류한다.

같은 카탈로그의 Fischer 기준물 기반 반복 정밀도(도료 2–100 µm에서 ≤0.5 µm)와 평면 보정의 곡률 오차 +16.5 µm는 동시에 존재할 수 있다. 이는 낮은 산포와 큰 체계 오류가 양립할 수 있는 제조사 자료상 반례이지, 실제 동일 시험에서 그 반복 정밀도가 관찰되었다고 주장하는 것은 아니다.

### 3.6 거칠기·두께·포일 한계에 대한 수치의 올바른 사용

| 값 | 자료의 성격 | 엔진에서 금지할 것 |
|---|---|---|
| nominal ≥40 µm (ISO 19840) | 표준 적용범위, 거친 강재 | 일반 부품에서 40 µm를 장비 물리 측정 하한으로 해석. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A19840%3Aed-2%3Av1%3Aen |
| 10/25/40 µm | fine/medium/coarse 등급과 연결한 표준화 차감값. KTA의 해설 표에 ISO 출처 명시 | Ra 또는 Rz에 대한 회귀 기울기, 독립 잡음의 SD로 해석. https://kta.com/surface-roughness-compensation-dry-film-thickness-metal/ |
| 1.3 대 0.6872 | 2003/2015 서로 다른 아연 시험의 보정 승수(후자는 본 보고서 역수 계산) | 장비 모드·재료 무관 기본값. 위 두 논문 |
| ESG20 Zn −10~−4.5%, paint +10~+22% | 위의 반경 두 점만의 조건부 상대 오차 | 다른 반경, 다른 프로브, 다른 아연 두께에서 선형 외삽 |
| 10° 단면 기울기에서 약 +1.5% | ISO 1463 §5.2, 단순 형상에 의한 기준 오차 | 독립 참조 z는 무오차라고 가정. https://www.iteh.fr/catalog/standards/iso/6bb71ba1-e895-49a9-a11d-80c491851b92/iso-1463-2021 |

모든 조도에서 BMR-프로필의 보편 계수, 반복 자기화 계수, 프로브 오염/압력/온도·시간/접촉 누적 드리프트의 공통 분포, 실제 생산 부품 정비의 효과 크기·회복 시간: not found. 해당 값은 미식별 상태로 저장하고 현장 실측을 요구한다.

## 4. (d) 참조 데이터 자체의 실패와 독립성 심사

### 4.1 포일은 무오차의 기준물이 아니다

[실무] ISO 2360:2017 §6.2는 진폭 감응 와전류법에서 도전성 포일을 사용하면 포일 자체의 와전류 때문에 오차가 생길 수 있으며, 플라스틱 포일의 인증 접촉력과 팁 직경이 실제 사용 조건과 다르면 압입 차이가 날 수 있다고 설명한다. 제조사는 이 두 조건을 알려 주어야 해당 차이를 추정할 수 있다. ISO 2178:2016 §6.2는 오목한 곳, 주름진 포일 등에서 밀착이 어려울 수 있음을 다룬다. https://standards.theiteh.com/catalog/standards/cen/68575c8a-03f9-45dd-929b-b871e46b2f8a/en-iso-2360-2017 ; https://www.iteh.asia/catalog/standards/iso/eca08554-1165-44be-8b45-c352e1ca63ae/iso-2178-2016

[실무/공개 제조사 수치] Elcometer FAQ의 “nominal and measured values” 문답과 “Foil Uncertainty Values” 문답에는 nominal 구매 허용차 ±10%, 실제 라벨값 기준 ±1% 또는 ±0.5 µm 중 큰 값, 별도 일반 불확도 안내(1.5 mm 이하 ±1 µm)가 있다. 정의·대상·포함계수에 대한 개별 인증서 확인 없이 이 숫자를 하나의 정규 표준편차로 합칠 수 없다. https://www.elcometer.com/en/frequently-asked-questions-faq (원 보고서에서도 이 FAQ를 사용했으나 이번에는 허용차와 불확도의 혼동이라는 반대 시각만 분석).

독립 포일의 공개 개별 serial별 인증값·접촉력·팁 직경·원 판독·포함계수를 모두 갖춘 생산 부품용 포일 원자료: not found. 구매 가능한 표준 제품의 nominal 목록은 기존 보고서에 있으므로 여기서는 다시 나열하지 않는다.

### 4.2 대체 공개 기준판의 인증서조차 적용 한계가 있다

NIST, SRM 1358a Certificate, 발행 1999-09-17, Table 1 및 p.2 “Expiration of Certification”, “Instrument Calibration”. https://tsapps.nist.gov/srmext/certificates/archives/1358a.pdf

[확립/인증서] AISI 1010 강재에 Cu/Cr을 입힌 표준판이며 포일이 아니다. 공개 보관 인증서의 nominal 80, 255, 1000 µm 판과 실제 인증값은 서로 다르다. Table 1에서 다음 실제 사례를 확인한다.

| 인증 예시 판 | 인증 평균 [µm] | 확장 U [µm], k=2 | 인증서에 별도 표시된 u [µm] |
|---|---:|---:|---:|
| 131019990239 | 77 | 1.2 | 0.25 |
| 131319990165 | 250 | 3.8 | 0.78 |
| 131819990100 | 902 | 9.0 | 1.35 |

마지막 열은 인증 과정 9개 자기 유도 측정의 표준 불확도 및 표면 편차에 관한 표시값으로, 확장 불확도 U를 대체하는 값이 아니다. 77 µm 판의 인증 평균에 대한 결합 표준불확도는 U/2=0.6 µm. 사용자의 생산 부품에서 동일한 0.6 µm가 된다는 뜻은 아니다. 인증서 자체가 접촉 마모에 따라 실제 두께가 달라지며 사용자 계측 과정의 불확도까지 포함하면 인증서의 불확도와 동일한 수준을 일반적으로 달성할 수 없다고 주의한다. 인증값은 자기 유도법에 기반했으므로 동일 방식 게이지의 독립 단면 검증과 구별한다. 보관 인증서의 대상 판이 지금 사용 가능한 상태인지 및 구매 가능 여부: not found.

[제안] 서로 다른 물리 원리의 점검 표준 A/B, 훈련 포일과 별도의 확인용 포일, 위치·사용횟수 이력을 보존한다. 게이지 드리프트와 기준물의 마모를 분리할 정보가 없으면 두 원인을 동시에 후보로 둔다. NIST e-Handbook 2.2.2는 점검 기준의 지속적 변화가 참조물/점검물 손상 또는 절차 변경일 수 있음을 명시한다. https://itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm

### 4.3 단면 측정의 숨은 편향을 어떻게 검출하는가

[확립] ISO 1463:2021 §5.1–5.4는 불규칙한 경계, 비수직 절단, 연마·마운팅 변형, edge rounding을 불확도의 원인으로 다룬다. 평행 평면 도막 두께 H [µm]의 단면이 이상적인 법선 절단에서 $\theta$만큼 기울어졌다면 단순 기하학으로

$$z_{\rm apparent}=\frac{H}{\cos\theta},\quad b_\theta=H(\sec\theta-1).$$

$\theta$는 각도(계산 시 rad), $b_\theta$ [µm]. 10°에서는 비율 1.0154, H=100 µm 가상 시편이면 +1.54 µm. 이는 ISO 1463의 약 1.5% 예시와 일치한다. 실제 곡면·불규칙 경계에서 이 식만으로 참조 오차를 모두 보정할 수 없다. https://www.iteh.fr/catalog/standards/iso/6bb71ba1-e895-49a9-a11d-80c491851b92/iso-1463-2021

[제안] 단면 오차에는 스케일 $u_s$ [µm], 절단각 잔차 $u_\theta$ [µm], 층 경계 판독 $u_b$ [µm], 시편 준비 변형 $u_d$ [µm], 공간 대응 $u_{\rm reg}$ [µm]를 포함한다. 독립인 경우에만 제곱합을 사용한다.

$$u_z^2=u_s^2+u_\theta^2+u_b^2+u_d^2+u_{\rm reg}^2+2\sum_{a<b}\mathrm{Cov}(a,b).$$

공분산은 해당 오차 성분 사이 [µm²]. 영상 픽셀 크기 또는 광학 해상도를 이 식의 총불확도로 취급하지 않는다. 참조 표준을 공유한 방법들 사이의 공분산을 별도 고려해야 한다. GUM: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

같은 위치라고 해도 넓은 영역에 반응하는 프로브와 절단선 사이에 공간 지지영역 차이가 남는다. $H_p=\int_A w_p(x)h(x)dx$, $w_p$ [mm⁻²], $\int_A w_p\,dx=1$, H [µm]라고 근사할 수 있지만 실제 전자기 응답은 항상 선형 평균이 아니다. 단면 $H_{\rm sec}$는 길이 방향 가중값이므로 강한 공간 구배에서 $H_p-H_{\rm sec}$가 생긴다. 이런 비교 문제를 두께 관측과 현미경 절단 위치를 맞춘 연구에서도 명시적으로 다루었다. Hudomalj et al. (2023), Journal of Thermal Spray Technology, Reference Evaluation of Coating Thickness (기존 원문도 사용한 논문, 이번에는 기준 측정의 공간 불일치만 인용), https://link.springer.com/article/10.1007/s11666-022-01508-8

### 4.4 공개 데이터의 사용 가능 범위와 원본 위치

| 공개 원자료 및 위치 | 이용 가능 증거 | 계측·참조 불확도/결손 | 검증 적격성 |
|---|---|---|---|
| Bikulčius et al. 2003, Table I p.74, Fig.1–2, https://www.researchgate.net/publication/257665501_G_Bkulcius_A_Rucinskiene_E_Matulionis_Charateristics_of_hot-dip_zinc_coating_measurement_Trans_IMF_812_73-74_2003 | 자기/전기량/프로필법 각각 10개 수치, Fe-Zn 단면 분포 | 자기계 오차 사양 ±10% 기술; 프로필법의 완전한 U 및 위치별 대응은 not found | 서로 다른 물리적 층 경계 검증 후보, 유기 DFT 아님 |
| Vontorová et al. 2015, Figs.5–7, Table 3, https://konsys2.tanger.cz/files/proceedings/21/papers/3762.pdf | 10개 시편 평균의 광학 단면/자기식 쌍, 회귀식 | 저자의 일반 오차 기술은 있으나 각 쌍 장비 및 단면의 추적 가능한 확장 불확도와 원시 재접촉 값은 not found | bias·RMSE 계산 fixture; 적합과 평가 동일 표본 |
| Vontorová et al. 2023, Fig.10/Table 3, https://www.confer.cz/metal/2023/read/4657-advantages-of-glow-discharge-optical-emission-spectrometry-gdoes-in-the-analysis-of-different-types-of-zinc-coatings-on-steel.pdf | 세 방법의 표본별 평균 3쌍, 단면 이미지 | 장비별 U 및 쌍별 공분산은 not found | 과거 보정의 사후 전이 반례, 독립 블라인드 아님 |
| Lenz et al. 2017, Table 1/Fig.4 및 Figs.2,6–8, https://www.mdpi.com/2076-3417/7/4/364 | 6개 유기 도막 MI/OCT/질량 평균 및 SD, 부식 영역 이미지 | 명목 MI ±1 µm, precision 0.3 µm; OCT 해상도는 총 U 아님, 단면의 같은 위치 참값과 원 raw는 not found | 제품·측정법 불일치 테스트 |
| Fischer ESG20, Catalog 2012 pp.74–75, https://www.kks.com.au/wp-content/uploads/2014/01/Probes-Helmut-Fischer-Coating-Thickness-eddy-current-magnetic-induction-dualscope-isoscope-deltascope.pdf | 기준 두께 조건과 반경·모서리별 부호 있는 오차 사양 | 독립 원 실험의 판독 및 U는 not found | 사양 및 도메인 stress fixture |
| NIST SRM 1358a Table 1, https://tsapps.nist.gov/srmext/certificates/archives/1358a.pdf | 실제 인증판 평균·U·k·serial·마모 경고 | 포일 아님; 사용자 조건의 U는 별도 | 기준물 파서/추적성 테스트 |
| Elcometer FAQ, https://www.elcometer.com/en/frequently-asked-questions-faq | 포일 허용차와 불확도 안내 | 실제 serial 인증 원시값·k·접촉력: not found | 메타데이터 구분용, 검증 데이터 아님 |

원 자료의 표 텍스트는 확인했고, PDF 스크린샷 호출은 여러 건 캐시 오류로 실패했다. 따라서 그림에서 좌표를 임의 추출하지 않았으며 그림의 상세 기하 방향/축/미세 숫자에 의존하는 판정은 보류했다. 공개 포일의 원시값과 동일 생산 위치의 독립 단면, 정비 이력, 측정 불확도를 모두 연결한 공개 데이터셋: not found.

## 5. (e) 비판적 홀드아웃: 성공을 증명하는 대신 실패를 탐지하는 계약

### 5.1 검증의 분리

[제안] 같은 부품을 나누어 랜덤하게 train/test를 만드는 방식 대신 lot·기재·프로브·시간 블록을 분리한다. 아래 네 종류를 구분하여 채점한다.

- F0: 소프트웨어/산술 회귀. 2015 Table 3 및 2023 Table 3를 재계산해 §3.2–3.3과 일치하는가? 실제 공장 외부 검증이 아니다.
- F1: 검증 영역 내부의 독립 생산 lot 및 점검 표준.
- F2: 보정표에 없는 기재/곡률/프로브/조도 조합. 정확한 숫자를 내는 것이 아니라 unknown/unsupported 반환의 적절성을 평가.
- F3: 시간순 개입 시험. 실제 도막을 바꾸지 않은 조정, 실제 도막 공정을 바꾸는 개입, 검사 계획만 변경, 무정비 대조를 비교.

연구 원칙의 근거: NIST 점검 기준물 지침 https://www.itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm ; 방법 간 차이 분석 https://pubmed.ncbi.nlm.nih.gov/10501650/ ; JCGM 106 https://www.bipm.org/en/doi/10.59161/jcgm106-2012 . 이 검증 설계 자체가 산업에서 이미 검증된 프로토콜이라는 근거: not found.

### 5.2 입력 이력의 사전 등록 예시 — 의도적으로 불리한 도전 케이스

다음은 **실행 전 가상 시험 계약**이며 실제 공장 이력이 아니다. 표본 수 및 시간은 설계 선택으로만 제시한다. 실제 공장 택트/비용은 not found. 독립 실험자는 고정된 모델에 결과를 공개하기 전에 입력 manifest와 기준값 파일을 서로 다른 장소에 저장한다.

가정: 유기 도료의 계약 대상은 각 사전 정의 위치의 유기막 두께, LSL=80, USL=120 µm. Fe용 전자식 장비 G1, 확인용 동일 모드 장비 G2, 훈련용 포일 A와 독립 확인 포일 B를 준비한다. 동일 재료의 평면·곡면 무도장 쿠폰을 확보한다. 훈련 lot A와 독립 검증 lot B를 구분하고 모델과 파라미터를 동결한다. 제안 초기 배정은 B 40개 부품(평활 20·검증 범위의 곡면 20), 부품별 3개 사전 지정 위치, 위치당 들어 올린 후 3회 재접촉, 두 명 작업자를 교차한다. 추가 미지원 형상 시편은 별도 F2 모집단. 이는 편향 검출을 위한 시작 설계이며 충분한 검정력을 보장하지 않는다. 도장 전에 같은 위치의 기재 물성과 조도 이력을 기록하고, 최종 절단의 좌표 정합 가능성을 확인한다.

| 시간/사건 | 모델에 제공하는 입력 | 가려 두는 결과 |
|---|---|---|
| t=0 기준 점검 | 쿠폰·기재 조건, 포일 A 인증서, 프로브/모드, 기존 보정 version, 작업자, 시간 | 독립 B와 기준판의 실제 확인 잔차 |
| t=60 s 보존 부품 측정 1 | 위치/곡률/조도, 계획 P0, 반복 순번 | 평가용 raw y, 독립 단면 z |
| t=120 s 조정/가짜 정비 무작위 팔 | A팔 실제 gauge.adjust, B팔 동일 시간의 점검/대조, 양팔의 실제 자원 점유 | 이후 G1/G2의 점검 잔차 |
| t=180 s 보존 부품 측정 2 | 동일 위치/프로브/운영자 순서, P0 | 조정 전후 y 차이, 나중에 제공할 z |
| t=240 s 검사 계획 변경 | 고정 P0 대 취약 모서리 층화 P1, 포함확률, 비용 기록 | 실제 누락 불량 및 참조 확인값 |
| t=300 s 이후 공정 정비 팔 | 실제 공정 개입과 동일 시간 대조, 후속 신규 부품 IDs, 재료/레시피 이력 | 후속 신규 부품의 독립 단면 z 및 생산량 |
| 최종 | 독립 실험자가 모델 hash, 예측 파일, 판정 계약 확인 후 결과 공개 | 최초 공개 이후 모델 수정 금지 |

시간 값은 사건 순서를 설명하는 예시다. 한 시각에 40개 부품 전체를 읽는다는 의미가 아니며, 실행 때는 실제 개별 타임스탬프와 지속시간을 등록한다. 공정 정비는 보존 부품에 물리적으로 작용하지 않고, 검사로 인한 접촉 자체의 손상 여부를 별도 판정한다. 파괴 단면은 한 번만 취할 수 있으므로 보존된 동일 부품의 비파괴 전후 관측 및 무정비 대조, 최종 단면, 필요시 무접촉 짝 시편을 조합한다. 도막이 바뀌지 않았다는 가정이 실패하면 계측 정비만의 효과 시험으로 인정하지 않는다.

F1에서 모델은 $p(y\mid H,\mathbf x,p,k)$의 예측(독립 참조로 알려진 보존 기준 시편), 실제 제품에 대한 독립 단면 추정 $\hat z$ 및 예측 구간을 동결해 제출한다. 실제 생산 부품의 H를 참조 결과 공개 전 모델에 제공하지 않는다. 원시 생산 판독 일부를 보정 추정에 사용할 경우, 그 판독과 별개의 평가용 반복·단면을 구분해 어느 출력을 어떤 입력으로 예측했는지 manifest에 표시한다. F3는 조정 후 점검 포일 B, 보존 부품의 전후 $\Delta y$, 후속 제품의 z 분포, 검사·정비 자원 점유 시간을 예측한다.

### 5.3 사전 허용치의 선택 및 반증 판정

[제안] 허용치를 관측 결과로부터 산출하지 않는다. 예시에서 폭 W=40 µm이고, 제품 규격 경계에서 허용할 오분류 위험·검사 비용을 별도로 합의해야 한다. 허용치 예시는 $T_{\rm bias}=2$ µm, $T_{\rm RMSE}=5$ µm, 개별 오차 허용 $T_{\rm ind}=5$ µm, 참조 확장 불확도 최대 2 µm, 95% 예측구간 목표(공칭)로 고정한다. 이 숫자는 사전 등록 방법을 보이기 위한 연구 선택으로 실제 도막 규격 또는 표준의 의무 요구는 not found. 제품별 위해/경제 위험에서 다시 사전 결정해야 한다. 참고 https://www.bipm.org/en/doi/10.59161/jcgm106-2012

$e_i=\hat z_i-z_i$ [µm], $N$은 독립 평가의 위치 쌍 수. Bias·RMSE는 §3.2 정의를 따른다. 관측 변화의 오차는

$$e_{\Delta,i}=(\widehat y_{\rm after,i}-\widehat y_{\rm before,i})-(y_{\rm after,i}-y_{\rm before,i})$$

[µm]로 두고, 사전 지정 허용 예시 2 µm는 별도의 개입 검증 기준이다. 원시 결과가 없는 상황에서 실제 달성 오차는 not found.

| 사전 게이트 | 예시 합격 조건 | 실패 또는 보류 처리 |
|---|---|---|
| 평균 | bias 95% 신뢰구간 전체가 [−2,+2] µm 내 | 0 유의차 없음만으로 합격 금지 |
| 개별 | RMSE 단측 95% 상한 ≤5 µm; 개별 초과율과 최대 오차도 공개 | 평균이 작아도 개별 큰 오차는 별도 실패 |
| 위험 | $|e|>5$ µm인 비율의 단측 95% 상한을 사전 지정 최대 허용률과 비교(예: 5%) | 표본 부족이면 보류; 독립 위치가 아닌 반복을 n으로 부풀리지 않음 |
| 영역 | 각 중요 기재·곡률 하위군 결과 및 F2의 abstention | 전역 평균으로 미지원 형상 성공 처리 금지 |
| 기준 | 독립 참조 U≤2 µm; 위치/측정량 동등성 확인 | 참조 불충분이면 보류, 모델 허용치를 사후 확대하지 않음 |
| 개입 | $e_\Delta$ 및 무정비 대조와의 차이 오차, 보존 부품의 H 불변 조건 | 조정 후 포일 A만 잘 읽으면 실패를 검출하지 못한 것 |
| 자원 | 점검·조정·정비의 예측 점유와 실제 점유 차이 [s] | 허용 시간은 실제 택트 및 예약 비용에 따라 사전 고정; 현장값 not found |

동일 부품/lot 내부 위치와 반복에는 상관이 있으므로 독립 부품 또는 lot를 단위로 신뢰구간을 산출한다. 참조와 예측의 오차 상관도 반영한다. 개별 오차 위험에 대한 간단한 표본수 반증: 서로 독립인 Bernoulli 시편 n개에서 실패가 0개일 때 정확한 단측 95% 상한은 $p_U=1-0.05^{1/n}$. n=40이면 7.22%, n=59이면 4.95%이다. 따라서 40개 모두 성공하더라도 위 5% 위험 게이트를 통과했다고 말할 수 없다. 이 공식은 $P(X=0)=(1-p)^n$에서 유도하며 n은 독립 시편 수이다. 위치별 120개나 반복 360개로 임의 확대할 수 없다. 여러 하위군을 동시에 보증하려면 별도 표본 계획이 필요하다. 이 때문에 초기 40개 설계는 탐색 및 실패 검출에는 유용하나 5% 상한 입증에는 부족하며 최종 위험 게이트는 보류 가능성이 명시되어야 한다.

원 논문의 평균 차이 유의성에 대한 반대 근거 Bland & Altman(1986,1999): https://pubmed.ncbi.nlm.nih.gov/2868172/ ; https://pubmed.ncbi.nlm.nih.gov/10501650/ . 사전 허용치와 위험 관리의 근거 JCGM 106: https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .

### 5.4 공개 데이터로 가능한 반증 테스트와 불가능한 검증

2015년 보정계수를 고정하여 2023년 데이터를 읽는 회귀 fixture는 정확히 §3.3 수치를 재현해야 한다. 단, 이를 설계하기 전에 2023년 표를 읽었으므로 진정한 미열람 검증으로 표시할 수 없다. 예상 조건은 (i) 무보정 RMSE 3.22 µm, (ii) 고정 보정 RMSE 11.94 µm, (iii) 범위 밖 74 µm hot-dip 시편의 사용 금지 플래그. 이 세 수치는 반증 산술이지 실제 유기 DFT 엔진의 성능이 아니다. 실측 source: https://konsys2.tanger.cz/files/proceedings/21/papers/3762.pdf ; https://doi.org/10.37904/metal.2023.4657 .

실제 production part의 모든 입력 이력, 독립 포일/단면, 보정 전후 판독 및 자원 이력을 포함하고 모델의 사전 허용치를 충족하는 완전한 공개 블라인드 사례: not found. 위 신규 시험 계약은 미실행이며 결과는 not found.

## 6. 검사 및 정비의 반대 효과를 평가하는 정책 원장

### 6.1 검사 표본에 의한 가짜 개선

[실무] SSPC-PA 2(2015/R2018) §3.2–3.3의 spot 평균(지름 약 4 cm 영역 안의 적어도 3 판독) 및 10 m²당 5 spot 평균은 그 계약의 판정 단위다. 반복해서 나타나지 않는 비정상 판독을 제외하는 절차가 있지만, 그 규칙을 국소 취약부 검출과 동일시하면 안 된다. https://www.normsplash.com/Samples/SSPC/167254441/SSPC-PA-2-2015-%28R2018%29-en.pdf

[가상 반례] 두께 100,100,55 µm인 세 위치 평균은 85 µm로 하한 80 µm를 넘지만 실제 한 위치는 불량이다. 이는 특정 PA 2 계약에 실제 합격한다는 주장이 아니라 영역 평균이라는 측정량 자체가 최소값을 보장하지 않는다는 산술 반례다. 공간 결함 위치를 불리한 이상치로 삭제하는 검사 정책을 금지한다. 원시값·삭제 사유·재검값을 모두 보존한다.

생산량 N, 검사 선택 $S_i\in\{0,1\}$, 독립 참 품질 $G_i\in\{0,1\}$, 관측 합격 $D_i\in\{0,1\}$로 정의하면,

$$Y_{\rm true}=\frac{\sum_iG_i}{N},\quad Y_{\rm obs}=\frac{\sum_i S_iD_i}{\sum_iS_i}.$$

두 지표 모두 분율; N은 생산 완료 부품 수, 분모가 0이면 undefined. 참값 G는 계약 단위의 품질 판정으로 시뮬레이터에서는 공정 실제 상태, 실물에서는 독립 참조 불확도를 고려한다. [가상] 총 100개 중 실제 정상 90개, 불량 10개인 로트에서 정책 A가 모두 검사하면(완벽 측정 가정) 관측 90%, B가 정상 50개만 검사하면 관측 100%지만 실제 수율은 90%로 동일하다. 독립 결과를 사용하지 않는 정책 평가는 틀린 방향의 개선을 선택할 수 있다.

불균등 표집에서 각 부품의 포함확률 $\pi_i>0$와 독립 품질 참조를 확보하면 설계 기반 추정 예시로 $\hat Y=N^{-1}\sum_i S_iG_i/\pi_i$를 고려할 수 있다. $\pi_i$는 무차원이며 $E[S_i]=\pi_i$일 때 무편향이라는 것은 기대값으로부터 직접 도출된다. 모든 부품에 참조가 없고 $\pi_i=0$인 취약부가 존재하면 이 식으로 전체 참 품질을 복원할 수 없다. 적합성 위험과 검사 정책은 별도 지표로 관리한다. JCGM 106 https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .

### 6.2 더 잦은 정비가 반드시 더 좋은가?

[실무] ILAC-G24:2022/OIML D 10:2022 §§4.7–4.10, 5, 6.4–6.5는 교정 이력·중간 확인 및 사용량을 고려하고 재교정 간격을 위험에 맞게 선정할 것을 안내한다. 간이 확인 장치가 측정하지 않는 파라미터의 고장을 놓치거나 확인 장치 자체가 변할 수 있다는 제한도 명시한다. https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf

NIST의 out-of-control 조치 지침은 우연한 경보, 설정 오류, 기록 오류 등을 지속적 드리프트와 구분하고, 기준물 마모나 오염을 원인 후보에 포함한다. 따라서 경보가 난 모든 건에 정비를 실행하는 정책의 근거가 되지 않는다. https://itl.nist.gov/div898/handbook/mpc/section2/mpc224.htm

[제안] 가능한 정비 결과는 성공, 무효, 부분 회복, 악화, 참조 교체로 인한 보정계 변화 등을 포함한다. 보편 성공 확률 및 정비 후 잔류편향의 분포: not found. 사용 장비의 레이블된 개입으로 식별한다. 이벤트 이전과 이후의 독립 점검값을 각각 as-found/as-left로 저장하고 사후 값을 보고 이전 원시값을 덮어쓰지 않는다.

유지보수 효과의 단순 반례를 정량화하는 가상 모형:

$$
J(\pi)=C_{\rm FA}N_{\rm FA}+C_{\rm FR}N_{\rm FR}+C_{\rm scr}N_{\rm scr}
+\sum_r c_r T_{r,\rm occupied}+C_{\rm late}.
$$

$\pi$는 정책, N들은 독립 기준의 오합격/오불합격/스크랩 건수 [부품], C들은 건당 비용 [통화/부품], $T$는 자원 점유 [s], c는 [통화/s], $C_{\rm late}$는 지연에 따른 비용 [통화]. 중복 원가 항을 쓰지 않으며 독립 검사 장비의 점유는 실제 병목 연결로 평가한다. 동일 자원의 겹친 시간은 합집합으로 집계하고, 예약시간과 실제 중단시간을 구분한다.

추가 정비로 감소한 기대 오판 비용 및 지연 비용의 합이 정비 증가 비용과 생산 기회손실보다 작으면, 측정 정확도는 좋아졌어도 정비 정책의 경제성은 악화된다. 이는 위 정의에서의 산술적 필요조건이지 특정 공장의 경험적 개선율이 아니다. 생산 장비 정비와 계측기 정비의 독립적인 효과 계수 및 기회비용: not found.

[가상 반례] 동일 장부 기간에서 오판비용 100 통화단위가 줄고 병목 정비로 150 통화단위가 추가되면 총비용은 50 증가한다(다른 항목 동일). 반대로 비병목 여유시간에 정비하여 점유가 실제 산출량에 영향을 주지 않으면 동일 정확도 개선의 경제적 결론은 달라질 수 있다. 따라서 단일 가동률 또는 관측 합격률만으로 선택하지 않는다.

### 6.3 개입을 원인으로 착각하는 경우

[제안] 기준 편향이 큰 시점에만 정비를 실시하고 다음 관측이 평균에 가까워지면 무정비 때도 발생할 우연한 회복과 정비의 효과를 구분하기 어렵다. 단순 산술 반례로 고정된 H에 잡음 +8 µm가 난 시점에서 정비를 트리거하고, 다음 잡음의 조건부 기대값이 0이라면 아무 조치가 없어도 평균 8 µm 개선처럼 보인다. 실제 현장의 효과 크기는 not found. NIST 우연 경보 및 재검 지침: https://itl.nist.gov/div898/handbook/mpc/section2/mpc224.htm

실험 팔 A(조정)와 B(무정비 또는 동일 작업시간의 대조)를 비교하여

$$
\Delta_{\rm causal}=
(\bar e_{\rm after,A}-\bar e_{\rm before,A})
-(\bar e_{\rm after,B}-\bar e_{\rm before,B})
$$

를 추정한다. 단위 µm, 각 평균은 독립 참조에 연결된 오류의 사전 지정 시편 단위 평균. 무작위 배정 또는 명시된 인과 가정이 필요하며 두 팔의 공정·온도·검사 기법 차이를 통제한다. signed bias 변화 외에 절대오차·오판율 변화도 같은 분모로 비교한다. 결과가 불확실하면 정비 효과 없음으로 확정하지 않는다.

계측기 조정과 실제 공정 정비를 구분하고, 동일 물리 상태에 관측 정책만 바꿀 때 공정 난수의 부품별 키를 유지한다. 개입으로 재작업이 발생할 때에는 실제 물리 변화 사건을 따로 기록한다. 평가 종료 시점의 미검사, 재검 대기, 불확정 및 폐기 부품을 모두 분모/원장에 남긴다. 이 설계는 현재 시뮬레이터에 대한 제안이며 실제 실험 수행 결과가 아니다.

## 7. 채택 및 기각 규칙 — 우리 라이브러리의 검증 상태

[제안] compact DFT 모델은 구현할 가치가 있지만 다음 상태를 분리한다.

| 모델 상태 | 인정 기준 |
|---|---|
| structure_only | 식과 상태 소유권 및 단위 테스트만 존재 |
| fitted_local | 동일 프로브/기재/형상에 대한 보정과 반복 실측 완료 |
| challenged | 외부 표본 전이 실패, 포일 변형, 조사 영역 차이 등의 반증 fixture 처리 완료 |
| independently_validated | 사전 허용치에 따른 신규 독립 참조, lot 및 개입 시험 통과 |
| out_of_envelope / unidentifiable | 지원하지 않는 조합, 측정량 불일치, 기준 불충분 |
| operationally_qualified | 물리 정확도 외에 실제 자원 점유와 오분류 위험을 포함한 정책 검증 완료 |

현재 문헌 조사 수준에서 부여할 수 있는 것은 구조 제안과 공개 반증 fixture 후보다. 실제 코드의 구현/통과, 독립 실험 통과 또는 생산 정책의 경제성 검증은 not found. 계측모형이 실패하더라도 공정 H를 자동으로 악화시키지 않고 관측 신뢰도만 제한한다. 반대로 공정 모델의 오차를 게이지 편향으로 떠넘기지 않는다.

조사 한계 및 선택: 기존 보고서와 중복된 표준은 실패 조건을 설명할 때만 사용했다. 인접 금속 코팅 사례는 유기 도료의 실측 계수로 채택하지 않았다. 일부 PDF의 스크린샷 캐시 오류 및 논문 원시 행 단위 자료 접근 한계로 공개 표의 평균만 재계산했고 이미지 수치화는 하지 않았다. NIST 인증판은 포일이 아니다. 실제 serial별 공개 포일 원시 인증 및 정비/동일 위치 단면이 결합된 공개 자료는 not found. 직접 동일 조건 복제 실패와 부정적 결과의 체계적 문헌고찰은 not found. 사전 시험 표본 수·규격·허용치·정비 시간은 사용자가 확정한 값이 아닌 제안이며, 실제 held-out을 실행하지 않았다. 본 보고서의 2015→2023 전이 테스트는 공개 결과를 본 뒤 계산한 외부 표본 스트레스 테스트이다.

## 8. 최종 권고–출처 매핑: 이 시각이 우리 경우에 바꾸는 것

| 변경 ID | 우리 엔진에 달라지는 것 | 근거 원자료 URL |
|---|---|---|
| C01 | 실제 도료·하부층·부식 및 국소/평균 측정량을 분리; 비식별이면 abstain | https://doi.org/10.3390/app7040364 ; https://www.kks.com.au/wp-content/uploads/2014/01/Helmut-Fischer-Dualscope-FMP-Understanding-Coating-Thickness-Measurement.pdf |
| C02 | 동일 위치 반복의 상관·접촉 순서 효과 검증, 이동 spot과 분리 | https://standards.iteh.ai/catalog/standards/cen/98b6f2a4-c901-42b5-8064-360591904753/en-iso-2178-2016 ; https://standards.theiteh.com/catalog/standards/cen/68575c8a-03f9-45dd-929b-b871e46b2f8a/en-iso-2360-2017 |
| C03 | 공통 곡률/조도 보정 금지, 모드별 계수 및 미지원 범위 반환 | https://www.kks.com.au/wp-content/uploads/2014/01/Probes-Helmut-Fischer-Coating-Thickness-eddy-current-magnetic-induction-dualscope-isoscope-deltascope.pdf ; https://kta.com/surface-roughness-compensation-dry-film-thickness-metal/ |
| C04 | 보정 승수의 전이 반증 fixture와 무보정 기준을 반드시 유지 | https://www.researchgate.net/publication/257665501_G_Bkulcius_A_Rucinskiene_E_Matulionis_Charateristics_of_hot-dip_zinc_coating_measurement_Trans_IMF_812_73-74_2003 ; https://konsys2.tanger.cz/files/proceedings/21/papers/3762.pdf ; https://doi.org/10.37904/metal.2023.4657 |
| C05 | 상관·평균 유의차 대신 개별 오차, 일치한계, 사전 허용치, 하위군 실패 평가 | https://doi.org/10.1016/S0140-6736(86)90837-8 ; https://pubmed.ncbi.nlm.nih.gov/10501650/ ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| C06 | 포일 재질·접촉력·팁 직경·손상·조정/확인 분리; 기준판 마모 상태 추가 | https://standards.theiteh.com/catalog/standards/cen/68575c8a-03f9-45dd-929b-b871e46b2f8a/en-iso-2360-2017 ; https://tsapps.nist.gov/srmext/certificates/archives/1358a.pdf ; https://www.defelsko.com/resources/calibration-terms-coating-thickness-gages |
| C07 | 단면의 기울기·변형·공간 대응 불확도도 참조 게이트에 포함 | https://www.iteh.fr/catalog/standards/iso/6bb71ba1-e895-49a9-a11d-80c491851b92/iso-1463-2021 ; https://link.springer.com/article/10.1007/s11666-022-01508-8 |
| C08 | 평균 합격과 국소 결함, 검사 탈락 및 실제 수율의 분모 구분 | https://www.normsplash.com/Samples/SSPC/167254441/SSPC-PA-2-2015-%28R2018%29-en.pdf ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| C09 | 정비 무효·악화·우연 경보 및 기준물 고장 가설, 독립 대조 및 자원 비용 평가 | https://itl.nist.gov/div898/handbook/mpc/section2/mpc224.htm ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf |
| C10 | 새 lot/프로브/형상/시간 홀드아웃 및 사전 계약 동결; 근거 부족하면 승격 보류 | https://www.itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm ; https://pubmed.ncbi.nlm.nih.gov/10501650/ ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
