---
id: T104-webgpt-critic
question_id: T104
domain: quality-metrology-maintenance
source: webgpt-critic
title: 비접촉 외경 측정의 정렬·형상 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LENGTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T104 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 레이저 마이크로미터의 보고 직경: 무엇을 잘못 측정하고, 무엇을 원리상 측정할 수 없는가

조사일: 2026-11-29 (KST). 조사 관점: 반대 증거, 무효 결과, 재현성 한계, 숨은 가정, 적용 범위의 반례. 딥리서치 미사용.

## 0. 판정 요약 및 선행 조사와의 차이

선행 일반 조사본을 GitHub master에서 읽었다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T104/webgpt.md (blob SHA 0db95e1f68552a0f64bda51c9dcf49567785adc5). 원형·타원형 투영 폭, 선형 교정, 위치 오차, 집계, 표준 핀 및 정비 개입의 일반적인 설명은 반복하지 않는다. 이번 보고서는 그러한 모델이 정상적으로 실행되고 작은 잔차를 내더라도 무엇이 틀릴 수 있는지에 집중한다.

**핵심 반론: 측정기의 정확도와 제품 품질에 대한 관측 가능성은 별개의 문제다.** 임의 단면의 모든 방향에서 정확한 투영 폭을 얻어도 홀수 로브나 내부 결함이 식별되지 않을 수 있다. 이는 장비 교정으로 해결할 수 없는 구조적 정보 손실이다. EURAMET IND62 TIM의 Hemming·Widmaier 가이드 §3.1.1, 그림 7의 Reuleaux 삼각형 반례 및 아래 독립 수학적 유도에 근거한다. https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf

또한 동일한 선재에서 진동 조건을 바꾸면 실제 형상이 바뀌었다는 증거 없이 보고 직경이 달라질 수 있다. 반대로 표본화·평균·센서 방향을 바꾸면 진짜 타원도가 사라져 보일 수 있다. Shi, Xing, Wolbarsht의 회절 CCD 실험 및 아래 계산 반례 참조. https://doi.org/10.1364/AO.32.002304 ; https://opg.optica.org/ao/abstract.cfm?uri=ao-32-13-2304

| 실패 종류 | 판정 | 이번 조사에서 추가한 근거 |
|---|---|---|
| 완벽한 폭 측정인데 비원형 제품을 구별 못 함 | 확립된 비식별성 | EURAMET의 홀수 로브 반례 및 지지함수 증명. https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf |
| 실제로 일정한 직경인데 센서가 변동을 보고함 | 특정 광학계에서 실험 관측 | 진동 회절 CCD 실험 Tables 3–4. https://doi.org/10.1364/AO.32.002304 |
| 논문이 잘 맞는다고 주장하지만 고주파의 표에 큰 잔차가 있음 | 검토 필요, 출판 표 내부 불일치 가능 | Shi et al. Table 4. https://opg.optica.org/ao/abstract.cfm?uri=ao-32-13-2304 |
| 위치 보정으로 오차가 줄었지만 동작 범위 가장자리에서 다시 커짐 | 특정 장비에서 실험 관측 | Rakhmanov et al. Table I, 결론과 표의 최대오차도 다름. https://www.naun.org/main/NAUN/circuitssystemssignal/2020/a502005-amx.pdf |
| 참조 표준 자체가 기관·방향·높이에 따라 불일치 | 비교교정에서 관측 | APMP.L-K4.2008 Tables 11–13, 부록 A. https://www.bipm.org/documents/20126/45451527/APMP.L-K4.pdf/0ad660b7-77f3-e5da-c64b-b2b01d9cf540 |
| 정비·검사 개입 후 보고 양품률은 개선되나 독립 양품 처리량은 악화 | 설계 반례, 현장 실측 아님 | 아래 사전 판정 계약과 인과 비교. 측정 프로세스 안정성과 정확성의 구분은 https://itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm 참조 |

**채택 권고:** 범위를 제한한 전방 관측모델을 proposed로 등록하되, 제품 형상 복원기와 합격 판정기를 별도로 두고, 관측 불능/범위 밖/독립 검증 실패를 일급 상태로 표현한다. 특히 T104에서 “정적 핀 교정 성공 → 이동 직경 검증 성공 → 실제 품질 판정 성공”이라는 추론을 금지한다.

### 0.1 근거 등급·가정·조사 범위

- E: 확립된 수학·측정 원리 또는 권위 기관의 방법론. P: 특정 조건의 실제 공개 실험/비교교정. M: 제조사·사용 현장의 관행 또는 사양. H: 저자의 해석이나 제한적인 주장, 외삽은 미검증. R: 본 보고서가 직접 유도한 식, 합성 반례, 제안한 시험·판정 계약. N: not found.
- 가정: 불투명한 국소 직선 봉재, 단면에 대해 평행 투영을 사용하는 주사형 레이저 또는 그림자 센서. 회절 CCD와 삼각측량은 대안 구조의 반례로 명시적으로 구분한다. 장비 모델, 제품 재질, 공차, 실제 생산 속도·시간 틱, 정비시간·수리효과는 미제공이다.
- 길이 단위 mm, 작은 잔차 µm, 시간 s, 각도 rad(표에 °로 명시된 경우 제외), 주파수 Hz, 속도 mm/s. 1 mm = 1000 µm. 수학적 유도 및 예시 숫자는 R로 표기하며 문헌 계수로 주장하지 않는다.
- 이번 조사에서는 Optica 출판사 공개 표, EURAMET/PTB 기술 가이드, BIPM 비교보고서, IMEKO 회의논문, NAUN 논문, ISO 카탈로그, NIST 핸드북, CORDIS 비교 연구 요약을 확인했다. 기존 보고서에 없던 자료를 우선 사용했다. 일부 DOI 또는 원문 페이지 접속이 실패하여 공개 초록/표 또는 추출 본문만 확인한 경우가 있다. EURAMET 가이드 그림 3, 4, 7의 페이지 이미지는 직접 확인했다. APMP 및 IMEKO, NAUN PDF의 페이지 이미지 조회는 실패해 텍스트 추출본 기준이며 수치 및 단위는 도입 전에 원본 화면 재대조 필요.
- 표준화된 독립 실험실이 동일한 상용 레이저 주사 모델과 동일 이동·회전 기준물로 수행한 실패 재현 연구, 등록된 null-result 연구, 논문 철회·공식 정정이 T104에 직접 해당하는 사례: **not found**. 출판 표의 이상값은 독립 재현 실패나 연구 부정행위로 확대하지 않는다.
- 검색은 영문 중심으로 vibration, laser scanning micrometer, edge detection, shadow diameter, telecentric, odd lobing, roundness intercomparison, calibration pin, multi-wave standard, gauge drift 등을 조합했다. 미검색 자료가 존재할 수 있다. not found는 이번 조사에서 증거를 찾지 못했다는 뜻이다.

## 1. (a) 공정 경계의 실패: 제품·장비·검사 계획의 혼동

### 1.1 정적 폭을 읽는 센서의 관측 경계

센서의 목표를 제품의 “진짜 직경” 하나로 부르면 안 된다. 제품 명세가 방향 폭, 면적 등가 직경, 원형도, 최소 외접 원, 내경이나 국소 결함 중 무엇인지 명시하지 않으면 정확한 센서도 잘못된 결정을 낸다. EURAMET 가이드는 두 점 폭 프로파일이 실제 원형도를 측정하지 못함에도 원형도 프로파일이라고 불리는 관행을 지적한다(§3.1.1). https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf ; 기존 조사에서 사용한 ISO 12181-1의 측정량 정의 범위: https://www.iso.org/standard/53620.html

다음은 잘못된 계측 경계에 대한 시험 요구사항(R)이다. 센서 내부 상태는 제품을 관찰하지만 제품 상태를 직접 덮어쓰지 않는다. 원인 라벨은 제품, 이송 장치, 계측 장치, 검사 정책 중 어느 상태에 개입했는지로 결정하며 보고 폭의 변화만으로 정답 라벨을 부여하지 않는다.

| 확인할 입력 | 측정 및 독립 대조 방법 | 잘못된 관행 또는 실패 조건 |
|---|---|---|
| 빔 중심·광선 방향·빔 폭, 검출 에지 위치 | 승인된 시험 포트의 빔 프로파일 또는 칼날 주사, 깊이별 위치와 에지 응답; 광량·임계값·포화 기록 | 레이저 파장이나 광학 분해능을 제품 직경 정확도로 대체; 실제 에지 위치 불확도 무시. Jablonski 2014, Fig.1. https://www.imeko.org/publications/tc14-2014/IMEKO-TC14-2014-28.pdf |
| 시야 깊이/광축 위치, 주사 방향, 물체 기울기 | 독립 위치 지그, 두 축의 격자 시험, 기준 핀의 각도·높이·온도 기록 | 중앙 한 점의 교정만으로 시야 전체 보증. Rakhmanov et al. 2020 Table I. https://www.naun.org/main/NAUN/circuitssystemssignal/2020/a502005-amx.pdf |
| 제품의 실제 단면, 회전 위상·로브 | 원형도 측정기·CMM 프로파일, 시리얼 및 물질 좌표 등록, 동일 단면의 방향별 지지폭 계산 | 두 방향 직경을 원형도 또는 진짜 타원도라고 표시. https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf |
| 이송 속도·횡진동·회전 각속도 | 독립 엔코더와 변위 측정기, 진동 진폭·주파수·위상 기록; 센서 출력과 공통 시각 | 제품 외경의 시간 패턴을 공구 마모로 단정. Shi et al. 1993 Tables 3–4. https://doi.org/10.1364/AO.32.002304 |
| raw 광학 스캔, 보고 갱신율 및 집계 정책 | 트리거·원시/표시 시각, N개 평균 여부, 출력 decimation, 장비 상태 플래그, 사라진 프레임 수 | 빠른 raw 스캔율을 그대로 실제 결함 검출률로 사용. 아래 §2.4 유도(R); 기존 장비 모드의 근거 https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html |
| 검사/교정/정비 시각 및 자원 | 조정용 표준과 독립 확인용 표준, 정비 전후 결과, 실제 작업시간·버퍼·라인 차단 여부 | 기준 핀에 다시 맞춘 결과를 독립 검증으로 사용하거나, 센서 정비를 제품 개선으로 기록. NIST Croarkin, 2003. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc453.htm ; https://itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm |

빔 자체의 특성은 ISO 11146-1:2021에서 다루는 측정량이고 외경 계측기 보정과 다른 목적이다(기존 조사 출처, 필요한 구분에 한해 재인용). https://www.iso.org/standard/77769.html . 원시 강도 파형, 임계값 설정, 광학 footprint, 위치별 빔 형상의 독립 측정 결과, 실제 공장의 진동 분포 및 검사 손실률: **not found**.

### 1.2 측정 프로세스가 안정적이라는 사실의 함정

NIST/SEMATECH Engineering Statistics Handbook, Croarkin (2003), §2.2.1은 측정 프로세스의 통계적 관리가 편향·변동의 과거 수준 대비 변화를 찾는 데 쓰이지만, 잘못 정의되거나 교정된 프로세스에서는 결과 간 비교 가능성만 보장할 수 있다고 명시한다. 통제 절차는 시간상 오차가 상관되지 않고 단일 분포에서 나오는 등의 가정을 갖는다. https://itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process

이것은 AMS의 경보가 줄어들었다는 결과를 계측 정확도 향상으로 간주하면 안 되는 이유다. 모델 내의 동일한 제품에 대해 센서 교정 이전과 이후를 비교하고, 실제 참조 제품의 독립 형상은 유지했는지 검증하는 음성대조를 추가한다(R). 기준물의 반복 안정성을 확인하지 않고 관리도 중심을 재설정하면, 실제 편향이 정상 상태로 학습되는 반례를 설계할 수 있다(R).

## 2. (b) 지배 방정식이 성립하더라도 실패하는 경우

### 2.1 홀수 로브의 완전한 비식별성: 센서 수 증가로 해결되지 않는 반례 (E/R)

단면 K의 지지함수를 $h(\theta)=\max_{x\in K} x\cdot n(\theta)$ [mm], $n=(\cos\theta,\sin\theta)$를 단위벡터, 각도 $\theta$ [rad]로 정의한다. 평행 투영의 폭은 $W(\theta)=h(\theta)+h(\theta+\pi)$ [mm]이다. 일반 보고서가 제시한 폭 정의에 대해 아래 반례를 직접 유도한다.

$$
h(\theta)=R+\sum_{m\ge 1}(a_m\cos m\theta+b_m\sin m\theta)
$$

$R,a_m,b_m$ [mm], $m$은 1회전당 조화 차수(UPR). 따라서

$$
W(\theta)=2R+\sum_{m\ge1}[1+(-1)^m](a_m\cos m\theta+b_m\sin m\theta).
$$

모든 홀수 $m$ 항은 정확히 소거된다. 이는 지지함수에 대한 엄밀한 결과이며 반경 함수의 단순 합과 혼동하지 않는다. 센서가 이상적으로 폭만 반환한다면 관측 횟수를 무한히 늘려도 이러한 정보는 되살아나지 않는다.

예시(R): $h_0(\theta)=5$ mm와 $h_1(\theta)=5+0.020\cos3\theta$ mm를 비교한다. 후자는 $h_1+h_1''=5-0.160\cos3\theta>0$이므로 부드러운 볼록 단면을 정의한다. 두 단면의 폭은 모든 방향에서 10 mm다. 그러나 후자는 원형이 아니며, 지지함수의 극값 차가 40 µm이다. 이 값은 지지거리 차이지 특정 원형도 측정 연산자의 인증 수치로 주장하지 않는다. 평면 볼록체의 면적 식을 적분하면

$$
S=\frac12\int_0^{2\pi}(h^2-(h')^2)d\theta,
\qquad S_1=\pi R^2-4\pi a_3^2.
$$

$S$ [mm²], $h'$는 rad 기준 미분. 면적은 달라지지만 폭은 전혀 달라지지 않는다. 내공·비볼록 부분도 외부 지지폭만으로는 복구할 수 없다.

권위 자료: Björn Hemming, Thomas Widmaier, Good Practice guide to measure roundness on roller machines and to estimate their uncertainty, EMRP IND62 TIM, 발행연도 표지에서 not found, pp.7–8, Fig.7. 이 가이드는 산업용 두 점 측정의 홀수 로브 및 회전축 오차 분리 실패를 설명한다. 그림은 직접 확인했다. https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf . 이 자료의 접촉식 두 점 기하를 이상적 광학 지지폭에 적용한 것은 위 직접 유도이지 같은 광학 장비에서 수행된 별도 실험이 아니다.

**반대 결론이 성립하는 조건:** 합격 규격이 오직 특정 방향의 투영 폭이며, 센서의 에지·방향·시간 정확도가 충분히 검증되었다면 홀수 로브 관측 불능은 그 측정량 자체의 실패는 아니다. 전체 단면·원형도·면적을 합격 조건으로 추가할 때만 다른 센싱 모드가 필수다(R). 비식별성을 센서 고장으로 라벨링하지 말 것.

### 2.2 두 축이면 타원도가 보인다는 숨은 가정 (R)

타원 전체 축 길이를 $A,B$ [mm], 장축 각도를 $\phi$ [rad]라 하면 이상적 직교 센서에서

$$
W_1^2=A^2\cos^2\phi+B^2\sin^2\phi,\quad
W_2^2=A^2\sin^2\phi+B^2\cos^2\phi.
$$

따라서 $W_1^2-W_2^2=(A^2-B^2)\cos 2\phi$이다. $\phi=\pi/4$이면 모든 타원에 대해 두 폭의 차가 0이다. $A=10.040$ mm, $B=9.960$ mm라 가정하면 두 보고 폭은 약 10.000080 mm로 동일하고 실제 장단축 차는 80 µm이다. 이 경우 2축 폭 차로 정의한 타원도는 0이며 제품의 실제 타원도는 0이 아니다.

각도를 독립 측정하거나 충분한 각도로 동일 단면을 회전시켜야 한다. 그러나 이송 중에는 서로 다른 재료 단면을 읽기 때문에 회전만 한다고 해결되지 않는다. $s(t)=s_0+\int v(t)dt$ [mm], $\phi(t)=\phi_0+\int\omega(t)dt$ [rad]이고 $v$ [mm/s], $\omega$ [rad/s]이다. 하나의 단면으로 합쳐도 되는지 확인하는 사전 조건은

$$
\max_{i,j\in\text{window}}|s_i-s_j|\cdot L_W\le e_{\rm spatial}
$$

이다. $L_W$ [mm/mm]는 독립 축방향 프로파일에서 얻은 폭의 최대 기울기 상계, $e_{\rm spatial}$ [mm]는 공간 혼합 오차 예산. 상계를 모르면 이 검사는 통과시킬 수 없다. 완벽한 타원 가정·동일 단면·독립 각도라는 제한 아래의 일반 조사 모델과 모순되지 않는다. 원형도와 폭의 차이의 근거 https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf ; https://www.iso.org/standard/53620.html .

### 2.3 동일한 직경, 서로 다른 에지: 광학 검출 오차의 구조 (E/H/R)

Ryszard Jablonski (2014), Measurement of Cylinder Diameter Based on Superposition of Laser Beams, 11th Laser Metrology for Precision Measurement and Inspection in Industry, Tsukuba, IMEKO TC14, Fig.1 및 서론. 저자는 주사형 센서에서 두 에지의 검출 불확도가 제한 요소라고 지적한다. 100 nm 수준의 정확도 요구에 기존 회절 해법이 충분하지 않다는 의견은 저자의 연구 동기이며 모든 최신 장비에 대해 증명된 보편적 한계는 아니다(H). https://www.imeko.org/publications/tc14-2014/IMEKO-TC14-2014-28.pdf

간단한 반례용 에지 모델을 직접 유도한다(R). 불투명 물체가 만들 이상적 계단의 가우스 블러를 가정하고, 두 에지가 충분히 분리되고 같은 강도·폭의 에지 응답을 갖는다고 하자. $\Phi$는 표준 정규 누적함수, $\sigma_{\rm PSF}$ [mm]는 스캔 방향 점확산의 표준편차, $p$ [무차원]는 밝은 배경 대비 정규화된 검출 임계값이다. 왼쪽 하강 에지와 오른쪽 상승 에지의 검출점은 각각

$$
x_L'=x_L-\sigma_{\rm PSF}\Phi^{-1}(p),\qquad
x_R'=x_R+\sigma_{\rm PSF}\Phi^{-1}(p).
$$

그러므로

$$
W'=x_R'-x_L'=W+2\sigma_{\rm PSF}\Phi^{-1}(p).
$$

$p=0.5$이면 이 가정에서만 폭 편향이 0이다. 좌우 에지 응답이 비대칭, 배경광 변화, 포화 또는 회절 오버슈트가 있을 때에는 이 식도 실패할 수 있다. 예시(R): $\sigma_{\rm PSF}=0.005$ mm, $p=0.4,0.6$이면 편향은 각각 약 −2.53, +2.53 µm로, 진짜 폭은 같아도 임계값 변화만으로 약 5.07 µm의 보고값 차이를 만든다. 이 값은 가상의 파라미터이지 논문에서 측정한 계수가 아니다. 근거가 되는 에지 문제: https://www.imeko.org/publications/tc14-2014/IMEKO-TC14-2014-28.pdf . 센서별 실제 $\sigma_{\rm PSF},p$ 및 그 상관관계: **not found**.

같은 광학 부류가 아닌 회절 CCD에서는 진동이 회절무늬에 미치는 영향이 별도로 관측된다(§3.1). 따라서 모든 기술에 같은 에지 가우스식을 강제하지 않고, optical_mode를 명시한 모델 선택을 제안한다.

### 2.4 표본화와 평균이 결함을 완전히 지울 수 있음 (R)

일반 보고서의 평균 전달함수에 추가하는 구체적인 반례다. 일정한 참조 직경 $D$ [mm]에 진짜 형상에서 오는 조화성분 $a$ [mm]가 있고, 그 시간 주파수 $f_d$ [Hz]라 하면

$$
w(t)=D+a\cos(2\pi f_dt+\varphi),\quad t_k=k/f_s.
$$

$f_s$ [Hz]는 원시 샘플률, $\varphi$ [rad]. $f_d=jf_s$ ($j$는 정수)이면 모든 샘플은 $D+a\cos\varphi$로 같다. $\varphi=\pi/2$일 경우 진짜 변동이 완전히 사라진다. 일반적으로 $f_{\rm alias}=|f_d-jf_s|$가 $[0,f_s/2]$가 되도록 정수 $j$를 선택하면 동일한 관측 주파수를 만들 수 있다. 노이즈를 줄여도 aliasing에 의한 정보 소실은 복원하지 못한다.

박스카 평균을 사용하는 경우 $f_d=f_s/N$이고 $N>1$이면 한 주기의 평균이 0이다. 가상 사례(R): $f_s=3200$ Hz, $N=32$, $a=0.040$ mm, $f_d=100$ Hz라면 raw 시계열에 80 µm peak-to-peak가 있어도 매 32점 평균은 명목 직경으로 복귀한다. 타원 근사에서 50 rev/s 회전이 이러한 2차 조화성분을 만들 수 있다. 이것은 합성 반례이며 특정 장비의 회전 속도 안전 사양이 아니다. 실제 타원의 정확한 폭에는 고차 성분과 DC 항이 있어 동일한 1차 신호로 취급할 때만 위 수치가 정확하다. 제조사 모드의 선행 근거: https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html .

또 다른 반례: 순간 불량이 축 길이 $\ell$ [mm]만큼 존재하고 이송 속도가 일정한 $|v|$ [mm/s]일 때 결함의 통과시간은 $T_d=\ell/|v|$ [s]. 점 샘플 간격 $\Delta t_s=1/f_s$이고 시작 위상이 균등 무작위이며 완전한 순간 검출·무평균을 가정하면

$$
P_{\rm hit}=\min(1,T_d/\Delta t_s)=\min(1,\ell f_s/|v|).
$$

예시(R): $\ell=0.1$ mm, $v=100$ mm/s, $f_s=100$ Hz의 검사 출력만 쓴다면 $P_{\rm hit}=0.1$이다. 반복 결함의 시작 위상이 동기화되어 있으면 이 확률 모델조차 성립하지 않으며 영구적으로 놓칠 수 있다. 실제 노출시간, 최소 연속 검사 수, 문턱값 때문에 검출률은 더 달라질 수 있다. 이는 위 가정에서의 계산 결과로 현장 검출율이 아니다.

**시뮬레이터 요구사항:** 원시 광학 샘플·보고값·검사 채택 여부를 각각 저장한다. 생산 틱마다 평균 직경 하나만 남기지 않는다. 알려진 동일 결함을 검사계획만 바꾸어 재생할 때, 감지 결과는 달라져도 실제 불량 라벨이 바뀌면 안 된다.

### 2.5 분산 분리와 원인 식별이 서로 다름 (R)

관측 $y_k=W_k+b_k+\varepsilon_k$ [mm] 하나만 존재하면 임의 함수 $\delta_k$ [mm]에 대해 $(W_k+\delta_k,b_k-\delta_k)$도 같은 $y_k$를 만든다. 따라서 완벽한 시계열 회귀, 고정된 난수 시드, 작은 오차를 갖더라도 실제 형상 편차와 장비 편향의 분리는 식별되지 않는다.

$$
\mathrm{Var}(y)=\mathrm{Var}(W)+\mathrm{Var}(b+\varepsilon)+2\mathrm{Cov}(W,b+\varepsilon).
$$

분산·공분산 단위 mm². 가상의 경우 큰 제품에서 위치 이동이 더 크고 센서 위치 편향도 커지면 공분산은 0이 아니다. 한 제품만 반복하는 gauge R&R로 모든 조건의 오차를 추정하는 것은 충분하지 않다. 근거: NIST Croarkin (2003), drift 평가에서는 다수 확인 표준 및 시간 경과 확인을 제안하며 드리프트가 같은 속도로 계속되는 경우가 드물다고 설명한다. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc453.htm . 서로 다른 제품·기준물과 센서 상태를 교차하고, 드리프트의 선형 무한 외삽을 정비 예측에 사용하지 말 것(R).

## 3. (c) 실제 공개 실패 사례 및 계수 범위에 대한 비판

### 3.1 사례 P1: 진동 주파수와 조명 프로파일이 다르면 다른 직경이 보고된다

D. Shi, X. Xing, M. L. Wolbarsht (1993), Influence of vibration on microdiameter measurements using a laser–charge-coupled device system, Applied Optics 32(13), 2304–2311. https://doi.org/10.1364/AO.32.002304 ; https://pubmed.ncbi.nlm.nih.gov/20820387/ ; 출판사 공개 Tables 1–4: https://opg.optica.org/ao/abstract.cfm?uri=ao-32-13-2304 .

대상은 레이저 회절과 CCD 검출 시스템의 명목 119.9 µm 선재다. 상용 주사형 그림자 마이크로미터와 동일하지 않다. 논문은 균일 광속 대신 TEM00 가우스 광속을 이용하면 진동 영향이 감소할 수 있다고 보고했다. 실험 조건별 공개 숫자 일부와 본 보고서의 차분을 아래 정리한다. 가우스 빔 매개변수 $w_0=0.5$ mm, 횡진동 진폭 $A_v$ [mm], 진동 주파수 $f_v$ [Hz]. 제품 타원 장축 기호 $A$와 진동 진폭 $A_v$를 구별한다.

| 조건 | 계산 또는 실측 근거 | 비판적으로 읽을 결과 |
|---|---|---|
| $f_v=50$ Hz, $A_v=2$ mm, Table 1 | 가우스 계산 120.051 µm, 균일 계산 121.262 µm | 명목 기준 차 +0.151 및 +1.362 µm. 이 두 값은 실험 측정값이 아니라 계산값이다. |
| $f_v=20$ Hz, $A_v=0.05–1.0$ mm, Table 3 | 측정값 최솟값 119.91, 최댓값 119.95 µm | 명목 대비 +0.01~+0.05 µm. 범위 내 변동을 장비 전체 오차 분포로 해석 금지. |
| $A_v=0.8$ mm, $f_v=5–200$ Hz, Table 4 | 실측 최솟값 119.90, 최댓값 120.10 µm | 명목 대비 0~+0.20 µm. 일정한 실제 선재 조건에서 진동에 따른 보고 차의 사례. |

위 표의 원자료: https://opg.optica.org/ao/abstract.cfm?uri=ao-32-13-2304 (Tables 1, 3, 4). 실측 조건의 개별 반복 수, 기준 선재의 독립 교정 성적서 및 표준불확도, 실제 시계열, 노출창과 주사 위상 전체: 이번 조사에서 **not found**. 명목 직경 대비 차이를 추적성 있는 참값 오차로 부르지 않는다.

#### Table 4 자체의 잠재적 외삽 실패 또는 오기

공개 출판 표의 일부 행에서 예측과 실측을 비교한다. $e=y_{\rm calc}-y_{\rm meas}$ [µm]는 직접 계산했다.

| 주파수 [Hz] | 계산 [µm] | 실측 [µm] | e [µm] |
|---:|---:|---:|---:|
| 5 | 119.903 | 119.90 | +0.003 |
| 40 | 119.983 | 119.96 | +0.023 |
| 100 | 120.060 | 120.05 | +0.010 |
| 150 | 120.741 | 120.08 | +0.661 |
| 200 | 120.890 | 120.10 | +0.790 |

출처: Shi et al., Table 4, $A_v=0.8$ mm, $w_0=0.5$ mm. https://opg.optica.org/ao/abstract.cfm?uri=ao-32-13-2304 .

저자 초록은 이론과 실험이 잘 일치한다고 기술한다. 그러나 공개 웹 표를 그대로 읽으면 고주파 두 행에서 잔차가 상당히 커진다. 인쇄본 오기, HTML 변환 오류 또는 진짜 고주파 모델 불일치 중 무엇인지는 **not found**. 정식 PDF 원본이나 공식 정정 및 독립 재현을 확인하지 못했으므로 결과를 확정적인 재현 실패로 주장하지 않는다. 라이브러리에는 source_discrepancy 플래그를 추가하고 150/200 Hz 행으로 고주파 정확도 승인하지 않는다.

#### 계수로 옮길 수 있는 것과 옮기면 안 되는 것

예시로 두 실측 끝점(5, 200 Hz)의 평균 민감도를 계산하면 $0.20/(200-5)=0.001026$ µm/Hz이다(R). 단순 할선이며 진동 주파수에 대한 보편적 편향 계수나 선형 동작 범위가 아니다. 진폭, 광원 프로파일, 노출시간, 직경, 회절 검출 알고리즘이 바뀌면 새로 식별해야 한다. 관측 범위와 보증 범위를 동일하게 취급하지 않는다. 동일 논문의 실험을 독립 기관이 반복한 원시 데이터: **not found**.

### 3.2 사례 P2: 위치 보정 성공의 평균값 뒤에 남는 가장자리 오류

V. V. Rakhmanov, S. V. Dvoynishnikov, D. O. Semenov (2020), Diameter measurement of cylindrical products with displacement compensation along the optical axis, International Journal of Circuits, Systems and Signal Processing, 14, DOI: 10.46300/9106.2020.14.26. 공개 PDF https://www.naun.org/main/NAUN/circuitssystemssignal/2020/a502005-amx.pdf .

이 연구는 레이저 광절단과 카메라를 사용하는 적응형 삼각측량 구조다. 직접 광선이 차단되는 주사형 레이저 마이크로미터와 다르므로 계수 이식 금지. 그래도 단순 중앙 교정과 위치 보상의 유효 범위가 다른 실제 사례다. Table I, 본문 p.173에서 8.196 mm의 무광 금속 원통을 광축 방향 60–100 mm 위치에서 10 mm 간격으로 이동시키며 측정했다. 다음은 표의 일부 표시값 및 계산 잔차다. 부호는 일관되게 보고값−8.196 mm로 재정의했다.

| 광축 거리 L [mm] | 보정 전 [mm] | 보정 후 [mm] | 보정 후 잔차 [µm] |
|---:|---:|---:|---:|
| 60 | 8.988 | 8.165 | −31 |
| 80 | 8.139 | 8.189 | −7 |
| 90 | 7.746 | 8.272 | +76 |
| 100 | 7.381 | 8.385 | +189 |

원자료: Table I, https://www.naun.org/main/NAUN/circuitssystemssignal/2020/a502005-amx.pdf . 보정 후 절대 최대값은 이 표 전체 5개 위치 기준 189 µm이다. 논문 결론은 ±20 mm 변위에서 76 µm 오차라고 기술하지만 100 mm 위치는 중심 80 mm에서 +20 mm이고 표에 +189 µm가 남는다. 이 차이가 별도 조건 제외인지 오기인지 설명은 **not found**. 결론의 76 µm만 채택해 가장자리까지 검증되었다고 선언하면 안 된다.

좁은 변위(75 mm ±1 mm), 여섯 원통의 별도 결과에서 공개된 평균 오차의 절댓값은 1–11 µm이지만 표의 S는 19–38 µm이다(저자 결과 표, Table I 인접). 따라서 작은 평균 편향을 각 개별 측정의 최대 오차로 사용할 수 없다. 기준물 성적서·동적 속도·측정 반복 간 상관과 불확도 전 예산: **not found**. 광축 방향 보상 전후를 같은 조건에서 비교하는 설계 사례로 사용하며 T104의 보편적인 광학 계수로 등록하지 않는다.

### 3.3 사례 H/P3: 해상도가 높아져도 정확도가 따라오지 않을 수 있다

Yury A. Chursin, Evgeny M. Fedorov (2015), Methods of resolution enhancement of laser diameter measuring instruments, Optics & Laser Technology 67, 86–92. https://doi.org/10.1016/j.optlastec.2014.09.017 ; https://www.sciencedirect.com/science/article/abs/pii/S0030399214002461 . 공개 초록은 회절 및 스펙트럼 분석에 의한 1 µm 수준 해상도 향상 방법을 소개한다. 논문 전체·독립 교정 정확도 및 다른 센서에서의 재현 실험은 확인하지 못했다. 해상도 향상을 절대 정확도 향상으로 옮기지 않는다.

Jablonski (2014)의 IMEKO 논문은 에지 검출 불확도를 논의하지만 100 nm 정확도의 범용 실패 임계값을 독립 실험으로 확립한 자료는 아니다. https://www.imeko.org/publications/tc14-2014/IMEKO-TC14-2014-28.pdf . 수치 정확도 보증 대신 에지 알고리즘을 바꾸어도 독립 핀 기준 오차가 개선되는지 확인하는 대조 시험을 요구한다(R).

### 3.4 계수 등록표: 공개 수치와 미확인 영역을 분리

| 파라미터 또는 영향 | 확인된 수치/범위와 조건 | T104 채택 판단 |
|---|---|---|
| 진동 주파수 영향 | 5–200 Hz, 진폭 0.8 mm, 가우스 빔 $w_0=0.5$ mm, 명목 119.9 µm, 보고 119.90–120.10 µm. Shi et al. Table 4. https://doi.org/10.1364/AO.32.002304 | P; 해당 회절 CCD 사례의 범위. 레이저 주사형 공통 계수 not found. |
| 광축 변위 보상 | 60–100 mm, 8.196 mm 원통; 가장자리 보정 후 +189 µm. Rakhmanov et al. Table I. https://www.naun.org/main/NAUN/circuitssystemssignal/2020/a502005-amx.pdf | P; 카메라 삼각측량용. 상용 shadow gauge의 보편 위치 기울기 not found. |
| 에지 임계값과 PSF | 식 §2.3; 실제 장비별 $\sigma_{\rm PSF}$ [mm] 및 p [무차원] 공개 독립 계수 | N: not found. Jablonski의 에지 문제 설명은 계수표가 아니다. https://www.imeko.org/publications/tc14-2014/IMEKO-TC14-2014-28.pdf |
| 물체 축 기울기·광축 오차·편심의 상호작용 | 정렬/교정 절차는 존재하나 주사형에서 이동 중 결합 영향의 독립 측정 계수 | N: not found. 기존 제조사 사양의 적용 범위만 참조 https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc |
| 드리프트 증가율 [µm/h], 장기 상관시간 [s] | 해당 장비에서 독립 추정한 공개 시간계열 | N: not found. 상수 drift를 무한 연장하지 말라는 NIST 논의 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc453.htm |
| 타원/다중 로브 회전과 축 이송 속도 결합 | 인증된 참조 단면에서 속도·각도 이력 및 불확도 포함한 독립 raw 표 | N: not found. EURAMET의 회전 형상 가이드는 다른 계측 구조 https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf |
| 정비 후 편향 복원율·재오염율·정비시간 | 대상 생산라인, 독립 참조 및 정비 라벨 포함 | N: not found. 일반적인 계측 관리 절차는 NIST https://itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm |

범위 적용 규칙(R): 독립 변수를 $\mathbf z=(D,X,Y,\theta,T,f_v,A_v,v,\omega,\mathrm{mode})$라 정의한다. 실제 교정/검증된 조건 집합 $\mathcal C$를 보존하며 각 변수의 최솟값·최댓값만 조합한 직육면체 전체를 검증 범위라고 선언하지 않는다. 지점 간 보간도 상호작용의 시험이 있어야 허용한다. 범위 밖의 예측은 null/invalid 또는 별도 외삽 실험 상태로 반환한다. 실제 허용 속도·가속도·진폭 상한: **not found**.

## 4. (d) 교정 기준 핀 및 회전 형상 표준: 독립 참조도 불완전하다

### 4.1 새로운 공개 핀 비교자료 — APMP.L-K4.2008

Jui-Hsi Chin, Toshiyuki Takatsuji, Masami Horita, Tsuyoshi Hamakawa 외 (2014), APMP L-K4 Key Comparison, Calibration of diameter standards, Final Report, June 2014, BIPM KCDB. 공개 PDF: https://www.bipm.org/documents/20126/45451527/APMP.L-K4.pdf/0ad660b7-77f3-e5da-c64b-b2b01d9cf540 ; 결과 페이지: https://www.bipm.org/kcdb/comparison?id=595 .

이 자료는 이전 일반 조사에 없던 별도 비교교정이다. 3.465 mm 플러그 게이지 Mahr 195337(강재, 높이 40.43 mm)는 특정 방향, 중앙 및 위/아래 10 mm의 위치에 대해 20°C·영 접촉력으로 보정한 직경을 요구한다(§3–4). §5에 따르면 CMS/ITRI는 이 게이지에 Zygo 1200B Laser Telemetric System을 사용했다. 다른 기관은 접촉식 비교기 등을 사용했으므로 이 보고서 전체를 한 광학 방식의 반복 실험으로 간주하지 않는다.

Table 12, 원문 p.25(표지부터 세는 PDF 페이지와 다를 수 있음)의 중앙 직경 편차, $u$ 표준불확도, $U$ 보고 확장불확도의 일부를 옮긴다. 단위는 µm이며 $x_i$는 명목 3.465 mm 대비 편차다.

| 기관 | $x_i$ [µm] | $u(x_i)$ [µm] | $U(x_i)$ [µm] |
|---|---:|---:|---:|
| CMS/ITRI | +0.10 | 0.112 | 0.30 |
| NMIJ/AIST | −0.30 | 0.0850 | 0.17 |
| NMIA | +0.16 | 0.06 | 0.12 |
| KRISS | −0.04 | 0.067 | 0.13 |

동일 표의 Birge ratio는 14개 기관을 포함하면 1.83(일관성 한계 1.34), NMIA를 제외한 13개 기관에서는 1.284(한계 1.35)이다. 가중평균 편차는 각각 −0.101 및 −0.170 µm이고 후자의 내부/외부 표준불확도는 각각 0.031 및 0.040 µm로 보고된다. 출처: 위 보고서 Table 12. 이 수치들은 공개 표의 기관간 통계이지 핀 자체의 모든 방향에서의 진짜 단면이 아니다. 제외가 필요한 통계적 불일치가 있었음을 보여주는 실질적 반대 증거다.

비교교정의 일반적 가중평균과 Birge ratio는 다음과 같다(E/R).

$$
w_i=\frac1{u_i^2},\quad \bar x=\frac{\sum_i w_ix_i}{\sum_i w_i},\quad
R_B=\sqrt{\frac{\sum_i w_i(x_i-\bar x)^2}{n-1}}.
$$

$x_i,u_i,\bar x$ [µm], $w_i$ [µm⁻²], $n$은 비교에 포함한 기관 수, $R_B$ 무차원. 위 기본식은 독립적이고 적절히 지정된 표준불확도를 전제한다. 해당 보고서의 실제 기준값 결정에서는 상관·안정성·유효 자유도·배제 절차와 내부/외부 불확도 선택을 원문 §6–8과 표의 각주에 따라야 한다. 통상적인 정규화 차이의 독립 예는 $E_n=(x_1-x_2)/\sqrt{U_1^2+U_2^2}$이며 참조값 산출에 참여한 기관과 가중평균을 비교할 경우 상관을 고려해야 한다. 원문 Table 12의 NMIA $E_n$은 1.98이고 별도 $E_n^*$는 2.44다. 이 값들을 보고서 외의 판정 기준으로 재계산하지 않는다.

Table 11(위), Table 13(아래), Appendix A(roundness plots)는 다른 높이에서의 교정 및 형상 정보의 후보 원자료 위치다. 원문 개별 스캔과 광학 원시 파형, 동일 핀을 실제 생산 속도로 움직인 실험, 실물 표준물의 구매/양도 가능 여부: **not found**. 공개 자료의 참조 교정값을 새 센서의 관측값이라고 부르지 않는다.

### 4.2 회전 형상 기준: 다중 로브 표준과 타원 표준을 구별

Hemming & Widmaier, EMRP IND62 TIM 가이드 §2, Table 1 및 p.6 Figs.3–4. https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf . 원형도 측정 시스템을 시험하기 위해 대형 원판형 표준을 설계했고, 표의 요구 조건은 다음과 같다. 이 숫자는 제조·설계 요구값이며 인증된 실측값으로 바꾸지 않는다.

| 표준 종류 | 설계 요구 형상 | 요구 원형도/조화성분 |
|---|---|---|
| R-MS type A | 거의 원형 | 0–2 µm |
| R-MS type B | 21 UPR | 20–25 µm |
| R-MS type C | 2–30 UPR 다중 파형 | 파형당 10 µm |

원판 직경 500–550 mm, 두께 30–50 mm가 요구된다. p.6 Fig.3은 MIKES의 type C 실제 극좌표 프로파일이며, Fig.4는 산업 파트너 RollCal 3, Aalto의 4점 장비, MIKES Legex 9106 CMM의 조화성분 비교 그래프다. 페이지 이미지를 확인했으며 세 장비 결과가 조화 차수마다 같지 않다. 정확한 각도별 수치 배열 및 개별 인증 불확도는 공개 그림에서 직접 얻을 수 없으므로 정량값을 임의 디지타이징하지 않았다. **공개 원시 배열·개별 표준 인증 불확도: not found.**

이 표준의 장점은 일반 타원시험이 놓치는 홀수 UPR의 검출 실패를 공격할 수 있다는 점이다. 단점은 거대한 원판이고 접촉식 다중 센서용이며, 실제 상용 레이저 마이크로미터에 장착하거나 같은 오차를 재현할 수 있다는 근거가 없다는 점이다. 물리적 인증값이 아닌 합성 3/5/21 UPR 테스트를 제작할 때 이 설계 개념만 참고한다(R).

### 4.3 재현성이 높은 기관끼리도 결과가 완전히 일치하지 않는다

Otto Jusko, Harald Bosse, David Flack, Bjorn Hemming, Marco Pisani, Ruedi Thalmann (2012), A comparison of sensitivity standards in form metrology—final results of the EURAMET project 649, Measurement Science and Technology 23, 054006. https://doi.org/10.1088/0957-0233/23/5/054006 . 출판사 공개 초록에 따르면 flick 및 두 multi-wave standards를 회람했고, 지배적 스펙트럼 성분 진폭에 대해 25 nm 미만 표준불확도가 가능하나 전체 형상 편차 결과는 약 50 nm 수준의 표준불확도에서 기대한 것보다 다소 큰 불일치를 보였다. 이는 광학 외경 측정기 실패율이 아니라 독립 형상 기준 측정의 한계를 보여 준다. 논문 전체 수치표 및 원시 프로파일 접근: **not found**.

A. Sacconi, W. Pasin (1994), An intercomparison of roundness measurements between ten European national standards laboratories, Measurement 13(2), 119–128. https://doi.org/10.1016/0263-2241(94)90005-1 . 공개 초록은 고정밀 원형도 비교에서 스핀들 오차가 주요 제한이고, 0.1 µm 아래에서는 오차 분리 기법을 가진 기관이 더 좋은 결과를 얻었다고 보고한다. 관련 EC CORDIS 사업 MTR123 요약에는 일부 오차 분리 사용 기관의 95% 구간이 서로 겹치지 않아 체계적 오류를 시사한다는 설명도 있다. https://cordis.europa.eu/project/id/MTR123 . 두 자료는 관련 비교 사업에 대한 근거이므로 독립된 두 번의 재현으로 중복 집계하지 않는다. 전체 비교의 원시 파형 및 레이저 외경과의 동일 물체 동시 측정 자료: **not found**.

### 4.4 표준 문헌의 오용 및 신규 자료 후보

ISO 4292:1985, Methods for the assessment of departure from roundness — Measurement by two- and three-point methods는 저비용 현장 검사에 관한 역사적 참고자료이나 ISO 카탈로그에 withdrawn으로 표시되어 있으며 철회일은 2012-10-16이다. https://www.iso.org/standard/10136.html . 이를 현행 필수 표준이라고 주장하지 않는다. 현재 제품의 규격 측정량에 적합한 기준은 제품 도면 및 적용 표준을 별도 확인한다. 기존 보고서 ISO 12181-1, ISO 14405-1 참조: https://www.iso.org/standard/53620.html ; https://www.iso.org/standard/14405-1 . 전체 유료 본문을 이번에 읽었다고 주장하지 않는다.

BIPM AFRIMETS.L-S2.4.n01, 2019–2022 비교, Metrologia 2024, 61 Tech. Suppl. 04006, 대상 명목 핀 0.5, 0.75, 1, 5.05, 10 mm. KCDB https://www.bipm.org/kcdb/comparison?id=1956 ; 결과 DOI https://doi.org/10.1088/0026-1394/61/1A/04006 . 비교 메타데이터와 승인 상태를 확인했으나 결과 DOI 열람 실패로 원시 수치표 및 불확도는 **not found**. 소형 핀의 추가 비교 연구 후보로만 등록한다.

### 4.5 공개 데이터 이용 등급

| 자료 | 공개된 내용 | 빠진 내용 및 승인 여부 |
|---|---|---|
| APMP.L-K4.2008 Tables 11–13, Appendix A | 교정된 핀의 기관별 방향/높이 지정 직경 및 u, U | 동적 광학 raw, 동일한 새 장비 검증 없음. 정적 참조 및 교정 불일치 재현용. https://www.bipm.org/documents/20126/45451527/APMP.L-K4.pdf/0ad660b7-77f3-e5da-c64b-b2b01d9cf540 |
| Shi et al. 1993 Tables 3–4 | 진동 조건별 명목 직경, 예측·실측 요약 | 독립 기준물 불확도, 원시 시계열, 고주파 행 정정 여부 not found. 조건별 동적 반례 후보. https://opg.optica.org/ao/abstract.cfm?uri=ao-32-13-2304 |
| Rakhmanov et al. 2020 Table I | 위치 보상 유무에 따른 평균 직경 | 인증값의 불확도, 다른 광학 방식, 결론과 표의 불일치. 위치 보정 실패 회귀용. https://www.naun.org/main/NAUN/circuitssystemssignal/2020/a502005-amx.pdf |
| IND62 TIM Fig.3–4 | 다중 로브 표준의 회전 프로파일 및 조화 성분 장비간 비교 그림 | 각도별 원시 수치와 인증 불확도 not found. 레이저 타원 표준 아님. https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf |
| 독립 교정 타원 봉·축별 인증 길이 및 각도·이송 이력·동기 광학 원시값 | not found | 실제 실험 설계와 데이터 취득 필수 |
| 센서 정비/검사계획 변경과 독립 제품 결과·소요시간의 공개 짝 데이터 | not found | 생산성 인과효과 승인 금지 |

공개 접근 가능한 기준 핀의 교정 정보와 회전 형상 그림은 존재한다. 그러나 사용자가 요구한 완전한 회전 타원 표준의 장·단축, 각도별 참값, 장비 불확도, 동기 원시표가 모두 있는 공개 자료는 **not found**. 표준물이 공개 보고서에 실려 있다는 사실은 물리적 표준물을 바로 대여할 수 있다는 뜻이 아니다.

## 5. (e) 실패를 통과해야 하는 홀드아웃 시험

### 5.1 공개 표의 사후 검토는 진짜 블라인드 홀드아웃이 아니다

이미 공개된 결과를 보았으므로 위 자료에 맞춘 사후 기준은 사전 등록 홀드아웃이라고 주장할 수 없다. 공개 자료는 회귀/문헌 일관성 시험으로 지정하고, 모델과 판정 계약을 별도 실물 검증 전에 동결한다(R). 논문에서 실험 결과를 보고 난 후 결정된 허용차, calibration 행과 validation 행이 섞였는지 불명확한 표, 다른 장비의 결과만으로 목표 장비의 물리 정확도를 승인하지 않는다. 결과 독립성에 대한 배경: NIST 측정 프로세스 관리 https://itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm 및 JCGM 106:2012 https://doi.org/10.59161/JCGM106-2012 .

| 공개 회귀 시험 | 입력 및 예측 대상 | 통과의 의미 | 실제 상태 |
|---|---|---|---|
| C1 APMP | 3.465 mm 핀, 교정 방향/높이, 기관별 편차 [µm], u 및 U | 단위 변환 및 기관간 불일치 검출, 제외 이력 저장 | 표 검토만 수행 |
| C2 Shi | $A_v=0.8$ mm, $w_0=0.5$ mm, 5–200 Hz; 회절 CCD 예측/실측 직경 [µm] | 고주파의 큰 잔차 플래그와 원문 오류 후보 표시 | 공개 표 차분 계산만 수행 |
| C3 Rakhmanov | 8.196 mm, 60–100 mm 위치, 보상 전후 직경 [mm] | 중앙의 좋은 평균을 범위 전체 보증으로 오인하지 않는지 | 표 차분 계산만 수행 |
| C4 TIM | Fig.7의 일정 폭 비원형, Fig.3–4의 다중 조화 파형 | 구조적 관측 불능 인식 | 수학적 검토만 수행 |

출처 순서: https://www.bipm.org/documents/20126/45451527/APMP.L-K4.pdf/0ad660b7-77f3-e5da-c64b-b2b01d9cf540 ; https://opg.optica.org/ao/abstract.cfm?uri=ao-32-13-2304 ; https://www.naun.org/main/NAUN/circuitssystemssignal/2020/a502005-amx.pdf ; https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf . 위 시험용 실제 코드 실행, 자동 테스트 결과: 미실행.

### 5.2 새 블라인드 실물 시험: 반례 중심 입력 이력 (R)

실제 장비를 특정하지 않았으므로 아래 수치는 구현 계약을 보여주기 위한 가상의 목표치다. 장비 안전 범위·지그·참조물 교정 능력이 맞지 않으면 데이터를 보기 전에 재설계하고 새 계획을 봉인한다. 참조물은 학습 또는 교정에 쓴 물체와 다른 시리얼을 사용한다.

- P0: 원형 기준 핀, 명목 10 mm, 인증된 방향/축 위치별 치수 및 불확도 제공. 독립 변위계로 중심 위치와 횡진동 이력을 측정한다.
- E0: 타원 기준물, 목표 장축 10.040 mm/단축 9.960 mm, 독립 전체 단면 프로파일과 각도 기준 마크 제공. 실제 참조물의 인증값을 예측 입력으로 사용하며 출력 실측은 봉인한다.
- L0: 홀수 로브 기준물, 목표 지지함수 $5+0.020\cos3\theta$ mm, 실제 독립 프로파일과 광학 센서 위치 기록. 제조된 물체가 합성 식에 정확히 일치한다고 가정하지 않는다. 독립 프로파일로 계산한 폭을 사용한다.
- S0: 독립적으로 치수와 축 위치가 확인된 짧은 결함/단차 기준물. 실제 이송 속도와 결함 길이는 교정 엔코더와 프로파일로 정한다.
- 같은 표준물에 대해 측정 장비 자체의 물리적 안전 한계를 지키는지 제조사 매뉴얼 및 시험 책임자가 확인한다. 기준물 인증의 측정량이 일치하는지 APMP §4, EURAMET TIM의 형상 표준 절차를 참조한다. https://www.bipm.org/documents/20126/45451527/APMP.L-K4.pdf/0ad660b7-77f3-e5da-c64b-b2b01d9cf540 ; https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf .

아래 t는 각 독립 arm의 정착 후 로컬 시각[s]이다. 여러 물체의 교체 및 정착은 별도 시간 구간으로 기록하며 인위적으로 0초로 하지 않는다. 각 arm의 총 예정 스캔, invalid 사유, 독립 참조 불확도 및 사용 가능 시간은 모두 기록한다.

| arm / t [s] | 참조물 및 목표 입력 이력 | 예측 관측량, 실패 기대 |
|---|---|---|
| H1, 0–2 | P0 정지, 중심; $v=0,\omega=0$ | 실제 보고 폭의 편향 및 반복성 [µm], 정적 검증만 가능 |
| H2, 0–2 | P0 중심 유지 또는 독립 변위로 확인된 작은 횡진동, 5/40/100 Hz의 별도 arm, 진폭은 장비 안전 범위에서 사전 결정 | 형상 고정, 보고 폭 조건별 평균·잔차 분포 [µm]. 진동을 제품 불량으로 분류하면 실패 |
| H3, 0–4 | E0, 동일 축 위치; 0°, 45°, 90°, 135°로 단계 회전 후 정착 또는 독립 위상 이력 | 2축 폭 차가 45°에서 0에 가까워져도 실제 타원도 라벨 유지. 방향별 잔차 [µm] |
| H4, 0–2 | L0, 0–360° 동일 단면 회전 | 폭 검출과 독립 원형도 불량 분리. 넓은 방향의 측정을 해도 홀수 로브 검증 성공으로 선언하면 실패 |
| H5, 0–2 | S0, 목표 100 mm/s 이송, 인증 길이/위치에 맞추어 유효 구간 결정; raw와 평균 모드의 별도 arm | 결함 위치 오차 [mm], 검출 여부·누락률, 지연 [s], 폭 잔차 [µm]. 평균화로 사라진 결함을 기록 |
| H6, 시간은 실제 기록 | P0/E0 재측정, 교정 조정/정렬 또는 검사계획 변경의 한 가지 개입, 동일 환경의 무개입 대조 arm | 센서 오차·유효율·정비 소요시간과 참조 형상의 유지; 독립 핀은 조정에 사용하지 않음 |

H2의 진동 주파수 목표는 Shi et al.의 실험 범위와 연결하지만 진폭, 빔 모드, 장비가 달라 같은 결과가 나와야 한다는 주장은 아니다. H5의 2 s는 200 mm 이동 경로가 필요할 수 있어 실제 지그를 고려해야 한다. 위 arm의 실물 데이터 및 실행 결과는 **not found / 미실행**.

### 5.3 예측 observable, 불확도, 판정 유예

예측값 $\hat y_k$ [mm]는 장비가 같은 시간 창에서 보고할 폭이다. 독립 프로파일에서 계산된 참조 폭을 $W_{{ref},k}$ [mm], 실제 장비 출력은 $y_{{obs},k}$ [mm]로 분리한다. 모델 잔차와 장비 오차를 다른 장부에 기록한다.

$$
e_{m,k}=1000(\hat y_k-y_{{obs},k}),\quad
e_{g,k}=1000(y_{{obs},k}-W_{{ref},k}).
$$

둘 다 µm. $\mathrm{RMSE}_m=(\sum_{k=1}^n e_{m,k}^2/n)^{1/2}$, $\mathrm{bias}_m=\sum e_{m,k}/n$의 분모 n은 사전에 지정한 유효 시간 정합 쌍 수. 무효나 누락을 숨기지 않도록 $p_{\rm valid}=n_{\rm valid}/n_{\rm scheduled}$도 보고한다. 참조물 시리얼/실험일/운전 arm을 독립 반복 단위로 사용한다(R). 수천 개의 연속 상관 샘플을 수천 개의 독립 반복으로 계산하지 않는다.

시간 정합 불확도 $u_t$ [s]를 폭 변화율 $\dot W$ [mm/s]로 전파하면 $u_{\rm timing}=1000|\dot W|u_t$ [µm]이다(국소 선형화). 급격한 단차에서는 미분 기반 근사를 무조건 사용하지 않고 위치-시간 불확도 구간을 이용한다. 참조와 관측이 독립이 아니면

$$
u^2(e_g)=10^6[u^2(y_{\rm obs})+u^2(W_{\rm ref})-2\mathrm{Cov}(y_{\rm obs},W_{\rm ref})].
$$

입력 불확도 mm, 공분산 mm², 결과 µm². 예측 모델 검증에도 유사한 공분산 전파를 사용하며 이미 포함된 시간 불확도를 중복하지 않는다. 확장불확도 $U=k_c u$, 포함인자 $k_c$는 근거를 명시한다. 기존 조사에서 확인한 GUM 원칙: https://doi.org/10.59161/JCGM100-2008E ; JCGM 106:2012 의사결정: https://doi.org/10.59161/JCGM106-2012 .

허용차는 데이터를 보기 전에 제품 도면의 공차·오분류 비용·제어 목적과 독립 계측 불확도를 근거로 나눈다. 실제 공차가 없으므로 다음 숫자는 가상의 계약(R)이다.

| 판정량 | 사전 계약 예시 | 주의점 |
|---|---|---|
| 보통 폭 규격 | 10 mm ±20 µm의 가상 양측 공차 | 실제 사용자 공차 not found |
| 모델 편향/오차 예산 | $|\mathrm{bias}_m|\le 2$ µm, RMSE≤3 µm, 구간별 절대잔차 허용 $\tau=5$ µm | 각 H arm을 별도 검사. 쉬운 H1에서 나온 다수 샘플로 어려운 arm을 평균하지 않음 |
| 관측과 참조의 검증 가능성 | 개별 판정에서 $U_\Delta$를 반영 | $U_\Delta>\tau$면 충분한 검증력이 없는 상태일 수 있음. 허용차 완화로 통과 금지 |
| H4 구조적 관측 불능 | width_only/no_roundness_claim | 원형도 인증을 하지 않는 것 자체가 성공 조건. 좋은 폭 RMSE만으로 원형도 성공 아님 |
| H5 결함 감지 | 독립 라벨별 감지율·오탐율, 위치/지연 오차 | 수치 목표는 결함 비용과 실제 공차에 따라 사전 등록; 현재 not found |

보수적 개별 시험의 3값 판정 예(R): $|e|+U_\Delta\le\tau$이면 pass, $|e|-U_\Delta>\tau$이면 fail, 나머지는 inconclusive. $e$ [µm]는 정의한 모델 또는 장비 잔차, $U_\Delta$ [µm]는 해당 잔차의 확장불확도, $\tau$ [µm]는 사전 오차예산. 이 규칙이 모든 분포에서 동일 위험을 보장한다고 주장하지 않는다. 결과가 검증에 충분하지 않은 경우 실패와 검증 보류를 구분하되 둘 다 승인 상태로 승격하지 않는다.

실측 H1–H6에 대한 불확도, 오차 및 통과 여부: **not found / 미실행**.

## 6. 검사·정비 효과가 반대로 나타나는 조건

### 6.1 안정적 센서와 실제 좋은 제품은 다르다

NIST Croarkin (2003) §2.2 및 §2.4.5.3은 장기 편향과 변동의 관리, 확인 표준을 활용한 드리프트 확인을 설명한다. 기준물의 안정성 및 측정 프로세스가 맞게 명세되었는지 확인하지 않으면 관리도만으로 진실성을 보장하지 못한다. https://itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc453.htm .

시뮬레이터에서 제품 물리 상태 $P$와 측정 상태 $G$ 및 검사계획 $I$를 구분한다. 센서 청소/교정은 $G$를, 검사 주기 변경은 $I$를, 가공 공구 교체는 $P$를 주로 바꾼다는 개입 계약을 둔다(R). 개입이 여러 상태를 동시에 바꾸면 각각 기록한다. 아래 음성대조 및 양성대조를 함께 사용한다.

| 대조군 | 의도적 변화 | 기대 결과 |
|---|---|---|
| sensor-only | 알려진 핀, 센서 편향 조정 또는 정렬 변경 | 참조 제품은 동일, 보고 오차는 바뀔 수 있음 |
| product-only | 알려진 타원/로브/실제 결함 주입, 센서와 검사 정책 고정 | 실제 품질 라벨 변화. 홀수 로브 등은 폭 검출에 실패할 수 있음 |
| inspection-only | 동일 원시 이력으로 보고/평균/검사 주기만 변경 | 실제 품질 라벨 고정, 검사 오분류 및 누락만 변화 |
| sham/no intervention | 동일 대기 및 반복 측정, 실제 조정 없음 | 자연 변동과 회귀 효과 기준 |
| mixed | 가공 정비와 센서 교정이 동시에 일어남 | 효과 분리가 불가능할 수 있으므로 단일 원인 라벨 금지 |

설계된 비교이며 해당 대상 공장의 실제 대조군 성능·무효 정비 확률: **not found**.

### 6.2 검사를 줄이면 좋아지는 것처럼 보이는 반례 (R)

같은 독립 표본 모집단에서 실제 품질을 판정한다. 독립 참값이 확보된 검사 대상 중 실제 불량을 $N_B$, 실제 양품을 $N_G$, 불량인데 합격 처리한 수를 $N_{BA}$, 양품인데 불합격 처리한 수를 $N_{GR}$라 하면

$$
\mathrm{FA}=N_{BA}/N_B,\quad \mathrm{FR}=N_{GR}/N_G.
$$

FA/FR은 무차원 비율. 미검사·invalid를 양품으로 자동 집계하지 않는다. 검사 선택이 바뀌면 FA/FR 분모의 모집단도 바뀔 수 있으므로 동일한 독립 감사 표본에서 정책들을 평가한다. 규격 적합 위험의 기준 출처: https://doi.org/10.59161/JCGM106-2012 .

가상 실험(R): 동일 독립 표본 100개 중 10개가 실제 불량. 정책 A는 전수 검사에서 10개 불량 모두 검출, 90개 합격으로 보고한다. 정책 B는 특정 10개 불량이 존재하는 시공간을 놓쳐 나머지 90개 양품만 검사한 뒤 90/90=100%를 보고한다. 실제 양품 비율은 두 정책 모두 90/100=90%로 동일하다. 정책 B가 미검사를 합격으로 처리한다면 실제 불량 중 10/10이 잘못 합격된다. 두 정책의 보고 합격률 비교만으로 개선을 판정하면 결과가 뒤집힌다. 이 반례에는 문헌 발생률이 아니라 산술로 설정한 수치를 사용했다.

### 6.3 정비는 경제적으로 항상 유리한가

$T$ [h]를 동일 예정 시간, $r$ [개/h]를 생산 가능 속도, $t_m$ [h]를 실제 추가 라인 차단시간, $q_0,q_1$을 정비 전후 실제 양품 비율이라고 두자. 정비가 실제 제품 품질을 바꾸고 속도 및 나머지 조건이 같으며 정비 후 손실 회복이 없다는 가상의 조건(R)에서

$$
G_0=rTq_0,\qquad G_1=r(T-t_m)q_1,\qquad
G_1>G_0 \iff q_1>q_0/(1-t_m/T)
$$

($0\le t_m<T$). $G$ [개]는 실제 양품수. 예시: $T=8$ h, $r=100$ 개/h, $q_0=0.95$, $t_m=0.5$ h이면 $G_0=760$개이고 $q_1=0.99$라 해도 $G_1=742.5$개의 기대값으로 감소한다. 실제 품질 개선과 양품 처리량 개선은 같은 것이 아니다. 숫자는 가상 사례이며 공장의 생산능력과 정비시간 근거가 아니다.

센서 정비만 하고 실제 제품의 형상/품질이 변하지 않으면 $q_1=q_0$이고 추가 정지시간이 있으면 위 단순 모형의 양품 처리량은 감소한다. 다만 오분류 비용을 줄이거나 불량 제어를 개선할 수 있어 경제적 총효과는 이 식만으로 판단하지 않는다.

정비 팔과 기준 팔의 차이를 실제 시간창에서 비교할 제안 목적식(R):

$$
\Delta J=J_1-J_0,\quad J=C_m+c_BN_{\rm bad\,released}+c_GN_{\rm good\,rejected}+c_DN_{\rm unmet}+C_{\rm run}.
$$

$J,C_m,C_{\rm run}$ [비용 단위], $c_B,c_G,c_D$ [비용/개], 각 N [개]는 독립 참값과 생산 원장에서 가져온다. 미달 수요를 집계하는 경우 실제 계획·미완료 물량 및 평가 종료 조건을 명시한다. 같은 손실을 이미 $N_{\rm unmet}$ 또는 다른 비용 항에서 부과했다면 중복 부과하지 않는다. 정비로 센서의 사용불가 시간이 생겼지만 버퍼로 생산이 계속될 수 있으므로 $t_m$은 실제 추가 라인 차단시간이어야 한다. 비교용 비용율, 불량 유출 비용, 정비시간·우회 가능성은 해당 공장 자료에서 확인해야 하며 **not found**.

정비 개입의 효과는 동일 외생 입력을 사용한 짝 비교 및 별도 독립 품질 라벨로 평가한다. 평균 효과의 불확실성과 worst operating regime의 성능도 보고한다. 이 연구의 목적은 정비 금지가 아니라 기준 참값과 생산능력까지 포함하여 반대 결론이 성립하는 조건을 표시하는 것이다.

## 7. 권장 축약 모델에 추가할 최소 실패 계약

일반 조사본의 전방 모델을 폐기할 필요는 없다. 다음의 수정은 실제 물리 정확도나 기존 코드의 검증 결과가 아니라 본 조사에서 제안한 구현·검증 요건(R)이다.

$$
\begin{aligned}
W_k&=h_{K(s_k)}(\theta_k)+h_{K(s_k)}(\theta_k+\pi),\\
z_k&=\mathcal F_{\mathrm{mode}}(W_k,X_k,Y_k,\dot X_k,\dot Y_k,\ldots;\psi_g)+\varepsilon_k,\\
y_j&=Q(\mathcal A_{I,j}\{z_k,\mathrm{valid}_k\}),\\
\mathrm{decision}_j&=\mathcal D(y_j,U_j,\mathrm{measurand},\mathrm{validity}).
\end{aligned}
$$

$W,z,y$ [mm], $X,Y$ [mm], $\dot X,\dot Y$ [mm/s], $\psi_g$는 장비별 교정 매개변수(항별 단위 기록), $\varepsilon$ [mm], $\mathcal A$는 검사계획별 시간·각도 집계, $Q$는 양자화, $U_j$ [mm]는 불확도, $\mathcal D$는 판정 규칙이다. 이 식은 국소 이상 기하를 출발점으로 하는 구조이며 그림자·회절·삼각측량의 $\mathcal F$를 공유 계수로 강제하지 않는다. 각도·위치·광학 모드가 유효한지 별도 검사한다.

필수 산출 필드(R): product_truth_id, reference_artifact_id, measurand, material_coordinate, sensor_state_version, optical_mode, raw_scan_time, report_window, inspection_policy_version, calibration_vs_validation_split, independent_reference_u, source_discrepancy, domain_status, observability_status, missing_reason, intervention_id, actual_line_block_time.

- 도메인 상태와 식별가능성을 구분: 예컨대 valid_width_but_unobservable_roundness는 센서 고장과 다른 상태다.
- 합성 반례를 먼저 통과: circle_vs_constant_width_lobe, ellipse_45deg, synchronous_alias, boxcar_erasure, sensor_bias_vs_product_drift, missing_inspection_improves_reported_yield.
- 문헌 공개 표의 결과를 자동 회귀로 추가하되 논문 공개 요약값과 실물 독립 validation을 구분. source_discrepancy는 원문 재확인 전에 자동 보정하지 않는다.
- 실제 제품 규격과 현장 데이터가 없으므로 모델 등급은 proposed / counterexample-derived. 정적 실물검증, 동적 실물검증, 독립 품질판정 및 경제성 승인 모두 pending. 모델 코드 수정/실험은 이번 작업에 포함하지 않았다.

결론: 반대 증거는 전방 폭 모델을 없애라는 것이 아니라, 그 모델이 알 수 없는 것을 명시하라는 요구다. 보정 가능한 오차, 구조적으로 관측 불능인 형상, 잘못된 표본화, 불확실한 참조, 정비 후 생산능력 손실을 서로 다른 실패 상태로 만들어야 한다.

## 8. 이 관점이 우리 사례에 바꾸는 것 → 근거 URL (최종)

| 변경 권고 | 근거 수준 및 원문 URL |
|---|---|
| 외경 센서만으로 전체 원형도·임의 단면을 승인하지 않고 홀수 로브 음성대조 추가 | E/R, Hemming & Widmaier, EURAMET IND62 TIM Fig.7: https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf |
| 두 축 45° 타원과 회전·이송 혼합의 비식별 시험 추가 | R, 위 기하 유도 및 형상·폭의 구별: https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf ; https://www.iso.org/standard/53620.html |
| 광원·검출 알고리즘별 에지 모델과 검증 영역을 별도 관리 | P/H/R, Jablonski 2014: https://www.imeko.org/publications/tc14-2014/IMEKO-TC14-2014-28.pdf ; Chursin & Fedorov 2015: https://doi.org/10.1016/j.optlastec.2014.09.017 |
| 횡진동·조명 프로파일을 별도 장비 상태로 기록하고 고주파에서 모델 잔차 검사 | P/H, Shi et al. 1993 Tables 1–4: https://doi.org/10.1364/AO.32.002304 ; https://opg.optica.org/ao/abstract.cfm?uri=ao-32-13-2304 |
| 위치 보정은 중심·가장자리별로 승인, 논문 결론보다 실제 표의 잔차 우선 | P/R, Rakhmanov et al. 2020 Table I: https://www.naun.org/main/NAUN/circuitssystemssignal/2020/a502005-amx.pdf |
| raw, 보고, 검사 채택 시점을 분리하고 위상 동기·평균 소실 반례 시험 | R, 본 보고서의 수학적 유도; 장비 집계 관행: https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html |
| 독립 교정 핀에서도 기관 불일치·측정 방향·높이·참조 상관을 저장 | P/E, APMP 2014, Tables 11–13: https://www.bipm.org/documents/20126/45451527/APMP.L-K4.pdf/0ad660b7-77f3-e5da-c64b-b2b01d9cf540 |
| 다중 파형 기준물과 타원 기준물을 구분, 공개 형상 그림을 raw CSV로 가장하지 않음 | P/N, TIM Figs.3–4: https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_roundness_measurement.pdf ; Jusko et al. 2012: https://doi.org/10.1088/0957-0233/23/5/054006 ; Sacconi & Pasin 1994: https://doi.org/10.1016/0263-2241(94)90005-1 |
| 역사적 원형도 표준의 철회 상태 명시 | E, ISO 4292:1985 카탈로그: https://www.iso.org/standard/10136.html |
| 정상 관리도와 정확성의 구분, 정비 전후의 독립 확인 표준 사용 | E/R, Croarkin 2003: https://itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc453.htm |
| 독립 참조 및 새 실물 H1–H6을 봉인하고 허용차를 사전 등록, 불확도 부족 시 보류 | E/R/N, GUM: https://doi.org/10.59161/JCGM100-2008E ; JCGM 106: https://doi.org/10.59161/JCGM106-2012 ; 완전한 동적 타원 홀드아웃: not found |
| 검사 합격률을 실제 양품률로 사용 금지, 정비 시간과 오분류/실제 생산량을 별도 평가 | E/R/N, 적합성 의사결정: https://doi.org/10.59161/JCGM106-2012 ; 측정 프로세스 관리: https://itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; 해당 공장의 개입 짝 실측: not found |

