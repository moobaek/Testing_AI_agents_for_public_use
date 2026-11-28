---
id: T106-webgpt
question_id: T106
domain: quality-metrology-maintenance
source: webgpt
title: 도막 두께 측정의 바탕재·곡률 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_THICKNESS 행의 공정 모델·실측 연결 한계
---
# T106 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T106 연구 보고서 — 생산 부품의 건조 도막 두께(DFT) 계측 불확도와 검사·정비 개입 모델

조사일: 2026-11-28. 방법: 일반 웹 검색으로 표준 발행기관, 국가 계측기관 인증서, 제조사 기술 자료, 연구자 논문을 찾아 공개 본문·표·도표 설명을 확인했다. Deep Research는 사용하지 않았다.

## 0. 요약 및 채택 판정

**권고: 부품의 실제 도막 두께와 계측기의 관측값을 분리하는, 기재·형상 조건부 편향 + 영점/감도 드리프트 + 반복 오차의 계층적 계측 모델을 채택한다.** 기재별 무도장 기준과 인증 포일로 편향을 식별하고, 동일 위치 반복으로 반복성을 추정하며, 별도의 단면 측정으로 실제 두께 추정값을 검증한다. 자력식과 와전류식의 파라미터는 공유하지 않는다. 검사 계획과 정비를 별도의 이산 사건으로 기록한다. 근거: ISO 2178:2016, ISO 2360:2017, NIST 계측 시스템 특성 연구, JCGM GUM.
- https://committee.iso.org/standard/63004.html?browse=ics
- https://www.iso.org/standard/69943.html
- https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm
- https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

이 모델은 **계측기의 디지털 트윈**이지 도장·건조 반응의 물리 모델 자체가 아니다. 도장 공정의 실제 두께 변화와 계측기 편향의 변화를 동일 상태 변수로 두지 않는다. 아래 모델의 수식·데이터 계약·판정 기준은 명시적으로 연구 제안이며, 문헌에서 검증된 보편적인 상수라는 뜻이 아니다.

| 항목 | 판정 |
|---|---|
| 기재 투과율, 두께, 곡률, 모서리, 조도, 프로브 접촉의 영향 | 확립: ISO 2178, ISO 2360에서 영향 인자로 다룸 |
| 편향과 반복성을 분리하는 국소 보정 모델 | 채택 권고: NIST/GUM 기반의 통계 모델, 현장 식별 필요 |
| 철강 거친 표면의 표준 보정값 | 조건부 채택: ISO 19840 적용 대상일 때만 |
| 모든 프로브에 통하는 곡률·조도·기재 계수 | not found — 공통 기본값으로 채택하지 않음 |
| 포일의 인증값, 표준판의 인증값, 단면 논문의 수치 | 공개 사례 확보, 서로 다른 측정량·데이터 등급을 구분 |
| 생산 부품의 위치 일치 원시 자력/와전류 반복값 + 인증 포일 + 단면 참값 + 정비 전후 라벨을 동시에 제공하는 공개 데이터셋 | not found |
| 실제 held-out 검증 통과 | 미실행. 사전 등록 가능한 실험 계약과 공개 자료 재현 후보를 제공 |

판정의 근거: https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf ; https://www.iso.org/standard/69943.html ; https://www.iso.org/standard/59523.html ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

### 0.1 근거 등급 및 조사 한계

- [확립] 표준의 적용 범위, 측정량 정의, 인증서 및 공개 실험에 직접 확인되는 내용.
- [통상 실무] 표준·제조사가 안내하는 교정, 확인, 조정, 반복 측정 절차. 모든 산업의 강제 규칙이라는 뜻은 아니다.
- [조건부] 특정 프로브, 기재, 도막 및 시험 조건의 정량 결과. 타 장비에 전이 금지.
- [제안] 시뮬레이터 구현, 표본 수, 가상 입력 이력, 검증 계약 등 본 보고서에서 선택한 설계.
- [논쟁/미확립] 보편적 계수·보정의 전이, 서로 다른 측정량의 동등성 등 증거가 부족한 주장. 문헌 간 직접적인 상반 실험이 확인되지 않으면 논쟁이 실증되었다고 표현하지 않는다.
- [not found] 이번 검색에서 해당 증거를 확인하지 못함. 존재하지 않는다는 뜻은 아니다.

검색 경로: ISO 2178/2360/19840/2808/1463, ASTM D7091/B499/D4138, NIST SRM 및 gauge R&R, BIPM/JCGM, coating gauge curvature/roughness/base metal correction, automotive paint cross-section, magnetic/eddy-current versus SEM thickness, calibration foil uncertainty, 제조사 프로브별 data sheet. ISO·ASTM 공식 페이지는 일부 전문이 유료여서 공개 미리보기와 제3자 공개 사본을 함께 확인했다. 표준을 현장 계약에 인용할 때는 정식 관리본과 현행 판본을 다시 대조해야 한다. PDF 본문 및 표 텍스트는 확인했으나 페이지 이미지 호출은 캐시 오류로 실패했다. 따라서 그림의 픽셀 좌표를 직접 읽어 수치를 만드는 작업은 하지 않았고, 표·텍스트로 확인되지 않는 원시 좌표는 not found 처리했다. 공개 표는 필요한 일부 수치와 요약 범위만 재기록한다.

가정: 금속 기재 위 건조된 비자성 또는 비전도성 도막을 우선 대상으로 한다. 철강용 전자식 자기 유도, 알루미늄 등 비자성 도전성 기재용 진폭 감응 와전류를 분리한다. 도막이 아직 젖거나 물리적으로 압입될 수 있는 상태는 별도 범위로 둔다. 부품별 위치 ID를 확보할 수 있고, 동일 위치를 재측정하거나 절단 전에 표시할 수 있다고 가정한다. 모든 예시에서 두께 단위는 µm, 기재 두께·곡률반경·모서리 거리는 mm, 시간은 s로 통일한다. 생산라인의 실제 사양, 사용 프로브, 택트, 정비시간, 조정 이력, 참값 데이터는 not found(이번 질문에 제공되지 않음).

## 1. (a) 공정 경계와 측정량

### 1.1 모델 경계

[제안] 투입은 건조·경화 공정에서 나온 부품의 실제 두께장, 기재 속성, 기하학, 검사 계획, 계측기 상태이다. 출력은 원시 표시 두께, 보정 두께, 불확도, 품질 판정, 검사 및 정비에 사용한 자원시간이다. 검사 결과를 보고 공정을 조절할 때에만 후속 부품의 두께 상태가 변경된다. 일반적인 자력식/와전류식 측정은 도막과 기재의 조합에서 센서 응답을 두께로 환산한다. 여러 층이 동일한 비자성·비전도성 조건을 만족하면 일반적인 총 두께 프로브를 개별 층 분석기로 간주하지 않는다. 적용 범위 근거: ISO 2178:2016, ISO 2360:2017, ISO 2808:2019.
https://committee.iso.org/standard/63004.html?browse=ics
https://www.iso.org/standard/69943.html
https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/15/71583.html

다음 세 측정량을 분리한다.

1. 실제 국소 건조 도막 두께 $H_{ij}$ [µm]: 부품 i, 위치 j의 정의된 기준면에 대한 두께.
2. 계측기 표시 $y_{ijr}$ [µm]: 위치 j를 r번째로 다시 접촉하여 얻은 표시값. 프로브의 감응 면적 및 신호 환산 영향을 포함한다.
3. 독립 기준값 $z_{ij}$ [µm]: 같은 위치 또는 명시된 작은 영역의 단면 현미경 결과. 기준면·절단 방향·시야·해상도에 따른 불확도를 포함한다.

거친 표면에서는 최고 돌출부 위 두께, 평균 단면 두께, 골까지 포함하는 두께가 같지 않을 수 있으므로 측정량 정의를 먼저 고정한다. ISO 19840은 거친 강재 표면의 도막 판정에 별도 보정 절차를 제공한다. 단면법은 준비 및 관찰 방향에 민감하다.
https://www.iso.org/standard/59523.html
https://www.iso.org/standard/78374.html
https://store.astm.org/d4138-07ar22.html

### 1.2 필수 측정 항목과 데이터 사전

| 항목 | 방법과 단위 | 저장 및 확인 사항 | 근거 URL |
|---|---|---|---|
| 기재 재료 | 합금·강종·열처리·가공·도금 이력, 자기 특성 또는 전기전도도 | lot ID, ferrous/nonferrous, 상대 투과율 무차원 또는 전도도 S/m, 직접 측정 여부; 무도장 동일 lot 기준 쿠폰 | https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf ; https://www.iso.org/standard/69943.html |
| 기재 두께 m | 미크로미터/적절한 독립 두께 측정, mm; 동일 재료 시편 두께를 변화시키며 표시값 안정화 확인 | 임계 기재 두께는 프로브별 식별; 얇은 판 뒤 받침 금속 기록 | https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf (5.4, Annex C) |
| 곡률 | CAD 또는 실측 반경, mm; 볼록·오목 및 원통/이중곡률 방향 | 위치 좌표, 주곡률, 프로브 방향, 동일 곡률의 무도장 쿠폰과 포일 적합성 | https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf (5.6, Annex C); https://www.twi-global.com/media-and-events/insights/measuring-coating-thickness-over-complex-geometries |
| 모서리 거리 e | 프로브 중심에서 금속의 모서리까지 mm | 홀, 용접부, 협소한 면, 모서리/후면 금속 조건 | https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf (5.5, Annex C) |
| 조도 | 접촉식/광학 프로필 측정으로 Ra·Rz [µm] 또는 지정 비교판 등급 | cutoff·필터·평가길이·방향·측정법을 기록; 비교판 fine/medium/coarse와 Ra/Rz를 임의 치환하지 않음 | https://www.iso.org/standard/51979.html ; https://www.iso.org/standard/59523.html |
| 기준 포일 | 인증서의 실제 두께와 불확도 [µm], 일련번호; 범위 양단 및 중간점 확보 | 인증값과 nominal 값 구분, 교정 유효 상태, 포일의 중심·오염·주름·변형·밀착 기록 | https://www.defelsko.com/coating-thickness-standards ; https://www.elcometer.com/en/coatings-inspection/industrial-finishing-inspection-products/dry-film-thickness/calibration/elcometer-990-individual-precision-foils.html |
| 프로브 기법 | 표면 법선 접촉, 안정 접촉, 다시 들어올리고 접촉, 일정한 힘·방향 | gauge/probe serial, 운영자, 지그, 접촉 시각, 접촉 여부, 오염, 온도, 원시 판독 | https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf (5.8–5.13) |
| 독립 단면 | 위치 표시 후 절단, 연마, 배율·스케일 교정, 층 경계 결정 | section ID, 원본 이미지, 좌표, 이미지 내 길이, 참조값·불확도·측정자 | https://store.astm.org/d4138-07ar22.html ; https://www.iso.org/standard/78374.html |
| 검사 계획 | 부품·영역별 위치 수, 위치당 반복 수, 샘플링 확률, 판정 규칙 | plan_version, 실제 검사 및 미검사 이유, 재검 포함 여부 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc431.htm ; https://www.iso.org/standard/59523.html |

[통상 실무] ISO 2178 Annex C는 무도장 기재 적층으로 기재 두께 영향이 사라지는 범위를 시험하거나, 모서리에 접근하며 판독을 비교하거나, 평면에서 영점 조정 후 여러 직경의 시편으로 곡률의 영향을 확인하는 접근을 제시한다. 무도장 생산 기재의 여러 판독을 통해 대표 기준을 선정할 수 있다. 실제 적용에서는 동일 재료명이라도 대표성이 확인된 기재를 사용한다.
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf

[통상 실무] ASTM D7091-22의 접근에 따라 제조사/적격 기관의 교정(calibration), 알려진 기준에 대한 정확도 확인(verification), 사용 조건에 맞춘 조정(adjustment)을 별도 이벤트로 구분한다. 포일로 영점을 맞추는 행위 전체를 공인 교정으로 기록하지 않는다. 풀오프형 자석 게이지는 전자식 게이지와 절차를 혼용하지 않는다.
https://store.astm.org/d7091-22.html
https://ecommerce.sist.si/catalog/standards/astm/1527efc8-645f-4fdc-996f-f88e3731e989/astm-d7091-22
https://standards.iteh.ai/catalog/standards/astm/f242f44c-dd88-42cf-9230-c928ea496557/astm-b499-092021e1

## 2. (b) 표준 참조 및 지배 방정식

### 2.1 적용 표준

| 표준 및 발행 주체 | 적용 및 주의점 | URL |
|---|---|---|
| ISO 2178:2016, ISO | 자성 기재 위 비자성 도막, 자기식 두께 측정; 영향 요인 및 불확도, 실험 예시 | https://committee.iso.org/standard/63004.html?browse=ics ; https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf |
| ISO 2360:2017, ISO | 비자성 도전성 기재의 비전도성 도막, 진폭 감응 와전류법; 도전성 다층은 범위를 별도 확인 | https://www.iso.org/standard/69943.html |
| ISO 2808:2019, ISO | 도료/바니시의 막 두께 측정법 선택 | https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/15/71583.html |
| ASTM D7091-22, ASTM International | 철계/비철계 금속 위 건조 도막 비파괴 게이지 사용 | https://store.astm.org/d7091-22.html |
| ASTM B499-09(2021)e1, ASTM International | 자성 기재 위 비자성 코팅 자기식 | https://standards.iteh.ai/catalog/standards/astm/f242f44c-dd88-42cf-9230-c928ea496557/astm-b499-092021e1 |
| ISO 19840:2012, ISO | 거친 강재 표면 보호 도장, DFT 및 합부 판정; 적용 범위 외 일반 부품에 자동 적용 금지 | https://www.iso.org/standard/59523.html ; https://standards.iteh.ai/catalog/standards/iso/874e26f1-24fc-4898-b060-e8fab21bd1b5/iso-19840-2012 |
| ISO 8503-1:2012, ISO | 블라스트 세정 강재 표면 비교판 | https://www.iso.org/standard/51979.html |
| ASTM D4138-07a(2022), ASTM International | 보호 도막의 파괴적 절개 측정; 단면·각도 절개에 의한 층 구별 | https://store.astm.org/d4138-07ar22.html |
| ISO 1463:2021, ISO | 금속/산화물 코팅 등의 현미경 단면 측정, 일반 유기 도료 전체의 규격으로 혼용하지 않음 | https://www.iso.org/standard/78374.html |
| JCGM 100:2008 (GUM), JCGM 106:2012 | 불확도 표현 및 적합성 평가 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| NIST/SEMATECH e-Handbook, NIST | Gauge R&R, 반복성·재현성·안정성·편향 분석 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |

판본 표기는 확인한 자료의 판본이다. 구매·계약에 적용할 최신 유효 판본의 완전한 목록은 not found(이번 조사에서 모든 규격의 개정/대체 여부까지 확인하지 못함).

### 2.2 물리적 근거와 축약

[확립] ISO 2178 Annex A는 자기 회로에서 비자성 간극과 자성 기재 투과율이 자기 응답을 변화시킬 수 있음을 설명한다. 단순 링 자기 회로를 예로 하면

$$
B=\frac{NI\mu_0\mu_r}{2\pi r-x+\mu_r x}.
$$

여기서 B [T]는 자속밀도, N은 권선 수, I [A]는 전류, $\mu_0$ [H/m]는 진공 투자율, $\mu_r$는 기재 상대 투자율, r [m]는 링 반경, x [m]는 비자성 간극이다. 이는 균일 자기 회로의 설명식이며 실제 열린 프로브의 곡률, 누설장, 유한 두께 및 다층 도막을 직접 푸는 정확한 지배식이 아니다. ISO 2178 Annex E의 측정 함수 및 영향량에 대한 국소 감도 개념을 축약 모델의 출발점으로 삼는다.
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf

와전류식의 경우 비자성 도전성 기재의 신호와 비전도성 도막으로 인한 간격 변화를 사용한다. 자기식의 투자율 계수나 위 자기 회로식을 와전류식에 그대로 사용하지 않는다. 출처: ISO 2360.
https://www.iso.org/standard/69943.html

[제안] 센서 전자기장 전체를 매 틱 해석하지 않고, 실제 프로브를 포함한 국소 응답을 기준 포일로 측정한 보간표로 대체한다. 정밀 해석은 검증된 물성·형상과 시험자료가 확보되었을 때 별도의 고정밀 어댑터로 둔다. 개별 프로브의 권선·자기장·전류·신호 변환 전 영역의 공개 데이터는 not found.

### 2.3 상태 및 관측 방정식

[제안] 공정의 실제 상태와 계측 상태를 각각 보존한다.

$$
H_{\ell ij}=\mu_H+\xi_\ell+\eta_{\ell i}+\zeta_{\ell ij}, \qquad H_{\ell ij}\ge 0.
$$

- $\ell$ lot, i 부품, j 위치, r 반복, k 이산 시간 단계, o 운영자.
- $\mu_H$ [µm] 공정 평균; $\xi_\ell,\eta_{\ell i},\zeta_{\ell ij}$ [µm]는 각각 lot/부품/공간 편차. 분포는 공정 자료로 식별한다. 정규성은 모델 선택이지 문헌에서 모든 도막에 확립된 법칙이 아니다.
- 도막 공정 모듈이 실제 두께장을 이미 생성한다면 위 분산항을 추가로 또 생성하지 않는다.

계측 관측식:

$$
y_{\ell ijrk}=\mathcal Q_d\{(1+g_k)H_{\ell ij}+b_k+B_p(\mathbf x_{\ell ij},H_{\ell ij})+a_o+\epsilon_{\ell ijrk}\}.
$$

$$
\mathcal Q_d(v)=d\,\operatorname{round}(v/d).
$$

| 기호 | 단위 및 정의 |
|---|---|
| $y,H$ | µm, 각각 표시값과 실제 두께 |
| p | 프로브 유형 및 일련번호; Fe/NFe 분리 |
| $g_k$ | 무차원 감도 오차 |
| $b_k$ | µm, 기준 조건의 영점 편향 및 장기 드리프트 |
| $B_p$ | µm, 기재·기하·조건에 종속되는 체계적 잔차, 기준 조건에서 0으로 정의 |
| $\mathbf x$ | 기재 재질, 두께, 곡률, 조도, 모서리, 온도, 기법 등의 벡터 |
| $a_o$ | µm, 운영자/지그의 재현성 편차. 동일 조건에서 유지되는 랜덤 효과로 식별 가능 |
| $\epsilon$ | µm, 같은 위치 재접촉 시 남는 단기 반복 잔차, 조건부 평균 0으로 정의 |
| d | µm, 표시 분해능. 실제 장비가 지정 |

시뮬레이터 모델의 근거 구조: ISO 2178의 영향량과 측정 함수, NIST Gauge R&R, JCGM GUM.
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf
https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm
https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

### 2.4 체계적 기재 효과: 조건부 보간을 우선

[제안] 기준 조건에서 알고 있는 포일 f [µm]를 여러 번 읽어 평균 잔차를 얻는다.

$$
R_p(\mathbf x,f)=\overline y_{\mathbf x,f}-f,\quad
B_p(\mathbf x,f)=R_p(\mathbf x,f)-R_p(\mathbf x_0,f).
$$

포일의 실제 인증값 f를 사용하며 nominal 값을 참값으로 쓰지 않는다. 기준 $\mathbf x_0$에는 같은 프로브, 기준 기재, 접촉법 및 온도가 포함된다. 보간표는 재료군·프로브군·보정 모드별로 생성한다. 보간 범위 바깥은 불확실성 확대만으로 자동 적격 처리하지 말고 out_of_envelope를 반환한다. 잔차의 변동 및 기준 포일 불확도도 함께 보존한다.

데이터가 충분하고 잔차 진단이 허용하는 경우에 한해 다음 국소 선형 모형을 쓸 수 있다.

$$
B_p(\mathbf x,H)=\beta_\mu\ln(\mu_r/\mu_{r0})+
\beta_\sigma\ln(\sigma/\sigma_0)+
\beta_\kappa(\kappa-\kappa_0)+
\beta_m[m_c-m]_++
\beta_e[e_c-e]_++\beta_R(R_z-R_{z0})+
\beta_T(T-T_0)+\lambda_l L+\beta_\theta \theta.
$$

$[v]_+=\max(v,0)$; $\kappa$는 부호 있는 곡률 [mm$^{-1}$], m과 e는 기재 두께 및 모서리 거리 [mm], $m_c,e_c$는 프로브별 영향 개시 기준 [mm], $R_z$는 조도 [µm], T는 온도 [°C], L은 lift-off [µm], $\theta$는 기준 자세로부터 기울기 [rad]. $\mu_r$는 상대 투자율, $\sigma$는 전기전도도 [S/m]. $\beta_\mu,\beta_\sigma$ [µm], $\beta_\kappa$ [µm·mm], $\beta_m,\beta_e$ [µm/mm], $\beta_R,\lambda_l$ 무차원, $\beta_T$ [µm/°C], $\beta_\theta$ [µm/rad]. 오목/볼록은 별도 계수 또는 구간으로 구현하며, 투자율과 전도도 항은 선택한 센서 방식에서 필요한 것만 사용한다. lift-off·기울기·압력 항은 선형화 가능성이 실험으로 확인된 경우만 사용한다. H에 따라 감도가 달라지면 별도 두께 구간 또는 상호작용을 둔다.

이 식은 표준에 실려 있는 보편 방정식이 아니라 ISO 2178/2360의 영향량을 모델 변수로 옮긴 연구 제안이다. 계수 전체의 공개 범위: not found. 초기에는 검증 가능한 소수 항 또는 표 형태를 채택한다.
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf
https://www.iso.org/standard/69943.html
https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

### 2.5 교정·조정과 드리프트

[제안] 평탄한 기준에서 알려진 두 포일 $f_1,f_2$를 측정하여 평균 $\bar y_1,\bar y_2$를 얻는 국소 선형 조정:

$$
\hat g=\frac{\bar y_2-\bar y_1}{f_2-f_1}-1,\qquad
\hat b=\bar y_1-(1+\hat g)f_1.
$$

$$
\hat H=\frac{y-\hat b-\hat B_p-\hat a_o}{1+\hat g}.
$$

B가 H의 함수이면 반복 계산이나 단조 보간의 역함수를 사용한다. 기준 포일의 실제 두께가 다르고 감도가 0에 가까워지지 않는 범위에서만 역변환한다. 무도장 기재를 사용할 수 있으면 영점과 양의 포일로 조정하고 독립된 중간 두께 포일은 확인용으로 남긴다. 조도 효과를 이미 맞춘 기준으로 조정했다면 같은 보정을 두 번 빼지 않는다. 근거: ISO 2178, ISO 19840 Annex A, ASTM D7091.
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf
https://www.iso.org/standard/59523.html
https://store.astm.org/d7091-22.html

시계열 드리프트는 예를 들어 다음과 같이 구현한다.

$$
b_{k+1}=b_k+v_b\Delta t+\sigma_b\sqrt{\Delta t}\,Z_k,\qquad Z_k\sim N(0,1).
$$

$\Delta t$ [s]는 틱 간격, $v_b$ [µm/s]는 영점 변화율, $\sigma_b$ [µm/$\sqrt{\mathrm{s}}$]는 랜덤워크 강도. $g_k$에도 필요시 같은 구조를 사용하되 단위는 1/s 및 1/$\sqrt{\mathrm{s}}$이다. 조정·정비 사건 이후에는 0으로 강제하지 않고 조정 후 확인 측정으로 추정한 잔류 편향으로 상태를 전이한다. 장기 드리프트·반복성 자료 없이 랜덤워크 강도와 분포를 문헌 상수로 설정할 수 없다: not found. 일정한 기준 시편의 장기 계측 이력으로 식별하는 제안의 근거는 NIST 계측 시스템의 안정성·편향 분석이다.
https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm
https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc45.htm

### 2.6 반복성, 재현성, 제품 편차의 분리

[확립] 동일 위치의 n회 반복 결과로 표본 표준편차와 평균의 표준 불확도를 계산할 수 있다. 독립·동일 분포 오차 및 안정된 측정량을 가정한다.

$$
\bar y_j=\frac{1}{n}\sum_{r=1}^{n}y_{jr},\qquad
s_j^2=\frac{\sum_{r=1}^{n}(y_{jr}-\bar y_j)^2}{n-1},\qquad
u_A(\bar y_j)=\frac{s_j}{\sqrt n}.
$$

동일 조건 그룹 J개의 풀드 반복성은

$$
s_r^2=\frac{\sum_{j=1}^J(n_j-1)s_j^2}{\sum_{j=1}^J(n_j-1)}.
$$

$s_r$ [µm], 자유도는 분모의 반복 자유도 합이다. 같은 위치의 연속 로그 샘플을 독립 재접촉 반복과 동일시하지 않는다. 동일한 독립 측정 결과 두 개의 차이가 정규분포라는 가정에서 95% 반복성 한계 $r_{95}\simeq1.96\sqrt2\,s_r$ [µm]가 된다. 재현성 한계 $R_{95}$는 운영자·실험실 등 조건 변화가 포함된 결과의 차이이다. 변환된 표준편차는 해당 결과 정의에 한정된다.
https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf (Annex E, G)

[제안] 부품 × 위치 × 운영자 × 프로브 × 날짜를 교차한 gauge R&R 설계를 사용한다. 동일 위치 반복을 먼저 얻고, 서로 다른 위치의 측정으로 공간 편차를 분리한다. 검사 계획의 위치 및 면적 가중치가 다르면 비교 시 동일한 측정량으로 표준화한다.

예를 들어 같은 부품에서 J개의 독립 무작위 위치를 각각 R회 독립 재접촉할 때, 면적 평균 추정에 대한 개념적 분산은

$$
\operatorname{Var}(\bar y-H_{\rm area})
=\sigma_{\rm common}^2+\frac{\sigma_{\rm spatial}^2}{J}
+\frac{\sigma_{\rm repeat}^2}{JR}
$$

이다. 여기서 $H_{\rm area}$는 해당 부품의 기준 면적 평균, 공통 항은 반복으로 감소하지 않는 영점·기재·공유 기준 불확도, 공간 항은 표본 위치에서 면적 평균을 추정하는 오차이다. 모든 분산 단위는 µm². 서로 다른 부품을 추출하는 경우 lot·부품 성분을 별도 추가한다. 상관 공간 자료에는 $w^\top\Sigma w$를 사용한다. 반복과 위치 수를 구분하지 않으면 검사 횟수의 증가를 공정 개선으로 잘못 해석할 수 있다. 수식은 NIST 설계 및 GUM 전파에 기초한 제안이다.
https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc431.htm
https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

### 2.7 불확도 합성과 독립 기준값

[확립] 측정 모형 $\hat H=F(X_1,\ldots,X_q)$, 감도계수 $c_i=\partial F/\partial X_i$일 때 1차 전파는

$$
u_c^2(\hat H)=\sum_i c_i^2u^2(X_i)+2\sum_{i<j}c_ic_j\operatorname{Cov}(X_i,X_j).
$$

입력 i의 표준 불확도는 해당 입력 단위, $c_i$는 µm/입력 단위, 합성 $u_c$는 µm. 대칭 직사각형 분포에서 한쪽 한계 a라면 $u=a/\sqrt3$이다. 확장 불확도 $U=k_{\rm cov}u_c$ [µm]이며 포함계수와 분포·자유도 조건을 기록한다. $k_{\rm cov}=2$가 모든 상황에서 정확히 95%임을 가정하지 않는다. Type A/B는 각각 통계적 평가와 그 밖의 정보에 의한 평가 방법이며 단순히 랜덤/체계 오차의 동의어가 아니다.
https://www.bipm.org/en/doi/10.59161/jcgm100-2008e
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf (Annex E)

[제안] 독립 단면 참조값을 $z_{ij}=H_{ij}+\delta_{\rm section,ij}$로 두고, 절단 각도·스케일·영상 경계·시편 변형·위치 일치의 불확도를 따로 계산한다. 평탄한 막의 정상 단면을 가정하면 픽셀 간격 $\ell_{\rm px}$ [pixel]와 교정 스케일 p [µm/pixel]로 $z=p\ell_{\rm px}$를 구한다. 정상 단면 방향에서 $\theta$만큼 비스듬히 자른 이상 평행막의 기하 관계는 $z=p\ell_{\rm px}\cos\theta$이다. 각도 절개법에서 표면에 대한 절개각 $\alpha$와 경사면을 따라 측정한 길이 L [µm]라면 $z=L\sin\alpha$; 평면 투영 길이 w를 측정했다면 $z=w\tan\alpha$이다. 실제 장비가 출력하는 길이 정의를 확인한다. ISO 1463:2021의 단면 준비 및 기울기 관련 주의사항과 ASTM D4138의 보호 코팅 절개법이 근거이며, 이 기하식은 이상적인 평행면 가정에서 도출한 것이다.
https://www.iso.org/standard/78374.html
https://www.standards.iteh.ai/catalog/standards/sist/ff8f9686-5ae9-4c03-ac2e-7fa6f594553e/sist-en-iso-1463-2021
https://store.astm.org/d4138-07ar22.html

이미 계측기 잔차로 평가한 불확도를 장비 전체 정확도 사양으로 다시 더하지 않는다. 여러 위치에 공유되는 포일 인증 오차를 매번 독립적으로 추출하지 않는다. 측정 오류의 발생 분포와 그 오류에 대한 지식 불확도도 구분한다.

## 3. (c) 공개 수치와 적용 한계

### 3.1 ISO 2178 Annex D: 얇은 자동차 도막의 측정 불확도 사례

[조건부, 표준의 예제] ISO 2178:2016 Annex D는 자동차 차체 철계 기재에 대한 약 25 µm 도막 측정 예를 제공한다. 아래 수치는 해당 공개 예제의 일부이며 산업 전체의 통계가 아니다. 출처: Annex D, 예제 표 및 계산, 인쇄 페이지 26–27.
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf

| 항목 | 값 및 의미 |
|---|---|
| 포일 실제 기준 두께 | 25.2 µm |
| 포일 허용 한계 | ±0.5 µm; 예제는 직사각형 분포 |
| 조정 전 포일 반복 | 10회, 평균 24.06 µm, s=0.11 µm |
| 조정 후 같은 포일 | 평균 24.87 µm, s=0.11 µm |
| 포일 표준 불확도 | 약 0.29 µm |
| 평균 반복성 표준 불확도 | 약 0.04 µm |
| 확인 단계 확장 불확도 | 약 0.58 µm |
| 실제 도장 부품 | 7개 위치 평균 22.8 µm, 위치 간 s=0.76 µm |
| 기재 물성 영향 | 해당 25 µm 조건에서 ±1.2 µm, 표준 불확도 약 0.69 µm |
| 부품 측정 합성 표준 불확도 | 약 0.81 µm |
| 부품 측정 확장 불확도 | 약 1.6 µm, k=2 |

각 수치의 URL은 위 Annex D이다. 계산으로 조정 전 잔차는 24.06−25.2=−1.14 µm, 조정 후 잔차는 24.87−25.2=−0.33 µm이다. 같은 포일로 조정과 확인을 한 사례이므로 독립 홀드아웃이 아니다. 7개 위치의 0.76 µm는 제품 공간 편차와 계측 영향이 섞일 수 있어 순수한 재접촉 반복성으로 쓰지 않는다. 10회의 개별 포일 원시값 및 각 위치의 대응 단면값: not found.

이 사례는 반복성을 낮게 모델링하더라도 기준 물성에 따른 편향 불확도가 남을 수 있음을 보여준다. 단순히 $1/\sqrt n$으로 전체 불확도를 감소시키는 구현을 피한다.

### 3.2 ISO 2178 Annex G: 실험실 간 비교 자료

[조건부] 12개 시험기관, 3개 제조사의 장비, 여러 철계 샘플을 사용한 비교가 Annex G에 공개되어 있다. nominal 12, 25, 125 µm 포일을 사용한 조정, 원래 기재/시편의 뒷면으로 조정하는 R 방식과 표준 강판을 사용한 S 방식이 비교된다. 첫 위치에서 3번, 추가 4개 위치에서 각 1번의 판독을 하는 프로토콜이다. Table G.2(인쇄 페이지 32–36의 Annex G)에 근거한 요약 범위는 다음과 같다.
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf

| 결과 분류 | 반복성 한계 r [µm] | 재현성 한계 R [µm] |
|---|---:|---:|
| 첫 동일 위치, R 방식, 세 포일 그룹 | 1.2–2.0 | 3.2–5.4 |
| 첫 동일 위치, S 방식, 세 포일 그룹 | 1.3–1.5 | 4.2–6.0 |
| 여러 위치 포함, R 방식 | 1.4–6.8 | 3.4–7.4 |
| 여러 위치 포함, S 방식 | 1.6–7.0 | 4.3–8.7 |

r과 R은 해당 시험 결과 정의와 조건에서의 두 결과 차이 한계이며 단일 판독의 표준편차가 아니다. 독립 정규 결과라는 추가 가정을 두고 r을 약 2.77로 나누면 첫 위치 시험 결과의 반복성 표준편차에 대응하는 값은 약 0.43–0.72 µm; R을 같은 방식으로 환산하면 약 1.15–2.17 µm이다. 이는 계산한 유효 범위이며 표준의 반복 결과 집계 프로토콜을 그대로 따라야 한다. 여러 위치의 수치에는 공간 변동도 들어갈 수 있다. 초기 탐색의 비교 범위일 뿐 단일 프로브의 $\sigma_{\rm repeat}$를 무조건 0.43–0.72 µm로 정하지 않는다. 샘플별 원시 반복값 및 독립 단면값의 전체 CSV: not found.

### 3.3 장비별 정량 사양: Fischer F20H / FW20H / D-F-ro

[조건부, 제조사 자료] Fischer 기술 데이터시트의 해당 프로브에 대한 정량 사양은 기준 조건(20 °C에서 조정 및 측정 등 문서 조건)에 한정된다. 문서 발행연도는 not found. 다음은 첫 페이지의 측정 범위, 정밀도 및 형상 영향 표에서 확인한 수치다.
https://content.ndtsupply.com/assets/Web-Categories/Coating-Thickness/Fischer/Separate-Probes/Fischer-DMP-Series/TDS_F20H_FW20H_D-F-ro_en.pdf

| 변수 | 공개 수치 | 해석 |
|---|---|---|
| 측정 범위 | 0–2500 µm | 특정 프로브 범위; 형상 등에 따른 추가 제한 있음 |
| 제조사 trueness | 0–100 µm에서 ≤1.5 µm; 100–1000 µm에서 ≤1.5% nominal; 1000–2500 µm에서 ≤3% nominal | 실제 오차의 정규분포 표준편차가 아님 |
| 제조사 repeatability precision | 0–100 µm에서 ≤0.3 µm; 100–2500 µm에서 ≤0.3% reading | 통계적 포함확률/자유도의 명확한 정의가 이번 공개 자료에서 확인되지 않음 |
| 기재 두께 영향, 기준 약 75 µm | 영향 없음(trueness 내) 기준 1.1±0.12 mm; 10% 영향 기준 0.6±0.03 mm | 임계값에 대한 자료; 보정 계수 자체가 아님 |
| 모서리 거리, 기준 약 75 µm | 영향 없음 기준 4.4±0.3 mm; 10% 영향 기준 1.4±0.12 mm | 거리 정의는 프로브 중심 기준 |
| 곡률, 기준 약 75 µm, 볼록 관련 표 | 영향 없음 기준 반경 80±6 mm; 10% 영향 기준 31±1 mm | 형상별 제한을 지켜야 함 |

데이터시트에는 다른 곡률 조건의 수치도 있으나 페이지 이미지 검증 실패로 형상 방향을 재확인하지 못하여 해당 수치의 오목/볼록 전이는 보류한다. 표의 ±는 문서가 지정한 임계값의 불확도이며 도막의 반복성 표준편차로 치환하지 않는다. 10%는 기준 도막 두께 대비 영향 크기이므로 75 µm 기준에서는 7.5 µm이다.

[제안, 계산 예] 영향을 무시할 수 있다고 기술된 경계에서 잔차를 0으로 근사하고 10% 경계까지 선형 변화시킨다면 크기의 할선 감도는 다음과 같다.

$$
|\beta_m|_{\rm sec}=\frac{7.5}{1.1-0.6}=15\ {\rm \mu m/mm},\quad
|\beta_e|_{\rm sec}=\frac{7.5}{4.4-1.4}=2.5\ {\rm \mu m/mm}.
$$

$$
|\beta_\kappa|_{\rm sec}=\frac{7.5}{1/31-1/80}\simeq380\ {\rm \mu m\cdot mm}.
$$

이는 데이터시트 두 경계로부터 산술적으로 만든 **가설적 국소 크기 감도**이다. 영점 근사, 단조성, 영향 부호, 두께별 감도 변화, 상호작용이 검증되지 않았다. 따라서 생산용 확정 계수로 등록하지 않고 독립 확인 실험을 설계하는 데만 사용한다. 실제로 측정된 연속 곡률/기재 두께 회귀계수와 공분산: not found. 원자료 URL은 위 Fischer 데이터시트이다.

### 3.4 다른 제조사와 비교 및 범위 설정

[조건부] DeFelsko PosiTector 6000의 F/N 계열 중 표준 범위 프로브에 제시되는 0–1500 µm, 0–50 µm에서 ±(1 µm+판독의 1%), 그보다 높은 범위에서 ±(2 µm+판독의 1%) 등은 모델 및 조건이 특정된 장비 정확도 사양이다. Elcometer 456 프로브 범위 표도 프로브에 따라 최소 곡률, 측정 범위 등이 달라진다. 서로 다른 제조사 사양을 평균하여 보편적인 계측 분산을 만드는 것은 금지한다. 정확도 사양을 확률 분포로 변환하려면 포함확률 또는 분포 가정을 명시해야 한다. 이를 이미 반영한 반복·편향 항과 중복 합산하지 않는다.
https://www.defelsko.com/positector-6000
https://www.elcometer.com/elcometer-456-coating-thickness-gauge-probe-range.html

### 3.5 거친 강재: ISO 19840 규칙과 모델 계수의 구분

[확립, 적용 조건부] ISO 19840:2012의 범위는 거친 강재 보호 도장에 관한 것이며 nominal dry-film thickness(NDFT)가 40 µm 이상인 조건을 대상으로 한다. 표준의 일반 조정 방식에서 Table 2에 제시된 프로필 등급별 보정값은 fine 10 µm, medium 25 µm, coarse 40 µm이다. 표면 프로필을 알 수 없고 무도장 시편이 없을 때의 25 µm 규칙도 조건부이다. 실제 거친 기준면을 이용한 Annex A 방식에서는 같은 보정량을 중복 차감하지 않는다.
https://www.iso.org/standard/59523.html
https://standards.iteh.ai/catalog/standards/iso/874e26f1-24fc-4898-b060-e8fab21bd1b5/iso-19840-2012
https://uscc.ua/uploads/page/images/normativnye%2520dokumenty/dstu/vigotovlennya-mk-mizhnarodna-gilka-standarty/114-dstu-iso-19840-2015-farbi-ta-laki-zahist-v-d-koroz-stalevih-konstrukc-j-zahisnimi-lakofarbovimi-sistemami.pdf (Table 2, Annex A)

$$
h_{\rm reported}=y-c_{\rm profile}.
$$

이 규칙은 정의된 강재 도막 측정량을 판정하기 위한 표준화된 보정이다. $c_{\rm profile}$ [µm]을 Ra/Rz에 대한 일반 물리적 기울기나 독립 정규 오차 표준편차로 쓰지 않는다. 자동차의 평활 박판, 금속 코팅, 미세패턴 및 얇은 막에 25 µm를 기본 차감하는 근거는 not found.

[확립, 해당 표준의 계약을 채택한 경우] ISO 19840 Clause 9의 판정은 검사영역 평균 ≥NDFT, 모든 개별 두께 ≥0.8 NDFT, $0.8\mathrm{NDFT}\le h_j<\mathrm{NDFT}$인 개별 값의 비율이 20% 미만, 그리고 지정 최대 두께 초과 없음이다. 분모는 해당 영역에서 얻은 개별 두께 측정 수이다. 표준 자체의 절차와 판정 불확도 취급을 지키며, 별도 guard band를 자동 중첩하지 않는다.
https://uscc.ua/uploads/page/images/normativnye%2520dokumenty/dstu/vigotovlennya-mk-mizhnarodna-gilka-standarty/114-dstu-iso-19840-2015-farbi-ta-laki-zahist-v-d-koroz-stalevih-konstrukc-j-zahisnimi-lakofarbovimi-sistemami.pdf (Clause 9)

### 3.6 적용 범위 및 실패 처리

| 영향 인자 | 근거 및 실패 시 대응 |
|---|---|
| 투자율/잔류 자화/가공 조직 | ISO 2178은 자성 기재 특성을 영향량으로 다룬다. 재료 변경 시 별도 쿠폰; 보편 계수 not found. https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf |
| 얇은 기재·다른 후면 재료 | 임계 두께가 프로브마다 달라진다. 최소 두께 및 후면 조건을 시험하고 범위 밖은 unsupported. https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf ; https://content.ndtsupply.com/assets/Web-Categories/Coating-Thickness/Fischer/Separate-Probes/Fischer-DMP-Series/TDS_F20H_FW20H_D-F-ro_en.pdf |
| 곡률/모서리 | 곡률·가장자리가 자기장에 영향을 주며 아주 작은 반경은 조정만으로 적절하지 않을 수 있다. 모양별 검증. https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf ; https://www.twi-global.com/media-and-events/insights/measuring-coating-thickness-over-complex-geometries |
| 조도 | 체계적·랜덤 영향, 위치 평균만으로 체계 편향이 사라진다고 볼 수 없음. https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf |
| 비정상 접촉 | 간극, 기울기, 접촉력 및 연성 도막 압입. 측정법 변경은 새 상태로 기록. 보편적인 압력·기울기 계수 not found. https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf |
| 온도·전자기 간섭 | 제조사 환경 범위와 조정 조건을 검사; 보편 온도 계수 not found. https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf |
| 전도성·자성 도막 또는 다층 도금 | ISO 2178/2360의 적용 조합을 넘어갈 수 있음. 별도 방식/층 분석법을 선택. https://committee.iso.org/standard/63004.html?browse=ics ; https://www.iso.org/standard/69943.html |
| 미경화 도막, 플라스틱 등 비도전성 기재 | 기본 전자기 모드로 측정 가능하다고 가정하지 않음. ISO 2808에서 다른 방식 선택. https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/15/71583.html |
| 형상 및 검사 기법 교호작용 | 독립 실험이 없으면 선형항을 단순 합산하지 않고 조건부 표를 채택. 일반화 계수 not found. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |

[논쟁/미확립] 아래 주장에는 채택 근거가 부족하다: 모든 조도에서 고정 차감량 적용, 보정 포일과 실제 거친 도막의 완전한 동등성, 제조사 정확도 한계=표준편차, 측정 횟수 증가=실제 품질 향상, 조정 후 잔차=0, 자력식과 와전류식의 보편적인 단일 파라미터. 표준이 각각 조건을 제한하고 있으므로 보편 주장으로 채택하지 않는다. 직접적인 상반 계수 실험을 동일 장비·조건에서 비교한 논쟁 자료는 not found.
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf
https://www.iso.org/standard/69943.html
https://www.iso.org/standard/59523.html
https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

## 4. (d) 공개 기준 포일, 표준판 및 단면 측정 자료

### 4.1 기준물질: 참조의 종류를 구분

| 자료 | 공개 수치/불확도 | 원자료 위치 및 제한 |
|---|---|---|
| ISO 2178 Annex D 포일 | 실제 25.2 µm, ±0.5 µm; u 약 0.29 µm | Annex D의 공개 예제, p.26–27; 실제 구매 가능한 해당 포일의 인증서/serial 및 개별 읽기 not found. https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf |
| DeFelsko Certified Shims | 제조사 인증 포일 허용 오차 ±2 µm, nominal 제품군은 페이지 표 참조 | 공개 제품/기준물질 페이지; 개별 serial 원시 교정 자료 not found. https://www.defelsko.com/coating-thickness-standards |
| Elcometer 990 Individual Precision Foils | 12.5, 25, 50, 75, 125 µm 등 nominal 선택지; 제조사 FAQ에서 라벨 실제값 정확도 ±1% 또는 ±0.5 µm 중 큰 값으로 설명 | 제품 표 및 FAQ; nominal 구매 허용차와 인증값의 불확도를 구분. serial별 원시 데이터 및 포함계수 not found. https://www.elcometer.com/en/coatings-inspection/industrial-finishing-inspection-products/dry-film-thickness/calibration/elcometer-990-individual-precision-foils.html ; https://www.elcometer.com/en/frequently-asked-questions-faq |
| NIST SRM 1359b | 금속 전착 도막 표준판의 인증값, 아래 별도 표 | 공개 sample certificate Table 1; 포일이 아니며 개별 구매/사용 시 동일 인증값을 가정하지 않음. https://tsapps.nist.gov/srmext/certificates/archives/1359b.pdf |

[확립] NIST SRM 1359b 공개 표본 인증서는 AISI 1010 강재 위 전착 구리/크롬 계열 두께 기준물질에 대한 자료다. 측정 소급성 및 인증 방법을 인증서에서 확인할 수 있다. 인증서는 표준판이지 유연한 포일이 아니다. Sample certificate Table 1, p.2에서 두께를 다음과 같이 읽을 수 있다.

| nominal [µm] | 표본 인증값 [µm] | 확장 불확도 U [µm], k=2 |
|---:|---:|---:|
| 48 | 49.78 | 0.75 |
| 140 | 136.1 | 2.0 |
| 505 | 471.4 | 4.7 |
| 800 | 784 | 7.8 |

출처: NIST SRM 1359b archived sample certificate, https://tsapps.nist.gov/srmext/certificates/archives/1359b.pdf . 표본 인증서의 수치는 모든 일련번호의 인증값이 아니다. 제품군은 단종/종료 이력이 있는 보관 자료이므로 신규 구매 가능하다고 가정하지 않는다. 인증에 자기식 측정이 사용되어 있으므로 완전히 독립된 자기식 센서 검증으로 과장하지 않는다. 개별 판독·단면 픽셀·공분산 전체 데이터: not found.

관련 원 연구: C.R. Beauchamp, R.S. Gates, J.R. Kelley, S.D. Leigh, 1999, NCSL Workshop & Symposium, “Overview of the Manufacture and Certification of Electrodeposited Coating Thickness Standard” (NIST 서지/공개 페이지).
https://www.nist.gov/publications/overview-manufacture-and-certification-electrodeposited-coating-thickness-standard

### 4.2 독립 단면 데이터 A: DAAAM 2018

[조건부, 원 연구] Mihaljević, Cajner, Markučić, Kožić (2018), Proceedings of the 29th DAAAM International Symposium, pp.341–346. 단면에서 얻은 도막 두께 자료가 공개 PDF Table 1에 실려 있다. 원문 Fig.4 및 Table 1(인쇄 p.343–344) 참조.
https://doi.org/10.2507/29th.daaam.proceedings.049
https://www.daaam.info/Downloads/Pdfs/proceedings/proceedings_2018/049.pdf

시편 M1의 영역별 단면 실측을 이용해 독립적인 두께의 공간 편차를 확인할 수 있다. 예를 들어 Table 1의 A 영역 단면 판독 65.13, 57.27, 71.88 µm의 평균은 64.76 µm, 표본 표준편차는 약 7.31 µm이다. B와 C 영역의 논문 평균은 각각 약 139.2, 195.07 µm이다. 이 수치들은 동일한 점의 자력식 재접촉 오차가 아니다.

| 확보된 항목 | 활용 가능성 |
|---|---|
| 개별 단면 두께 | 실제 두께 변화/공간 분산의 오프라인 테스트 |
| 같은 위치의 자력식 원시 판독과 쌍 | not found |
| 단면 현미경의 해당 판독별 교정·확장 불확도 | not found |
| 정비·교정 전후 타임라인 | not found |

논문 내 다른 표의 기재 두께 mm 값과 도막 µm 값을 섞지 않는다. 단면 표의 공간 분산만으로 프로브 편향을 학습하지 않는다.

### 4.3 독립 단면 데이터 B: 자동차 도료 다층 분석, Applied Optics 2016

[조건부, 원 연구] J. Dong, S. Lawman, Y. Zheng, B. Williams, S. Zhang, Y.-C. Shen (2016), “Non-destructive analysis of automotive paints with spectral domain optical coherence tomography,” Applied Optics, 55(13), 3695쪽 시작. 원문 Table 1에 OCT, 초음파, 광학 현미경 비교가 있다.
https://opg.optica.org/ao/abstract.cfm?uri=ao-55-13-3695
https://livrepository.liverpool.ac.uk/3004037/1/Non-destructive%20analysis%20of%20automotive%20paints%20with%20spectral%20domain%20optical%20coherence%20tomography_final.pdf

Table 1에서 선택한 clear coat 사례:

| 시편 | OCT 평균 [µm] | OCT 공간 SD [µm] | 광학 단면 [µm] | OCT−광학 [µm], 계산 |
|---|---:|---:|---:|---:|
| Black A | 99.8 | 1.33 | 103.3 | −3.5 |
| Black B | 72.3 | 1.58 | 74.4 | −2.1 |
| Onyx A | 44.6 | 1.81 | 45.5 | −0.9 |
| Onyx B | 85.5 | 1.46 | 87.9 | −2.4 |

동일 출처 Table 1의 선택 자료이다. 이 논문에는 base coat 비교도 있다. OCT의 축 방향 해상도 약 5.5 µm와 횡 방향 해상도 약 12.4 µm가 기술되어 있으나 해상도 자체는 측정 불확도와 동일하지 않다. OCT 공간 표준편차도 자력식 반복성으로 전환하지 않는다. 광학 단면의 위치별 확장 불확도 및 자기 유도 게이지 원시값: not found.

[활용] 다층 도막의 참조 자료 구조와 측정량별 오차 계산을 테스트하기 좋다. 자력식 또는 와전류식 총 도막 측정기의 실증 검증을 대체하지 않는다. 표의 결과를 이미 읽었으므로 현 보고서의 결과를 사전 블라인드 검증이라고 부르지 않는다.

### 4.4 직접적인 와전류 계열 게이지–SEM 비교: Surface & Coatings Technology 2024

[조건부, 원 연구] F. Careri, C. Sergi, P. Shashkov, R.H. Khan, M.M. Attallah (2024), Surface & Coatings Technology, 489, 131122. 레이저 분말 베드 용융으로 제작한 알루미늄계 기재의 plasma electrolytic oxidation(PEO) 도막 연구. 거친/as-built 및 표면 준비 조건 비교가 있으며 실험방법에 Elcometer 456이 등장하고, Fig.3은 SEM 단면, Fig.4(a)는 게이지/SEM 두께 비교 자료를 제공한다.
https://doi.org/10.1016/j.surfcoat.2024.131122
https://pure-oai.bham.ac.uk/ws/portalfiles/portal/235951334/1-s2.0-S0257897224007539-main.pdf

이 자료는 이번 조사에서 찾은 **형상·조도 조건이 다른 비철 기재와 비파괴 게이지/단면 비교**의 유용한 후보이다. 유기 자동차 도료가 아닌 산화물계 PEO 코팅이며, 프로브·기재 조합에 따라 다른 응답을 기대해야 한다. 정확한 그림 좌표, 동일 위치 쌍별 raw CSV, 프로브 serial, 완전한 게이지 및 SEM 불확도 예산은 not found. PDF 이미지 확인이 실패했으므로 그림에서 숫자를 추정해 표로 만들지 않았다. 차후 그림 수치화는 원본 확인, 좌표 오차 기록 및 저자 원데이터 요청을 거쳐야 한다. 지금 단계에서 유기 도막용 계수 추정에 사용하지 않는다.

### 4.5 시간 이력과 독립 단면 비교: 열용사 연구

[조건부, 원 연구] J. Hudomalj, H. Fallahi Sichani, M. Weiss, S. Nabavi, K. Wegener (온라인 2022, 인쇄 2023), Journal of Thermal Spray Technology, 32, 673–680.
https://link.springer.com/article/10.1007/s11666-022-01508-8

연구는 6/10/14/18층 증착 조건을 포함한 16개 시험, 증착 전후 반복 측정 및 2층마다 약 5초 중단하는 두께 확인 이력을 사용한다. 절단면의 광학 현미경 측정과 비교한 Fig.4, 층별 증가 이력 Fig.5가 공개되어 있다. Fig.5 관련 약 6 µm 수준의 불확도 기술은 해당 측정 구성 및 결과에 한정되며 일반적인 DFT 게이지 조도 보정 상수가 아니다. 3명의 측정자, 이미지 및 반복 위치에 대한 평가도 서술된다.

이 방식은 생산 중 계측을 위해 공정을 중단하고, 이후 독립 단면을 사용하는 개입 이력의 설계 참고 자료이다. 측정 방식은 본 보고서의 자기 유도/진폭 감응 와전류와 다르므로 프로브 오차를 전이하지 않는다. 각 중단의 자원점유 원시 로그 및 모든 동일 위치 원시값: not found.

### 4.6 데이터 라이브러리 등급과 미확보 항목

| 자료 | 가능한 검증 | 불가능한 검증 |
|---|---|---|
| ISO Annex D | 인증 포일 오차 전파, 조정 전후 편향 산술 | 실제 부품의 독립 단면 검증 |
| ISO Annex G | 반복성/재현성 및 위치 혼합 확인 | 개별 센서 일련번호의 분포 식별 |
| NIST SRM sample | 인증값/포함계수 단위 및 불확도 계산 | 실제 개별 제품 인증값 대체, 완전히 독립된 단면 참값 |
| DAAAM 2018 Table 1 | 단면 공간 편차, 참조 데이터 스키마 | paired 자력식 계수 |
| Dong et al. 2016 Table 1 | 다른 광학 방식의 층별 오차 비교 및 테스트 | 자기식 총 DFT의 검증 |
| Careri et al. 2024 Fig.3–4 | 비철 기재 조건별 게이지/단면 비교 후보 | 그림 수치 미확보, 유기 도료 전이 |
| Hudomalj et al. 2023 Fig.4–5 | 시간 이력과 단면 비교의 실험 설계 | 자기식/와전류 계수 전이, 실제 정비 자원 로그 |

근거 URL:
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf
https://tsapps.nist.gov/srmext/certificates/archives/1359b.pdf
https://www.daaam.info/Downloads/Pdfs/proceedings/proceedings_2018/049.pdf
https://livrepository.liverpool.ac.uk/3004037/1/Non-destructive%20analysis%20of%20automotive%20paints%20with%20spectral%20domain%20optical%20coherence%20tomography_final.pdf
https://doi.org/10.1016/j.surfcoat.2024.131122
https://link.springer.com/article/10.1007/s11666-022-01508-8

필요하지만 미확보: 정확히 동일한 생산 부품 위치에서 포일 인증값, 도장 전 기재 물성/형상, 재접촉 원시값, 검사 계획 변경, 정비 전후 시각, 동일 위치 독립 단면 및 참조 불확도를 모두 담은 공개 데이터셋 — not found. 장비별 전체 회귀계수·측정 조건·상관행렬 — not found. 공장별 생산 검사/정비 소요시간의 일반화 가능한 데이터 — not found. 따라서 현재 연구를 완성된 외부 검증으로 분류하지 않는다.

## 5. (e) 사전 등록 홀드아웃 검증 계약

### 5.1 목적과 가정

[제안] 실제 사용 장비의 철강용 전자식 프로브, 동일 제조법의 건조 도막을 사용한 현장 시험을 우선 실시한다. 비철 모드는 별도 계약을 만든다. 목표는 (i) 기재/형상 조건부 편향을 제거한 뒤 독립 단면 두께를 얼마나 정확히 예측하는가, (ii) 조정 및 검사 계획 변경이 실제 두께 변화 없이 관측값과 품질 판정을 바꿀 수 있는가, (iii) 정비가 자원용량에 어떤 영향을 주는가이다.

공개 논문을 이미 읽었으므로 공개 수치를 진정한 미열람 홀드아웃으로 주장하지 않는다. 공개 Table 1 등은 회귀 테스트 fixture에 쓰고, 아래 신규 독립 측정의 결과를 가린다. 전체 입력 이력과 실제 독립 참값이 연결된 공개 홀드아웃: not found.

아래 수치와 시간은 **실험 계약의 가상 설계 선택**이다. 문헌에서 정해진 공장 설정이나 범용 수치가 아니다. 실제 공장 사양 및 위험 비용에 맞추어 결과를 보기 전에 서명한다. 설계의 근거는 NIST gauge study 설계, GUM 및 JCGM 106이다.
https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc431.htm
https://www.bipm.org/en/doi/10.59161/jcgm100-2008e
https://www.bipm.org/en/doi/10.59161/jcgm106-2012

### 5.2 분할 및 입력 이력

- 학습 lot A 및 다른 별도 lot에서 기준 조건·편향표·반복성을 추정한다. 홀드아웃 lot B의 모든 도막 단면은 동결 전 접근 금지. 같은 부품의 다른 위치를 학습/시험에 무작위로 나누지 않는다.
- 기준 포일 실제 인증값으로 영점 및 여러 두께를 조정하되 중간 포일은 확인용으로 분리한다. 제안 nominal 50/125 µm 학습, 75 µm 확인 포일. 실제 인증값과 온도·serial을 입력 파일에 기록한다.
- lot B에서 평탄부와 곡률부가 있는 부품 20개, 부품당 사전 지정 위치 3개, 각 위치에서 운영자별 3회 재접촉을 예시 계획으로 둔다. 2명 운영자 순서를 무작위화한다. 곡률/모서리/두께는 해당 프로브 envelope 안에 있어야 한다. 표본 수는 파일럿 분산과 판정 정밀도로 조정하되 test 결과는 열지 않는다.
- 도막 단면 판독자는 게이지의 표시, 보정값, 합격/불합격을 모르게 한다. 단면은 게이지 측정이 끝난 뒤 절단하고 원본 위치를 대응시킨다. 위치 대응이 실패한 측정은 원인 및 사전 제외 규칙을 기록하며 편의적인 결과 삭제를 금지한다.

| 입력 이벤트 순서 | 모델에 입력되는 정보 | 숨겨진 결과 |
|---|---|---|
| E0: 학습 기준 및 기재 | probe serial, mode, 무도장 평탄/곡면 쿠폰, 기재 m, e, 곡률, 조도, 온도, 포일 인증값 | lot B의 도막 단면 전부 |
| E1: 계수 적합·동결 | 학습 재접촉값, 학습 독립 단면, 편향표/오차모델, 검사 판정과 사전 허용치 | lot B의 게이지 원시 결과 및 단면 |
| E2: 독립 확인 포일 | 다른 75 µm 포일의 인증값, 날짜 및 조건; 예측 게이지 값 생성 | 확인 포일의 실제 판독은 예측 저장 후 공개 |
| E3: lot B 검사 | 위치, 기재, 온도, raw y; 동결 역모델이 $\hat H$와 $U$ 계산 | 동일 위치 z 및 단면 불확도 |
| E4: 계측기 정비/조정 | 정비 시작·종료, 교체 여부, 기준 확인/조정 잔차, 변경된 게이지 상태; 부품은 그대로 | 정비 후 게이지 원시 결과는 예측 후 공개 |
| E5: 같은 부품 재검 | 동일 위치·기법, 정비 후 raw y, 검사 계획 변경 여부 | 단면 참값 |
| E6: 파괴 단면 및 공개 | 좌표·절단·스케일 교정·독립 단면, 제외 사유 | 없음; 동결 결과에 대해 평가 |

E0–E6의 타임스탬프는 실제 실험에서 관측한다. 예시 이산 모델의 $\Delta t=30$ s는 구현 테스트 가정이며 해당 실험의 실제 장비 소요시간을 뜻하지 않는다. 이벤트는 한 틱보다 길 수 있다. 반복 측정의 실제 시간 이력과 정비 지속시간을 기록한다. 정비 중 물리적 도막 변화가 발생하지 않았는지 온도·보관·경화 상태를 관리하고, 동일 부품의 불변성이 의심되면 별도 대조군을 둔다.

### 5.3 사전에 동결할 관측량·오차 및 허용치

| 시험 | 예측 | 관측 및 오차 | 분모 |
|---|---|---|---|
| 독립 포일 전방 검증 | $\hat y_f$ [µm], 인증 f 및 동결 계측모델로 계산 | $\bar y_f-\hat y_f$ [µm] | 확인 포일 및 조건별 유효 측정 |
| 생산 단면 역검증 | $\hat H_{ij}$ [µm] | $e_{ij}=\hat H_{ij}-z_{ij}$ [µm] | 위치 일치한 독립 단면 수 N |
| 반복성 예측 | 동일 위치 분산 $\hat\sigma_r^2$ [µm²] | 실측 pooled $s_r^2$ [µm²] 및 그 비율 | 해당 그룹의 반복 자유도 |
| 정비 개입 | $\widehat{\Delta y}$ [µm] | $(\bar y_{\rm after}-\bar y_{\rm before})-\widehat{\Delta y}$ [µm] | 같은 부품·위치의 전후 쌍 |
| 참값 불변성 | 같은 보존된 부품 H | 독립 단면 및 무정비 대조의 확인; 파괴 전후 같은 위치를 두 번 파괴할 수 없으므로 대조 설계 필요 | 대응 대조 및 보존 부품 |
| 시간 | 검사/정비별 자원 점유 [s] | 실제 기록−예측 [s] | 유효 사건 수 |

다음 지표를 출력한다.

$$
\mathrm{Bias}=\frac{1}{N}\sum_{i=1}^N e_i,\quad
\mathrm{MAE}=\frac{1}{N}\sum_{i=1}^N|e_i|,\quad
\mathrm{RMSE}=\sqrt{\frac{1}{N}\sum_{i=1}^N e_i^2}.
$$

세 지표는 µm. 개별 위치 오차가 동일 부품에 묶이므로 신뢰구간은 부품 또는 lot 단위 군집 부트스트랩이나 적절한 계층 모델로 산출한다. 예측구간 포함률은 $\sum_i 1\{z_i\in I_i\}/N$로 계산한다. 구간 $I_i$는 단면 참조 오차도 고려한 관측값 z에 대한 예측구간이어야 한다. 동일 기준 공유 시 공분산 포함.

$$
u^2(e_i)=u^2(\hat H_i)+u^2(z_i)-2\operatorname{Cov}(\hat H_i,z_i).
$$

서로 독립이라고 입증된 경우에만 공분산을 0으로 둔다. 기준 측정이 부정확하다고 모델 허용치 자체를 늘리지 말고 시험 불충분으로 처리할 수 있다. 근거: GUM, JCGM 106 및 NIST 계측 연구.
https://www.bipm.org/en/doi/10.59161/jcgm100-2008e
https://www.bipm.org/en/doi/10.59161/jcgm106-2012
https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

**사전 허용치 선택 예시(가상 계약)**: 제품 규격을 [80,120] µm로 가정해 폭 W=40 µm를 얻는다. 계약 전에 허용되는 모델 RMSE를 W/8=5 µm, 절대 체계 편향을 W/20=2 µm, 참조 측정 확장 불확도 목표를 2 µm 이하로 선택한다. 이 값은 산업 표준의 요구가 아니다. 시험 결과에 상관없이 고정한다. 계약을 채택하면 다음으로 판정한다.

1. 단면 검증 RMSE의 부품 군집 기반 단측 95% 상한 ≤5 µm.
2. Bias의 사전 지정 95% 신뢰구간 전체가 [−2,+2] µm 안에 위치.
3. 사전에 지정한 포일 확인 한계 및 참조 불확도 조건 충족. 반복성 및 예측구간 포함률은 보고하고, 표본 크기 기반의 별도 합격 기준을 결과 열람 전 지정한다.
4. 곡률/기재 등 필수 하위군에서 out_of_envelope 결과를 숨기지 않음. 하위군의 관측량이 부족하면 그 범위의 검증은 미완료.
5. 정비 전후 관측 변화 예측의 오차와 정비 지속시간을 별도로 평가. 경제성 평가와 센서 정확도 평가를 분리.

합격·보류·실패 중 보류는 데이터가 부족하거나 참조 불확도가 계약을 충족하지 못한 경우다. 결과를 열어본 뒤 허용치를 완화하여 같은 판을 합격 처리하지 않는다. 공장 사양·위험 기반 허용치 선정 방법의 근거는 JCGM 106이며 W/8, W/20 등의 숫자는 본 연구가 제안한 값으로 실증 근거는 not found.
https://www.bipm.org/en/doi/10.59161/jcgm106-2012

### 5.4 공개 수치에 대한 재현 테스트와 순수 합성 테스트

공개 ISO 2178 Annex D를 재현하는 회귀 테스트는 f=25.2 µm, 조정 전후 평균 24.06 및 24.87 µm를 넣었을 때 −1.14, −0.33 µm의 잔차가 나오는지 확인한다. 반복 10회에서 s=0.11 µm를 적용하면 평균의 반복성 표준 불확도는 $0.11/\sqrt{10}\simeq0.035$ µm, 포일 허용 한계 ±0.5 µm를 직사각형으로 처리하면 약 0.289 µm이다. 독립이라는 가정 아래 $2\sqrt{0.035^2+0.289^2}\simeq0.58$ µm로 표준 예와 맞는다. 이것은 불확도 산술 테스트이지 새로운 데이터에 대한 정확도 검증은 아니다.
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf (Annex D)

합성 상태 전이 단위 테스트(모든 입력은 가상, 물리 검증 아님):

| tick | 실제 H [µm] | b [µm] | B [µm] | g | 반복 오차 [µm] | 예상 y [µm] |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 100 | 4 | 3 | 0 | 0 | 107 |
| 1: 조정 후 재측정 | 100 | 0.5 | 3 | 0 | 0 | 103.5 |
| 2: 다른 위치 | 95 | 0.5 | 3 | 0 | 0 | 98.5 |

표시 분해능이 위 숫자를 표현한다고 가정한다. 조정만으로 100 µm 실제 두께가 바뀌지 않아야 한다. 위치 변경에 의한 실제 5 µm 차이와 영점 조정에 의한 3.5 µm 표시 차이가 서로 구분되어야 한다. 기준 포일에 대한 역모형으로 편향이 완벽하게 알려진 경우 100/100/95 µm를 복원한다. 실물과 맞는다는 증거가 아니라 구현 식별성·상태 변경의 테스트다. 설계 구조 근거:
https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc45.htm
https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

## 6. 생산 이산시간 엔진과 검사·정비 연결

### 6.1 데이터 계약과 소유권

[제안] 실제 공정 상태를 part_quality, 관측을 measurement, 기준값을 reference, 조정을 calibration_event, 샘플링을 inspection_plan, 점유를 resource_event로 분리한다.

| 테이블/레코드 | 주요 필드 | 소유권 |
|---|---|---|
| part_quality | part_id, lot_id, process_time, face/spot_id, true_dft, true_material, coat_state | 물리·공정 모듈; 실제 시스템에서는 참값 미관측을 허용 |
| substrate_geometry | material_id, measured_m, curvature_1/2, edge_distance, roughness_method, Ra/Rz, surface_temp | CAD/실측 입력 |
| gauge_state | serial, method, probe, b, g, calibration_version, health, valid_domain | 계측 모듈 |
| reference | foil_id/coupon_id/section_id, certificate_url, actual_value, u/U/k, location, provenance | 독립 참조 모듈 |
| measurement | timestamp, operator, part/spot/repeat, raw_y, corrected_y, u, mode, conditions, flags | 관측 모듈 |
| inspection_plan | version, location_rule, sample_probability, repeat_count, decision_rule | 검사 정책 |
| intervention | id, label, target, start/end, before/after state, expected observable, control_id | 사건 관리자 |
| resource_event | resource_id, start/end, reserved_duration, overlap, queue, reason | 자원 스케줄러 |
| validation | frozen_model_hash, split, prior_tolerance, predictions, reference_release, residuals, verdict | 독립 검증 관리자 |

제안의 계측 및 추적성 근거: ISO 2178, ISO 19840 Clause 10, NIST Gauge R&R, JCGM GUM.
https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf
https://www.iso.org/standard/59523.html
https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm
https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

### 6.2 개입 라벨과 인과적 효과

[제안] 다음 사건은 동일한 조치로 합치지 않는다.

| 라벨 | 바뀌는 상태 | 바뀌지 않아야 할 상태(다른 원인 없는 가정) |
|---|---|---|
| gauge.verify | 확인 결과, 적격/부적격 상태 | 제품 H, b/g 자체 |
| gauge.adjust | b/g, 보정표 version, 불확도 상태 | 보존된 부품 H |
| gauge.replace | 장비/프로브별 계수와 반복성 상태 | 보존된 부품 H |
| inspection.plan_change | 검사 위치, 반복 수, 샘플링·판정 룰 | 생산 공정 자체의 H |
| process.maintenance | 공정 장비의 상태, 이후 생산되는 H | 이미 생산 완료된 부품 H |
| process.recipe_change | 이후 실제 공정 입력 및 H | 과거 원시 계측 기록 |
| section.reference | 독립 관측 z, 파괴검사로 인한 샘플 소모 | 이전 원시 계측 기록 |

검사가 후속 재작업을 유발하면 inspection.plan_change에서 H를 직접 변경하지 않고 rework 사건을 연결한다. 공정 정비는 계측기 정비와 분리한다. 근거: ASTM D7091의 교정/확인/조정 구분, NIST 측정 시스템 편향 분석. 자원 및 인과 상태 구조는 본 보고서 제안이다.
https://store.astm.org/d7091-22.html
https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc45.htm

### 6.3 시간 및 용량

[제안] 자원 r의 정비 시작과 종료가 $s_j,e_j$ [s]이면 사건 지속시간 $D_j=e_j-s_j$ [s]. 틱만 사용하는 단순 엔진에서는 $n_j=\lceil D_j/\Delta t\rceil$개 틱을 자원 예약한다. 더 정확한 방식은 실제 사건 시간과 각 틱의 중첩 길이를 이용한다.

$$
\tau_{r,k}=\left|[k\Delta t,(k+1)\Delta t)\cap
\bigcup_{j\in M_r}[s_j,e_j)\right|,\qquad
T_{{\rm maint},r}=\sum_k\tau_{r,k}.
$$

$M_r$는 자원 r을 점유한 정비 사건 집합, $|\cdot|$는 시간 구간 길이 [s], $T$ [s]. 겹치는 정비를 합집합으로 집계해 같은 자원의 시간을 중복 계상하지 않는다. 계획 가용시간 $T_{\rm plan,r}$ [s]에 대한 정비 점유율 $A_{\rm maint}=T_{\rm maint,r}/T_{\rm plan,r}$, 분모가 0이면 undefined. 정비가 생산과 같은 자원을 독점하는 경우에만 가용 생산 용량을 감소시킨다. 독립 검사 장비나 별도 운영자가 정비 중이면 병목과 버퍼를 통해서만 생산에 영향이 전달될 수 있으므로 일률적으로 라인 전체를 중단시키지 않는다.

예를 들어 nominal 자원 처리율 $\lambda_r$ [부품/s], 틱 가용 시간이 $\Delta t-\tau_{r,k}$이면 유체 근사 처리 가능량은 $\lambda_r(\Delta t-\tau_{r,k})$ [부품]이다. 실제 이산 엔진은 공정 중단·재시작 규칙과 정수 부품 완성 이벤트를 따른다. 검사 점유와 공정 정비 점유를 같은 자원에 중복 예약하지 않는다.

정비시간과 검사시간의 보편 공개 계수: not found. 현장 스톱워치 또는 설비 로그에서 측정한다. 생산 중 계측 중단 이력을 실제 실험에 기록한 참고 연구는 Hudomalj et al.이지만 약 5초라는 해당 장비의 측정 중단시간을 생산 공장 정비시간으로 복사하지 않는다.
https://link.springer.com/article/10.1007/s11666-022-01508-8

### 6.4 검사 계획 평가 및 독립 품질 KPI

[제안] 공정 규격 LSL/USL [µm] 및 제품의 실제 판정 단위를 동결한다. 시뮬레이터에서는 실제 부품 상태 H로 참 합부 G, 검사로 관측 합부 D를 정의한다. 실험에서는 독립 참조 z 및 불확도로 G를 평가하되 기준 근처의 불확정 사례는 따로 분류한다.

$$
\mathrm{TrueYield}=\frac{\#(G=\mathrm{pass})}{N_{\rm produced}},\quad
\mathrm{ObservedPass}=\frac{\#(D=\mathrm{pass})}{N_{\rm inspected}},
$$

$$
\mathrm{FAR}=\frac{\#(D=\mathrm{pass},G=\mathrm{fail})}{\#(G=\mathrm{fail},\mathrm{paired})},\qquad
\mathrm{FRR}=\frac{\#(D=\mathrm{fail},G=\mathrm{pass})}{\#(G=\mathrm{pass},\mathrm{paired})}.
$$

$N_{\rm produced}$는 대상 기간 생산 완료 부품 수, $N_{\rm inspected}$는 검사 판정이 있는 부품 수, paired는 독립 참조와 검사 판정이 대응된 부품 또는 사전 정의 영역. 분모를 반드시 기록하고 0인 경우 undefined. 검사를 못한 부품, 참조 불확정, 결측, 재검, 스크랩을 포함한 전체 흐름을 공개한다. 검사 표본의 선택 확률이 균일하지 않으면 관측 합격률을 전체 공정 합격률로 취급하지 않는다.

일반적인 두께 상·하한 계약에 보수적 판정의 예로 $[\hat H-U,\hat H+U]\subseteq [LSL,USL]$일 때 pass, 명확히 범위를 벗어나면 fail, 나머지는 review로 둘 수 있다. 이는 guard band 정책의 예시이며 고객 위험 계약과 적용 표준을 먼저 확인한다. ISO 19840 Clause 9와 같은 별도 표준의 판정법을 자동 덮어쓰지 않는다.
https://www.bipm.org/en/doi/10.59161/jcgm106-2012
https://www.iso.org/standard/59523.html

정비/검사 정책 A와 B를 비교할 때 [제안] 실제 공정 난수와 관측 난수를 분리하고 부품 ID·위치·반복 ID로 재현 가능한 난수 스트림을 구성한다. 동일한 공정 상태에 대해 관측 정책만 바뀐 경우 실제 H가 같아야 한다. 공정 정비 개입은 후속 물리 상태를 변화시킬 수 있다. 각 팔의 산출량, 참 품질, 검사 오류, 검사/정비 시간, 큐 대기와 경제성을 따로 보고한다. 물리 정확도를 개선하지 않은 정책도 검사 오판을 줄일 수 있고, 반대로 검사 합격률만 높이는 정책은 실제 품질을 개선했다는 근거가 아니다. 이 비교 설계는 본 연구 제안이며 실제 공장 효과값: not found.

## 7. 구현 순서 및 판정

[제안] 우선순위는 아래와 같다.

- P0: 실제 두께·원시 판독·기재 조건·보정 이력을 분리하고 단위, 위치, 프로브 유형 및 불확도 메타데이터를 저장한다. 적용 표준과 계측 기법을 명시한다.
- P1: ISO Annex D 산술 테스트 및 합성 사건 상태 전이를 구현한다. 숫자를 하드코딩한 성공 사례를 외부 검증으로 간주하지 않는다.
- P2: 실제 사용 장비의 대표 무도장 기재/포일 실험으로 편향표를 식별하고, 반복성 및 재현성을 교차 설계로 측정한다. 기준 포일과 홀드아웃 포일은 분리한다.
- P3: 생산 부품 위치를 표시하고 독립 단면의 참조 불확도 예산을 확보한다. 사전 계약에 따라 lot B를 평가한다.
- P4: 정비·검사 계획 변경의 자원 점유와 관측 변화, 실제 제품 품질을 별도로 평가한다. 새로운 기재/프로브/형상은 별도 검증 전까지 미지원 상태로 처리한다.

검증 성숙도 판정: **구조 제안 및 부분 문헌 수치 확보 / 실제 생산 부품 정확도 미검증**. 실제 계수 식별, 독립 시험, 정비 시간 실측이 완료되기 전에는 validated physical model로 등록하지 않는다. 소프트웨어 상태전이 테스트 통과와 공장 물리적 정확도 검증을 별도 칸으로 유지한다.

한계 및 본 연구의 임의 선택: 금속 기재의 건조 유기 도막을 우선 대상으로 좁혔다. 특정 장비의 불확도·조도·형상 계수는 다른 장비로 이식하지 않았다. 홀드아웃의 [80,120] µm 사양, 20개 부품, 3개 위치, 3회 반복, 2명 운영자, RMSE 5 µm 및 편향 2 µm는 예시 계약이며 사용자가 확정한 값이 아니다. 일부 표준의 정식 전문 확인과 PDF 그림 시각 확인에 제한이 있었다. 공개 논문 그림의 정확한 원시 데이터와 전체 위치 대응 데이터, 정비 시간은 not found. 실제 실험을 수행하지 않았으며 홀드아웃 성능 수치는 만들지 않았다.

## 8. 권고–출처 URL 매핑 (최종)

| 권고 ID | 권고 및 채택 조건 | 근거 자료 및 전체 URL |
|---|---|---|
| T106-R01 | Fe/NFe 별도 계측 모델, 코팅·기재 조합 확인 | ISO 2178:2016 https://committee.iso.org/standard/63004.html?browse=ics ; ISO 2360:2017 https://www.iso.org/standard/69943.html ; ISO 2808:2019 https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/15/71583.html |
| T106-R02 | 실제 H, 관측 y, 독립 z 및 불확도 분리 | ISO 2178 Annex E https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf ; JCGM 100:2008 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; NIST https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| T106-R03 | 기재·곡률·조도·모서리 편향표, envelope 검사 | ISO 2178 Annex C https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf ; Fischer 기술자료 https://content.ndtsupply.com/assets/Web-Categories/Coating-Thickness/Fischer/Separate-Probes/Fischer-DMP-Series/TDS_F20H_FW20H_D-F-ro_en.pdf ; TWI https://www.twi-global.com/media-and-events/insights/measuring-coating-thickness-over-complex-geometries |
| T106-R04 | 교정·확인·조정 분리, 실제 인증 포일값, 독립 포일 유지 | ASTM D7091-22 https://store.astm.org/d7091-22.html ; DeFelsko https://www.defelsko.com/coating-thickness-standards ; Elcometer https://www.elcometer.com/en/coatings-inspection/industrial-finishing-inspection-products/dry-film-thickness/calibration/elcometer-990-individual-precision-foils.html |
| T106-R05 | 동일 위치 반복, 위치·운영자·일자 교차 연구 | NIST https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc431.htm ; ISO 2178 Annex D/G https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf |
| T106-R06 | GUM 공분산 포함 불확도, 공유 오차의 중복 계상 금지 | JCGM 100:2008 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; ISO 2178 Annex E https://www.normsplash.com/FreeDownload/129962253/ISO-2178-2016-en.pdf |
| T106-R07 | 조도 10/25/40 µm 차감은 ISO 19840 적용 조건에 한정; 중복 차감 금지 | ISO 19840:2012 https://www.iso.org/standard/59523.html ; https://standards.iteh.ai/catalog/standards/iso/874e26f1-24fc-4898-b060-e8fab21bd1b5/iso-19840-2012 ; ISO 8503-1 https://www.iso.org/standard/51979.html |
| T106-R08 | 장비 정확도·반복성·형상 임계값을 구분, 보편 계수 금지 | Fischer https://content.ndtsupply.com/assets/Web-Categories/Coating-Thickness/Fischer/Separate-Probes/Fischer-DMP-Series/TDS_F20H_FW20H_D-F-ro_en.pdf ; DeFelsko https://www.defelsko.com/positector-6000 ; Elcometer https://www.elcometer.com/elcometer-456-coating-thickness-gauge-probe-range.html |
| T106-R09 | NIST 인증 표준판과 포일 데이터 분리, serial·U·k 추적 | NIST SRM 1359b https://tsapps.nist.gov/srmext/certificates/archives/1359b.pdf ; Beauchamp et al. 1999 NCSL https://www.nist.gov/publications/overview-manufacture-and-certification-electrodeposited-coating-thickness-standard |
| T106-R10 | 단면 참값의 절단 방향·교정 스케일·위치 일치 및 불확도 측정 | ASTM D4138-07a(2022) https://store.astm.org/d4138-07ar22.html ; ISO 1463:2021 https://www.iso.org/standard/78374.html |
| T106-R11 | 공개 단면 Table 1을 데이터 구조 및 산술 재현에 사용, 자기식 성능 검증으로 전이 금지 | Mihaljević et al. 2018, DAAAM https://doi.org/10.2507/29th.daaam.proceedings.049 ; https://www.daaam.info/Downloads/Pdfs/proceedings/proceedings_2018/049.pdf ; Dong et al. 2016, Applied Optics https://opg.optica.org/ao/abstract.cfm?uri=ao-55-13-3695 ; https://livrepository.liverpool.ac.uk/3004037/1/Non-destructive%20analysis%20of%20automotive%20paints%20with%20spectral%20domain%20optical%20coherence%20tomography_final.pdf |
| T106-R12 | 비철 거친 기재의 게이지–SEM 비교는 별도 후보; 그림 정확값 및 독립 불확도 확보 후 사용 | Careri et al. 2024, Surface & Coatings Technology https://doi.org/10.1016/j.surfcoat.2024.131122 ; https://pure-oai.bham.ac.uk/ws/portalfiles/portal/235951334/1-s2.0-S0257897224007539-main.pdf |
| T106-R13 | 생산 중 검사·중단 이력과 독립 단면 연결, 장비별 실측 시간 사용 | Hudomalj et al. 2023, Journal of Thermal Spray Technology https://link.springer.com/article/10.1007/s11666-022-01508-8 ; 보편 정비시간 not found |
| T106-R14 | 부품/lot 기준 홀드아웃, 계수·허용치 사전 동결, 독립 참조 오차 예산 | NIST https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc431.htm ; JCGM 100:2008 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; JCGM 106:2012 https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; 제안한 수치의 보편 규정 not found |
| T106-R15 | 실제 품질, 검사 오판, 정비 자원 점유 및 경제성 분리; 검사/조정/공정 정비 개입 라벨 | ASTM D7091 https://store.astm.org/d7091-22.html ; NIST https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc45.htm ; JCGM 106 https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; 시간·자원 원장 및 인과 상태전이는 연구 제안, 실제 생산 paired 데이터 not found |
