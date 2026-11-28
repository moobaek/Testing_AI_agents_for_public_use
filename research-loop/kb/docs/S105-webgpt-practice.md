---
id: S105-webgpt-practice
question_id: S105
domain: semiconductor-processes
source: webgpt-practice
title: 식각 깊이와 패턴 밀도에 따른 속도 변화
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PLASMA_ETCH 행의 공정 모델·실측 연결 한계
---
# S105 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S105 — 식각 깊이와 패턴 개방 면적: 현장 실무 · 표준 · 벤더 관점

조사 기준일: 2026-11-29

## 1. 요약과 판단

### 1.1 결론

실제 공정에 가까운 이산시간 제조 시뮬레이터에는 다음 세 효과를 분리한 **레시피·챔버별 축약 모델**을 권장한다.

1. **전역 반응물 고갈(macroloading):** 웨이퍼 전체에서 노출된 식각 가능 면적이 증가하면 플라즈마 안의 활성종 농도와 평균 식각률이 변한다.
2. **국소 패턴 로딩(microloading):** 같은 웨이퍼 개방 면적이라도 각 영역 주변의 패턴 밀도, 배치, 패턴 크기가 다르면 영역별 식각률이 달라질 수 있다.
3. **종횡비 의존 식각(ARDE):** 피처가 깊고 좁아질수록 활성종의 바닥 도달과 반응 부산물의 배출이 어려워져 깊이 증가율이 낮아진다.

따라서 각 영역의 깊이는 다음과 같이 계산하는 것이 실용적이다.

\[
\Delta d_i =
R_{0,r}(u)\,
F_{\mathrm{macro}}(\phi_w)\,
F_{\mathrm{local}}(L_{\ell,i},u)\,
F_{\mathrm{AR}}(AR_i)\,
\Delta t_{\mathrm{etch}}
\]

여기서 \(r\)은 장비·챔버·레시피 식별자이고, \(u\)는 실제 공정 입력 이력이다. 이 식은 SEMI가 규정한 공식이 아니라, 공개된 DRIE 로딩 실험, ARDE 실험, 공정 장비 자료를 조합한 **시뮬레이터용 권장 구조**다.

현장 표준 측면에서 가장 직접적인 자료는 SEMI MS13이다. 이 표준의 공개 카탈로그 설명은 실리콘 DRIE 시험 패턴의 웨이퍼 개방 면적을 1~60%로 다루고, 기하학적 패턴 로딩, 깊이, 재료, 시료 준비 및 장비·챔버·레시피 조건을 함께 고려한다. 즉, 업계가 실제로 관리하는 것은 단순한 개방 면적 하나가 아니라 패턴과 공정 조건의 조합이다. 출처: https://store-us.semi.org/products/ms01300-semi-ms13-test-patterns-for-deep-reactive-ion-etching

**중요한 한계:** 공개 문헌과 벤더 자료에서 전역 로딩 계수, 국소 로딩 계수, ARDE 계수를 모든 장비에 적용할 수 있는 보편적인 숫자로 확인하지 못했다. 공개된 수치는 특정 장비·재료·레시피·패턴에서 얻은 값이다. 따라서 다른 장비의 계수를 그대로 이식해서는 안 된다.

### 1.2 이번 시각에서 확인한 핵심 차이

기존 일반 연구조사와 중복되는 이론 문헌의 나열보다, 이번 보고서는 다음 현장 자료에 무게를 둔다.

- SEMI MS13의 DRIE 시험 패턴과 실제 데이터 수집 표준
- VTT의 공개 실리콘 DRIE 시험 및 패턴 로딩 프로파일
- HORIBA의 SiF4 레이저 흡수 분광 기반 공정 모니터링
- Bosch, Samco, SPTS/EPFL, Plasmetrex의 공정·장비 자료
- 실제 장비 신호와 웨이퍼 계측을 포함한 공개 데이터셋

표준의 공개 카탈로그 설명만 확인할 수 있는 경우에는 규범 조항을 확인한 것처럼 쓰지 않았다. SEMI의 전체 규격은 라이선스가 필요한 문서이며, 여기서는 공개된 제품 설명·초록만을 근거로 범위를 정리했다.

## 2. 범위와 가정

### 2.1 기본 공정 가정

기본 모델은 **실리콘 웨이퍼의 Bosch형 DRIE**를 대상으로 한다.

- 식각 단계: SF6 플라즈마에서 F 계열 활성종을 사용해 실리콘을 제거
- 패시베이션 단계: C4F8 계열 플라즈마에서 측벽 보호막 형성
- 기하: 웨이퍼의 여러 영역에 서로 다른 개방 면적, 피처 폭, 피치 및 패턴 배치가 존재
- 출력: 각 영역의 실리콘 식각 깊이, 식각률, 필요 시 마스크 잔량
- 시간: 레시피 단계와 반복 사이클을 내부적으로 적분하는 이산시간 모델

연속식 RIE, 산화막 식각, 금속 식각, 극저온 식각은 같은 계수 집합으로 취급하지 않는다. 이들은 가스 화학, 반응 생성물, 측벽 보호 방식이 다르므로 별도의 공정 프로파일과 보정이 필요하다. Samco의 공개 자료도 실리콘 DRIE와 산화막 식각에서 서로 다른 가스·공정 조건을 사용한다. 출처: https://www.samcointl.com/

### 2.2 공정 경계

축약 모델의 경계는 다음과 같이 설정한다.

| 구간 | 모델에서 처리할 항목 | 비고 |
|---|---|---|
| 웨이퍼 투입 | 웨이퍼 크기, 재료, 마스크, 패턴 배치 | 포토리소그래피 자체는 제외 |
| 챔버 안정화 | 챔버 압력, 온도, 가스 유량, 챔버 상태 | 실제 센서 이력 사용 |
| 플라즈마 식각 | SF6 유량, 압력, ICP 전력, 바이어스 전력, 식각 시간 | 깊이 증가가 일어나는 단계 |
| 패시베이션 | C4F8 유량, 압력, RF 조건, 시간 | Bosch형 공정에서 별도 단계 |
| 반복·종점 | 반복 횟수, 종점 신호, 종료 시간 | 종점 검출과 깊이 계측은 구분 |
| 웨이퍼 배출·계측 | 영역별 깊이, 피처 폭, 측벽 형상 | 검증 데이터 생성 |

마스크 소모, 선택비, 식각 정지층, 측벽 각도 변화는 정확한 깊이 예측에 영향을 준다. 1차 축약 모델에서는 마스크와 재료를 레시피별 상수로 취급할 수 있지만, 마스크가 소진되거나 선택비가 달라지는 조건에서는 별도 상태변수로 추가해야 한다. VTT의 DRIE 자료는 깊은 식각에서 실리콘 대 산화막 선택비와 측벽 형상이 공정 조건에 따라 달라짐을 보고한다. 출처: https://publications.vtt.fi/pdf/publications/2005/P559.pdf

## 3. 입력량과 계측 방법

### 3.1 개방 면적과 국소 패턴 밀도

개방 면적은 마스크로 덮이지 않은 실리콘의 면적 비율로 정의한다.

\[
\phi_i=\frac{A_{\mathrm{open},i}}{A_{\mathrm{region},i}}
\]

- \(\phi_i\): 영역 \(i\)의 개방 면적 비율, 무차원
- \(A_{\mathrm{open},i}\): 영역 \(i\)에서 노출된 실리콘 면적, m²
- \(A_{\mathrm{region},i}\): 해당 영역의 기준 면적, m²

웨이퍼 전체 개방 면적은 다음과 같다.

\[
\phi_w=\frac{\sum_i A_{\mathrm{region},i}\phi_i}{A_{\mathrm{wafer}}}
\]

여기서 \(A_{\mathrm{wafer}}\)는 웨이퍼의 유효 패턴 면적 또는 정의된 웨이퍼 기준 면적이다. 사용한 기준 면적을 데이터에 함께 저장해야 한다.

**전역 개방 면적과 국소 패턴 밀도는 같은 변수가 아니다.** 전역 개방 면적이 같더라도 열린 패턴이 웨이퍼 중앙에 몰려 있는지, 가장자리에 분산되어 있는지, 작은 셀에 모여 있는지에 따라 국소 공급 조건이 달라질 수 있다. Hada 등은 전체 개방 면적이 5%인 정사각형 배치와 직사각형 배치에서 SiF4 신호의 안정화 시간이 달라지는 사례를 보고했다. 출처: https://doi.org/10.35848/1347-4065/accc95

시뮬레이터는 각 영역 자체의 \(\phi_i\)만 보지 말고 주변 영역의 밀도도 계산해야 한다. 권장하는 국소 밀도 변수는 다음과 같다.

\[
L_{\ell,i}=
\frac{\sum_j A_{\mathrm{region},j}\phi_j
K(r_{ij};\ell)}
{\sum_j A_{\mathrm{region},j}K(r_{ij};\ell)}
\]

- \(L_{\ell,i}\): 영역 \(i\) 주변의 가중 국소 개방 면적 비율, 무차원
- \(r_{ij}\): 영역 \(i,j\) 사이 거리, mm
- \(K\): 거리 가중 함수
- \(\ell\): 국소 영향 길이, mm

첫 구현에서는 \(K(r;\ell)=\exp(-r/\ell)\)를 사용할 수 있다. 이는 모델 구현을 위한 선택이며, 표준에서 정한 함수가 아니다. \(\ell\)은 시험 패턴으로 보정해야 한다. VTT의 DRIE 실험에서는 국소 패턴 로딩이 수 mm 범위에서 관찰되었고, 약 3~5 mm의 영향 거리가 보고되었다. 이 값을 모든 장비에 적용할 수 있는 보편 상수로 해석해서는 안 된다. 출처: https://publications.vtt.fi/pdf/publications/2005/P559.pdf

CAD/GDSII 또는 마스크 레이아웃에서 개방 영역을 계산할 때 다음을 별도 필드로 저장한다.

- 웨이퍼 전체 개방 면적 비율
- 각 시뮬레이션 영역의 개방 면적 비율
- 2.5 mm, 5 mm, 10 mm 등 여러 국소 창의 밀도
- 피처 폭, 피치, 원형·슬릿형 등 형상
- 피처의 깊이와 폭으로 계산한 종횡비

위 창 크기는 VTT의 시험 구조에서 사용한 크기를 참고한 시작점이다. 실제 장비에서는 SEMI MS13 시험 패턴과 장비별 DOE로 결정해야 한다. 출처: https://publications.vtt.fi/pdf/publications/2005/P559.pdf ; https://store-us.semi.org/products/ms01300-semi-ms13-test-patterns-for-deep-reactive-ion-etching

### 3.2 가스 유량

가스별로 다음 값을 분리해서 기록한다.

- 레시피 설정 유량
- MFC 실제 유량 읽기값
- 사용 가스와 MFC 교정 가스
- 교정 일자와 교정 불확도
- 레시피 단계별 시작·종료 시각

유량 단위는 sccm을 사용할 수 있지만, 표준 체적 유량의 기준 온도와 압력을 명시해야 한다. sccm만 저장하고 기준 조건을 저장하지 않으면 몰 유량 변환에서 오차가 발생한다. SEMI E12는 압력·온도·밀도·유량 단위를 다루고, SEMI E17은 MFC의 과도 응답 특성을 시험하는 방법을 다룬다.

표준 체적 유량 \(Q_s\)를 몰 유량으로 변환하는 식은 다음과 같다.

\[
\dot n=
\frac{Q_s\,10^{-6}}{60}
\frac{P_s}{R T_s}
\]

- \(\dot n\): 몰 유량, mol/s
- \(Q_s\): sccm 수치, cm³/min
- \(10^{-6}\): cm³에서 m³로의 변환
- \(P_s\): 표준 유량의 기준 압력, Pa
- \(T_s\): 표준 유량의 기준 온도, K
- \(R\): 기체 상수, J/(mol·K)

가스별 교정은 중요하다. NIST의 질량 유량 교정 자료는 질소 교정값을 다른 공정 가스에 단순 적용하는 방식이 SF6, C4F8 등에서 의미 있는 오차를 만들 수 있음을 지적한다. 따라서 실제 공정 가스 교정 또는 검증된 가스 보정 계수를 사용해야 한다. 출처: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication250-83.pdf

SEMI 관련 자료:
- SEMI E12: https://store-us.semi.org/products/e01200-semi-e012-standard-pressure-temperature-density-and-flow-units
- SEMI E17: https://store-us.semi.org/products/e01700-semi-e017-test-method-for-determining-the-transient-characteristics-of-mass-flow-controllers
- SEMI E29: https://store-us.semi.org/products/e02900-semi-e029-standard-flow-units-for-mass-flow-controllers-and-mass-flow-meters

### 3.3 RF 전력

ICP 소스 전력과 웨이퍼 바이어스 전력을 하나의 RF 전력으로 합치지 않는다.

최소한 다음을 별도 저장한다.

- ICP/source generator 설정값과 실제 출력값, W
- bias/platen generator 설정값과 실제 출력값, W
- 순방향 전력 \(P_f\), W
- 반사 전력 \(P_r\), W
- 매칭 네트워크 상태와 임피던스
- 가능하면 전극의 전압·전류·위상 또는 VI probe 값

발생기 출력 \(P_f-P_r\)는 발생기 출력단의 순전력에 가까운 값이지, 웨이퍼 표면에 흡수된 전력과 동일하지 않다. 매칭 네트워크와 RF 케이블 손실을 구분해야 한다. SEMI E113은 RF 전력 전달 시스템의 출력 측정 가이드를, E114는 RF 케이블 어셈블리의 전기적 특성 측정 가이드를, E115는 RF 매칭 네트워크의 부하 임피던스와 효율 측정 방법을 다룬다. SEMI E136은 RF 발생기 출력 전력 시험 방법을 다룬다.

출처:
- https://store-us.semi.org/products/e11300-semi-e113-guide-for-measuring-the-output-of-rf-power-delivery-systems
- https://store-us.semi.org/products/e11400-semi-e114-guide-for-measuring-the-electrical-characteristics-of-rf-cable-assemblies
- https://store-us.semi.org/products/e11500-semi-e115-test-method-for-measuring-the-load-impedance-and-efficiency-of-rf-matching-networks
- https://store-us.semi.org/products/e13600-semi-e136-test-method-for-rf-generator-output-power

공개된 공정 사례에서도 소스 전력과 바이어스 전력은 별도로 기록된다. VTT의 한 DRIE 공정 예시는 코일 전력 600 W와 플래튼 전력 10 W를 구분하고, Hada 등의 ICP-RIE 사례는 ICP 500 W와 바이어스 30 W를 구분한다. 이 숫자는 서로 다른 장비·공정의 예시이지 공통 권장값이 아니다. 출처: https://publications.vtt.fi/pdf/publications/2005/P559.pdf ; https://doi.org/10.35848/1347-4065/accc95

### 3.4 시간과 레시피 단계

총 식각 시간 하나만 저장하지 않는다. 다음을 기록한다.

- 식각 단계 시간
- 패시베이션 단계 시간
- 반복 횟수
- 가스 전환 시각
- 플라즈마 점화 및 안정화 시간
- 종점 검출 시각
- 각 신호의 타임스탬프

Bosch 공정은 식각과 패시베이션이 반복되므로, 시뮬레이션 틱이 실제 레시피 사이클보다 길더라도 내부에서 하위 단계를 적분해야 한다. 예를 들어 VTT의 한 공정은 13초 식각과 7초 패시베이션을 사용한다. 이 경우 30초 시뮬레이션 틱을 단일 평균 식각 시간으로 취급하면 사이클 경계가 잘못 표현될 수 있다. 출처: https://publications.vtt.fi/pdf/publications/2005/P559.pdf

SEMI E157은 모듈과 기판의 공정 이력 추적을 다루고, E148은 시간 동기화와 타임스탬프를 다룬다. 장비 성능 추적에는 E116, 데이터 수집 관리에는 E134가 관련된다.

출처:
- https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-and-substrate-process-tracking
- https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object
- https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking
- https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management

### 3.5 깊이 계측

공정 출력은 레시피 설정값이나 종점 신호가 아니라 **실제 깊이 측정값**이어야 한다.

권장 계측 조합은 다음과 같다.

| 방법 | 측정량 | 적용상 주의 |
|---|---|---|
| 스타일러스 프로파일러 | 노출 표면과 마스크/기준면 사이 단차 | 좁고 깊은 홈에서는 팁 접근과 측벽 형상 영향 |
| 광학 프로파일러·간섭계 | 표면 높이 지도와 단차 | 재료 반사율, 급경사, 그림자, 수직 측정 범위 확인 |
| 단면 SEM/FIB-SEM | 홈 깊이, 폭, 측벽 각도, 보잉·스캘럽 | 단면 위치와 SEM 배율 보정이 필요 |
| 타원계 | 박막의 식각 전후 두께 | 깊은 실리콘 트렌치의 직접 계측법은 아님 |
| 웨이퍼 질량 변화 | 전체 제거량의 평균 | 국소 영역별 깊이를 직접 제공하지 않음 |

Hada 등은 식각 전후 타원계 두께와 웨이퍼 질량을 사용하고, VTT는 단면 SEM과 질량 변화를 사용했다. 두 자료 모두 공개 설명에서 완전한 계측 불확도 예산을 제공하지는 않는다. 출처: https://doi.org/10.35848/1347-4065/accc95 ; https://publications.vtt.fi/pdf/publications/2005/P559.pdf

계측 표준·가이드는 다음과 같다.

- ISO 5436-1: 프로파일 측정의 재료 기준물, 단차 높이 기준물에 관련된다. https://www.iso.org/standard/31547.html
- ISO 25178-600: 면적 표면 형상 측정 방법의 계측 특성을 다룬다. https://www.iso.org/standard/77344.html
- ISO 25178-701: 접촉식 스타일러스 장비의 계측 특성을 다룬다. https://www.iso.org/standard/54915.html
- ASTM E766-14(2020): SEM 배율 보정에 관한 표준이다. SEM 이미지의 픽셀 스케일을 보정하는 데 관련되지만, 이것만으로 단면 깊이의 전체 불확도가 정해지는 것은 아니다. https://www.astm.org/e0766-14r20.html
- JCGM 100:2008(GUM): 측정 불확도 평가와 표현의 일반 가이드다. https://www.bipm.org/en/committees/jc/jcgm/publications

NIST의 SEM 높이 측정 예에서는 높이 6.409 μm에 대해 확장 불확도 약 0.5 μm, 즉 약 7.8%(k=2)를 보고한다. 이는 특정 나노 구조와 측정 절차의 사례이지, 모든 DRIE 깊이 측정에 적용할 수 있는 불확도 값은 아니다. 출처: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.250-96.pdf

## 4. 현장에서 참조할 표준

표준은 측정·데이터 수집·시험 패턴을 정리하는 데 유용하지만, 일반적으로 개방 면적에서 식각 깊이를 계산하는 보편적인 물리 계수를 제공하지 않는다.

| 표준 | 현장 적용 | 제공하지 않는 것 | 공개 출처 |
|---|---|---|---|
| SEMI MS13 | DRIE 시험 패턴, 1~60% 웨이퍼 개방 면적, 기하학적 패턴 로딩, 깊이, 재료·시료 준비 | 모든 장비에 통용되는 식각률 계수 | https://store-us.semi.org/products/ms01300-semi-ms13-test-patterns-for-deep-reactive-ion-etching |
| SEMI E157 | 모듈·기판 공정 이력 추적 | 플라즈마 반응식이나 깊이 예측식 | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-and-substrate-process-tracking |
| SEMI E116 | 장비 성능 추적 | 웨이퍼별 깊이 계측 불확도 | https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking |
| SEMI E134 | 데이터 수집 관리 | 센서 자체의 정확도 보증 | https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management |
| SEMI E190.1 | 식각 장비 구성요소의 공통 데이터 표현 | 공정 물리 모델과 보정 계수 | https://store-us.semi.org/products/e190100-semi-e190-1-specification-for-common-data-for-etch-components |
| SEMI E12/E17/E29 | 유량·압력·온도 단위 및 MFC 과도 특성 | 가스별 MFC 교정 인증 자체 | https://store-us.semi.org/products/e01200-semi-e012-standard-pressure-temperature-density-and-flow-units ; https://store-us.semi.org/products/e01700-semi-e017-test-method-for-determining-the-transient-characteristics-of-mass-flow-controllers ; https://store-us.semi.org/products/e02900-semi-e029-standard-flow-units-for-mass-flow-controllers-and-mass-flow-meters |
| SEMI E113/E114/E115/E136 | RF 전력 전달, 케이블, 매칭 네트워크, 발생기 출력 측정 | 웨이퍼 표면의 실제 흡수 전력에 대한 완전한 보증 | https://store-us.semi.org/products/e11300-semi-e113-guide-for-measuring-the-output-of-rf-power-delivery-systems ; https://store-us.semi.org/products/e11400-semi-e114-guide-for-measuring-the-electrical-characteristics-of-rf-cable-assemblies ; https://store-us.semi.org/products/e11500-semi-e115-test-method-for-measuring-the-load-impedance-and-efficiency-of-rf-matching-networks ; https://store-us.semi.org/products/e13600-semi-e136-test-method-for-rf-generator-output-power |
| SEMI E148 | 시간 동기화와 타임스탬프 | 공정 단계 자체의 물리 시간 상수 | https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object |
| ISO 5436-1 | 프로파일 단차 기준물 | 고종횡비 트렌치의 공정 모델 | https://www.iso.org/standard/31547.html |
| ISO 25178-600/701 | 면적 표면 형상 및 스타일러스 계측 특성 | DRIE 반응·수송 계수 | https://www.iso.org/standard/77344.html ; https://www.iso.org/standard/54915.html |
| ASTM E766 | SEM 배율 보정 | SEM 단면 깊이 측정의 전체 불확도 예산 | https://www.astm.org/e0766-14r20.html |
| ISO 14253-1 | 측정 불확도를 고려한 적합성 판정 | 식각 공정의 보편적 깊이 허용오차 | https://www.iso.org/standard/53628.html |
| JCGM 100(GUM) | 측정 불확도 평가·표현 | 공정별 합격 기준 | https://www.bipm.org/en/committees/jc/jcgm/publications |
| VDA 5.3 | 광학 센서·영상 처리 계측 프로세스의 능력 평가 | 스타일러스·SEM·다차원 깊이 지도의 모든 경우에 그대로 적용되는 공식 | https://vda-qmc.de/en/publications/ |

VDA 5.3은 광학 측정 시스템을 위한 가이드다. \(Q_{MP}=2U_{MP}/T\) 형태의 계측 프로세스 능력 지표와 초기 판정 기준을 제공하며, 일반적으로 측정 프로세스 시험에서 30개 측정값을 사용한다. 다만 문서 자체가 다차원 측정량이나 복잡한 비선형 측정 문제에서는 단순 공식을 그대로 적용하지 말고 GUM 또는 VDI/VDE 2600-2와 같은 방법을 사용하도록 안내한다. 따라서 영역별 깊이 지도 전체에 단일 QMP 숫자를 부여하지 말고, 위치별 불확도 또는 지도 전체의 불확도 모델을 따로 계산해야 한다. 출처: https://vda-qmc.de/en/publications/

**찾지 못한 표준:** 공개 자료에서 IEC, SAE 또는 VDI가 개방 면적·ARDE·실리콘 식각 깊이 사이의 보편적인 계산식을 규정하는 전용 표준은 찾지 못했다. VDI/VDE 2600-2는 측정 프로세스 능력과 관련된 일반 지침으로 언급되지만, DRIE 전용 계수 표준은 아니다. 표준 전문의 규범 조항을 확인하지 못한 경우에는 위 표의 공개 카탈로그 설명 범위를 넘어서 해석하지 않았다.

## 5. 현장·벤더 자료가 보여 주는 실제 운용

### 5.1 SEMI MS13: 시험 패턴을 먼저 표준화

SEMI MS13의 공개 설명에서 가장 중요한 부분은 개방 면적 범위가 1~60%이고, 패턴의 기하학적 로딩과 깊이 및 재료·시료 준비를 함께 다룬다는 점이다. 공개 설명은 장비, 챔버, 레시피에 따라 가스 유량, 처리 시간, 온도 등이 달라진다는 점도 전제로 한다.

시뮬레이터 검증을 위해서는 MS13의 시험 패턴을 기준으로 삼되, 전체 규격 전문을 확보하지 못했으므로 공개 초록에서 확인되지 않는 세부 패턴 치수나 시험 순서를 임의로 만들어서는 안 된다. 정확한 패턴 레이아웃과 시험 절차는 라이선스가 있는 표준 원문에서 확인해야 한다. 출처: https://store-us.semi.org/products/ms01300-semi-ms13-test-patterns-for-deep-reactive-ion-etching

### 5.2 Bosch: 생산 공정에서의 깊이·개방 면적 예

Bosch의 공개 MEMS 파운드리 설명은 다음과 같은 공정 능력 예를 제시한다.

- 약 30% 개방 면적에서 75 μm 깊이, 약 6 μm/min 식각률, 1σ 깊이 변동 4% 미만
- 약 15% 개방 면적에서 250 μm 깊이, 22 μm/min 초과 식각률, 1σ 깊이 변동 6% 미만
- 양산에서 약 40:1 종횡비, 공정 능력으로 약 80:1 종횡비
- 개방 면적이 약 1%인 조건에서도 종점 검출 사례

이 수치들은 서로 다른 깊이·패턴·공정 조건의 파운드리 능력 예다. 동일한 레시피에서 개방 면적만 변화시킨 실험이 아니므로, 6 μm/min과 22 μm/min의 차이를 개방 면적 계수로 역산해서는 안 된다. 출처: https://www.bosch-semiconductors.com/

### 5.3 Samco: 개방 면적에 따른 식각률과 보정 조치

Samco의 공개 DRIE 자료는 8인치 웨이퍼에서 개방 면적이 낮은 조건과 높은 조건의 식각률 차이를 그래프로 제시한다. 기술 보고서에는 개방 면적 약 30%, 약 150 μm 식각 깊이, 약 16 μm/min의 사례가 기재되어 있다. 같은 문서에는 스크라이브 라인 폭이 30 nm로 인쇄되어 있는데, 이 값은 공정 맥락상 단위 오류 가능성이 있으나 원문을 임의로 30 μm로 고치지 않는다.

Samco 자료는 압력, 식각·증착 시간, 패시베이션 두께를 함께 조정해 로딩과 식각률을 균형시키는 실무 방향을 설명한다. 즉, 현장에서는 개방 면적 계수 하나만 바꾸기보다 압력과 패시베이션·식각 시간의 조합으로 공정 균일도를 관리한다. 공개 자료의 그래프에는 원시 수치 표와 계측 불확도가 제공되지 않는다. 출처: https://www.samcointl.com/

### 5.4 SPTS Rapier와 EPFL 공정 시설 자료

EPFL의 SPTS Rapier 공정 자료는 실제 공정에서 피처 크기와 전체 표면 로딩이 식각률에 영향을 주며, 시간이 지나 종횡비가 증가하면 식각률이 낮아진다고 설명한다.

공개된 공정 예에는 다음과 같은 값이 있다.

- 2 μm 폭 트렌치: 약 300 nm/loop
- 200 μm보다 넓은 트렌치: 약 800 nm/loop
- 고종횡비 공정의 10 μm 홀: 약 200 nm/loop
- 고종횡비 공정의 2 μm 트렌치: 약 165 nm/loop
- 350 nm 트렌치: 약 150 nm/loop
- 약 25% 실리콘 로딩의 다이싱 공정: 100 μm 트렌치에서 약 2 μm/loop, 20 μm 트렌치에서 약 1.5 μm/loop
- 웨이퍼 박막화 사례: 약 4.4 μm/min, 균일도 ±3.5%

이 값은 서로 다른 레시피와 형상의 공정 사례다. nm/loop와 μm/min을 변환하려면 해당 레시피의 한 loop 시간과 실제 식각 단계 시간을 알아야 한다. 출처: https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/06/Deep-Si-Etching.pdf

### 5.5 Plasmetrex: 반응물 소비량을 포함하는 벤더 모델

Plasmetrex의 공개 공정 모델 자료는 단순 식각률 모델을 넘어서 다음을 계산하는 접근을 제시한다.

- 유입 가스와 플라즈마 분해
- 활성종 생성량
- 웨이퍼 표면에서의 반응물 소비
- 부산물 생성과 배출
- 챔버 체적 및 가스 체류 시간

한 모델 예에서는 SF6 800 sccm, 10 Pa, 1초 식각 단계에서 개방 면적 20%일 때 약 20 μm/min, 55%일 때 약 13 μm/min의 모델 결과를 제시한다. 같은 예에서 SF6 소비량과 이용률도 개방 면적에 따라 달라진다. 이 숫자는 **벤더 모델의 계산 결과**이며, 독립 실험으로 측정한 식각률이라고 취급하면 안 된다.

자료는 공정 단계 시간이 가스 체류 시간의 약 2배보다 짧으면 잘 정의된 정상 상태 가정을 사용하기 어렵다는 실무 지침도 제시한다. 이 조건은 해당 모델의 가이드이지 모든 챔버에 적용되는 보편 규칙은 아니다. 출처: https://www.plasmetrex.com/

### 5.6 현장 자료에서 도출되는 운용 원칙

- 시험 패턴은 개방 면적과 피처 폭·피치·배치가 분리되도록 설계한다.
- 실제 MFC 유량과 실제 RF 전달 조건을 수집한다.
- 식각과 패시베이션을 분리해 시간 이력을 보존한다.
- 종점 신호는 종료 시각을 알려주는 보조 관측량이지, 각 영역의 최종 깊이를 직접 대체하지 않는다.
- 보정 계수는 장비·챔버·레시피별로 관리한다.

이 원칙은 SEMI MS13의 시험 패턴 범위, SEMI E157/E148의 공정 이력·시간 추적, EPFL과 Bosch의 공정 예, Plasmetrex의 가스 소비 모델을 함께 고려한 권고다. 출처: https://store-us.semi.org/products/ms01300-semi-ms13-test-patterns-for-deep-reactive-ion-etching ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-and-substrate-process-tracking ; https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object ; https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/06/Deep-Si-Etching.pdf ; https://www.bosch-semiconductors.com/

## 6. 권장 축약 모델과 지배 방정식

### 6.1 전역 반응물 고갈: macroloading

VTT의 공개 DRIE 자료는 웨이퍼 전체의 식각 가능 면적이 커질수록 평균 식각률이 낮아지는 현상을 다루고, 역식각률과 식각 가능 면적 사이의 관계를 사용해 로딩 모델을 비교한다. 해당 자료에서 사용하는 고전적 형태는 다음과 같이 쓸 수 있다.

\[
ER_w =
\frac{\beta\tau G}
{V+\beta\tau\delta A_w}
\]

- \(ER_w\): 웨이퍼 평균 식각률, m/s 또는 μm/min
- \(A_w\): 웨이퍼의 전체 식각 가능 면적, m²
- \(V\): 유효 플라즈마 체적, m³
- \(\tau\): 활성종의 평균 수명, s
- \(G\): 활성종 생성률
- \(\beta\): 활성종과 표면 반응을 연결하는 비례 계수
- \(\delta\): 반응·재료 상수를 포함하는 계수

공개 문헌은 \(\beta,G,\delta\) 각각의 보편적인 SI 계수 범위를 제공하지 않는다. 차원상 \(\beta\tau\delta A_w\)는 \(V\)와 같은 체적 차원을 가져야 하고, 전체 식의 결과는 식각률 차원을 가져야 한다. 이 개별 계수의 독립 측정값은 공개 자료에서 찾지 못했다. 출처: https://publications.vtt.fi/pdf/publications/2005/P559.pdf

시뮬레이터에서 웨이퍼 면적 비율을 입력으로 사용하면 다음과 같이 정규화할 수 있다.

\[
ER_w =
\frac{ER_0}{1+\lambda_r\phi_w}
\]

- \(ER_0\): 기준 레시피에서의 무부하 기준 식각률, μm/min
- \(\lambda_r\): 해당 레시피의 전역 로딩 계수, 무차원
- \(\phi_w\): 웨이퍼 전체 개방 면적 비율, 무차원

이 정규화식은 위의 물리적 형태를 시뮬레이터에서 보정하기 쉽게 다시 쓴 것이다. \(\lambda_r\)는 레시피별 시험 패턴 실험으로 추정해야 하며, 공개된 보편값은 없다.

### 6.2 종횡비 의존 수송: ARDE

실리콘 트렌치의 바닥에 도달하는 활성종의 수송 확률을 고려하는 축약식으로 다음을 사용할 수 있다.

\[
ER(AR)=ER_0
\frac{K}{K+S-SK}
\]

- \(AR=h/w\): 종횡비, 무차원
- \(h\): 현재 식각 깊이, μm
- \(w\): 피처 폭, μm
- \(K\): 피처 내부의 수송 확률 또는 투과 확률, 무차원
- \(S\): 바닥 표면의 반응 확률, 무차원
- \(ER_0\): 기준 식각률, μm/s 또는 μm/min

긴 슬릿 형태의 높은 종횡비 조건에서 다음 근사를 사용할 수 있다.

\[
K \approx \frac{\ln(AR)}{AR}
\]

이 근사는 임의의 원형 홀, 복잡한 3차원 패턴, 저종횡비 피처에 그대로 적용하면 안 된다. Shi 등의 2020년 연구는 높은 종횡비의 실리콘 격자에서 이 형태를 사용하고, \(AR>10\)인 슬릿형 구조에서 근사 투과 확률과 정확한 계산의 차이가 4.4% 미만이라고 보고한다. 이는 해당 구조·조건에서의 결과이지 모든 형상에 대한 보증이 아니다. 출처: https://doi.org/10.3390/mi11090864

### 6.3 국소 패턴 로딩 보정

전역 로딩 모델은 웨이퍼 전체에 동일한 평균 농도 변화를 적용한다. 하지만 같은 전역 개방 면적이라도 패턴의 공간 분포가 다르면 영역별 결과가 달라질 수 있다. 따라서 국소 밀도에 대한 별도 보정항을 둔다.

\[
F_{\mathrm{local},i}
=
\exp\left[
\gamma_{1,r}(L_{\ell,i}-L_0)
+
\gamma_{2,r}(L_{\ell,i}-L_0)^2
\right]
\]

- \(L_{\ell,i}\): 영역 \(i\)의 국소 개방 면적 밀도, 무차원
- \(L_0\): 기준 국소 밀도, 무차원
- \(\gamma_{1,r},\gamma_{2,r}\): 레시피별 보정 계수, 무차원
- \(\ell\): 국소 영향 길이, mm

지수형을 사용하면 보정항이 항상 양수다. \(\gamma_1\)의 부호를 고정하지 않는 이유는 공정 조건에 따라 국소 로딩의 방향과 크기가 달라질 수 있기 때문이다. 이 식은 공개 표준식이 아니라, 동일한 전역 개방 면적에서 패턴 배치 효과를 표현하기 위한 제안이다. Hada 등의 5% 개방 면적 정사각형·직사각형 배치 실험과 VTT의 국소 패턴 실험이 이 분리의 필요성을 뒷받침한다. 출처: https://doi.org/10.35848/1347-4065/accc95 ; https://publications.vtt.fi/pdf/publications/2005/P559.pdf

### 6.4 결합 모델

영역별 식각률은 다음과 같이 계산한다.

\[
ER_{i,k} =
ER_{0,r}(u_k)
\frac{1}{1+\lambda_r\phi_{w,k}}
F_{\mathrm{local},i,k}
\frac{K(AR_{i,k})}
{K(AR_{i,k})+S_r-S_rK(AR_{i,k})}
\]

\[
d_{i,k+1}=d_{i,k}+ER_{i,k}\Delta t_{\mathrm{etch},k}
\]

- \(i\): 웨이퍼 영역 인덱스
- \(k\): 시뮬레이션 시간 단계
- \(u_k\): 실제 레시피 입력 이력
- \(d_{i,k}\): 영역별 누적 식각 깊이, μm
- \(\Delta t_{\mathrm{etch},k}\): 해당 틱 안의 실제 식각 단계 시간, s
- \(\lambda_r,\gamma_{1,r},\gamma_{2,r},S_r\): 장비·챔버·레시피별 계수

Bosch 공정에서 패시베이션 시간은 식각 시간에 포함하지 않는다. 패시베이션이 식각률에 영향을 주는 효과는 레시피별 \(ER_0\), 국소 보정항 또는 별도 패시베이션 상태변수에 반영한다. 공정 단계 시간이 바뀌면 기존 평균 식각률을 그대로 사용하지 말고 재보정해야 한다.

### 6.5 반응물 농도를 상태변수로 두는 확장형

MFC와 부산물 센서 이력을 충분히 확보할 수 있다면 전역 로딩 계수 대신 활성종 농도 상태를 둘 수 있다.

\[
\frac{dC_F}{dt}
=
\frac{\eta_F\dot n_{SF6}}{V}
-
\frac{C_F}{\tau_g}
-
\frac{1}{V}\sum_i A_{\mathrm{open},i}J_{F,i}
\]

\[
J_{F,i}=k_s C_{F,i}F_{\mathrm{local},i}F_{\mathrm{AR},i}
\]

\[
v_i=\frac{M_{Si}}{4\rho_{Si}}J_{F,i}
\]

- \(C_F\): 활성 F 종 농도, mol/m³
- \(\eta_F\): SF6 1 mol당 유효 활성 F 종 생성량, mol F/mol SF6
- \(\dot n_{SF6}\): SF6 몰 유량, mol/s
- \(V\): 유효 챔버 체적, m³
- \(\tau_g\): 유효 가스 체류 시간, s
- \(A_{\mathrm{open},i}\): 노출 실리콘 면적, m²
- \(J_{F,i}\): F 종의 표면 플럭스, mol F/(m²·s)
- \(k_s\): 표면 반응 계수, m/s
- \(M_{Si}\): 실리콘 몰 질량, kg/mol
- \(\rho_{Si}\): 실리콘 밀도, kg/m³
- \(v_i\): 실리콘 표면의 깊이 증가 속도, m/s

여기서는 SiF4 형성에 실리콘 원자 1개당 F 원자 4개가 필요하다는 화학량론을 사용한다. 실제 플라즈마에서 SF6가 활성 F로 분해되는 유효 수율 \(\eta_F\)는 전력·압력·가스 조성·챔버 상태에 따라 달라진다. 이 계수의 장비 공통 공개 범위는 찾지 못했다.

이 확장형은 반응물 농도를 시간에 따라 추적하는 모델이며, 위의 경험적 전역 로딩항과 동시에 곱해 쓰면 전역 고갈을 이중 계산할 수 있다. 따라서 둘 중 하나를 선택한다.

Hada 등의 연구는 SiF4 부분압의 시간 적분값이 식각된 Si 원자 수와 상관됨을 보이고, 특정 SiO2 식각 조건에서 SiF4 부분압과 식각률의 선형 상관계수 \(R^2=0.999\)를 보고한다. 이 신호는 반응 플럭스의 독립적인 검증 관측량으로 활용할 수 있다. 다만 해당 실험은 Bosch 실리콘 DRIE가 아니라 SiO2 계열 ICP 식각이므로, 수치 계수를 DRIE에 이식해서는 안 된다. 출처: https://doi.org/10.35848/1347-4065/accc95

## 7. 공개된 계수와 실제 공정 범위

| 자료 | 공개된 수치·조건 | 모델에 사용할 수 있는 의미 | 주의점 |
|---|---|---|---|
| VTT Publications 559 / Kiihamäki·Karttunen 등의 DRIE 실험 | 웨이퍼 로딩 약 8%에서 약 5.4 μm/min, 100% 로딩에서 약 1.7 μm/min; 무부하 외삽 약 7.3 μm/min; 국소 밀도 약 1.15%, 6.91%, 13.82%, 41.46%; 국소 패턴 크기 2.5, 5, 10 mm | 전역 로딩과 국소 로딩을 분리해야 한다는 직접 실험 근거 | 공개 원문은 그래프와 일부 표 중심이며, 전체 원시 데이터와 계측 불확도 예산은 찾지 못함 |
| VTT의 ARDE 모델 예 | \(R_0\approx7.27\) μm/min, \(S\approx0.27\)의 모델 예 | 특정 실리콘 DRIE 조건에서 ARDE 모델을 맞춘 사례 | 보편 계수가 아니며 다른 장비로 이식할 수 없음 |
| Shi 등, 2020 | \(R_0=18\)~73.3 nm/s, \(S=0.0040\)~0.0315; 15~25 mTorr, ICP 600~800 W, RF 30~50 W, 0°C; 격자 주기 1.2, 3, 5.25 μm, 높은 종횡비 | ARDE 계수의 장비·레시피 의존성을 보여 주는 공개 실험 | 가스 유량은 압력에 맞춰 조정했다고 설명하지만 수치 유량은 찾지 못함; \(S\)는 깊이 곡선에 맞춘 값 |
| Hada 등, 2023 | 4인치 웨이퍼, SiO2, C4F8/O2 30/20 sccm, 1.0 Pa, ICP 500 W, 바이어스 30 W, 60초 식각; 개방 면적 100%, 40%, 5% | 개방 면적과 부산물 신호를 연결하는 실제 계측 예 | SiO2 ICP 식각이며 Bosch 실리콘 DRIE 계수가 아님 |
| Bosch 파운드리 자료 | 30% OA·75 μm·6 μm/min·1σ<4%; 15% OA·250 μm·22 μm/min 초과·1σ<6%; 양산 AR 약 40:1, 능력 약 80:1 | 생산 레시피에서 깊이·균일도·AR이 관리되는 범위의 예 | 서로 다른 레시피의 성능 사례로, OA만의 인과 효과를 나타내지 않음 |
| Samco 기술 보고서 | 8인치 웨이퍼, 30% OA, 약 150 μm 식각, 약 16 μm/min | 장비 공급자의 실무 공정 예 | 공개 그래프·문서에서 계측 불확도와 원시 수치 표는 찾지 못함 |
| EPFL SPTS Rapier 공정 자료 | 피처 폭에 따라 약 150~800 nm/loop 등 차이 | 같은 장비 계열에서도 피처 폭과 AR에 따라 loop당 깊이가 달라짐 | 서로 다른 공정 레시피·피처 형상 값이므로 단일 계수 범위로 합치면 안 됨 |

출처:
- VTT: https://publications.vtt.fi/pdf/publications/2005/P559.pdf
- Shi et al.: https://doi.org/10.3390/mi11090864
- Hada et al.: https://doi.org/10.35848/1347-4065/accc95
- Bosch: https://www.bosch-semiconductors.com/
- Samco: https://www.samcointl.com/
- EPFL: https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/06/Deep-Si-Etching.pdf

### 7.1 ARDE 계수의 구체적인 공개 범위

Shi 등의 연구는 Oxford PlasmaLab 100 계열 장비에서 실리콘 격자를 식각하며 다음 값을 제시한다.

- 기준 식각률 \(R_0\): 18~73.3 nm/s
- 반응 확률 \(S\): 0.0040~0.0315
- 압력: 15~25 mTorr
- ICP 전력: 600~800 W
- RF 전력: 30~50 W
- 온도: 0°C
- 격자 주기: 1.2~5.25 μm
- 모델 적용 구조: 높은 종횡비의 슬릿형 격자

\(R_0\)는 SEM 단면에서 여러 스캘럽의 높이를 측정해 식각 단계 시간으로 나누는 방식으로 추정한다. \(S\)는 깊이-시간 실험 곡선에 맞춰 구한 값이므로 독립적인 재료 상수로 취급하지 않는다. 측정된 \(R_0\)와 피팅된 \(S\)의 출처·측정 조건을 분리해 저장해야 한다. 원시 깊이-시간 데이터는 논문의 Figure 4, 계수는 Table 1과 Table 2에 있다. 출처: https://doi.org/10.3390/mi11090864

VTT 자료에서 제시한 \(S\approx0.27\)과 Shi 등의 \(S=0.0040\)~0.0315는 숫자 차이가 크다. 이는 하나의 보편적인 \(S\) 범위를 만들 수 없다는 뜻이다. 두 자료는 장비·레시피·형상·모델 적합 조건이 다르므로 하나의 분포로 합치지 않는다. 출처: https://publications.vtt.fi/pdf/publications/2005/P559.pdf ; https://doi.org/10.3390/mi11090864

### 7.2 개방 면적에 대한 공개 수치의 해석

VTT 실험에서 약 8% 웨이퍼 로딩과 100% 웨이퍼 로딩의 식각률은 각각 약 5.4 μm/min과 1.7 μm/min이었다. 같은 자료는 100% 로딩에서 깊이 균일도가 크게 악화되는 사례를 보여 준다. 이는 전역 개방 면적만으로도 평균 식각률이 크게 달라질 수 있음을 보여 주지만, 이 값으로 다른 장비의 \(\lambda\)를 정하면 안 된다. 출처: https://publications.vtt.fi/pdf/publications/2005/P559.pdf

Hada 등의 SiO2 ICP 식각 실험에서는 100%, 40%, 5% 개방 면적을 비교하고, 5% 개방 면적의 정사각형 배치와 직사각형 배치를 별도로 비교했다. 같은 5% 개방 면적에서도 SiF4 신호가 안정화되는 시각이 달라졌다. 이는 전역 면적 비율 외에 패턴의 공간 분포를 별도 변수로 관리해야 한다는 근거다. 출처: https://doi.org/10.35848/1347-4065/accc95

### 7.3 실무적으로 확인된 계수와 찾지 못한 계수

| 계수 | 공개된 근거 | 상태 |
|---|---|---|
| \(R_0\) | VTT 및 Shi 등의 특정 레시피별 기준 식각률 | 특정 조건의 측정값 또는 피팅값 존재 |
| \(S\) | VTT 및 Shi 등의 ARDE 피팅 | 특정 조건의 피팅값 존재; 보편 범위 아님 |
| \(\lambda\) | VTT의 전역 로딩 그래프와 모델 | 그래프에서 재피팅 가능하나, 현대 상용 장비에 적용 가능한 공개 보편값은 not found |
| \(\gamma_1,\gamma_2\) | 국소 밀도·배치 실험 | 보편적인 공개 수치 범위는 not found |
| \(\ell\) | VTT에서 약 3~5 mm의 국소 영향 길이 예 | 특정 실험의 예; 보편 상수 아님 |
| \(\eta_F\) | 플라즈마 활성종 생성률·SiF4 신호와 관련 | 장비별 독립 측정 수치 범위는 not found |
| \(k_s\) | 표면 반응 플럭스 계수 | 동일한 장비·레시피에 대한 공개 독립 계수 범위는 not found |
| 계측 불확도 | NIST의 SEM 측정 예 등 일반 계측 자료 | 개별 공개 DRIE 프로파일의 완전한 불확도 예산은 not found |

## 8. 공개 깊이 데이터와 계측 불확도

### 8.1 패턴 밀도를 독립적으로 바꾼 DRIE 데이터: VTT

Jyrki Kiihamäki의 VTT Publications 559(2005)는 실리콘 DRIE의 웨이퍼·칩 규모 로딩과 ARDE를 함께 다룬다. 부록에는 Jani Karttunen, Jyrki Kiihamäki, Sami Franssila의 “Loading effects in deep silicon etching”, Proceedings of SPIE 4174, 90–97(2000)이 포함되어 있다.

원시 자료 위치:

- Figure 2: 웨이퍼 전체 식각 가능 면적에 따른 식각률
- Figure 3: 칩 규모 패턴 로딩
- Figure 4: 국소 패턴 로딩과 피처 크기에 따른 깊이 프로파일, 10분 및 80분 조건
- Figure 10: 역식각률과 식각 가능 면적의 관계
- Figure 11 및 관련 표: 종횡비·피처 형상에 따른 깊이

시험 패턴은 국소 로딩 1.15%, 6.91%, 13.82%, 41.46% 등을 포함하고, 여러 크기의 패턴 구조를 사용한다. 이 자료는 국소 밀도에 따라 깊이가 달라지는 실리콘 DRIE 공개 자료로 유용하다.

계측은 단면 SEM과 질량 변화 등을 사용한다. 웨이퍼 TTV가 1 μm 미만인 시험 웨이퍼 조건이 보고되지만, 이는 계측기의 깊이 측정 불확도와 같은 뜻이 아니다. 개별 깊이 측정의 표준불확도 또는 확장불확도 예산은 not found. Figure에 표시된 데이터는 디지털화할 수 있으나, 원시 숫자 테이블 전체는 not found. 출처: https://publications.vtt.fi/pdf/publications/2005/P559.pdf

### 8.2 개방 면적을 바꾼 paired before/after 데이터: Hada 등

Miyako Hada 등, “Chamber in-situ estimation during etching process by SiF4 monitoring using laser absorption spectroscopy”, Japanese Journal of Applied Physics 62, SI1013(2023)은 SiO2 ICP 식각에서 개방 면적과 부산물 신호를 함께 조사한다.

공정 조건:

- 장비: Samco RIE-400iPB
- 웨이퍼: 4인치 실리콘 웨이퍼 위 SiO2
- C4F8/O2 유량: 30/20 sccm
- 압력: 1.0 Pa
- ICP 전력: 500 W
- 바이어스 전력: 30 W
- 개방 면적: 100%, 40%, 5%
- 5% 개방 면적에서 정사각형·직사각형 배치 비교

측정:

- 식각 전후 타원계 두께 측정
- 웨이퍼 질량 변화
- SiF4 레이저 흡수 분광 신호
- LAS 샘플링 간격 약 100 ms
- LAS 검출 한계 약 \(6.5\times10^{-3}\) mTorr(3σ)
- LAS 신호 지연 약 0.3초 미만

원시 자료 위치:

- Figure 3~4: 장비 및 계측 구성
- Figure 6: 개방 면적과 SiF4 신호
- Figure 7: 웨이퍼 식각률 분포
- Figure 8: 동일한 5% 개방 면적에서 패턴 배치 비교
- Figure 9: SiF4 신호 적분값과 식각된 Si 원자 수의 관계

특정 바이어스 전력 범위에서 SiF4 부분압과 식각률 사이의 선형 상관계수 \(R^2=0.999\)가 보고된다. 이 값은 해당 SiO2 ICP 식각 조건의 결과다. LAS 검출 한계는 측정 불확도와 같지 않으며, 타원계 두께 측정의 전체 불확도 예산은 not found. 이 자료는 반응 부산물 기반의 공정 관측량을 검증하는 데 유용하지만, Bosch 실리콘 DRIE의 깊이 계수로 직접 사용하면 안 된다. 출처: https://doi.org/10.35848/1347-4065/accc95

### 8.3 ARDE 깊이-시간 데이터: Shi 등

Shi 등의 2020년 연구는 실리콘 고종횡비 격자의 식각 깊이-시간 데이터를 공개한다.

- Table 1: 기준 식각률 \(R_0\)와 공정 조건
- Table 2: 반응 확률 \(S\)
- Figure 2: 스캘럽 높이 계측
- Figure 4: 서로 다른 격자 주기에서의 깊이-시간 실험점과 모델 곡선

패턴 밀도만을 독립적으로 바꾼 실험은 아니므로 개방 면적 보정에는 사용하지 않는다. 대신 ARDE 항의 적합과 피처 폭·주기 영향의 검증에 사용한다. 측정 불확도 예산은 not found. 출처: https://doi.org/10.3390/mi11090864

### 8.4 피처 크기에 따른 깊이 프로파일: Naniwa 등

Irizo Naniwa 등, “Etching characteristics of micro apertures for three-dimensional structures in silicon”, IEEJ Transactions on Sensors and Micromachines 129(11), 426–429(2009)은 실리콘 3차원 구조의 마이크로 개구를 이용해 피처 크기와 식각 깊이의 관계를 다룬다.

Table 1에는 SF6 유량 120 sccm, 소스 전력 1000 W, RF 전력 110 W, SF6:C4F8 비율 7:4가 기재되어 있다. Figure 3은 15, 30, 60, 90, 120분 조건에서 개구 크기에 따른 깊이 관계를 보여 준다. 본문은 다음과 같은 로그형 경험식을 제시한다.

\[
y=a\ln(x)+b
\]

여기서 \(x\)는 개구 직경, \(y\)는 식각 깊이다. 시간별 회귀 계수는 Figure 3에 기재되어 있으며, 예를 들어 15분 조건은 \(a=10.9\), \(b=17.0\), 120분 조건은 \(a=55.7\), \(b=32.1\)이다. 이 자료는 피처 크기 보정에 유용하지만 개방 면적 비율을 독립적으로 바꾼 실험은 아니다. 압력·온도 및 계측 불확도는 not found. 원시 자료 위치: Table 1, Figure 3, Figure 4. 출처: https://www.jstage.jst.go.jp/article/ieejsmas/129/11/129_11_426/_pdf

### 8.5 실제 공정 데이터셋: Zenodo

공개 데이터셋 “A Multi-Model Dataset for BOSCH Plasma-Etching: Optical Emission Spectra, Process Parameters, and Wafer Measurements for Data-Driven Plasma Modeling”은 Bosch 플라즈마 식각의 실제 공정 파라미터와 웨이퍼 계측을 함께 제공한다.

공개 설명에 따르면 다음 자료가 포함된다.

- 공정 파라미터 시계열
- OES 스펙트럼
- 식각 전후 산화막 두께
- 9점 및 89점 계측 위치 자료
- 웨이퍼 레이아웃과 데이터 사전

원시 파일 위치로는 Process_data.nc, Day_*.nc, Si_Oxide_etch_89_points.csv, Readme.pdf 등이 제시된다. 이는 실제 시간 이력과 웨이퍼 공간 분포를 연결하는 데 유용하다. 다만 공개 설명에서 패턴 개방 면적을 독립적으로 변화시킨 DOE는 확인하지 못했고, 계측 불확도 예산도 not found. 따라서 이 데이터는 시간 이력·챔버 상태·공간 계측의 외부 검증에 사용하고, 개방 면적 계수의 직접 보정 데이터로 취급하지 않는다. 출처: https://doi.org/10.5281/zenodo.17122442

### 8.6 최신 공정 최적화 사례: Wang 등

Dandan Wang 등, “Optimization Method for the Synergistic Control of DRIE Process Parameters”, Micromachines 17(1), 13(2026)은 DRIE 공정 조건을 조정하고 다섯 위치의 깊이를 측정한 적용 연구다.

Table 3에는 100회 반복 후 깊이 106.1~109.427 μm의 다섯 측정값이 보고된다. 이 다섯 값에서 최대-최소 범위를 평균으로 나눈 값은 약 3.09%다. 반범위/평균 정의를 사용하면 약 1.54%이므로, 균일도 수치를 비교할 때는 분자·분모와 2로 나누는지 여부를 반드시 명시해야 한다.

이 연구는 패턴 개방 면적을 독립적으로 변화시킨 실험은 아니므로 개방 면적 계수에는 사용하지 않는다. 대신 공정 최적화, 다점 깊이 계측, 깊이와 피처 크기 사이의 상호작용을 확인하는 보조 자료로 사용한다. 출처: https://doi.org/10.3390/mi17010013

### 8.7 공개 데이터의 종합 판정

**독립적으로 변화시킨 개방 면적, 식각 전후 깊이 프로파일, 원시 숫자 표, 계측 불확도 예산을 한 번에 모두 제공하는 공개 DRIE 데이터셋은 찾지 못했다.**

가장 가까운 자료는 다음과 같이 서로 다른 장점을 가진다.

| 자료 | 독립 OA 변화 | 식각 전후 계측 | 원시 표·그림 | 계측 불확도 |
|---|---|---|---|---|
| VTT P559 | 웨이퍼·국소 로딩 변화 | SEM 단면·질량 변화 | Figure 2~4, 10~11 및 일부 표 | 완전한 예산 not found |
| Hada 2023 | 100%, 40%, 5% 및 5% 배치 변화 | 타원계 전후 두께·질량 변화 | Figure 6~9 | 타원계 불확도 not found; LAS 검출 한계는 제시 |
| Shi 2020 | OA 독립 변화 아님 | 깊이-시간 단면 데이터 | Table 1~2, Figure 2·4 | not found |
| Naniwa 2009 | OA 독립 변화 아님 | 시간·개구 크기별 깊이 | Table 1, Figure 3~4 | not found |
| Zenodo 데이터셋 | OA DOE 확인 못함 | 전후 산화막 두께·공간 계측 | CSV·NetCDF 파일 | 공개 설명에서 not found |

## 9. 운영 범위와 모델 실패 조건

### 9.1 전역 로딩 모델이 부족한 경우

- 웨이퍼 전체 개방 면적이 아니라 국소 패턴 배치가 중요한 경우
- 웨이퍼 중앙·가장자리의 공급 및 플라즈마 조건이 다른 경우
- 높은 종횡비 때문에 피처 바닥의 수송이 제한되는 경우
- 패턴의 국소 길이 척도가 장비의 국소 로딩 영향 거리보다 작은 경우

VTT는 수 mm 규모의 국소 영향 길이와 여러 크기의 중첩 패턴을 사용해 이를 분석한다. 전역 면적 비율 하나만으로 모든 영역을 표현하는 모델은 이런 공간 차이를 놓친다. 출처: https://publications.vtt.fi/pdf/publications/2005/P559.pdf

### 9.2 ARDE 모델이 부족한 경우

- 슬릿형 고종횡비 구조에 맞춘 \(K\approx\ln(AR)/AR\) 근사를 원형 홀이나 복잡한 3차원 구조에 그대로 적용
- 패시베이션 막 두께, 이온 입사각, 충전, 부산물 배출 제한이 주요 지배 요인이 되는 경우
- 피처가 깊어지며 폭과 측벽 각도까지 변하는데 상부 폭만으로 AR을 계산하는 경우
- 식각률이 깊이에 따라 포화되거나 바닥이 닫히는 경우

Wang 등의 2026년 공정 최적화 사례는 5 μm급 트렌치에서 반복 횟수를 늘려도 깊이가 계속 선형 증가하지 않는 조건을 보고한다. 이는 일정한 식각률을 시간에 곱하는 단순 모델이 깊은 영역에서 실패할 수 있음을 보여 준다. 출처: https://doi.org/10.3390/mi17010013

### 9.3 표준 범위 밖

SEMI MS13의 공개 설명에 나타난 1~60% 개방 면적 범위 밖에서는 해당 시험 패턴 표준을 근거로 모델을 검증했다고 주장할 수 없다. 60% 초과 또는 매우 낮은 개방 면적의 조건은 별도의 시험 패턴과 장비별 DOE로 검증해야 한다. 출처: https://store-us.semi.org/products/ms01300-semi-ms13-test-patterns-for-deep-reactive-ion-etching

### 9.4 시간 평균 모델이 부족한 경우

가스 전환·플라즈마 점화·패시베이션 단계의 과도 응답이 식각 결과에 영향을 주는데 시뮬레이터가 전체 시간을 하나의 평균 단계로 처리하면 오차가 커질 수 있다. MFC 과도 응답은 SEMI E17의 시험 대상이며, Plasmetrex 자료도 가스 체류 시간과 단계 시간을 구분한다. 출처: https://store-us.semi.org/products/e01700-semi-e017-test-method-for-determining-the-transient-characteristics-of-mass-flow-controllers ; https://www.plasmetrex.com/

## 10. 홀드아웃 검증 설계

### 10.1 DRIE 패턴 로딩 홀드아웃: VTT Figure 4

목표는 전역 로딩과 ARDE를 학습한 모델이 학습에 사용하지 않은 국소 밀도에서 깊이 프로파일을 예측할 수 있는지 확인하는 것이다.

**입력 이력**

VTT의 공개 DRIE 실험에서 다음 조건을 사용한다.

- 식각 가스: SF6
- 패시베이션 가스: C4F8
- 식각/패시베이션 시간: 13초/7초
- 가스 유량: SF6 129 sccm, C4F8 85 sccm
- 압력: 약 45 mTorr
- 코일 전력: 600 W
- 바이어스 전력: 10 W
- 비교 시간: 10분 및 80분
- 국소 패턴 밀도: 1.15%, 6.91%, 13.82%, 41.46%
- 피처 크기: 공개 Figure 4의 폭 범위

이 입력 조건은 VTT 보고서의 해당 DRIE 시험 조건을 기준으로 한다. Figure 4의 특정 웨이퍼 직경이 공개 설명에서 명확히 연결되지 않는 부분은 not found로 남긴다. 출처: https://publications.vtt.fi/pdf/publications/2005/P559.pdf

**학습/홀드아웃 분리**

- 학습: 국소 밀도 1.15%, 6.91%, 13.82%의 깊이 프로파일
- 홀드아웃: 국소 밀도 41.46%의 프로파일 전체
- 10분과 80분 결과를 별도 검증한다.
- 동일한 웨이퍼의 일부 위치를 무작위로 나눠 학습·검증에 넣지 않는다.

**예측 관측량**

각 피처 폭 \(w\)와 시간 \(t\)에 대한 깊이 \(d(w,t,L=41.46\%)\)를 예측한다.

\[
e_{w,t}=\hat d(w,t)-d_{\mathrm{meas}}(w,t)
\]

- \(e\): 깊이 예측 오차, μm
- MAE: μm
- RMSE: μm
- 상대 오차: %

VTT의 공개 원시 숫자 표가 아니라 Figure 4의 곡선을 디지털화해야 하는 경우, 그래프 디지털화 오차도 별도로 기록한다. 원시 숫자 테이블과 측정 불확도는 not found이므로 이 자료만으로 정식 합격을 선언하지 않는다.

### 10.2 동일한 개방 면적·다른 배치 홀드아웃: Hada Figure 8

국소 패턴 보정항이 전역 개방 면적과 패턴 배치를 구분하는지 확인한다.

**입력 이력**

- 장비: Samco RIE-400iPB
- 웨이퍼: 4인치 SiO2
- C4F8/O2: 30/20 sccm
- 압력: 1.0 Pa
- ICP: 500 W
- 바이어스: 30 W
- 패턴: 전체 5% 개방 면적
- 학습 패턴: 정사각형 배치
- 홀드아웃 패턴: 직사각형 배치
- LAS: 약 100 ms 샘플링

**예측 관측량**

- SiF4 부분압 시간 이력, mTorr
- SiF4 신호의 안정화 시각, s
- 식각 전후 막 두께 차이, nm
- 필요하면 SiF4 시간 적분값과 식각된 Si 양 사이의 관계

논문은 동일한 5% 개방 면적의 정사각형과 직사각형 배치에서 SiF4 신호가 안정화되는 시각이 다르게 나타나는 사례를 보고한다. 이 사례는 SiO2 ICP 식각이므로, Bosch 실리콘 DRIE 계수 검증이 아니라 전역 면적과 국소 배치를 분리하는 구조 검증으로만 사용한다. 출처: https://doi.org/10.35848/1347-4065/accc95

### 10.3 허용오차는 결과를 보기 전에 정한다

공개 논문에서 모든 장비에 통용되는 식각 깊이 예측 허용오차는 찾지 못했다. 따라서 제품·공정의 실제 깊이 허용차가 있으면 그것을 사용하고, 없으면 시뮬레이터의 사용 목적에 맞는 내부 기준을 사전에 등록한다.

권장 절차:

1. 제품 또는 공정 규격에서 깊이 허용 구간을 정한다.
2. 프로파일러·SEM·타원계의 교정과 반복성으로 측정 확장불확도 \(U_{95}\)를 계산한다.
3. 측정 불확도가 예측 허용차에 비해 충분히 작은지 확인한다.
4. 홀드아웃 결과를 열기 전에 평가 지표와 합격 기준을 고정한다.
5. 깊이 평균뿐 아니라 각 영역 및 각 개방 면적 구간의 오차를 따로 평가한다.

측정 불확도를 포함한 보수적 판정식은 다음과 같다.

\[
|e_i|+U_{95,i}\le T_{\mathrm{half}}
\]

- \(e_i\): 예측 깊이와 측정 깊이의 차이, μm
- \(U_{95,i}\): 해당 위치의 확장 측정 불확도, μm
- \(T_{\mathrm{half}}\): 사전에 정의한 깊이 허용 구간의 반폭, μm

시뮬레이터 개발용 임시 기준이 꼭 필요하고 제품 규격이 없다면, **기준 깊이의 ±10%**를 내부 계획용 허용폭으로 제안할 수 있다. 이는 SEMI·ISO·VDA가 정한 숫자가 아니라 이 프로젝트에서 사전에 선택할 수 있는 예시 기준이다. 실제 공정 릴리스나 제품 적합성 판정에는 제품 규격을 사용해야 한다.

광학 계측을 사용하면 VDA 5.3의 측정 프로세스 능력 지표 \(Q_{MP}=2U_{MP}/T\)와 초기 30% 기준을 참고할 수 있다. 다만 이 가이드는 광학 센서용이며, SEM·스타일러스 또는 다차원 깊이 지도 전체에 무비판적으로 적용하면 안 된다. 출처: https://vda-qmc.de/en/publications/

**측정 불확도가 공개되지 않은 경우:** 모델의 예측 오차가 작아 보여도 정식 합격이라고 하지 않는다. 측정 불확도 미확정 상태로 표시하고, 새 시험 웨이퍼에서 MSA를 먼저 수행한다.

## 11. 시뮬레이터 구현 권고

### 11.1 영역별 입력 데이터 구조

각 웨이퍼 영역에 다음을 저장한다.

| 필드 | 단위 | 설명 |
|---|---|---|
| region_id | - | CAD 영역 식별자 |
| material_id | - | Si, SiO2 등 |
| open_fraction | - | 해당 영역의 실리콘 개방 면적 비율 |
| local_density_2p5mm | - | 2.5 mm 국소 창의 패턴 밀도 |
| local_density_5mm | - | 5 mm 국소 창의 패턴 밀도 |
| local_density_10mm | - | 10 mm 국소 창의 패턴 밀도 |
| feature_width | μm | 대표 피처 폭 |
| pitch | μm | 패턴 피치 |
| feature_shape | - | slit, hole, trench 등 |
| depth | μm | 현재 누적 깊이 |
| aspect_ratio | - | 현재 깊이/대표 폭 |
| mask_remaining | μm | 마스크 잔량, 필요 시 |

### 11.2 레시피 이력 구조

각 레시피 단계마다 다음을 저장한다.

| 필드 | 단위 | 설명 |
|---|---|---|
| chamber_id | - | 챔버 식별자 |
| recipe_id/version | - | 레시피와 버전 |
| phase | - | etch 또는 passivation |
| gas_flow_setpoint | sccm | 설정 유량 |
| gas_flow_actual | sccm | MFC 읽기값 |
| pressure_actual | Pa 또는 mTorr | 실제 압력 |
| ICP_power_forward | W | 소스 순방향 전력 |
| bias_power_forward | W | 바이어스 순방향 전력 |
| reflected_power | W | 반사 전력 |
| chuck_temperature | °C | 웨이퍼 척 온도 |
| phase_duration | s | 실제 단계 시간 |
| timestamp | s 또는 ISO 8601 | 동기화된 시간 |

### 11.3 계수의 출처 태그

계수는 숫자만 저장하지 말고 다음 상태를 구분한다.

- measured: 독립 계측으로 얻은 값
- fitted: 깊이·시간·패턴 실험에 맞춘 값
- derived: 형상 또는 질량 보존식에서 계산한 값
- assumed: 근거가 부족해 임시로 둔 값

각 계수에 장비·챔버·레시피·재료·패턴 범위·교정일·불확도·출처 URL을 함께 저장한다. \(S\)와 국소 로딩 계수는 특히 fitted로 표시하고, 독립 측정값처럼 취급하지 않는다.

### 11.4 검증 DOE

SEMI MS13의 1~60% 공개 범위를 출발점으로 삼고, 다음 실험을 분리한다.

1. 전역 OA 시험: 피처 폭·피치·국소 배치를 고정하고 웨이퍼 전체 OA만 변화
2. 국소 로딩 시험: 전역 OA를 고정하고 2.5/5/10 mm 창의 패턴 배치만 변화
3. ARDE 시험: OA를 고정하고 피처 폭과 깊이만 변화
4. 레시피 시험: 가스 유량, 압력, ICP, 바이어스, 식각/패시베이션 시간의 변화
5. 반복 시험: 웨이퍼·챔버·날짜를 나눠 재현성과 챔버 상태 영향 확인

검증 시에는 한 패턴 밀도 또는 한 웨이퍼 전체를 홀드아웃으로 남긴다. 같은 웨이퍼의 측정 위치를 무작위로 학습·검증에 나누면 동일한 공정 이력이 양쪽에 들어가므로 일반화 성능을 과대평가할 수 있다.

### 11.5 범위 밖 판정

다음 조건에서는 모델이 외삽 중임을 표시하고 예측 신뢰도를 낮춘다.

- 개방 면적이 검증된 범위 밖
- 패턴 배치의 국소 크기가 보정된 \(\ell\) 범위 밖
- 피처 형상 또는 종횡비가 검증 범위 밖
- 다른 가스 화학이나 다른 장비·챔버로 변경
- 실제 MFC·RF·압력 이력이 없는 경우
- 마스크 소모나 패시베이션 상태가 모델 범위를 벗어나는 경우

## 12. 최종 권고: 이번 시뮬레이터에서 바뀌어야 할 점

| 권고 | 이번 사례에 미치는 변화 | 근거 URL |
|---|---|---|
| 단일 OA 계수 대신 전역·국소·ARDE를 분리 | 같은 웨이퍼 개방 면적에서도 영역별 깊이가 달라지는 현상을 표현 | https://store-us.semi.org/products/ms01300-semi-ms13-test-patterns-for-deep-reactive-ion-etching ; https://publications.vtt.fi/pdf/publications/2005/P559.pdf ; https://doi.org/10.35848/1347-4065/accc95 |
| SEMI MS13 범위의 시험 패턴으로 초기 보정 | 1~60% OA에서 레시피별 시험 매트릭스를 구축 | https://store-us.semi.org/products/ms01300-semi-ms13-test-patterns-for-deep-reactive-ion-etching |
| 실제 MFC 유량과 가스별 교정 이력을 사용 | SF6·C4F8의 유량 입력을 질소 환산 설정값과 혼동하지 않음 | https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication250-83.pdf ; https://store-us.semi.org/products/e01700-semi-e017-test-method-for-determining-the-transient-characteristics-of-mass-flow-controllers |
| ICP와 바이어스 RF를 별도 입력 | 소스 플라즈마 생성과 이온 에너지 효과를 분리 | https://store-us.semi.org/products/e11300-semi-e113-guide-for-measuring-the-output-of-rf-power-delivery-systems ; https://store-us.semi.org/products/e11500-semi-e115-test-method-for-measuring-the-load-impedance-and-efficiency-of-rf-matching-networks |
| 식각·패시베이션 시간과 사이클을 별도 추적 | 평균 시간 모델이 Bosch 사이클 경계를 놓치는 문제를 방지 | https://publications.vtt.fi/pdf/publications/2005/P559.pdf ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-and-substrate-process-tracking |
| SiF4 등 부산물 신호를 독립 관측량으로 활용 | 반응 플럭스와 깊이 변화의 교차 검증 | https://doi.org/10.35848/1347-4065/accc95 |
| ARDE 계수는 레시피별 피팅값으로 저장 | 다른 장비·피처에 문헌의 \(S\)를 그대로 이식하지 않음 | https://doi.org/10.3390/mi11090864 ; https://publications.vtt.fi/pdf/publications/2005/P559.pdf |
| 깊이 계측의 불확도 예산을 함께 저장 | 예측 오차와 계측 오차를 분리하고 사전 허용오차를 설정 | https://www.bipm.org/en/committees/jc/jcgm/publications ; https://www.iso.org/standard/53628.html ; https://vda-qmc.de/en/publications/ |
| 홀드아웃은 웨이퍼·밀도 조건 단위로 분리 | 동일 웨이퍼의 공정 이력이 학습과 검증에 섞이는 누출 방지 | https://doi.org/10.5281/zenodo.17122442 ; https://publications.vtt.fi/pdf/publications/2005/P559.pdf |

## 13. 참고 자료 및 공개 원문 URL

### 표준·계측

1. SEMI MS13, Test Patterns for Deep Reactive Ion Etching: https://store-us.semi.org/products/ms01300-semi-ms13-test-patterns-for-deep-reactive-ion-etching
2. SEMI E157, Module and Substrate Process Tracking: https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-and-substrate-process-tracking
3. SEMI E116, Equipment Performance Tracking: https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking
4. SEMI E134, Data Collection Management: https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management
5. SEMI E190.1, Common Data for Etch Components: https://store-us.semi.org/products/e190100-semi-e190-1-specification-for-common-data-for-etch-components
6. SEMI E12, Standard Pressure, Temperature, Density, and Flow Units: https://store-us.semi.org/products/e01200-semi-e012-standard-pressure-temperature-density-and-flow-units
7. SEMI E17, MFC Transient Characteristics: https://store-us.semi.org/products/e01700-semi-e017-test-method-for-determining-the-transient-characteristics-of-mass-flow-controllers
8. SEMI E29, Standard Flow Units for MFCs and MFMs: https://store-us.semi.org/products/e02900-semi-e029-standard-flow-units-for-mass-flow-controllers-and-mass-flow-meters
9. SEMI E113, RF Power Delivery Systems: https://store-us.semi.org/products/e11300-semi-e113-guide-for-measuring-the-output-of-rf-power-delivery-systems
10. SEMI E114, RF Cable Assemblies: https://store-us.semi.org/products/e11400-semi-e114-guide-for-measuring-the-electrical-characteristics-of-rf-cable-assemblies
11. SEMI E115, RF Matching Networks: https://store-us.semi.org/products/e11500-semi-e115-test-method-for-measuring-the-load-impedance-and-efficiency-of-rf-matching-networks
12. SEMI E136, RF Generator Output Power: https://store-us.semi.org/products/e13600-semi-e136-test-method-for-rf-generator-output-power
13. SEMI E148, Time Synchronization: https://store-us.semi.org/products/e14800-semi-e148-specification-for-time-synchronization-and-definition-of-the-ts-clock-object
14. ISO 5436-1, Profile Method Material Measures: https://www.iso.org/standard/31547.html
15. ISO 25178-600, Areal Topography Metrological Characteristics: https://www.iso.org/standard/77344.html
16. ISO 25178-701, Contact Stylus Instruments: https://www.iso.org/standard/54915.html
17. ASTM E766-14(2020), SEM Magnification Calibration: https://www.astm.org/e0766-14r20.html
18. ISO 14253-1, Decision Rules for Conformity Assessment: https://www.iso.org/standard/53628.html
19. JCGM 100:2008, Guide to the Expression of Uncertainty in Measurement: https://www.bipm.org/en/committees/jc/jcgm/publications
20. VDA 5.3, Measurement Process Capability for Optical Sensors and Image Processing Systems: https://vda-qmc.de/en/publications/

### 논문·데이터·공정 자료

21. Jyrki Kiihamäki, VTT Publications 559, Fabrication of SOI Micromechanical Devices (2005), 포함 자료: Karttunen, Kiihamäki, Franssila, “Loading effects in deep silicon etching”, Proceedings of SPIE 4174, 90–97 (2000): https://publications.vtt.fi/pdf/publications/2005/P559.pdf
22. Shi et al., “Towards the Fabrication of High-Aspect-Ratio Silicon Gratings by Deep Reactive Ion Etching”, Micromachines 11(9), 864 (2020): https://doi.org/10.3390/mi11090864
23. Hada et al., “Chamber in-situ estimation during etching process by SiF4 monitoring using laser absorption spectroscopy”, Japanese Journal of Applied Physics 62, SI1013 (2023): https://doi.org/10.35848/1347-4065/accc95
24. Naniwa et al., “Etching characteristics of micro apertures for three-dimensional structures in silicon”, IEEJ Transactions on Sensors and Micromachines 129(11), 426–429 (2009): https://www.jstage.jst.go.jp/article/ieejsmas/129/11/129_11_426/_pdf
25. Wang et al., “Optimization Method for the Synergistic Control of DRIE Process Parameters”, Micromachines 17(1), 13 (2026): https://doi.org/10.3390/mi17010013
26. A Multi-Model Dataset for BOSCH Plasma-Etching, Zenodo: https://doi.org/10.5281/zenodo.17122442
27. Bosch Semiconductor Foundry: https://www.bosch-semiconductors.com/
28. Samco International: https://www.samcointl.com/
29. EPFL SPTS Rapier Deep Silicon Etching process material: https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/06/Deep-Si-Etching.pdf
30. Plasmetrex process modeling material: https://www.plasmetrex.com/
31. NIST mass-flow calibration reference: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication250-83.pdf
32. NIST SEM height measurement uncertainty reference: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.250-96.pdf

## 14. 최종 판단

이번 현장 실무·표준·벤더 관점에서의 결론은 다음과 같다.

- **기본 모델:** 전역 고갈 + 국소 패턴 밀도 + ARDE의 결합 모델
- **표준 시험:** SEMI MS13의 1~60% 개방 면적 시험 패턴을 기준으로 장비별 DOE 수행
- **실제 입력:** 가스별 MFC 실측 유량, ICP와 바이어스 RF 분리, 압력·온도·단계 시간·사이클 이력
- **실제 출력:** 영역별 깊이 지도와 계측 불확도
- **계수 관리:** \(R_0,\lambda,\gamma_1,\gamma_2,\ell,S\)를 장비·챔버·레시피별로 저장하고 measured/fitted/derived/assumed 출처를 구분
- **검증:** 밀도 또는 웨이퍼 단위 홀드아웃, 측정 불확도 사전 산정, 결과 확인 전 허용오차 등록

가장 중요한 설계 변경은 **개방 면적을 단일 지역 속성으로만 보지 않는 것**이다. 웨이퍼 전체 개방 면적은 전역 반응물 고갈을 결정하고, 주변 패턴 배치는 국소 공급 조건을 바꾸며, 피처의 깊이와 폭은 ARDE를 결정한다. 이 세 효과를 분리해 저장하고 검증해야 서로 다른 공정과 장비를 연결하는 공정 독립형 물리 엔진에서도 모델의 적용 범위를 명확히 관리할 수 있다.
