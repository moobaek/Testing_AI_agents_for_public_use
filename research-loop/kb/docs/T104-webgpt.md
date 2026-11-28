---
id: T104-webgpt
question_id: T104
domain: quality-metrology-maintenance
source: webgpt
title: 비접촉 외경 측정의 정렬·형상 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LENGTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T104 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T104 연구 보고서 — 레이저 마이크로미터의 보고 직경, 제품 형상과 계측 오차의 분리

조사일: 2026-11-28. 대상: 이동하는 봉재·선재·원통형 제품의 비접촉 외경 계측을 이산시간 제조 시뮬레이터에 연결하는 축약 모델. 조사 방식: 일반 웹 검색, 표준 발행기관·국가 계량기관·논문 원문·제조사 기술문서 확인. 딥리서치 미사용.

## 0. 결론 및 근거 판정

**권고: 실제 단면의 방향별 투영 폭을 계산하는 기하 모델과, 그 폭을 장비가 어떻게 관측하고 집계하는지 기술하는 계측 모델을 분리한다.** 초기 구현은 원형/타원형 단면, 이동·회전·기울기, 장비별 선형 교정과 위치 오차, 시간에 따른 영점 변화, 반복 오차, 표본화·평균·양자화 및 유효성 플래그로 구성한다. 제품의 실제 직경 또는 면적을 장비 표시값으로 덮어쓰지 않는다.

- **확립:** 평행 투영에서 볼록 단면의 폭은 두 평행 지지선 간 거리다. 원형이면 직경, 타원이면 방향에 따라 다른 값이다. 여러 방향의 평균 폭과 면적 등가 직경 및 원형도는 서로 다른 측정량이다. ISO 2971 및 CORESTA Guide 10의 원리와 METAS의 원통 직경 비교를 근거로 한다. https://www.iso.org/standard/54738.html ; https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf ; https://oar.ptb.de/files/download/681c517853218de84f08e68b
- **확립:** 측정 결과에 대한 불확도와 제품의 규격 적합 여부는 구분해야 한다. 측정모델, 입력량 간 공분산 및 의사결정 위험을 고려한다. https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012
- **관행·장비별 조건:** 기준 핀을 이용한 교정, 위치별 오차 확인, 일정 시간의 평균, 환경 관리 및 청소는 실제 계측 시스템에서 사용한다. 어떤 범위와 계수를 쓸지는 장비·설치·측정 모드에 종속된다. https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm
- **논쟁적이거나 일반화 불가:** 광학 방식의 직경과 접촉식 직경을 언제나 동일시하는 것, 두 방향만으로 임의 단면의 원형도를 계산하는 것, 제조사 최대허용오차를 정규분포 표준편차로 해석하는 것, 정적 교정으로 고속 이동의 동적 정확도를 보증하는 것은 지지하지 않는다. 서로 다른 측정량의 차이는 실제 관측된 문제다. https://oar.ptb.de/files/download/681c517853218de84f08e68b ; https://www.iso.org/standard/53620.html ; https://doi.org/10.59161/JCGM100-2008E
- **증거 공백:** 독립 교정된 타원 표준의 축 길이·각도별 참값·불확도와 레이저 마이크로미터의 시간별 표시값, 이동 속도, 회전 이력이 모두 들어 있는 공개 원시 데이터: **not found**. 독립 장비에서 검증된 범용 위치·오염·정비 드리프트 계수: **not found**. 아래 공개 핀 데이터는 부분 검증 근거이지, 이 공백을 메우는 완전한 동적 벤치마크가 아니다.

근거 등급: E = 확립된 기하·계량 원리 또는 적용 범위가 명시된 표준, P = 특정 장비/조건에서 공개된 실험 또는 교정 결과, M = 제조사 사양·사용 지침, R = 본 연구의 설계 권고·유도식·시험 계획, N = not found. 수식의 수학적 유도, 가상의 입력 및 판정 계약 예시는 R이며 실제 계수 측정 결과로 주장하지 않는다.

### 가정과 조사 한계

1. 불투명하고 단면이 국소적으로 볼록한 원형 또는 타원형 봉재를 1차 범위로 한다. 반투명 섬유, 회절 기반 극세선 측정, 비볼록 단면, 모서리의 복합 산란은 별도 모델 후보다.
2. 레이저 주사형과 LED/CCD 그림자형은 광학 기하를 공유할 수 있지만 노출·주사 시간, 교정계수와 오차 모델은 따로 둔다. 장비가 아직 특정되지 않았으므로 제조사의 서로 다른 사양을 평균하여 가상 장비를 만들지 않는다.
3. 시뮬레이터의 생산 틱과 광학계의 측정 시각은 독립이다. 초 단위 물리 시간으로 연결하며 특정 공장의 틱 길이, 재질, 공차, 실제 장비 모델, 정비 소요시간은 가정하지 않는다.
4. 원문을 읽어 얻은 표와 원시 스캔 파일을 구별했다. 주요 PDF는 웹에서 추출된 본문과 표를 읽었으나 페이지 이미지 조회는 캐시 오류로 실패하여 원본 화면과의 별도 육안 대조는 하지 못했다. 따라서 수치 채택 전에 원문 표의 행·열·단위 재확인을 권고한다. 출판사가 초록만 제공한 경우는 초록 수준으로 표시했다. 완전한 공개 데이터가 없다는 것은 이번 검색에서 not found라는 뜻이며, 존재하지 않는다는 단정이 아니다.

## 1. (a) 공정 경계 및 계측해야 할 입력·출력

### 1.1 공정 경계와 상태 소유권

계측기의 입력은 생산 공정에서 만들어진 물체와 그 운동, 계측기 내부 상태, 측정 계획이다. 출력은 시간표시를 가진 방향별 폭, 가공된 표시값 및 상태 플래그다. 물리적으로 실제 단면을 바꾸는 가공·마모와, 센서의 정렬·교정·오염을 바꾸는 계측 개입을 별도 사건으로 기록한다. 계측기 정비는 일반적으로 장비 사용설명서에 점검·교정·청소 절차가 있지만 그 소요시간은 현장 자료가 필요하다. https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

다음은 시뮬레이터용 권장 상태 스키마(R)다. 길이는 내부적으로 mm, 시각은 s, 각은 rad, 온도는 °C 또는 절대온도 K로 명시하며 보고 잔차는 µm로 통일한다.

| 상태/입출력 | 기호·단위 | 독립 측정 및 기록 방법 |
|---|---|---|
| 제품 ID·물질 좌표·형상 | $s$ [mm], $A,B$ [mm], $\phi$ [rad], 단면 프로파일 | 기준 온도에서 접촉식 길이 비교기/CMM/원형도 측정기로 독립 측정하고 위치·방향·교정성적서 ID 보존 |
| 실제 단면적과 등가 직경 | $S$ [mm²], $D_A$ [mm] | 독립 프로파일에서 적분 또는 타원 적합; 광학 표시값으로 대체하지 않음 |
| 물체 중심과 축 방향 | $X,Y$ [mm], $\mathbf u$ [무차원 단위벡터] | 정렬 지그, 두 위치의 중심, 좌표 측정, 영상/변위센서로 기록 |
| 선재 이동·회전 | $v$ [mm/s], $\omega$ [rad/s] | 교정된 엔코더, 회전 기준 마크·타코미터, 공통 시각 기준 |
| 광원·광학 기하 | $\lambda$ [nm], 광축, 주사 방향, 광속 프로파일, 주사속도 $v_{\rm scan}$ [mm/s], 측정영역 [mm] | 장비 도면/사양, 제조사 정렬 절차, 기준 물체의 공간 격자 시험, 허용되는 경우 빔 프로파일러 |
| 온도·환경 | $T_p,T_g$ [°C], 상대습도 [%], 오염 상태 | 제품·계측기·주변 온도 별도 센서, 청소 전후 라벨, 환경 기록 |
| 장비 교정 | $g$ [무차원], $b$ [mm], 위치 보정 맵 [mm], 상태 버전 | 독립 기준 핀과 공간별 측정값, 영점 확인, 교정 전후 결과 |
| 표본화와 집계 | $f_s,f_o$ [Hz], $N$ [개], 지연 [s], $q$ [mm] | raw scan과 표시 출력 각각 타임스탬프, 트리거, 출력 모드, 평균 개수 및 유효 표본 수 |
| 계측 결과 | $y$ [mm], valid, quality code | 실제 사용자의 보고 직경, 단위, 집계 창 시작/종료, 상태 코드 |
| 정비 및 검사계획 개입 | 개입 ID, 시작/종료 [s], 대상 ID, 전후 상태 | 설비 사용 불가 시간, 실제 라인 정지/우회/버퍼, 검사 기준과 샘플링 변경을 기록 |

추적성 및 측정량 정의 근거: EURAMET Calibration Guide No. 6, Version 3.0 (2024), Extent of Calibration for Cylindrical Diameter Standards, https://www.euramet.org/download?tx_eurametfiles_download%5Baction%5D=download&tx_eurametfiles_download%5Bcontroller%5D=File&tx_eurametfiles_download%5Bfiles%5D=51187&tx_eurametfiles_download%5Bidentifier%5D=%252Fdocs%252FPublications%252Fcalguides%252FI-CAL-GUI-006_Calibration_Guide_No._6_web.pdf ; ISO 12181-1:2011, https://www.iso.org/standard/53620.html ; NIST/SEMATECH Engineering Statistics Handbook, Measurement Process Characterization, https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm . 정렬 및 샘플링 장비 사례: Mitutoyo LSM-02-A/30-A 사용자 설명서 및 카탈로그, https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc ; https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html .

### 1.2 빔 기하 및 정렬을 어떻게 측정할 것인가

**광학계의 빔 직경과 제품의 외경은 서로 다른 측정량이다.** ISO 11146-1:2021은 레이저 빔 폭·발산각·빔 전파비 측정 표준이다. 레이저 마이크로미터의 제품 외경 교정 표준으로 그대로 쓰지 않는다. Shao Yang (2010), NIST Special Publication 250-87, Calibration Service for Instruments that Measure Laser Beam Diameter, 는 빔 직경 계측기의 교정을 다룬다. https://www.iso.org/standard/77769.html ; https://www.nist.gov/publications/calibration-service-instruments-measure-laser-beam-diameter ; https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication250-87.pdf

권장 절차(R):

- 광선 진행 방향을 $y$, 외경을 주사하는 방향을 $x$, 정상 이송축을 $z$로 정의한다. 헤드 간 거리와 중심, 각도, 외경 측정 영역, 유효 광학 깊이를 기록한다. 기준 핀을 중심·중간·경계에서 측정하여 위치별 편차를 추정한다. 좌표계 표준화와 교정은 제조사 정렬 절차에 따라 실시한다. https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc
- 개방된 시험 광학계 또는 제조사가 허용하는 시험 포트에서 빔 프로파일을 측정한다. 정규화한 강도 분포 $I(x)$에서 $\bar x=\int xI(x)dx/\int I(x)dx$, $D_{4\sigma,x}=4\sqrt{\int(x-\bar x)^2I(x)dx/\int I(x)dx}$를 사용한다. $D_{4\sigma,x}$ [mm]는 2차 모멘트 기반 빔 폭이다. 광학 깊이별로 중심·폭을 기록하여 광축 기울기와 발산을 구한다. 칼날 주사법을 쓰면 보정된 위치와 투과광 전력의 곡선으로 에지 응답을 확인한다. 밀폐형 장비를 임의 분해하는 방법은 권장하지 않는다. 원리: https://www.iso.org/standard/77769.html ; https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication250-87.pdf
- 주사형은 정해진 두 에지의 통과 시각 차와 독립 교정된 거리로 주사속도 및 위치-시간 맵을 점검하고, 실제 처리 지연은 공통 시간 기준의 입력 트리거와 출력으로 측정한다. 제조사 명목 주사율과 출력 메시지율을 구분한다. 제품에 축 방향으로 급격한 형상 변화가 있는 경우, 동일 깊이의 교정된 계단형 시험물을 사용해 광학 footprint와 시간 응답을 별도로 측정할 것을 제안한다. 장비 주사·교정 원리: https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf ; https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc
- 기준 핀 자체의 진원도·테이퍼·직경 교정 방향을 기록한다. EURAMET Guide 6은 중심 부근의 제한된 방향·위치에서 적어도 다섯 번의 측정으로 국소적 형상 영향을 조사하는 절차(각도 ±10° 또는 원주상의 ±1 mm 중 더 작은 범위, 축 방향 ±1 mm의 예)를 다룬다. 전체 원형도 프로파일을 대체하지 않는다. https://www.euramet.org/download?tx_eurametfiles_download%5Baction%5D=download&tx_eurametfiles_download%5Bcontroller%5D=File&tx_eurametfiles_download%5Bfiles%5D=51187&tx_eurametfiles_download%5Bidentifier%5D=%252Fdocs%252FPublications%252Fcalguides%252FI-CAL-GUI-006_Calibration_Guide_No._6_web.pdf

장비 내부의 실제 빔 폭, 축 방향 footprint, 에지 검출 임계값과 그 불확도, 주사 위상별 속도 맵의 보편적인 공개 범위: **not found**. 파장으로 빔 폭이나 외경 정확도를 대체하지 않는다.

## 2. (b) 표준·측정량과 지배 방정식

### 2.1 적용 가능한 표준 및 권위 자료

| 문헌·기관·연도 | 적용 내용 | 적용 한계 및 원문 URL |
|---|---|---|
| ISO 2971:2013 | 광학 비접촉 방식의 명목상 원형/타원형 궐련 및 필터 봉의 직경·타원도 | 담배 제품 분야 표준이며 일반 금속 선재의 인증 규격이 아님. https://www.iso.org/standard/54738.html ; 공개 본문 미리보기 https://www.iteh.eu/catalog/standards/sist/7a76c116-a219-4740-a20a-4cc46e0e8cbd/sist-iso-2971-2014 |
| ISO 14405-1:2025 | GPS 선형 크기의 명세 | 어떤 크기 연산자를 적용할지 제품 도면에서 결정; 단면적과 동일하다는 뜻 아님. https://www.iso.org/standard/14405-1 |
| ISO 12181-1:2011 | 원형도 관련 용어와 측정량 | 폭 극값 차만으로 완전한 원형도 프로파일을 대체할 수 없음. https://www.iso.org/standard/53620.html |
| ISO 1:2022 | 기하·치수 특성 명세의 표준 기준 온도 | 기준 온도와 실제 측정 온도를 구분. https://www.iso.org/standard/80702.html |
| ISO 11146-1:2021; Yang, 2010, NIST SP 250-87 | 빔 폭·전파 특성, 빔 직경 계측기 교정 | 제품 외경 교정과 별개. https://www.iso.org/standard/77769.html ; https://www.nist.gov/publications/calibration-service-instruments-measure-laser-beam-diameter |
| CORESTA Physical Test Methods Subgroup, Guide No. 10, March 2020 | 광학 직경·타원도, 방향별 스캔, 정렬, 검사/교정 | 담배·필터 제품 실험; 기하 원리와 수치 적용 범위를 구분. https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf |
| EURAMET Calibration Guide No. 6, v3 (2024) | 원통형 길이 표준의 교정 범위와 형상 영향 | 교정성적서가 어떤 방향·위치를 대표하는지 확인. https://www.euramet.org/download?tx_eurametfiles_download%5Baction%5D=download&tx_eurametfiles_download%5Bcontroller%5D=File&tx_eurametfiles_download%5Bfiles%5D=51187&tx_eurametfiles_download%5Bidentifier%5D=%252Fdocs%252FPublications%252Fcalguides%252FI-CAL-GUI-006_Calibration_Guide_No._6_web.pdf |
| JCGM 100:2008; JCGM GUM-6:2020; JCGM 106:2012 | 불확도 전파, 측정모델, 적합성 의사결정 | 성능 사양을 곧바로 통계적 불확도로 변환하지 않음. https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGMGUM-6-2020 ; https://doi.org/10.59161/JCGM106-2012 |
| NIST/SEMATECH e-Handbook, Measurement Process Characterization, Croarkin (2003) | 반복성·재현성·안정성·편향·선형성 검토 | 실제 데이터로 계측 프로세스를 특성화. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |

공개 ISO 카탈로그의 범위 및 ISO 2971 본문 미리보기까지 확인했다. 다른 ISO 표준 전체 유료 본문을 열람한 것으로 주장하지 않는다. 특히 ISO 2971의 성능 기준을 다른 산업의 필수 요구로 승격하지 않는다.

### 2.2 이상적인 투영 폭: 실제 단면과 표시 직경의 구분 (E/R)

단면 $K(s,t)\subset\mathbb R^2$를 재료축에 수직인 평면에서 정의한다. $\mathbf n=(\cos\theta,\sin\theta)$는 단면에서의 측정 방향 단위벡터, $\theta$ [rad]는 기준 방향부터의 각도, $\mathbf r$ [mm]는 단면 점이다. 지지함수와 폭을 다음과 같이 정의한다.

$$
h_K(\mathbf n)=\max_{\mathbf r\in K}\mathbf n^\top\mathbf r,\qquad
W_K(\theta)=h_K(\mathbf n)+h_K(-\mathbf n).
$$

$h_K,W_K$ [mm]. 이는 광선에 수직인 두 극단 위치의 차다. 좌표 평행이동은 이상적 폭에서 소거된다. 그러나 실제 계측기에 위치 의존 오차가 없다는 뜻은 아니다. 비볼록 단면의 외곽 투영은 볼록껍질과 구별되지 않으므로 이 방식만으로 내부 오목함이나 구멍은 복원할 수 없다. 수학적 정의 및 유도(R), 광학 직경 원리(E): https://www.iso.org/standard/54738.html ; https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf

타원의 전체 장축과 단축 길이를 각각 $A\ge B>0$ [mm], 장축 방향을 $\phi$ [rad]라 두면, 단면 좌표에서 지지함수의 극값을 취해

$$
W(\theta)=\sqrt{A^2\cos^2(\theta-\phi)+B^2\sin^2(\theta-\phi)}.
$$

원형 $A=B=D$이면 모든 $\theta$에서 $W=D$. 반면 타원 중심을 통과하는 방향별 현 길이는

$$
L_{\rm chord}(\theta)=\frac{AB}{\sqrt{B^2\cos^2(\theta-\phi)+A^2\sin^2(\theta-\phi)}}.
$$

따라서 현 길이를 투영 폭으로 사용하면 일반적으로 틀린다. 면적 $S=\pi AB/4$ [mm²], 면적 등가 직경 $D_A=\sqrt{AB}$ [mm]. 방향 평균 폭 및 둘레 등가 직경은

$$
\bar W=\frac{1}{\pi}\int_0^\pi W(\theta)d\theta=\frac{P}{\pi},\qquad D_P=P/\pi ,
$$

여기서 $P$ [mm]는 볼록 단면의 둘레다. 마지막 등식은 볼록체의 평균 폭과 둘레의 관계이며 CORESTA Guide 10 §2 및 ISO 2971의 원리와 일치한다. 타원 투영과 현·면적 식은 이 기하 정의에서 본 보고서가 직접 유도했다. https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf ; https://www.iso.org/standard/54738.html

절대 타원도 및 상대 타원도는 ISO 2971의 정의를 채택할 경우 다음과 같다.

$$
O_{\rm abs}=W_{\max}-W_{\min},\quad
O_{\rm rel}=100\,\frac{W_{\max}-W_{\min}}{\bar W}.
$$

$O_{\rm abs}$ [mm], $O_{\rm rel}$ [%], 분모는 평균 방향 폭 [mm]. 이상 타원에서 $W_{\max}=A,W_{\min}=B$. 절대 타원도와 상대 타원도를 명시하며, 상대값의 분모를 명목 직경·최대 직경 등으로 변경하는 다른 사내 정의와 혼용하지 않는다. 출처: ISO 2971:2013 §3 및 §4, https://www.iteh.eu/catalog/standards/sist/7a76c116-a219-4740-a20a-4cc46e0e8cbd/sist-iso-2971-2014 .

작은 타원도의 경우 $D_m=(A+B)/2$, $\delta=(A-B)/2$라고 하면

$$
W(\theta)=D_m+\delta\cos[2(\theta-\phi)]+O(\delta^2/D_m).
$$

$D_m,\delta$ [mm]. 각도 두 배의 변동이므로 타원형 제품의 회전은 외경 신호에 2차 조화성분을 만들 수 있다. 이를 계측기 진동 또는 영점 드리프트로 바로 분류하면 안 된다. 이 식은 위 타원식의 1차 전개(R)다.

타원 가정하에 독립 각도에서 $W^2$를 회귀하는 방법:

$$
W^2=c_0+c_c\cos2\theta+c_s\sin2\theta,\quad R=\sqrt{c_c^2+c_s^2},
$$
$$
A=\sqrt{c_0+R},\quad B=\sqrt{c_0-R},\quad
\phi=\tfrac12\operatorname{atan2}(c_s,c_c).
$$

$c_0,c_c,c_s,R$ [mm²]. 서로 독립인 최소 세 방향의 방정식이 필요하며, 오차가 있으면 더 많은 각도와 양의 고윳값 제약을 사용한다. $A=B$인 경우 장축 방향은 식별되지 않는다. 한 방향 또는 두 직교 방향만으로 미지의 $A,B,\phi$를 일반적으로 모두 식별할 수 없다. 이 결과는 선형대수에 따른 직접 유도(R)다. 임의 단면의 원형도/비대칭 형상은 독립 프로파일로 검증한다. https://www.iso.org/standard/53620.html ; https://oar.ptb.de/files/download/681c517853218de84f08e68b

### 2.3 기울기, 위치, 이동하는 제품의 폭 (E/R)

무한히 긴 직선 원통이 명목 $z$축에서 주사 방향 $x$로 $\gamma$만큼 기울고 광선이 $y$방향일 때, 이상적인 고정 높이의 주사 폭은

$$
W_{\rm tilt}=D/\cos\gamma,\qquad \Delta W=D(\sec\gamma-1).
$$

$D,\Delta W$ [mm], $\gamma$ [rad]. 작은 각이면 $\Delta W\approx D\gamma^2/2$. CORESTA Guide 10 §2.5.1의 기울기 사례와 동일한 기하이며, 이 식을 임의 축 방향의 기울기에 그대로 적용하지 않는다. https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf

3차원 일반화(R): $\mathbf k$는 광선 진행 방향, $\mathbf n$은 센서 주사 방향, $\mathbf u$는 실제 재료축 단위벡터이며 $\mathbf k\perp\mathbf n$. 직선 프리즘이고 $\mathbf k$와 $\mathbf u$가 평행하지 않다면

$$
\mathbf m=\frac{\mathbf k\times\mathbf u}{\|\mathbf k\times\mathbf u\|},\qquad
W_{\rm geom}=\frac{W_K(\mathbf m)}{|\mathbf m\cdot\mathbf n|}.
$$

$\mathbf m$은 재료축에 수직이면서 광선에 수직인 단면 지지방향이다. 분모는 측정선에서 폭 방향으로의 투영률이다. $\mathbf m\cdot\mathbf n$이 0에 가까우면 교차가 불량한 기하이므로 이 축약 모델의 결과를 무효 처리한다. 빔 진행 방향만의 축 기울기는 이상적인 무한 원통 투영에서 주사 폭을 확대하지 않을 수 있다. 유한 길이·축 만곡·테이퍼·주사면 부근 끝단에는 이 유도를 그대로 적용하지 않는다. 광학 기하 원리의 근거: https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf

물질 좌표 및 회전 이력:

$$
s(t)=s_0+\int_0^t v(\tau)d\tau,\qquad
\phi(t)=\phi_0+\int_0^t\omega(\tau)d\tau.
$$

$s$ [mm]는 계측 위치를 순차 통과하는 재료의 좌표로 정의한다. $v$ [mm/s], $\omega$ [rad/s]. 부호와 원점은 장비 좌표계와 연결한다. $A,B$는 $s,t$의 함수일 수 있으므로 다른 시각의 서로 다른 단면을 하나의 회전 단면으로 묶지 않는다. 이는 운동학적 정의(R)다.

온도 모델(R): 교정 기준 온도 $T_0$에서의 형상 $A_0,B_0$, 등방 선팽창계수 $\alpha_p$ [1/K], 실제 제품 온도 $T_p$ [°C]에 대해 국소 선형 근사

$$
A(T_p)=A_0[1+\alpha_p(T_p-T_0)],\quad
B(T_p)=B_0[1+\alpha_p(T_p-T_0)].
$$

재질과 온도에 따른 $\alpha_p$는 물성 라이브러리 또는 독립 실험으로 공급한다. 기준 온도와 장비의 열적 오차를 분리한다. ISO 1 및 비교 교정 실험의 근거: https://www.iso.org/standard/80702.html ; https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf . 해당 공장 재질·온도 이력과 실측 팽창계수: **not found**.

### 2.4 주사형 광학계의 시간 방정식

레이저 주사형에서 이동 광속이 제품의 왼쪽·오른쪽 극단을 통과하는 시각을 $t_L,t_R$ [s], 주사 위치를 $x_{\rm scan}(t)$ [mm]라고 하면 정지 물체와 이상적인 에지 검출의 경우

$$
W=x_{\rm scan}(t_R)-x_{\rm scan}(t_L).
$$

주사속도가 일정하면 $W=v_{\rm scan}(t_R-t_L)$, $v_{\rm scan}$ [mm/s]. 회전 미러와 평행 주사 광학의 원리: CORESTA Guide 10 §2.4; https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf . 제조사 주사속도 사양: https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html

같은 방향으로 중심이 일정한 속도 $u_x$ [mm/s]로 움직이고 주사 중 폭이 변하지 않는다고 가정한 직접 유도(R):

$$
W_{\rm app}=\frac{v_{\rm scan}}{v_{\rm scan}-u_x}W,\qquad
W_{\rm app}-W=\frac{u_x}{v_{\rm scan}-u_x}W.
$$

이는 두 경계의 교차 시각을 풀어 얻은 결과다. $v_{\rm scan}>u_x$인 해당 주사 방향에서만 적용한다. 반대 방향 주사는 부호를 변경한다. LED 그림자 이미지에서 두 에지를 사실상 동시에 관측하는 방식에 같은 주사 시간 오차식을 기계적으로 적용하지 않는다.

주사 통과 시간 $\tau_{\rm cross}\approx W/v_{\rm scan}$ [s], 이 기간 재료 이동량 $\Delta s=v\tau_{\rm cross}$ [mm], 회전각 변화 $\Delta\phi=\omega\tau_{\rm cross}$ [rad]. 허용 예측 오차 예산 $\epsilon_{\rm dyn}$ [mm]에 대해

$$
|\partial_s W|\,|v|\tau_{\rm cross}
+|\partial_\phi W|\,|\omega|\tau_{\rm cross}
+\left|W_{\rm app}-W\right|
\le \epsilon_{\rm dyn}
$$

를 1차 보수적 적용성 점검식(R)으로 둔다. 기울기나 가속도에 따른 추가 항이 필요할 수 있다. 광학 축 방향의 footprint가 작고 형상 변화가 부드러운 경우에만 정규화된 커널 $K_z(\zeta)$ [1/mm], $\int K_z d\zeta=1$로 $W_f=\int K_z(\zeta)W(s+\zeta)d\zeta$라는 평균 근사를 사용한다. 실제 유한 폭 광학계는 에지 가림·임계값 검출의 비선형성을 갖기 때문에 단차에서 이 평균을 정확한 물리법칙으로 주장하지 않는다. 이동속도에 따른 보편적 허용치와 footprint 커널 실측값: **not found**.

### 2.5 축약 계측모델

개별 유효 스캔 $i$에 대한 전방 모델(R):

$$
z_i=(1+g_i)W_{{\rm geom},i}+b_i+p(X_i,Y_i,W_i)
+\beta_g(T_{g,i}-T_0)+e_{{\rm surface},i}+e_{{\rm dyn},i}+\varepsilon_i.
$$

| 기호 | 뜻·단위 | 초기 식별 및 제한 |
|---|---|---|
| $z_i$ | 필터 전 원시 보고 폭 [mm] | 원시 장비 출력 정의에 맞춤 |
| $g_i$ | 잔여 스케일 오차 [무차원] | 다수 직경의 교정, 교정 버전별 유지 |
| $b_i$ | 잔여 영점 오차 [mm] | 기준 핀 반복 측정, 정비 후 다시 확인 |
| $p(X,Y,W)$ | 중심 위치·직경에 따른 잔여 오차 [mm] | 2차원 격자에서 보정 잔차 맵; 선형/이차항은 데이터가 지지할 때만 |
| $\beta_g$ | 장비 열적 편향 기울기 [mm/K] | 제품 팽창을 별도로 보정한 참조 실험 |
| $e_{\rm surface}$ | 액막, 표면 반사 또는 광로 오염 영향 [mm] | 제품 오염과 센서 창 오염을 별도 상태로 관리 |
| $e_{\rm dyn}$ | 주사 및 이동에 의한 잔여 오차 [mm] | 동적 독립 실험으로 식별; 기하에서 이미 계산한 항 중복 금지 |
| $\varepsilon_i$ | 스캔 수준 잔여 확률오차 [mm] | 반복 시험, 자기상관 및 조건부 분산 조사 |

구조 근거는 GUM-6 측정모델, NIST 측정프로세스 분석, 그리고 위치/환경 영향 실험이다. 위 합산 형태는 본 보고서가 제안한 1차 국소 모델이지 논문에서 보편적 모형으로 검증된 식이 아니다. https://doi.org/10.59161/JCGMGUM-6-2020 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://doi.org/10.1016/j.measurement.2018.09.031 ; https://doi.org/10.1088/1361-6501/ac0ace

선택 확장(R):

$$
b_{i+1}=b_i+\mu_b\Delta t+\sigma_b\sqrt{\Delta t}\,\xi_i,
$$
$$
\varepsilon_{i+1}=\rho\varepsilon_i+\sigma_\varepsilon\sqrt{1-\rho^2}\eta_i,\quad |\rho|<1.
$$

$\mu_b$ [mm/s], $\sigma_b$ [mm/$\sqrt{\rm s}$], $\sigma_\varepsilon$ [mm], $\rho$ [무차원], $\xi,\eta$는 독립 표준 정규 혁신항(가정). 이산시간 간격 변화 시 AR(1)의 $\rho$를 그대로 쓰지 않고 연속시간 상관시간 모델 등을 통해 다시 계산한다. 실제 계측기의 랜덤워크 계수, 상관계수, 창 오염의 누적 법칙, 정비 후 복원률: **not found**. 근거 없이 임의 값을 실물 계수로 등록하지 않는다. 초기 버전은 교정 이력에서 얻은 구간별 $b$와 실측 잔차를 쓰고, 데이터 부족 상태를 명시한다.

### 2.6 표본화·집계·검사계획

보고값 $y_k$ [mm]를 다음과 같이 구현한다(R).

$$
y_k=Q_q\!\left(\sum_{i\in I_k}w_i z_i\right),\qquad
\sum_{i\in I_k}w_i=1,\quad Q_q(x)=q\,{\rm round}(x/q).
$$

$q$ [mm]는 표시 양자화 간격, $I_k$는 해당 보고 창에 포함되는 유효 스캔 집합, $w_i$는 집계 가중치. 유효한 스캔이 부족하면 NA/invalid를 반환한다. 실제 장비가 고정 창, 이동 평균, 최대/최소 모드 중 무엇을 사용하는지 별도 프로파일에 명시한다. 최대/최소 모드는 위 선형 평균식 대신 해당 연산자를 적용한다.

원시 균등 샘플링 $f_s$ [Hz], $N$개 박스카 평균에 대한 진폭응답과 중심 지연의 직접 유도(R):

$$
|H(f)|=\left|\frac{\sin(\pi f N/f_s)}{N\sin(\pi f/f_s)}\right|,\qquad
t_{\rm delay}=(N-1)/(2f_s).
$$

$f$ [Hz], 영분모에서는 극한값을 사용한다. 실제 통신·처리 지연은 추가한다. 동일 분산의 독립 표본이면 평균의 표준편차가 $1/\sqrt N$ 배지만, 상관이 있으면

$$
u_{\bar z}^2=\frac{\sigma^2}{N}
\left[1+2\sum_{j=1}^{N-1}(1-j/N)\rho_j\right]
$$

이다. $\sigma$ [mm], $\rho_j$는 $j$ 표본 간격의 자기상관. 제조사 반복성 수치에서 raw 스캔의 $\sigma$를 역산하려면 평균 조건과 상관을 알아야 한다. 불확도 근거: https://doi.org/10.59161/JCGM100-2008E ; 샘플/평균의 장비 예: https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html ; https://www.keyence.com/products/measure/micrometer/ls-7000/models/ls-7070/

이동 시 원시 샘플 간격 $\Delta s=|v|/f_s$ [mm]. 축 방향 결함의 파장 $\lambda_s$ [mm]는 시간 주파수 $f_{\rm spatial}=|v|/\lambda_s$ [Hz]에 대응한다. 회전 주파수 $f_{\rm rot}=|\omega|/(2\pi)$ [Hz]에서 타원 성분의 1차 근사 주파수는 $2f_{\rm rot}$. 가정한 공간·회전 신호의 곱 변조를 포함하는 대역 제한 모델의 보수적 샘플 조건 예는 $f_s>2(|v|/\lambda_{\min}+2f_{\rm rot})$이다. 고차 조화성분, 급격한 흠집, 가변 속도, 보고 시 재표본화, 동기 오차가 있으면 추가 검증한다. 이 식은 위 운동학과 표본화 관계를 기반으로 한 본 보고서의 설계 조건(R)이지 제조사의 보증 속도가 아니다.

ISO 2971:2013 §5.2.1은 해당 담배/필터 봉 계측에서 반회전당 최소 32회(전회전 64회) 스캔과 0.01 mm 이하의 직경 측정 불확도를 요구한다. §4는 회전을 포함한 여러 방향의 측정을 기초로 한다. 이는 일반 금속 제품에 대한 의무 스캔 수가 아니다. https://www.iteh.eu/catalog/standards/sist/7a76c116-a219-4740-a20a-4cc46e0e8cbd/sist-iso-2971-2014

CORESTA Guide 10은 타원도 약 40% 미만의 이론 사례에서 전회전 36방향 측정으로 평균 직경 차 약 1 µm, 상대 타원도 차 약 1%p 수준을 제시하고, 타원도 30% 미만의 실험에서 64방향과 1024방향의 동일 계측 방식 결과 차가 평균 직경 1 µm 미만, 상대 타원도 0.2%p 미만인 사례를 기술한다. 1024방향 값은 독립 참값이 아니다. 같은 가이드는 비균일 각도 가중(일정 원주 선속도와 일정 각속도 차이) 때문에 직경 8 mm, 타원도 30%인 예에서 0.1 mm 정도의 편향이 생길 수 있음을 설명한다. §2 관련 그래프 및 설명, https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf

시뮬레이션에서는 광학 원시 샘플을 생산 틱으로 단순 축소하지 말고 별도 하위 시간축 또는 동등한 적분·이벤트 집계로 처리한다. 평균 구간의 형상 정보가 사라지는 경우 원시 폭·집계 표시값 모두를 남기는 정책을 권장한다(R).

## 3. (c) 공개 수치, 계수 식별 조건, 작동 범위

### 3.1 장비별 사양: 계수와 혼동하지 말 것 (M)

Mitutoyo의 LSM-02-A와 LSM-30-A는 같은 제조사의 서로 다른 크기용 주사식 장비다. 제조사 사용자 설명서 99MBC152A(2023-06-01) 및 센서 카탈로그의 해당 모델 사양/각주에서 다음 수치를 확인했다. https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc ; https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html ; https://www.mitutoyo.co.jp/products/sensors-and-devices-incorporated-units/non-contact-sensors/lsm/inline-compatible/measuring-unit/544-123/

| 사양 | LSM-02-A | LSM-30-A | 해석 |
|---|---:|---:|---|
| 직경 측정 범위 [mm] | 극세선 0.005–2; 일반 0.05–2 | 0.3–30 | 모드별 범위 |
| 표시 간격 [µm] | 0.01 | 0.01 | 실제 정확도 아님 |
| 주사율 [scan/s] | 3200 | 3200 | 보고 갱신율 아님 |
| 주사속도 [m/s] | 76 | 226 | 물체 이송속도 아님 |
| 파장 [nm] | 650 | 650 | 빔 폭 아님 |
| 측정영역 깊이×주사 폭 [mm] | 1×2 | 10×30 (중심 5×20) | 중심 및 경계 조건을 구분 |
| 선형성 [µm] | ±0.3 | ±1.0 | 제조사 정의에 따른 사양 |
| 위치 오차 [µm] | ±0.4 | 전 영역 ±1.8, 중심 ±1.0 | 위치별 보정맵 없이 확률분포로 사용 금지 |
| 반복성 [µm], ±2σ | φ2: ±0.03; φ1: ±0.015 | φ30: ±0.09; φ10: ±0.06 | 해당 조건의 반복성 |
| 사용 환경 [°C, %RH] | 0–40, 35–85, 결로 없음 | 동일 | 이 전역에서 최고 정확도가 보장된다는 뜻 아님 |

출처: 제조사 카탈로그 사양표 및 각주 https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html ; 설치/교정 설명 https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc . 반복성 및 검사 조건 각주에는 0.32 s 측정 간격, 2분, 20±1°C, 50±10% RH와 유리 위 크롬 패턴을 사용하는 검사 조건이 제시된다. 모드별 평균 횟수는 극세선의 경우 16–2048, 일반 모드는 1–8도 가능하며, LSM-30-A는 1–2048 설정 범위다. 실제 구성별 세부 조건을 카탈로그와 다시 대조할 것. 최대 사양과 반복성은 독립 항으로 간주하여 무조건 합산하지 않는다.

제조사 LSM-30-A의 좁은 범위 선형성 사양은 ±(0.6+0.1ΔD) µm, ΔD [mm]는 마스터 게이지 직경과 측정 직경의 차이 크기다. 이는 0.1 µm/mm의 사양 기울기이며 실측 스케일 오차 $g$의 보편값이 아니다. https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html

제조사가 ±2σ로 정의한 위 반복성 수치만 산술 변환하면 해당 표시/시험 조건에서 LSM-02-A의 σ는 0.0075–0.015 µm, LSM-30-A는 0.03–0.045 µm이다. 이는 보고서의 나눗셈 결과(R)이고 개별 광학 스캔 노이즈 또는 설치 현장 전체 불확도가 아니다. https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html

설치 조건 예: LSM-30-A 사용자 설명서 §3.2.3에서 송수광 헤드 간 거리 130 mm 이하일 때 X/Y 위치 편차 각각 1 mm 이하, 각도 0.4° 이하(약 7 mrad), 350 mm 이하일 때 X/Y 각각 1 mm 이하, 각도 0.16° 이하(약 2.8 mrad)를 제시한다. 이 값들은 헤드 설치 허용치로서 제품 축의 허용 기울기와 다르다. §2의 두 점 교정에서는 HIGH/LOW 기준 직경비 1.2 이상을 권장하며 측정 대상과 유사한 재질을 고려하도록 한다. 설명서의 예시 기준 직경은 LSM-02-A 0.1 및 2 mm, LSM-30-A 1 및 30 mm이다. https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc

**대조 장비 — Keyence LS-7070**: 제조사 사양상 광원은 녹색 GaN LED이며, 주사형 레이저와 동일한 광학 메커니즘으로 모델링하지 않는다. 범위 0.5–65 mm, 20 mm 봉을 20×40 mm 측정 영역에서 이동시킨 조건의 정확도 ±3 µm, 중심의 20 mm 봉 및 512회 평균 조건에서 반복성 ±0.2 µm(2σ), 2400 sample/s(간섭방지 사용 시 1200), 헤드 간 거리 250±50 mm, 환경 0–50°C 및 35–85% RH. 해당 정확도 시험의 이송속도와 가속도 이력: **not found**. https://www.keyence.com/products/measure/micrometer/ls-7000/models/ls-7070/

이 사양들의 합리적 사용법은 장비 프로파일별 유효범위·제조사 오차 경계로 보관하는 것이고, 통합 범용 계수를 산출하는 것은 아니다.

### 3.2 실험에서 공개된 위치·환경 영향 및 계수 (P)

| 연구와 조건 | 관측값/계수 | 사용 가능성 및 출처 |
|---|---|---|
| Chursin, Redko, Fedorov (2019), Measurement 131, 647–653, divergent-beam CCD 방식; 원 방식과 수정 광학·교정 비교, Table 1 | 원 방식의 절대 상대오차: 중심 0.17–0.21%, 반경 절반 0.93–1.18%, 가장자리 1.83–2.29%; 수정 방식: 중심 0.04–0.05%, 반경 절반 0.09–0.12%, 가장자리 0.15–0.19% (논문 표의 상대값 범위) | 위치 의존 오차와 개입 전후의 사례. 다른 장비의 계수로 이식 불가. https://doi.org/10.1016/j.measurement.2018.09.031 ; https://portal.tpu.ru/SHARED/f/FEM/news/Tab/statya_final.pdf |
| Qiaolin Li (2022), Tohoku University 박사논문, Chapter 5 Fig. 5-4; 명목 20 mm 세라믹 원통, 중심에서 18 h 동안 1 Hz 기록을 포함한 위치별 열 영향 실험 | 위치별 온도 응답의 관측 기울기 약 −0.47~+1.33 µm/K (저자 식 5-2의 계수 사례) | 장비+기준물의 실험적 응답이며 물체 팽창을 제외한 보편 $\beta_g$가 아님. https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf |
| Li (2022), Fig. 5-6 및 Table 5-2, 명목 50 mm 측정 반복성 | 표준편차 0.169 µm | 특정 장비·측정조건의 반복성. https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf |
| Li (2022), Chapter 5; Shimizu, Li, Kogure, Nishimura, Sato, Matsukuma, Gao (2021), Measurement Science and Technology 32, 105012 | 논문/학위논문에서 비교 교정 전후의 확장불확도 결과로 2.03→0.92 µm (k=2)를 보고 | 동일 재질의 참조물을 쓰는 비교법 사례. 학위논문 Table 5-2 및 인접 설명에 중간 불확도 수치 0.889와 1.014의 불일치가 있어 예산의 세부 항을 재구성하지 않음. https://doi.org/10.1088/1361-6501/ac0ace ; https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf |
| Valiño, Wdowik, Misiura, Zapico (2017), Procedia Manufacturing 13, 534–541, Keyence LS-7070; 회전하는 공구/원통 부품의 폭 측정 | 원통 기준 게이지 확장불확도 3.17 µm (k=2), 측정 전 예열 14분 초과; shaft 반복 측정의 s가 새 공구 최대 1.6 µm, 사용 공구 최대 0.9 µm | 예열 및 반복 시험의 실제 조건; 재질·형상·방법 종속. https://doi.org/10.1016/j.promfg.2017.09.080 ; https://digibuo.uniovi.es/dspace/bitstream/handle/10651/45531/Noncontact.pdf?isAllowed=y&sequence=1 |
| M. S. Khodier (2004), Optics & Laser Technology 36(1), 63–67, diffraction 방식; 직경 170–450 µm, 633 nm 안정화 He-Ne 1 mW | 확장불확도 ±1.45→±0.57 µm (k=2) 보고 | 회절 계측의 별도 후보. 초록/서지 중심 확인; 완전한 원시표 not found. 그림자 모델의 정확도 계수로 전용 금지. https://doi.org/10.1016/S0030-3992(03)00134-8 ; https://www.sciencedirect.com/science/article/abs/pii/S0030399203001348 |

연구 결과를 교정 테이블로 저장할 때 저자, 연도, 장비, 직경, 위치, 재료, 표본율, 평균 수, 온도, 참조불확도, 측정량과 단위를 함께 저장한다. 일부 항이 없으면 null과 not found를 기록한다. 위치 오차를 %로 보고한 연구는 먼저 각 기준 직경의 µm 잔차로 환산해야 하며, 직경 의존성을 실제 교정 없이 분리할 수 없다.

### 3.3 교정 및 불확도 전파

두 점 교정의 권장 선형 역변환(R):

$$
a=\frac{d_2-d_1}{m_2-m_1},\qquad c=d_1-am_1,\qquad d_{\rm corr}=am+c .
$$

$d_1,d_2$ [mm]는 독립 교정 기준 직경, $m_1,m_2$ [mm]는 각각의 원시 표시 평균, $a$ [무차원], $c$ [mm]. 더 많은 기준 핀과 위치·온도별 자료가 있으면 기준 불확도 및 잔차의 조건부 분산을 고려한 적합을 시행한다. 위 역교정과 §2.5의 잔여 편향을 적용하는 순서를 버전으로 관리하여 같은 보정을 중복하지 않는다. 실제 교정 절차 및 측정프로세스 선형성 평가 근거: https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

GUM의 1차 불확도 전파:

$$
u_c^2(y)=\mathbf J\mathbf\Sigma\mathbf J^\top,\quad
J_j=\partial y/\partial x_j,\qquad U=k u_c(y).
$$

$\mathbf x$는 교정된 입력량 벡터, $\mathbf\Sigma$는 공분산 행렬(각 원소 단위는 해당 두 입력량 단위의 곱), $u_c,U$ [mm], $k$ [무차원]는 포함인자. 비선형성이 크거나 각도/극값 경계가 있으면 1차 근사의 적합성부터 확인한다. 양자화 오차를 구간 내 균일 독립으로 모델링할 근거가 있는 경우에만 $u_q=q/\sqrt{12}$ [mm]를 사용한다. 단순 표시 자리수와 참조 불확도를 중복 계상하지 않는다. https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGMGUM-6-2020

제품 변동과 계측 변동을 분리할 때 $y=w+e$이면

$$
\operatorname{Var}(y)=\operatorname{Var}(w)+\operatorname{Var}(e)
+2\operatorname{Cov}(w,e).
$$

분산 단위 mm². 제품 폭 $w$가 위치·속도와 연관되고 계측오차 $e$도 그 상태에 의존하면 공분산을 무조건 0으로 두지 않는다. 동일 물체의 반복 측정, 다른 시각·작업자·설치 조건의 교차 시험, 서로 다른 참조 직경을 이용한 계측 시스템 분석을 권고한다. NIST 측정프로세스 분석 및 GUM의 근거: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://doi.org/10.59161/JCGM100-2008E

### 3.4 적용 불가 또는 성능 미검증 영역

| 조건 | 판정 및 처리 권고 |
|---|---|
| 교정한 직경/위치/온도 범위 밖, 결로·센서 가림, 장비 정렬 사양 이탈 | 범위 밖 플래그, 값과 원인을 따로 기록; 보정맵의 외삽을 정상 결과로 승인하지 않음 |
| 급격한 축 방향 단차, 끝단, 만곡, 진동, 빠른 가속 | 국소 직선 프리즘 가정 검토; 동적 광학 모델 또는 실험으로 전환 |
| 회전과 이송 때문에 다른 단면을 읽는 경우 | 독립 위치 동기화 또는 인증된 균일 구간 없이는 원형도/타원도 복원 금지 |
| 비볼록·비타원·다중 로브 단면 | 외경 투영 폭만 제공; 전체 원형도는 별도 참조 프로파일 필요 |
| 극세선에서 회절/표면 광학 효과가 지배적인 경우 | 그림자 모델의 검증된 범위 밖이면 회절/광학 에지 모델 따로 검토 |
| 액막, 오염, 광량 변화 | 제품의 외형 변화와 광학 편향을 구분하는 시험 필요; 범용 보정계수 not found |
| 표본율보다 빠른 변화, 과도한 평균, 누락 | aliasing 및 평활에 따른 관측 불능을 플래그; 불량 없음으로 처리하지 않음 |

근거: 제조사 범위/설치 조건 https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc ; https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html ; 광학 기하 https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf ; 원형도 https://www.iso.org/standard/53620.html ; 극세선 회절 https://doi.org/10.1016/S0030-3992(03)00134-8 ; 오염·환경 영향 https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf . 표의 처리 정책 자체는 본 보고서의 R 권고다.

정량적 보편 이송속도 상한, 타원형 표준의 최대 편심/기울기 허용치, 오염의 흡광도-외경 오차 계수, 정비 간격-오차 증가율: **not found**. 장비별 허용 사양과 검증 실험의 합집합을 보편적 작동 범위로 간주하지 않는다.

## 4. (d) 공개 교정 기준, 원자료 위치와 한계

### 4.1 국가 계량기관 비교: 실물 기준 핀의 공개 교정값

Gian Bartolo Picotto 외, EURAMET.L-K4.2015 Final Report (October 2021), BIPM key comparison final report. 서로 다른 기관의 원통 게이지 교정 결과를 공개한다. 원문 p.30/83의 Plug Φ 5 mm sn1655135, Group 1 표는 기준값 및 참가기관 측정값을 제공한다. 다음 수치는 명목 5 mm에서의 편차 [µm]와 표준불확도 [µm]다.

| 기준/기관 | 명목 대비 직경 편차 [µm] | 표준불확도 [µm] |
|---|---:|---:|
| Group 1 reference | −0.567 | 0.024 |
| INRIM | −0.570 | 0.045 |
| METAS | −0.590 | 0.053 |
| VSL | −0.600 | 0.100 |
| EIM | −0.878 | 0.173 |

출처: https://www.bipm.org/documents/20126/45451527/EURAMET.L-K4.2015.pdf/04dc7e78-7dcf-9d97-392a-e764bd7adb20 . 같은 표의 별도 $u_{\rm ext}$ 값은 0.026 µm로 나타난다. 이를 $u(x_{\rm ref})$와 임의로 독립 합산하지 않는다. 참조 직경은 단위 변환으로 $5-0.000567=4.999433$ mm(R 계산). 기준값 산출에 참여한 기관과 기준값은 상관될 수 있으므로 해당 기관 데이터를 동일 기준으로 독립 검증한 것으로 간주하지 않는다.

사용 용도: 참조물 ID, 교정값, 표준불확도, 기준 온도/방향 및 데이터 추적성 스키마의 시험, 단위 변환과 불확도 계산 점검. 이 자료는 국가 계량기관 교정 결과이지 레이저 마이크로미터의 raw 시간 이력은 아니다. 위 실물 핀을 확보하여 새로운 장비에서 실제 측정하지 않는 한 이 값만으로 외경 모델의 검증을 완료할 수 없다. 실물 양도 또는 공개 다운로드 가능한 스캔 파일: **not found**.

### 4.2 METAS: 어떤 직경이 중요한가

Rudolf Thalmann, Daniel Kündig, Which Diameter Matters?, MacroScale 2014 (발표일 2014-11-14). 논문/발표자료는 여러 측정 장비 및 측정량을 비교한다. 저자 기관이 보고한 교정 측정능력(CMC) 예로 Movotelit의 0.05 mm까지의 범위에 대해 U=0.08 µm, LMM5의 2 mm까지 U=0.07 µm, µCMM의 0.2 mm까지 U=0.05 µm가 제시된다. 이는 장비·방법별 교정능력 수치이며 모든 개별 핀의 불확도가 아니다. https://oar.ptb.de/files/download/681c517853218de84f08e68b ; https://www.kalorimetrietage.ptb.de/fileadmin/documents/macroscale/presentations/2014/rudolf.thalmann%40metas.ch/Which_diameter_matters.pdf

공개 원자료 위치: 논문 pp.8–9 Figs. 8–10, 명목 직경 0.5, 0.65, 1.5, 1.63, 2.14, 2.29 mm 기준 핀의 세 높이에서 측정한 직경 편차/원형도 비교와 k=2 오차막대. 그림은 여러 장비의 결과 및 측정량 차이를 평가하는 데 유용하다. 시리얼별 절대 교정값 전체와 각도별 원시 프로파일 CSV: **not found**. 축/원형도/접촉식과 광학 직경의 의미를 구분하고, 그림 디지타이징 시 축 판독 오차를 별도 기록한다. https://oar.ptb.de/files/download/681c517853218de84f08e68b

### 4.3 공개 레이저 계측 논문: 위치별 교정 전후의 수치표

Chursin, Redko, Fedorov (2019), Measurement 131, 647–653. DOI 10.1016/j.measurement.2018.09.031. 공개 PDF Table 1에 5개 참조 직경과 위치별 원 방식 및 수정 광학/교정 방식의 평균값이 제시된다. 각 조건은 11회 측정 평균을 사용하는 연구 사례다. 수정 방식은 광학 변경과 121점 교정을 결합하므로 어느 한 요소의 순수 인과효과로 해석하지 않는다. https://doi.org/10.1016/j.measurement.2018.09.031 ; https://portal.tpu.ru/SHARED/f/FEM/news/Tab/statya_final.pdf

Table 1의 공개 직경값 [mm]을 원문 표의 표시 자릿수로 옮겼다. 중심/반경 절반/가장자리 순서다.

| 참조 [mm] | 원 방식 중심 | 원 방식 중간 | 원 방식 가장자리 | 수정 방식 중심 | 수정 방식 중간 | 수정 방식 가장자리 |
|---:|---:|---:|---:|---:|---:|---:|
| 1.212 | 1.214 | 1.223 | 1.190 | 1.213 | 1.211 | 1.210 |
| 3.208 | 3.202 | 3.170 | 3.273 | 3.207 | 3.205 | 3.214 |
| 6.781 | 6.795 | 6.855 | 6.913 | 6.784 | 6.773 | 6.770 |
| 9.836 | 9.816 | 9.932 | 10.062 | 9.831 | 9.826 | 9.852 |
| 12.341 | 12.320 | 12.487 | 12.115 | 12.347 | 12.355 | 12.360 |

표 출처: https://portal.tpu.ru/SHARED/f/FEM/news/Tab/statya_final.pdf (Table 1). 논문에서 산출한 상대오차의 부호 기준과 반올림된 mm 수치로 직접 계산한 오차는 다를 수 있다. 본 보고서에서는 $r=1000(y-d_{\rm ref})$ [µm]로 통일한다. 예로 9.836 mm 기준의 가장자리 잔차는 원 방식 +226 µm, 수정 방식 +16 µm이며, 이 값은 위 표로 계산한 결과다.

참조 직경의 독립 교정성적서 ID·확장불확도, 각 11회 개별 관측값, 정확한 시간·위치 시퀀스, 속도·각도 이력, 해당 5개 기준이 121점 교정 집합에서 완전히 제외되었는지에 대한 증거: **not found**. 그러므로 이 표는 정적 위치별 평균값 비교 및 교정 개입의 공개 회귀 테스트 후보이며 엄격한 독립 동적 검증 데이터가 아니다. 논문 측정 시스템은 발산형 광원/CCD 방식이므로 다른 주사형 장비로 오차맵을 복사하지 않는다.

### 4.4 독립 CMM 방향별 측정과 환경 개입

Qiaolin Li (2022), Precision Measurement of Cylindrical Parts, Tohoku University 박사논문, Chapter 5. Shimizu 외 (2021), Measurement Science and Technology 32, 105012의 비교 교정 연구와 함께 참고한다. https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf ; https://doi.org/10.1088/1361-6501/ac0ace

학위논문 Table 5-8 (p.108 부근)은 CMM으로 얻은 명목 50 mm 원통의 대향점 측정값과 표준불확도를 제시한다. 값은 표의 각도 쌍 및 불확도 표기대로 옮겼다.

| 방향 쌍 [°] | 측정 직경 [mm] | 표준불확도 [µm] |
|---|---:|---:|
| 0 / 180 | 50.00397 | 0.208 |
| 45 / 225 | 50.00375 | 0.445 |
| 90 / 270 | 50.00407 | 0.205 |
| 135 / 315 | 50.00407 | 0.872 |

출처: https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf (Table 5-8). 이 값은 실제 대향점 거리이며 모든 경우 이상적인 광학 지지폭과 같다고 가정하지 않는다. 교정에 선택한 90°/270° 값 등 원문의 측정량 및 선택을 확인한다. 각도별 데이터가 있다는 이유만으로 이를 독립적으로 교정된 의도적 타원 표준이라 부르지 않는다.

같은 논문 Table 5-1 (p.96 부근)은 물체에 액체를 분사하고 에어 블로우로 제거하는 개입을 제공한다.

| 측정 사례 | 분사 전 [mm] | 분사 후 [mm] | 에어 블로우 후 [mm] | 분사 변화 [µm] | 최종 잔차 [µm] |
|---|---:|---:|---:|---:|---:|
| 1 | 49.99222 | 50.01938 | 49.99240 | +27.16 | +0.18 |
| 2 | 49.99155 | 50.00891 | 49.99173 | +17.36 | +0.18 |

원자료 출처: https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf (Table 5-1). 변화값은 본 보고서의 단위 환산이다. 액막으로 인한 외곽의 물리적 증가 및 광학 효과를 독립적으로 분해하는 데이터는 **not found**. 에어 블로우는 제품 표면에 대한 개입이지 센서 광학창 정비와 동일하지 않다. 개입 소요시간, 다운타임, 개별 스캔 전체 이력: **not found**. 이 자료는 labeled intervention의 개념을 시험하는 데 적합하나 실제 정비 비용 추정에는 부족하다.

### 4.5 회전·공구 마모 자료: 타원 표준과의 차이

Valiño, Wdowik, Misiura, Zapico (2017), Procedia Manufacturing 13, 534–541. https://doi.org/10.1016/j.promfg.2017.09.080 ; https://digibuo.uniovi.es/dspace/bitstream/handle/10651/45531/Noncontact.pdf?isAllowed=y&sequence=1

공개 논문의 첫 시험은 20 mm 구간을 0.05 mm 간격으로 위치 이동하고 8방향(45° 간격)에서 정지 측정을 하는 조건을 포함한다. 위치 간 이동속도 150 mm/min을 연속 이동 측정속도로 혼동하지 않는다. 별도 회전 시험은 1024 Hz, 171 rpm, 위치당 0.8 s로 약 2.28회전 및 약 1°당 한 표본을 얻는다(마지막 값은 주어진 수치에서 산술 확인). Figs. 3–4는 새 공구/사용 공구의 직경 및 방향별 측정 결과를 제공한다. 논문에서 명시한 원통 기준 게이지 확장불확도는 3.17 µm(k=2). 

이 연구의 장점은 회전·축 위치·마모 라벨을 명시한다는 점이다. 그러나 새/사용 공구의 변화는 제품/공구 실제 형상의 변화이며 계측기 오류 변화와 다르다. 독립 측정한 완전한 원주 프로파일, 타원 표준 장·단축 교정성적서, 각도별 원시 CSV: **not found**. 장비는 LS-7070이며 제조사 사양은 LED 방식이다. https://www.keyence.com/products/measure/micrometer/ls-7000/models/ls-7070/

### 4.6 자료 채택 등급 및 원시자료 공백

| 자료 | 독립 참조 | 광학 실측 | 각도/이동 이력 | 불확도 | 검증 등급 |
|---|---|---|---|---|---|
| EURAMET.L-K4.2015, p.30 등 | 기관간 교정값·시리얼 | 대상 장비의 실측 not found | not found | 참조 표준불확도 있음 | 참조값/추적성 시험 |
| Thalmann & Kündig, Figs. 8–10 | 비교 계측 | 그림으로 일부 있음 | 세 높이; 상세 raw not found | 그림 오차막대 및 CMC | 측정량 차이·부분 비교 |
| Chursin et al., Table 1 | 참조 직경 표시; 독립 불확도 not found | 위치별 전후 평균 30셀 | 3 위치; 동적 이력 not found | 기준물 개별 U not found | 정적 교정 회귀 테스트 |
| Li, Tables 5-1, 5-8 | CMM 대향점 일부 | 액막 개입과 비교법 결과 | 완전한 동기 이력 not found | CMM 방향별 u 및 일부 예산 | 개입·불확도 부분 검증 |
| Valiño et al., Figs. 3–4 | 기준 게이지 교정; 대상 독립 형상 not found | 회전·위치별 그림 | 일부 실험 설정 공개, raw not found | 기준 게이지 U | 회전·마모 사례 |
| 독립 교정된 회전 타원 표준 | not found | not found | not found | not found | 신규 실험 필요 |

각 행 원문 URL: https://www.bipm.org/documents/20126/45451527/EURAMET.L-K4.2015.pdf/04dc7e78-7dcf-9d97-392a-e764bd7adb20 ; https://oar.ptb.de/files/download/681c517853218de84f08e68b ; https://portal.tpu.ru/SHARED/f/FEM/news/Tab/statya_final.pdf ; https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf ; https://digibuo.uniovi.es/dspace/bitstream/handle/10651/45531/Noncontact.pdf?isAllowed=y&sequence=1 . 순서대로 해당 행의 출처다.

공개로 확인할 수 있는 것은 교정값 표·논문 표·그림과 장비 사양이다. 이들을 raw sample 시계열로 부풀리지 않는다. 검증 라이브러리에는 원문 표 위치, 추출 방법, 원본 자릿수, 단위, 데이터 누락 사유, 원자료 이용 조건을 기록한다.

## 5. (e) 홀드아웃 검증 설계와 사전 판정 계약

### 5.1 3단계 분리

1. **V0 — 수학/코드 검증:** 해석적으로 정확한 원형/타원 폭, 기울기, 운동학, 평균, 양자화 및 상태 저장/재실행 테스트. 합성 데이터이며 물리 계측 정확도 검증 아님.
2. **V1 — 공개 데이터 회귀:** 공개 기준 핀 및 위치별 평균을 이용한 단위 변환·공개 관측량 재현, 명시적인 정적 오차 비교. 공개 결과를 본 연구에서 이미 읽었으므로 현재 자료로 신규 블라인드 검증을 완료했다고 주장하지 않음.
3. **V2 — 실물 홀드아웃:** 독립 교정된 신규 기준 핀 및 타원 표준, 동기화된 원시 이동·회전 이력과 장비 보고값을 미리 정한 판정 계약으로 평가. 이 단계의 완전한 기존 공개 원시 데이터: **not found**.

불확도 및 적합성 판정 원칙 근거: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 . 구체적 세 단계와 통과 정책은 본 보고서의 권고(R).

### 5.2 V0: 정확한 합성 단면 회귀 시험

가상 타원 $A=10.020$ mm, $B=9.980$ mm, 초기 장축이 측정 방향과 일치, 일정 회전 10 rev/s, 표본율 80 Hz, 제품 온도 고정, 기울기·편심·모든 계측편향=0으로 지정한다. 이는 계산 검증을 위해 의도적으로 설정한 값이며 제조사 성능 사양, 실제 제품 또는 ISO 2971 시험조건이 아니다. 본 보고서 §2.2 직접 유도식으로 다음 기대값을 생성한다.

| 시각 [s] | 상대각 [°] | 예상 투영 폭 [mm] | 2표본 이동평균 [mm], 양자화 전 |
|---:|---:|---:|---:|
| 0 | 0 | 10.020000 | 미정(창 미완성) |
| 0.0125 | 45 | 10.000020 | 10.010010 |
| 0.025 | 90 | 9.980000 | 9.990010 |
| 0.0375 | 135 | 10.000020 | 9.990010 |
| 0.050 | 180 | 10.020000 | 10.010010 |

면적 등가 직경 $\sqrt{10.020\times9.980}\approx9.999980$ mm이고 절대 타원도 0.040 mm=40 µm. 별도 원형 10 mm 핀의 주사 방향 기울기 1°에 대해 예상 증가는 $1000\times10(\sec1^\circ-1)\approx1.523$ µm. 표 값과 모든 수치는 합성 입력 및 위 기하식의 계산 결과이며 외부 실험 수치가 아니다. 수학 원리의 근거: https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf

V0 사전 기준 예(R): 위의 반올림 전 해석 기대값과 수치 구현 차 0.001 µm 이하(수치 테스트), 2표본 창 미완성의 유효성 플래그 일치, 저장/복원 후 동일 샘플의 시각과 상태 일치. 이 수치 허용오차는 제품 공차가 아니다. 임의로 표시 간격보다 좋은 실제 정확도를 보장한다는 의미도 아니다.

### 5.3 V1: 공개 표를 활용한 정적 사례의 제약

Chursin et al. Table 1에서 새 학습자가 1.212, 3.208, 6.781, 12.341 mm의 4개 직경 전체를 교정 집합으로 쓰고 9.836 mm 핀의 3 위치 및 2 방식의 6셀을 별도 검증으로 봉인할 수 있다. 이는 행 단위 분할 예시다. 입력 이력은 독립 3개 정적 위치/11회 평균이라는 원문에서 확인된 수준으로 제한한다. 절대 위치 [mm], 각 11회의 시간, 기준물 불확도, 학습 집합과 121점 교정의 겹침 여부는 not found. 공개 연구의 두 방식은 다른 광학 구성/교정 상태로 기록한다. https://portal.tpu.ru/SHARED/f/FEM/news/Tab/statya_final.pdf

본 보고서는 이미 해당 공개 표의 숫자를 확인했기 때문에 이 분할을 새로운 블라인드 검증으로 발표하지 않는다. 후속 연구가 해당 원문을 보지 않은 구현자에게 위 홀드아웃을 적용한다 해도, 논문 원래 교정과의 독립성이 입증되지 않는 한 V1 수준이다. 결과 비교는 6개의 예측 평균과 실측 평균의 잔차 [µm]에 한정한다. 임의 사전 허용차를 정해 실제 불확도가 없는 데이터로 통과를 선언하지 않는다.

### 5.4 V2: 제안하는 실물 블라인드 홀드아웃 케이스

아래 숫자는 시험 설계 제안(R)이며 기존 공개 데이터가 아니다. 가령 LSM-30-A 범위 내 10 mm 부근의 봉재를 선택한다. 제조사 3200 scan/s를 지원하는 프로파일을 기준으로 하되 실제 장비가 내보내는 원시 시각·유효 스캔을 사전 확인한다. 근거: https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html

**참조물과 독립 측정**

- 원형 핀 3개 이상으로 스케일 및 영점 교정 후, 교정에 전혀 사용하지 않은 다른 시리얼의 명목 10 mm 핀을 시험물로 봉인한다.
- 명목 장축 10.020 mm, 단축 9.980 mm인 의도적 타원 표준을 신규 조달 또는 제작한다. 명목값은 설계 목표일 뿐 참값이 아니다. 독립 CMM/원형도 측정으로 인증된 전체 단면 프로파일과 기준 방향, 위치별 형상, 불확도 및 온도를 저장한다. CMM 접촉점으로부터 동일 광학 방향의 지지폭을 산출한다. 타원에서 벗어나면 인증 프로파일을 참조로 삼고 타원 모델 오차도 함께 평가한다.
- 이동·회전 중 재료 위치는 독립 엔코더와 기준 마크로 기록한다. 동일 구간의 실제 축 방향 형상을 독립 측정하여 동기화한다. 기준물 재료·온도, 지그 정렬, 교정성적서, 측정일은 시험 설계와 별도로 기록한다.
- 독립 타원 인증·이동 표준의 공공 데이터는 not found이므로 확보 전 상태는 pending이다.

기준물과 측정량의 근거: https://www.euramet.org/download?tx_eurametfiles_download%5Baction%5D=download&tx_eurametfiles_download%5Bcontroller%5D=File&tx_eurametfiles_download%5Bfiles%5D=51187&tx_eurametfiles_download%5Bidentifier%5D=%252Fdocs%252FPublications%252Fcalguides%252FI-CAL-GUI-006_Calibration_Guide_No._6_web.pdf ; https://www.iso.org/standard/53620.html ; https://oar.ptb.de/files/download/681c517853218de84f08e68b

**입력 시계열 예 — 매 구간 시작/정지·변경 이벤트 기록**

| 구간 [s] | 참조물 및 입력 이력 | 측정 모드 | 비교할 관측량 |
|---|---|---|---|
| 0–1 | 홀드아웃 원형 핀, 중심, 정지, 회전 없음 | $f_s$=3200 Hz, N=1, 장비가 지원 시 | 개별 폭 및 평균 편향 |
| 1–2 | 동일 핀, X=+1 mm, Y=+1 mm의 목표 위치로 이동 후 정지, 정확한 실제 운동/정착 기록 | 동일 | 정착 구간의 위치별 폭, 전환 invalid 여부 |
| 2–3 | 타원 표준, 중심, 이송 없음, 10 rev/s 목표 회전, 각도 이력 기록 | 동일 | 2차 조화성분 및 각도별 폭 |
| 3–4 | 같은 인증 구간 또는 별도 인증된 축 구간, 100 mm/s 목표 이송, 10 rev/s 목표 회전 | N=1 및 별도 동일 조건 N=32 반복 | 동적 raw 폭 및 평균/지연 |
| 별도 개입 팔 | 기준 핀 점검→정렬 또는 청소→재점검, 생산 및 정비 시간 기록 | 기존 모드 유지; 이후 별도 검사계획 변경 | 개입 전후의 편향/불확도, 생산능력과 유효율 |

위 이력의 X/Y 위치, 회전/이송속도는 실험 목표치이지 장비가 그 속도에서 정확도를 보증한다는 의미가 아니다. 1초 이동에는 100 mm의 인증된 구간이 필요하므로 실물 길이 및 지그 확보가 선행 조건이다. 교환·정착 시간이 위 예시보다 길면 별도의 명시적 무효 구간으로 처리하고, 계획을 데이터를 보기 전에 수정한다. N=32는 장비 설정 가능성을 확인한 뒤 채택한다. 3200/32=100 Hz는 비중첩 32스캔 블록을 별도로 출력하는 경우의 이론 보고율이며 장비의 실제 출력 주기를 뜻하지 않는다. 원형 핀에서 타원으로의 교환은 실제 장비 이력으로 기록한다. 정비 기간과 청소 절차는 안전·제조사 지침을 준수한다. https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc

**데이터 필드 계약**: run_id, artifact_serial, calibration_id, material_coordinate_mm, time_s, angle_rad, velocity_mm_s, angular_velocity_rad_s, center_x_mm, center_y_mm, axis_vector, product_temp_C, gauge_temp_C, mode, sample_index, window_start_s, window_end_s, raw_or_reported_width_mm, valid, reason, intervention_id, reference_width_mm, reference_u_mm, reference_method, observation_id, source_hash. 본 스키마는 R 제안이다.

모델을 적합한 핀·각도·환경 시험과 검증 데이터를 시리얼, 시험일, 연속 이동 이력, 개입 팔 단위로 분리한다. 동일 물체의 인접 샘플을 무작위 섞어 훈련과 검증에 넣는 방식은 이 연구의 독립성 요건을 충족하지 않는 것으로 정한다. 훈련 종료 시 파라미터·코드·보정맵·집계 창·판정 계약의 해시를 기록한다. 참조값과 장비 출력은 별도의 담당자가 해제 전까지 봉인한다. 검증에 필요한 입력 형상은 독립 성적서로 제공하되 평가 대상 관측 $y_{\rm obs}$는 봉인한다. 시험용 입력 자체를 학습에 재사용하지 않는다.

### 5.5 관측량·오차·사전 허용차

검증 대상은 세 가지다.

- 광학 측정량의 기하 참값 $w_{{\rm ref},i}$ [mm]: 독립 프로파일에서 예측한 방향별 폭.
- 장비가 실제로 출력한 $y_{{\rm obs},k}$ [mm]: 동일한 유효 스캔·보고 창과 시간 정의로 저장.
- 시뮬레이터가 예측한 $\hat y_k$ [mm]: 장비 모드와 상태를 반영한 값.

장비 오차와 모델 오차는 서로 다르다. 장비 오차는 같은 시간 창의 참조량에 대한 $1000(y_{\rm obs}-w_{\rm ref,window})$ [µm]. 모델 오차는 보고 관측에 대한

$$
r_k=1000(\hat y_k-y_{{\rm obs},k}),\quad
{\rm bias}=\frac1n\sum_{k=1}^n r_k,\quad
{\rm MAE}=\frac1n\sum_{k=1}^n|r_k|,
$$
$$
{\rm RMSE}=\sqrt{\frac1n\sum_{k=1}^n r_k^2},\quad
E_{\max}=\max_k |r_k|.
$$

모두 [µm], 분모 $n$은 사전에 정의된 유효한 시간 정합 쌍 개수. 전체 예정 개수 $n_{\rm scheduled}$ 대비 유효율 $n_{\rm valid}/n_{\rm scheduled}$와 제외 이유도 별도 보고한다. 동일 실험에서 많은 상관 스캔을 독립 실험 반복 수로 계산하지 않는다. 난수 모델의 경우 한 번의 난수 실현값이 개별 실제 노이즈를 정확히 추측해야 한다는 요건을 두지 않고, 반복 실험의 평균·분산·잔차 분포 및 시계열 상관을 추가 비교한다. 근거: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://doi.org/10.59161/JCGM100-2008E . 지표의 선택은 본 보고서의 R 정의다.

허용차를 결과 확인 전에 선정하는 절차:

1. 제품 도면과 의사결정 목적을 먼저 정한다. 예컨대 보고 폭이 제어에 사용되는지, 실제 면적 등가 직경의 합격 여부가 필요한지에 따라 필요한 오차 예산이 달라진다.
2. 허용차는 제품의 허용 편차, 별도의 계측 불확도, 모델오차 예산, 오분류 비용을 고려하여 배분한다. 기준 표준의 불확도가 예산보다 큰 경우 실험 자체를 다시 설계한다.
3. 기하 참값과 장비 출력의 두 불확도 및 상관을 반영하고, 사전 정의한 적합성 의사결정 규칙을 사용한다. JCGM 106:2012은 측정불확도 하의 적합성 위험과 가드밴드를 다룬다. https://doi.org/10.59161/JCGM106-2012
4. 참고용 예시(R): 가상의 제품 규격이 명목 10 mm ±20 µm(총 폭 40 µm)이고, 반폭의 25%인 5 µm를 모델 최대오차 예산으로 배정한다고 가정한다. 이때 $|{\rm bias}|\le2$ µm, RMSE≤3 µm, $E_{\max}\le5$ µm를 예시로 사전 등록할 수 있다. 이 수치들은 문헌 허용차나 실제 사용자 공차가 아니다. 제품별 오분류 위험 허용수준도 함께 사전 지정한다. 적절한 유효율 목표와 반복 실험 수는 실제 의사결정 위험에 의해 선택하고 임의로 합격을 선언하지 않는다.

예를 들어 개별 잔차의 확장불확도를 $U_\Delta$ [µm]라 두고 보수적 검증 규칙 $|r|+U_\Delta\le\tau$를 사전 선택할 수 있다. $\tau$ [µm]는 허용 모델오차다. 독립이라면 잔차 불확도는 두 결과 분산의 합에서 계산할 수 있으나 공분산이 존재하면 포함한다. 이 규칙은 모든 상황에서 동일한 위험을 보증하는 규칙이 아니라 JCGM 106의 의사결정 원칙을 참고한 R 예시다. https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012

V2의 실제 $r$, RMSE, bias, $U_\Delta$, 통과 여부: **not found / 미실행**. 검증 데이터와 제품 공차, 참조 성적서가 없으므로 성능 수치 또는 통과 등급을 만들지 않는다.

## 6. 검사 및 정비 개입과 생산능력 평가

### 6.1 개입 타입과 상태 갱신 (R)

| 사건 | 갱신하는 상태 | 변경하지 않을 상태 | 독립 결과 |
|---|---|---|---|
| calibration_check | 확인 결과, 불확도 상태 | 실제 제품 형상, 교정계수(조정 없는 점검인 경우) | 기준 핀의 독립 참값 대비 편향 |
| calibration_adjust | $g,b,p$와 교정 버전 | 실제 제품 형상 | 조정에 사용하지 않은 핀의 전후 잔차 |
| alignment | 센서 축·위치 오차맵 | 제품 가공 형상 | 독립 지그/각도 측정과 핀 잔차 |
| clean_window | 광로 오염 및 valid 모델 | 제품의 실제 면적·직경 | 기준 핀 및 독립 광량 검사 |
| product_air_blow | 제품 액막 상태 및 광학 관측 | 센서 창 상태(별도 행위 없으면) | 제품의 참조 상태 및 표시 폭 |
| replace_tool / process_maintenance | 가공설비의 마모·형상 생성 상태 | 계측기 교정 상태(별도 행위 없으면) | 독립 제품 치수/수율 |
| inspection_plan_change | 샘플율, 평균, 공차 판정, 검사 위치 | 실제 제품 형상 및 장비 교정계수 | 독립적으로 확인한 불량·합격률, 검출 지연 |

근거가 된 실제 개입 사례: Mitutoyo 설명서 §2–4 교정, 정렬, 정비 https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc ; 액체 분사/제거 실험 https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf ; 마모 상태 비교 https://doi.org/10.1016/j.promfg.2017.09.080 . 검사 변경의 실물 무작위 비교 연구 및 이 공장의 정비 소요시간·수리 효과 확률: **not found**.

CORESTA Guide No.10 §4–5는 교정용 게이지의 성적서, 서로 다른 단면을 확인하는 게이지 점검(교정 정확도 0.003 mm 사례), 근무조/일별 확인 및 조정 전후 점검 관행을 설명한다. 담배 시험장비용 절차이며 금속 생산라인의 정비주기로 바로 전용하지 않는다. https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf

### 6.2 독립 품질과 생산성의 지표

아래 지표는 시뮬레이터 평가 계약을 위한 정의(R)다. true good/bad 판정 기준을 사전에 제품 도면의 실제 측정량으로 고정한다. 광학 센서가 관측한 폭만으로 참값 라벨을 만들지 않는다. 모델 결과 자체를 그 모델의 검증 참값으로 삼지 않는다.

$$
Y_{\rm true}=\frac{N_{\rm true\,good}}{N_{\rm produced}},\quad
Y_{\rm reported}=\frac{N_{\rm reported\,accept}}{N_{\rm inspected}},
$$
$$
{\rm FA}=\frac{N_{\rm true\,bad\,and\,accept}}{N_{\rm true\,bad}},\quad
{\rm FR}=\frac{N_{\rm true\,good\,and\,reject}}{N_{\rm true\,good}}.
$$

FA/FR 분모는 독립 참값이 있는 검사 대상 중 실제 불량/실제 양품 각각의 수다. 독립 참값이 확보된 표본의 선별 방식과 누락도 보고한다. 분모가 0이면 not applicable, 참값이 없으면 not found. 미검사 또는 invalid 품목은 별도 상태로 남기며 양품/불량에 자동 합산하지 않는다. 검사 계획의 변경으로 분모가 달라지므로 동일 모집단 기준의 별도 독립 감사 표본으로 비교할 것을 권고한다. 적합성 위험의 근거: https://doi.org/10.59161/JCGM106-2012

정비의 비용·능력 제약을 명시한다.

$$
A_{\rm line}=1-\frac{T_{\rm blocked}}{T_{\rm scheduled}},\qquad
C_{\rm lost}=\int_{t\in\mathcal B}r_{\rm potential}(t)dt,\qquad
G=\frac{N_{\rm true\,good}}{T_{\rm scheduled}}.
$$

$T_{\rm blocked},T_{\rm scheduled}$ [s], $\mathcal B$는 계획 운전시간 중 실제 해당 라인이 차단된 구간들의 합집합, $r_{\rm potential}$ [개/s]는 해당 상황에서의 잠재 처리율, $C_{\rm lost}$ [개]는 잠재 손실 처리량 추정치, $G$ [개/s]는 예정 시간 기준 실제 양품 처리량. 계측기 정비 중 우회가 가능하거나 버퍼가 생산을 유지하면 센서 사용불가 시간과 실제 라인 차단시간을 분리한다. 다른 원인으로 이미 차단된 시간을 중복 부과하지 않는다. $\int r_{\rm potential}dt$는 회복 생산량을 무시한 잠재값이므로 실제 생산량의 차이와 구분한다.

기준판과 개입판을 동일 제품 입력·외생 충격의 짝으로 비교하고, 센서 정비에 대해서는 실제 단면 입력을 유지한 반사실 비교를 별도 실행한다. 실제 가공설비 정비는 제품 상태에 영향을 줄 수 있으므로 별도의 물리·경제 평가를 둔다. 검사 모드를 변경하여 더 많은 불량을 검출한 것과 실제 불량 발생률을 줄인 것을 구분한다. 구체적 현장 정비시간, 처리율, 인력 비용, 우회 확률, 개입의 인과효과: **not found**. 현장 데이터 수집 후 채택한다.

## 7. 구현 우선순위와 연구 라이브러리 등록 판정

**1순위 — 형상·운동·보고값 분리:** 실제 단면을 별도 상태로 유지하고 원형/타원 폭, 방향, 기울기, 위치, 이송, 회전, 온도를 입력받는다. 같은 제품의 형상과 센서 관측에 대해 별도의 타임스탬프 및 좌표를 보존한다.

**2순위 — 장비 프로파일:** LSM-02-A, LSM-30-A 또는 LED/CCD 방식 중 실제 사용할 장비만 선택하고 장비별 사양, 교정 보정맵, 필터링, 유효범위와 invalid 이유를 저장한다. 제조사 수치의 출처·조건을 유지하고 미식별 계수는 not found로 표시한다.

**3순위 — 실험 원장:** 독립 기준 핀, 온도별 안정성, 위치별 격자, 회전 타원, 이동 이력, 개입 전후를 수집한다. 제품과 계측기의 참값/관측값/조치 라벨을 구분한다. 국가 계량기관 비교와 공개 논문 표는 라이브러리 초기 부분 검증 자료로 등록한다.

**4순위 — 사전 검증:** V0 계산 테스트 및 V1 공개 평균 회귀를 먼저 완료하고, 신규 V2 홀드아웃을 봉인하여 독립 교정 참조값과 장비 관측값을 각각 검증한다. 모델 등록 상태는 proposed, geometry-verified, static-data-checked, dynamic-heldout-validated 등으로 분리할 것을 제안한다. 본 연구 시점에는 문헌 조사와 수식·시험 설계가 완료되었으나 코드를 실행하거나 실물 V2를 수행하지 않았다. 따라서 T104 모델의 물리적 정확도 승인: pending.

**5순위 — 생산성 결합:** 정비와 검사 변경을 개입으로 기록하고 실제 품질·보고 품질·누락률·처리량·라인 차단시간의 짝 비교를 통해 평가한다. 정비로 센서 편향이 개선되어도 실제 제품 수율 개선으로 잘못 집계하지 않는다.

## 8. 권고-근거 URL 대응표 (최종)

| 권고 | 근거 수준 | 적용 내용 및 원문 URL |
|---|---|---|
| 제품의 실제 단면과 광학 보고 폭을 분리 | E/R | ISO 2971 https://www.iso.org/standard/54738.html ; CORESTA Guide 10 https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf ; METAS https://oar.ptb.de/files/download/681c517853218de84f08e68b |
| 타원 투영식 및 방향 평균·타원도 사용, 원형도와 구별 | E/R | ISO 2971 본문 https://www.iteh.eu/catalog/standards/sist/7a76c116-a219-4740-a20a-4cc46e0e8cbd/sist-iso-2971-2014 ; ISO 12181-1 https://www.iso.org/standard/53620.html ; ISO 14405-1 https://www.iso.org/standard/14405-1 |
| 빔 폭·광축·설치·기준 위치를 측정 | E/M/R | ISO 11146-1 https://www.iso.org/standard/77769.html ; NIST SP 250-87 https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication250-87.pdf ; Mitutoyo 설명서 https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc |
| 기울기 및 주사 시간의 기하 보정, 별도 이동 유효성 점검 | E/R | CORESTA §2 https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf ; 제조사 주사 사양 https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html ; Valiño et al. https://doi.org/10.1016/j.promfg.2017.09.080 |
| 장비별 위치 오차 및 스케일 계수 교정 | M/P/R | Mitutoyo https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc ; https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html ; Chursin et al. Table 1 https://portal.tpu.ru/SHARED/f/FEM/news/Tab/statya_final.pdf |
| 레이저 주사와 LED 그림자 방식의 프로파일 구분 | M/R | Mitutoyo https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html ; Keyence LS-7070 https://www.keyence.com/products/measure/micrometer/ls-7000/models/ls-7070/ |
| 원시 주사율·평균·출력 시간·누락 분리 | M/E/R | Mitutoyo https://www2.mitutoyo.co.jp/catalog-sensors/seo/0224.html ; ISO 2971 https://www.iteh.eu/catalog/standards/sist/7a76c116-a219-4740-a20a-4cc46e0e8cbd/sist-iso-2971-2014 ; CORESTA https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf |
| 제품 온도와 계측기 온도 편향 분리 | E/P/R | ISO 1 https://www.iso.org/standard/80702.html ; Li Chapter 5 https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf ; Shimizu et al. https://doi.org/10.1088/1361-6501/ac0ace |
| 국가 계량 추적 가능한 기준 핀 및 불확도 저장 | E/P | EURAMET Guide 6 https://www.euramet.org/download?tx_eurametfiles_download%5Baction%5D=download&tx_eurametfiles_download%5Bcontroller%5D=File&tx_eurametfiles_download%5Bfiles%5D=51187&tx_eurametfiles_download%5Bidentifier%5D=%252Fdocs%252FPublications%252Fcalguides%252FI-CAL-GUI-006_Calibration_Guide_No._6_web.pdf ; BIPM 비교 https://www.bipm.org/documents/20126/45451527/EURAMET.L-K4.2015.pdf/04dc7e78-7dcf-9d97-392a-e764bd7adb20 |
| 공개 정적 교정 전후 및 위치별 관측을 부분 검증으로 등록 | P | Chursin et al. https://doi.org/10.1016/j.measurement.2018.09.031 ; 원문 Table 1 https://portal.tpu.ru/SHARED/f/FEM/news/Tab/statya_final.pdf |
| 공개 회전 및 방향별 측정은 독립 타원 표준과 구분 | P/N/R | Valiño et al. https://digibuo.uniovi.es/dspace/bitstream/handle/10651/45531/Noncontact.pdf?isAllowed=y&sequence=1 ; Li Table 5-8 https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf ; 완전한 타원 표준 raw 데이터: not found |
| 극세선 회절이 지배적일 경우 별도 모델 | P/R | Khodier https://doi.org/10.1016/S0030-3992(03)00134-8 ; 공개 초록 https://www.sciencedirect.com/science/article/abs/pii/S0030399203001348 |
| GUM 불확도 전파와 독립 계측 시스템 분석 | E/R | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGMGUM-6-2020 ; NIST https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| 참조물·교정일·개입별 홀드아웃 및 허용차 사전 등록 | R/E/N | JCGM 106 https://doi.org/10.59161/JCGM106-2012 ; EURAMET Guide 6 https://www.euramet.org/download?tx_eurametfiles_download%5Baction%5D=download&tx_eurametfiles_download%5Bcontroller%5D=File&tx_eurametfiles_download%5Bfiles%5D=51187&tx_eurametfiles_download%5Bidentifier%5D=%252Fdocs%252FPublications%252Fcalguides%252FI-CAL-GUI-006_Calibration_Guide_No._6_web.pdf ; 완전한 동적 홀드아웃 실측: not found |
| 액막/센서 청소/가공 정비를 다른 개입으로 저장 | P/M/R | Li Table 5-1 https://tohoku.repo.nii.ac.jp/record/138484/files/220325-LI-5980-1.pdf ; Mitutoyo 설명서 https://manual.mitutoyo.co.jp/download/pdf?id=145265&type=inc ; Valiño et al. https://doi.org/10.1016/j.promfg.2017.09.080 |
| 검사 변경 효과와 실제 품질·정비 생산능력 손실을 구분 | E/R/N | JCGM 106 https://doi.org/10.59161/JCGM106-2012 ; NIST 측정 분석 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; 해당 생산라인의 정비시간·손실률 공개 실측: not found |
