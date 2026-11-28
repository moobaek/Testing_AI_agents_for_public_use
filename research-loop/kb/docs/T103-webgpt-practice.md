---
id: T103-webgpt-practice
question_id: T103
domain: quality-metrology-maintenance
source: webgpt-practice
title: 접촉식 길이 검사의 측정력과 변형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LENGTH_CONTACT_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 접촉식 길이 측정의 편향 — 현장 계측기, 교정 절차, 검사능력 및 정비 개입

조사일: 2026-11-29. 일반 채팅에서 웹 검색 및 공개 기관·벤더 원문을 조사하였다. Deep Research는 사용하지 않았다.

## 0. 결론과 이번 시각의 범위

기존 종합 보고서를 master에서 읽었다(당시 blob SHA 5054480348565167068c61a83080af22fbccc663). Hertz 이론의 유도, NBS TN 962, NIST Monograph 180, EURAMET CG-2, Decker 등의 2008년 반복 지시값, ABS 박벽 실험 및 SIM 비교는 이미 다뤄져 있다. 이번에는 이론을 다시 길게 설명하기보다 장비가 실제로 내놓는 값, 제조사 사양의 의미, 교정·재승인 및 검사·정비 비용으로 연결하는 증거를 우선한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T103/webgpt.md

**권고:** 공통 물리 엔진에 하나의 보편적인 접촉 길이 오차 계수를 넣지 말고, 측정량 정의와 장비별 교정 프로필을 갖는 관측 어댑터를 넣는다. 최소 세 종류(구면 정적 비교기, 트리거 탐침, 평면 가압 두께계)를 구분한다. 구면 비교기는 기존 Hertz 식을 재사용하되, 벤더가 이미 적용한 보정은 중복 적용하지 않는다. 트리거 방식에는 방향·속도·스타일러스 자격확인(qualification) 상태가, 평면 가압 방식에는 규정 압력·접촉 면적·하중 지속시간이 필요하다. 근거: Mitutoyo 비교기 카탈로그 https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf ; Renishaw TP20 사양 https://www.renishaw.com/cmmsupport/knowledgebase/en/tp20-probe-modules--13937 ; Elastocon EV01 사양 https://www.elastocon.com/various-testing-equipment/thickness-gauge-ev-01 .

| 증거 수준 | 판단 |
|---|---|
| 확립 | 탄성 구면 압입식은 조건부 물리 법칙이다. 교정된 기준물과의 비교, 측정불확도와 측정능력의 분리, 교정 상태 추적은 별도로 필요하다. https://doi.org/10.6028/NBS.TN.962 ; https://www.iso.org/standard/89276.html |
| 현장 제품으로 확인 | Mitutoyo 비교기 SW가 접촉 변형 및 온도 보정을 지원한다. Renishaw는 트리거 힘과 단방향 반복성을 별도 사양으로 제공하고 실제 측정속도에서의 qualification을 요구한다. 고무 두께계는 힘만이 아니라 압력과 발의 크기로 사양을 정한다. https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf ; https://www.renishaw.com/cmmsupport/knowledgebase/en/tp200-probe-operation--13628 ; https://www.elastocon.com/various-testing-equipment/thickness-gauge-ev-01 |
| 조건부 / 논쟁점 | 광학 기준도 밀착·광학 위상 등의 계통 영향이 있으므로 완전무오차의 참값은 아니다. 고정된 교정 주기나 단일 MSA 합격 수치가 모든 기기에 최적이라는 근거도 없다. https://www.nist.gov/publications/case-against-optical-gauge-block-metrology ; https://www.oiml.org/en/publications/documents/en/files/pdf_d/d010-e22.pdf |
| 이번 조사에서 not found | 모든 접촉의 R·F(t)·T(t)·독립 E,ν·개별 반복값·기준값·완전한 불확도 예산이 한데 있는 공개 실험; 현장 정비 개입 전후의 같은 시편 독립 길이와 생산 손실을 함께 기록한 공개 데이터; 보편적인 경험적 Hertz 계수 범위; 실제 held-out 검증 결과. |

가정: 첫 구현은 외측 길이, 정적/준정적 측정, 단일 치수 채널을 대상으로 한다. 기계 비교기와 CMM 및 연질 두께계를 같은 물리 모드로 취급하지 않는다. 아래 시험 횟수, 상태 천이, 비용 정의 및 허용오차 예시는 프로젝트에 대한 연구 제안이지 표준 강제값이 아니다. 현장 제품 공차·장비 시리얼·교정 성적서·비용은 제공되지 않았다. ISO·AIAG 등의 유료 전문은 공개 범위까지만 확인했으며 PDF 일부는 페이지 이미지 조회 실패로 추출 텍스트를 확인하였다. not found는 이번 공개 검색에서 확인하지 못했다는 의미이며 존재하지 않는다는 단정이 아니다.

## 1. (a) 공정 경계: 계측기가 측정하는 것과 생산품의 실제 상태를 분리

### 1.1 세 가지 현장 장비의 경계

| 장비/측정량 | 제조사의 실제 구성 또는 조작 | 물리 어댑터에 대한 결론 |
|---|---|---|
| 게이지 블록 비교기: 기준 블록과 시험 블록의 길이 차 | GBCD 장비는 상하 탐침·기준물·온도 보정 SW를 갖는다. Mitutoyo E12001(4), 인쇄 pp.4–7. https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf | 두 접촉의 차등 접근량을 계산. 보정 전 지시인지 SW 보정 후 결과인지 구별. |
| CMM/트리거 탐침: 좌표와 형상으로 계산한 길이 | Renishaw TP20은 방향별 트리거 힘, 단방향 반복성, 스타일러스 길이와 모듈을 사양에 명시한다. https://www.renishaw.com/cmmsupport/knowledgebase/en/tp20-probe-modules--13937 | 물리 팁 반경 외에 유효 반경·방향별 트리거 지연·재자격확인 상태가 필요. |
| 평면 가압 두께계: 정해진 하중 조건에서의 재료 두께 | Elastocon EV01B/F의 압력, 측정발 지름, 정확도 등은 별도 명시된다. https://www.elastocon.com/various-testing-equipment/thickness-gauge-ev-01 | 평면 가압, 구조 압축 및 시간 응답 모델. 규정 압력 하 두께가 측정량이라면 모든 변형을 오차로 간주하지 않음. |
| 외측 마이크로미터 | NPL 가이드는 일정한 힘으로 영점과 실제 측정을 수행하는 방법, 래칫 작동, 청소 및 과도한 힘의 문제를 다룬다. David Flack, NPL Good Practice Guide 40, 2001, 2판 업데이트 2014, Ch.3. https://eprintspublications.npl.co.uk/2043/1/mgpg40.pdf | 평면 앤빌과 구면 탐침을 분리하고 힘 발생장치 및 영점 조건 기록. |

공정 경계(설계 제안): 제조 완료 시 실제 제품 상태 L20과 형상·재료·손상 플래그를 등록한다. 검사 작업은 시편 이송 → 온도 확인 → 기준물/탐침 확인 → 접촉·정착 또는 트리거 → 지시값 저장 → 교정·보정 → 판정 → 해제로 끝난다. 정비는 장비의 상태를 변경하는 별도 작업이며 생산 설비 정비와 검사기 정비를 분리한다. 영구변형 없는 접촉은 제품의 자유 상태 길이를 변경하지 않는다. 압흔, 소성변형, 파손, 클램프에 의한 잔류 변형은 제품 상태 변경 이벤트로 승격한다. 탄성 모델의 범위 근거: https://doi.org/10.6028/NBS.TN.962 ; https://emtoolbox.nist.gov/elastic/documentation.asp .

### 1.2 무엇을 독립 계측해야 하는가

다음은 라이브러리 입력 계약 제안이다. 값마다 nominal / measured / certificate / inferred / unknown의 출처 구분, 측정시각, 교정 ID, 단위, 표준불확도와 유효범위를 기록한다.

| 입력과 단위 | 현장 독립 확인 절차 | 근거와 주의 |
|---|---|---|
| 물리 반경 R [m], 실제 접촉 위치, 구면 형상 잔차 [m] | 팁을 형상 측정기/광학 계측기로 측정하여 접촉 부위에 구면 적합. 다른 위치·방향으로 반복. 반경뿐 아니라 편평 마모, 오염, 형상 잔차를 저장. | NBS TN 962의 팁 형상 확인 원리를 재사용. https://doi.org/10.6028/NBS.TN.962 |
| 유효 반경 R_eff [m] | 교정 구/링과 제조사 qualification 절차로 실제 스타일러스·방향·속도에서 결정. 물리 반경과 서로 다른 필드. | 트리거의 지연을 포함한 전자적 유효 반경과 물리 반경은 구별해야 한다. Renishaw MP700 매뉴얼 Fundamentals. https://www.renishaw.com/resourcecentre/download/%280007792fbc734d3ca943d95c104d971a%29?userLanguage=en |
| 힘 F_j(t) [N], 트리거 순간의 힘 [N] | 실제 접촉 축의 교정 로드셀로 하중 증가·정착·제하를 시간 동기화. 상/하 탐침 따로, 스트로크 위치와 속도별 반복. 트리거 신호와 힘 신호를 함께 기록. 제조사 안전범위 내에서만 시험. | 정적 비교기의 상하 힘이 다르며 CMM은 방향별 트리거 힘 사양을 갖는다. https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf ; https://www.renishaw.com/cmmsupport/knowledgebase/en/tp20-probe-modules--13937 |
| 접촉면적 A [m²], 명목 압력 p [Pa] | 평면 측정발의 지름과 평탄도 확인. 실제 축방향 힘과 명목 면적으로 p=F/A 산출. 접촉 면적이 변하는 재료는 명목 압력과 실제 국소 응력 구분. | EV01 제조사 사양의 발 지름 및 압력. https://www.elastocon.com/various-testing-equipment/thickness-gauge-ev-01 |
| E [Pa], ν [무차원], 구조 순응도 C_s [m/N] | 동일 재료 배치/열처리 시편의 응력-변형률과 횡변형률 시험. 구조 순응도는 지지조건이 같은 독립 하중-변위 시험(광학 변위 등)으로 확인. 국소 압입을 두 번 합산하지 않는다. | ASTM E111 및 기존 보고서의 ABS 반례. https://store.astm.org/standards/e111 ; https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf |
| 제품·기준물·장비 온도 T_w,T_r,T_g [°C], α [K⁻¹] | 교정 온도센서와 접촉 측정 시각을 동기화. 시편과 기준물 사이 온도차, 지지대와 실내의 상태, 열평형 여부, CTE 성적서 기록. | ISO 1 기준온도 20 °C 및 NPL 현장 온도 영향 지침. https://www.iso.org/standard/80702.html ; https://eprintspublications.npl.co.uk/2043/1/mgpg40.pdf |
| y_raw, y_reported [m], q [m], 반복값·환경·작업자 | 가능한 경우 보정 전 지시값, 보정항, 보정 후 출력 및 기기의 진단로그를 각각 보존. 기준물의 교정 불확도·측정기 ID·날짜를 별도로 저장. | Mitutoyo GBPAK-AJ 텍스트 출력 및 보정 기능; NIST check standard 데이터베이스 예시. https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm |

측정 시간에 대한 공통 권고: 안정된 정적 접촉과 트리거 순간의 동적 측정을 분리한다. 정착시간·접근속도·샘플링 주기를 장비 설정에서 가져오고, 실제 이력을 보존한다. 모든 설비에 통용되는 접촉 정착시간/온도 안정화 시간: not found. 공장 엔진의 tick이 센서 시간 해상도보다 길더라도 측정 이벤트 내부의 타임스탬프를 보존한다. Renishaw의 실제 측정속도 qualification 근거: https://www.renishaw.com/cmmsupport/knowledgebase/en/tp200-probe-operation--13628 .

## 2. (b) 표준 및 지배 방정식: 무엇이 규격이고 무엇이 모델인가

### 2.1 실무 문서 지도

| 문서·발행처·연도 | 적용 범위 / 채택할 실무 기능 | 제한 |
|---|---|---|
| ISO 10360-5:2020, ISO GPS | 접촉식 CMM의 구면/반구면 스타일러스를 사용한 탐침 성능의 인수·주기적 재검증. https://www.iso.org/standard/73431.html | 측정 결과는 CMM과 탐침의 결합 성능이며 접촉 변형만 따로 인증하는 것이 아님. |
| ISO 22514-7:2026, ISO, 제3판 | 측정 프로세스 능력. 공개 범위에서 일차원 측정, 측정 시스템 및 프로세스 능력, 측정 방법/사양 자체의 불확도가 충분히 작은 경우를 구분. https://www.iso.org/standard/89276.html | 기존 2021판은 개정됨. https://www.iso.org/standard/80624.html . 신규 유료 전문의 개별 산식·한계값은 not found. |
| ISO 10012:2026, ISO | 측정관리시스템 요구사항. 계측 프로세스·자원·관리의 운영 근거. https://www.iso.org/standard/10012 | 특정 장비의 교정주기나 Hertz 계수 표준은 아님. |
| VDA 5 제3판(2021), VDA QMC White Paper(2022) | 검사 프로세스 계획, 위험 및 측정 프로세스 능력, 안정성 확인, 부적합 측정 시스템 대응, AIAG 접근과의 연계. https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-VDA-5-EN.pdf (p.4) | 공개 백서와 유료 본편 구분. 모든 제품에 공통인 수치 합격 기준은 공개 원문에서 확인하지 못함. |
| AIAG MSA 4, AIAG | 자동차 산업 측정시스템 분석 매뉴얼. https://www.aiag.org/training-and-resources/manuals/details/MSA-4 | 전문의 판정 수치를 재현하지 않음. |
| ISO 16012:2015, ISO | 강성 플라스틱 시험편의 선형 치수 측정. https://www.iso.org/standard/63481.html | 반강성 재료는 공개 preview의 별도 참조 범위 확인. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A16012%3Aed-2%3Av1%3Aen |
| ISO 23529:2016, ISO | 고무 시험편 준비 및 물리 시험의 일반 절차. https://www.iso.org/standard/70323.html | 세부 힘·압력은 해당 측정량과 재료 표준/기기 사양으로 확인. |
| ISO 4593:1993, ISO; ASTM D6988-26, ASTM | 필름의 기계적 두께 측정; ASTM은 시험편 두께 측정 가이드이며 상업 QC의 샘플링 규칙과 동일하지 않음. https://www.iso.org/standard/20759.html ; https://store.astm.org/d6988-26.html | ISO 4593의 적용 제외인 엠보싱 필름 등과 ASTM 적용 조건 확인. 서로 무조건 동일한 절차라고 가정하지 않음. |
| ILAC G8:2019; ILAC G24/OIML D10:2022 | 적합성 판정 규칙과 재교정 주기 결정. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://www.oiml.org/en/publications/documents/en/files/pdf_d/d010-e22.pdf | 교정주기를 하나의 고정 상수로 제공하지 않음. |
| SEMI E10-0422, SEMI | 설비 신뢰성·가용성·정비성·이용률 측정, 설비 상태 및 정비 시간 지표. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization | 접촉 길이의 보정식이 아니라 정비 시간·가용성 원장 설계 근거. |

NPL의 마이크로미터 가이드(Flack, 2001/2014)와 NMI의 교정 사례는 실제 계측 능력을 설명하는 데 쓰고, 표준과 동일한 강제 규칙으로 보지 않는다. https://www.npl.co.uk/resources/gpgs/callipers-micrometers ; https://www.nml.org.tw/en/laboratory-technology-2/achievement/report-in-2018/peports-in-year-2023.html . 이번 질문에 직접 적용할 공개 IEC/VDI/SAE/SEMI의 구면 압입 계수 표준 또는 장비 공통 force–bias 데이터 표: not found. 이들 조직의 다른 분야 표준을 억지로 인용하지 않았다.

### 2.2 구면 접촉의 최소 계산(기존 모델 재사용)

$$
S_j=\frac{1-\nu_{p,j}^{2}}{E_{p,j}}+\frac{1-\nu_{w,j}^{2}}{E_{w,j}},\quad
K_j=\left(\frac{9S_j^2}{16R_j}\right)^{1/3}
$$

$$
a_j=\left(\frac{3F_jR_j S_j}{4}\right)^{1/3},\quad
\delta_j=K_jF_j^{2/3},\quad p_{0,j}=\frac{3F_j}{2\pi a_j^2}.
$$

F_j: 접촉별 법선 압축력 [N]; R_j: 구면 반경 [m]; E_p,E_w: 팁·시편 Young 계수 [Pa]; ν: Poisson 비 [무차원]; S: 합성 탄성 순응도 [Pa⁻¹]; K: 압입 계수 [m/N^(2/3)]; a: 접촉 반경 [m]; δ: 두 물체 합산 탄성 접근량 [m]; p0: 최대 접촉압 [Pa]. F=0에서는 δ=0, 비접촉으로 분리. 구면–평면, 매끄럽고 작은 탄성 접촉의 근거는 기존 보고서와 NBS TN 962(John S. Beers, James E. Taylor, 1978)이다. https://doi.org/10.6028/NBS.TN.962 ; https://emtoolbox.nist.gov/elastic/documentation.asp .

외측 두 접촉의 변형을 D_H=Σ_j δ_j, 구조 변형을 작은 하중에서 D_s=C_s F (단일 하중 모드, C_s [m/N])로 두면, 설계 제안인 원시 지시 모델은 다음과 같다.

$$
y_{raw}=Q_q[L_{20}(1+\alpha(T_w-20))-D_H-D_s+b_g+b_{trigger}(\mathbf n,v,\ell)+\epsilon].
$$

L20 [m]은 제품 자유 상태 기준 길이(게이지 블록은 규정된 측정량); α [K⁻¹]; b_g [m]는 교정·스케일·시간 상태의 잔류 지시오차(길이 의존 시 별도 스케일 항); b_trigger [m]는 방향 n, 접근속도 v [m/s], 스타일러스 길이 ℓ [m]의 함수인 트리거 잔류오차; ε [m]는 조건부 평균 0의 반복성 잔차; Q_q(x)=q round(x/q), q [m]는 표시 간격이다. 정적 비교기에는 b_trigger를 강제로 추가하지 않고, 트리거 탐침에서는 이미 자격확인으로 보정된 부분을 또 더하지 않는다. 이 결합식은 프로젝트 제안이다. 근거가 되는 물리와 장비 조건: https://doi.org/10.6028/NBS.TN.962 ; https://www.renishaw.com/cmmsupport/knowledgebase/en/tp200-probe-operation--13628 ; https://eprintspublications.npl.co.uk/2043/1/mgpg40.pdf .

기준물 r과 시험물 w의 비교기에서:

$$
d_{raw}=L_w(T_w)-L_r(T_r)-(D_w-D_r)+\Delta b+\epsilon_d .
$$

단위는 모두 m. D=D_H+D_s, Δb는 두 측정 시점의 지시오차 차이. 시험물의 접촉 변형이 기준물보다 작으면 동일한 참 길이에서 차 지시는 양의 방향이다. 보정은 D_w−D_r를 더하는 부호를 사용한다. 이 항은 벤더 SW가 이미 보정했다면 중복 적용하지 않는다. Mitutoyo GBPAK-AJ에는 Hertz 기반 변형 보정과 온도 보정 기능이 있다. 기존 논문의 독립 이론만으로 장비가 raw를 내보낸다고 가정하면 오히려 오차를 만든다. https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf ; https://doi.org/10.6028/NBS.TN.962 .

### 2.3 평면 가압 및 트리거의 별도 처리

원형 평면발 지름 d [m], 명목 면적 A [m²], 압력 p [Pa]:

$$
A=\pi d^2/4,\quad p=F/A.
$$

균일 축응력·선형탄성·측면 자유의 이상화된 시편 두께 h [m]에서는 압축 변형의 크기 Δh≈hp/E=Fh/(AE) [m]. 실제 얇은 벽, 클램프, 부분 접촉, 거친 면, 점탄성 고무와 발 주변의 구속에는 이 이상화가 충분하지 않다. 힘–변위 및 유지시간 응답으로 C_s와 시간 모델을 검증한다. 규정 압력에서의 두께가 목적이면 h(p,t_dwell)가 측정량이므로 무하중 값으로 임의 복원하지 않는다. 근거: ASTM E111의 탄성계수 범위 https://store.astm.org/standards/e111 ; ISO 23529 https://www.iso.org/standard/70323.html ; 압력과 발을 명시한 벤더 https://www.elastocon.com/various-testing-equipment/thickness-gauge-ev-01 .

CMM 트리거 방식은 접촉 후 신호 발생까지의 위치 변화 및 유효 반경을 별도 취급한다. 유효 반경·방향별 잔차는 교정 구/링에서 얻고, 실제 속도 변경 시 재확인한다. 구면 팁이 있다고 해서 트리거 시 변위 전체를 Hertz 압입으로 설명할 수 없다. Renishaw MP700 매뉴얼 Fundamentals https://www.renishaw.com/resourcecentre/download/%280007792fbc734d3ca943d95c104d971a%29?userLanguage=en ; TP200 https://www.renishaw.com/cmmsupport/knowledgebase/en/tp200-probe-operation--13628 ; SP25M 스캔 가이드 https://www.renishaw.com/cmmsupport/knowledgebase/en/sp25m-stylus-performance-guidelines--12341 .

### 2.4 반복성, 능력 및 불확도의 구별

동일 기준물·설정·방향·짧은 시간의 n회 독립 재접촉 y_i [m]:

$$
\bar y=\sum_i y_i/n,\qquad s_{rep}=\sqrt{\sum_i(y_i-\bar y)^2/(n-1)}.
$$

독립 기준값 L_ref와 동일한 측정량의 편향 추정 b_hat=mean(y)−L_ref [m]. 독립 반복 평균의 표준불확도 s_rep/√n [m]. 온도, 힘, 교정 기준값을 공통으로 공유하면 그 불확도는 반복 횟수만 늘려 제거할 수 없다. 합성 표준불확도 및 확장불확도:

$$
u_c^2=\sum_i\sum_j c_ic_j\operatorname{cov}(x_i,x_j),\qquad U=k u_c,\quad c_i=\partial f/\partial x_i .
$$

u_c,U는 길이 단위 [m], k 무차원. q/√12를 양자화의 별도 표준불확도로 사용하는 경우는 균일·독립 반올림 오차 가정이며, 관측 반복성에 이미 포함된 부분은 다시 더하지 않는다. 근거: JCGM GUM https://doi.org/10.59161/JCGM100-2008E ; NPL Flack, GPG40 Ch.2–3 및 Table 8 https://eprintspublications.npl.co.uk/2043/1/mgpg40.pdf .

시뮬레이터의 비교용 지표 정의(특정 신규 ISO의 규범 산식이라고 주장하지 않음):

$$
\sigma_{GRR}^2=\sigma_{repeat}^2+\sigma_{reprod}^2,\quad
GRR_{study}=100\,\sigma_{GRR}/\sigma_{total},\quad
GRR_{tol}=100\,6\sigma_{GRR}/W,\quad Q_U=100\,2U/W .
$$

분산 [m²]은 해당 성분 독립 가정; σ [m]; W=USL−LSL [m]는 양측 제품 공차 폭, U [m]는 확장불확도 반폭, 비율들은 %. σ_total에는 해당 연구 설계의 제품 간 산포가 들어가며, 공차 대비 6σ 비율과 분모가 다르다. Q_U는 연구자가 선택한 전체 불확도 폭 대 공차 비율이다. 부품 변동이 작은 집단과 큰 집단의 GRR_study 값이 달라질 수 있으므로 검사 정책 평가 시 두 비율을 모두 저장한다. AIAG MSA4 https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; VDA 5 백서 https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-VDA-5-EN.pdf ; ISO 22514-7:2026 공개 범위 https://www.iso.org/standard/89276.html . 신규 표준의 공식 한계 수치 및 모든 계측기의 보편 합격률: not found. 제품 공차·측정 목적·오판 위험으로 승인한다.

## 3. (c) 실무에서 쓰는 수치와 적용 창

### 3.1 실제 장비의 힘·반경·표시 및 정확도

표의 값은 각 모델의 사양이다. 시장 전체의 보증범위나 상호 교환 가능한 계수 범위가 아니다. 정확도, MPE, U, 표시 간격 q, 반복성 2σ를 혼동하지 않는다.

| 장비 | 힘·접촉 기하 | 치수 범위 / 표시 / 사양과 조건 | 출처 |
|---|---|---|---|
| Mitutoyo 자동 GBCD-100A | 상부 1.0 N, R=20 mm; 하부 0.6 N, R=5 mm; carbide 접촉자 | 0.5–100 mm, q=0.01 µm; 20±1 °C, RH 58±15%; 동일 공칭 길이의 정확도 95% ±(0.03+0.3L/1000) µm, L [mm], 기준 블록 불확도 및 환경 온도 영향 제외 | E12001(4), 인쇄 pp.4–5. https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf |
| Mitutoyo GBCD-250 | 상부 0.4 N, R=20 mm; 하부 0.2 N, R=5 mm | 0.1–250 mm, nominal resolution 0.001 µm(유효 표시 0.01 µm); 20±1 °C, RH 30–60%; 동일 공칭 길이에서 위 정확도식, 공칭 길이 ±3 mm 차이 비교에서는 ±(0.06+0.3L/1000) µm; 기준 블록 및 온도 영향 제외 | E12001(4), pp.6–7. https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf |
| HEIDENHAIN METRO 길이 게이지 | 일부 변형에서 0.01 N까지 낮은 힘; motorized MT60M/MT101M 스트로크 전반 일정 힘 | 제품군 최대 100 mm, 정확도 등급 최소 ±0.2 µm | https://www.heidenhain.com/products/encoders/length-gauges/metro |
| HEIDENHAIN MT1281MW | 스프링 측정력 <0.1 N | 12 mm, 정확도 등급 0.2 µm, 작동 온도 +10~+40 °C(전 온도 범위 동일 정확도를 단정하지 않음) | https://www.heidenhain.com/product-details/length-gauges/359355-10 |
| Mitutoyo Series 227 가변 힘 디스크 마이크로미터 | 227-221-22: 0.5–2.5 N; 227-223 계열: 2–10 N; 디스크 지름 14.3 mm | 모델별 0–15 또는 0–10 mm, 표시 0.001 mm, 정확도 ±4 µm | https://pim.mitutoyo.com/products/small-tool-instruments-and-data-management/micrometers/digimatic-micrometers/disc-micrometer-non-rotating-spindle-quickmike-adjustable/ |
| Elastocon EV01B / F | 평면 발 지름 4.3 / 10 mm, 각각 22 kPa | 범위 12 mm, 표시 0.001 mm, 정확도 ±0.003 mm(공개 사양에 포함계수 not found) | https://www.elastocon.com/various-testing-equipment/thickness-gauge-ev-01 |

EV01의 명목 힘 계산: 22,000×π(0.0043)^2/4≈0.3195 N, 10 mm 발에서는 약 1.728 N. 동일 압력인데 힘이 약 5.4배 다르다(표 사양의 계산 결과이지 로드셀 실측 아님). 구면 압입의 힘 계수를 그대로 두께계에 재사용할 수 없음을 보여주는 현장 사례다. 또 Hildebrand HTG의 사양은 일반 고무에서 4 mm 발/22 kPa, 35 IRHD 미만 고무에서 16 mm/10 kPa 등의 선택을 제공한다. https://www.hildebrand-gmbh.de/en/dickenmessgeraete-gb.html .

### 3.2 CMM 트리거 사양의 수치 예

Renishaw, TP20 probe modules, 제조사 기술문서(공개 웹판, 개정일 not found). 다음은 모듈별 표의 명목 트리거 힘과 별도 반복성 시험이다. https://www.renishaw.com/cmmsupport/knowledgebase/en/tp20-probe-modules--13937 .

| 모듈 | XY 힘 [N] | Z 힘 [N] | 힘 사양에 해당하는 스타일러스 길이 [mm] | 단방향 반복성 2σ [µm] | XY 형상 오차 [µm] |
|---|---:|---:|---:|---:|---:|
| LF | 0.055 | 0.65 | 10 | 0.35 | ±0.6 |
| SF | 0.08 | 0.75 | 10 | 0.35 | ±0.8 |
| MF | 0.10 | 1.9 | 25 | 0.50 | ±1.0 |
| EF | 0.10 | 3.2 | 50 | 0.65 | ±2.0 |
| 6W | 0.14 | 1.6 | 10 | 0.80 | ±1.5 |

반복성 성능 표의 시험은 10 mm 스타일러스, 4 mm 볼, 8 mm/s 조건이며 제조사의 고정밀 시험 설비에서 얻은 값이다. 힘 표의 길이 조건과 동일하다고 보거나 실제 CMM 전체 반복성이라고 선언하지 않는다. 정확한 개별 반복 로그 및 독립 불확도 예산: not found. 위 2σ를 정상분포 표준편차로 해석할 때의 조건부 계산은 0.175–0.400 µm이지만 시뮬레이터 현장 noise 상수로 무조건 넣지 않는다. 벤더는 저하중 모듈의 섬세한 측정과 높은 힘이 관성·진동의 오작동 트리거를 줄이는 경우를 구분한다. https://www.renishaw.com/cmmsupport/knowledgebase/en/tp20-probe-modules--13937 .

따라서 탐침 모듈 변경은 힘 감소 하나로 최적화하면 안 된다. 모듈·길이·속도·방향별 qualification, 반복성, 오작동 및 재검사 시간을 함께 바꾸는 개입으로 구현한다. Renishaw는 TP200에서 실제 gauging speed에서 qualification을 시행하고 속도·감도 설정을 변경하면 재확인하도록 안내한다. https://www.renishaw.com/cmmsupport/knowledgebase/en/tp200-probe-operation--13628 .

### 3.3 벤더 재료 물성과 계산한 압입계수 범위

Mitutoyo, Gage Blocks, Textbook 7012(©1995–2008), Table 11(인쇄 p.14)은 자사 블록 재료의 대표 물성을 제공한다. https://www.mitutoyo.com/webfoo/wp-content/uploads/7012-Gage-Blocks1.pdf . 아래 E는 원문의 kgf/mm²를 1 kgf/mm²=9.80665 MPa로 환산하였다.

| 블록 재료 | E [GPa] | ν | α [10⁻⁶/K] | 계산 K(R20 mm) [µm/N^(2/3)] | 계산 K(R5 mm) [µm/N^(2/3)] |
|---|---:|---:|---:|---:|---:|
| 강 | 205.94 | 0.30 | 11.5±1 | 0.100 | 0.159 |
| 지르코니아 | 205.94 | 0.30 | 10±1 | 0.100 | 0.159 |
| 텅스텐 카바이드 | 617.82 | 0.20 | 5 | 0.065 | 0.103 |
| 질화규소 | 284.39 | 0.30 | 2 | 0.086 | 0.137 |

오른쪽 두 열은 문헌 실측 계수가 아니라, 탐침도 표의 텅스텐 카바이드와 동일한 E,ν라고 가정하여 §2.2의 식으로 계산한 값이다. 접촉자 등급/결합재와 실제 블록 재료가 동일하다는 증거, 개별 물성 시험 조건 및 산포: not found. 출처: 재료 표 https://www.mitutoyo.com/webfoo/wp-content/uploads/7012-Gage-Blocks1.pdf ; 탐침 기하 https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf ; 계산식 https://doi.org/10.6028/NBS.TN.962 .

이 제한된 조합에서만 K≈0.065–0.159 µm/N^(2/3)이다. 양 접촉 합산 계산 예:

| 힘 프로필 | 강 D_H [µm] | 카바이드 D_H [µm] | 강 기준물 대비 카바이드의 원시 지시 편향 [nm] |
|---|---:|---:|---:|
| 상 1.0 N, 하 0.6 N (GBCD-100A 명목값) | 0.213 | 0.138 | +75 |
| 상 0.4 N, 하 0.2 N (GBCD-250 명목값) | 0.109 | 0.070 | +39 |

두 장비 프로필의 예측 차이는 약 −36 nm. 실측 정확도나 업체의 보정 성능 검증 결과가 아니라 사양과 대표 물성을 이용한 계산 sanity check이다. 같은 재료 기준물·시험물의 동일 조건에서는 절대 접근량이 있어도 차등 항이 대체로 소거되는 이유를 보여준다. 사양상 L=10 mm에서 비교기 정확도 항은 약 ±33 nm이나 기준물·온도 영향은 제외되어 있으므로 −36 nm 차이를 항상 분해할 수 있다는 결론을 내리지 않는다. https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf ; https://www.mitutoyo.com/webfoo/wp-content/uploads/7012-Gage-Blocks1.pdf .

### 3.4 적용 창 밖에 대한 현장 차단 조건

| 조건 | 처리 |
|---|---|
| 구면 형상 잔차, 마모/오염, 팁 파손, 큰 편평부 | 팁 점검 및 재교정까지 해당 교정 프로필 사용 중단. NBS 접촉자 확인 절차 https://doi.org/10.6028/NBS.TN.962 |
| 재료 비탄성, 얇은 벽/복잡한 지지, 접촉크기와 두께가 비슷함 | Hertz 단독 적용 중단, 별도 구조/재료 모델. 기존 ABS 반례 https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf |
| 하중 증가/감소에서 서로 다른 변위, 시간 의존 응답 | 정적 단일 K 대신 이력 모델 또는 해당 상태에서의 독립 교정표. 계수·시간상수의 보편 범위 not found. ASTM E111 범위 https://store.astm.org/standards/e111 |
| 측정속도·감도·스타일러스/헤드 변경 또는 충돌 | 자격확인 상태 무효화 후 적절한 검증. https://www.renishaw.com/cmmsupport/knowledgebase/en/tp200-probe-operation--13628 ; https://www.renishaw.com/cmmsupport/knowledgebase/en/mh20-operation--29260 |
| 제조사 온도 범위 내이지만 교정 기준온도와 다르거나 시편 온도 구배 존재 | 운전 허용과 정확도 보증 분리. 온도/환경의 실제 영향이 확인되지 않으면 정밀 판정 보류. https://eprintspublications.npl.co.uk/2043/1/mgpg40.pdf ; https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf |
| 특정 표준의 규정 압력·형상으로 정의된 두께 | 자유 상태 길이 보정 강제 금지. 해당 측정량을 별도 정의. https://www.iso.org/standard/70323.html ; https://www.iso.org/standard/20759.html ; https://www.elastocon.com/various-testing-equipment/thickness-gauge-ev-01 |

a/R, a/h, p0, 잔류 변형과 하중 회복성은 진단값으로 저장한다. 모든 재료에 통용되는 안전 하중, a/h 한계, 마모율, 응력 한계, 힘 드리프트 속도의 보편 실측 범위: not found. 장비별 승인 시험으로 확정한다. 구면의 물리 한계 근거 https://emtoolbox.nist.gov/elastic/documentation.asp .

## 4. (d) 공개 반복 측정 및 불확도: 기존 보고서와 다른 실무 자료

### 4.1 NBS 장척 블록 비교 프로세스: 여러 달/날짜에 걸친 반복 비교

P. E. Pontius (1975), NBS Monograph 149, National Bureau of Standards. 공개 원문: https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph149.pdf . §6.3 Table 20, 인쇄 p.36의 Process II 반복 결과를 다음과 같이 정리한다. 값은 해당 비교 프로세스의 길이 편차/차이이며 절대 길이가 아니다. 단위 µin(1 µin=25.4 nm).

| 블록 공칭 길이 [in] | 관측 수 n | 평균 차이 [µin] | 총 관측 SD [µin] | 평균의 SD [µin] |
|---:|---:|---:|---:|---:|
| 5 | 61 | 28.5 | 0.46 | 0.059 |
| 6 | 111 | 32.1 | 0.47 | 0.045 |
| 7 | 58 | 22.0 | 0.34 | 0.045 |
| 8 | 112 | 44.2 | 0.76 | 0.072 |
| 10 | 66 | 61.4 | 0.65 | 0.081 |
| 12 | 62 | 57.0 | 0.91 | 0.115 |
| 16 | 40 | 57.5 | 0.79 | 0.125 |
| 20 | 54 | −16.5 | 1.14 | 0.156 |

출처: https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph149.pdf (Table 20). 계산상 총 관측 SD는 8.64–28.96 nm, 5 in의 평균 SD는 1.50 nm이다. 이 표는 개별 접촉 로그가 아니라 여러 관측의 통계 요약이며 기기 자체의 단일 접촉 반복성, 제품 산포 또는 완전한 U로 치환하지 않는다.

동 보고서 Table 21은 독립 프로세스 간 closure 점검의 실무적 예시다. Process I은 광학 측정에 기반한 1973년 7월 예측값, Process II는 비교 측정 평균이다. 아래는 표의 일부이며 원문이 제시한 불확실성 표현이 서로 다르므로 동일 k의 U라고 해석하지 않는다.

| 공칭 길이 [in] | Process I 예측 ± 차이의 불확실성 [µin] | Process II 평균 ± 3SD_mean [µin] | II−I [nm] (계산) |
|---:|---:|---:|---:|
| 5 | 27.8±1.58 | 28.5±0.177 | +17.78 |
| 6 | 34.1±1.84 | 32.1±0.135 | −50.80 |
| 10 | 63.7±2.00 | 61.4±0.243 | −58.42 |
| 16 | 59.4±1.84 | 57.5±0.375 | −48.26 |

원문: https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph149.pdf (Table 21; 이후 §6.4 및 Table 25의 재추정과 구분). 이 자료는 광학과 비교 측정의 상호 확인 및 장기간 상태 관리에 유용하다. 초기 closure 불일치를 확인한 후 다시 추정한 결과를 독립 held-out 성공으로 세면 안 된다. 힘별 원시 지시, 탐침 반경, 시편 E·ν·온도 이력이 붙은 재현 가능한 원시 테이블: not found. Fig.20 등에는 장척 블록의 날짜별 반복 비교 자료가 그림으로 있다. Fig.12의 16 in 블록 사례는 조명·감싸기 조건이 기록된 열 영향 관찰로서 열 환경 개입 라벨의 사례이지 접촉 힘 시험이 아니다. 개별 그림 좌표의 디지털 원자료 및 전체 시각별 불확도: not found. 동일 원문 참조.

### 4.2 NBS 측정 보증 프로그램: 기준물·드리프트·반복값을 함께 관리

M. C. Croarkin, J. S. Beers, C. D. Tucker, J. M. Cameron, NBS Monograph 163 (1979), National Bureau of Standards. https://doi.org/10.6028/NBS.MONO.163 ; 공개 전문 https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf .

§3.1–3.4는 기준물/시험물의 반복 설계 및 드리프트를 제어하는 비교 설계를 제공한다. Fig.18–21(인쇄 p.61 부근)은 실제 관리도이며, Fig.20의 장척 블록 비교 관리도는 시간에 따른 상태 관찰에 활용할 수 있다. 그림의 정확한 개별 수치가 들어 있는 디지털 원자료 및 완전한 개별 불확도 예산: not found.

Appendix A, 인쇄 pp.67–68의 계산 예에는 비교값과 반복 통계가 포함된다. 아래는 예제의 6개 실행에 대한 요약값이다. 단위 µin.

| 실행 | L_c [µin] | 실행 내 반복성 추정 [µin] |
|---:|---:|---:|
| 1 | 4.00 | 0.407 |
| 2 | 3.26 | 0.283 |
| 3 | 3.60 | 0.930 |
| 4 | 3.02 | 0.537 |
| 5 | 2.82 | 0.525 |
| 6 | 1.98 | 0.729 |

예제의 평균 3.11 µin, pooled within-run SD 0.606 µin, 총 SD 0.696 µin(약 15.39 및 17.68 nm). 출처: https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf (Appendix A). 이 계산 예가 공개된 완전한 실제 원시 실험이라는 근거는 not found. 따라서 계산·로그 구조·관리도 검산에 사용하고 독립 물리 검증의 실측 건수에는 더하지 않는다. 실제 관리 기록에는 날짜, 기준물·측정설계·기기 ID, 결과, 반복성, 자유도, 작업자와 환경 등 메타데이터를 유지한다는 NIST의 공개 사례도 참고할 수 있다. https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm .

### 4.3 NPL 현장용 마이크로미터 불확도 예

David Flack, Callipers and Micrometers, NPL Measurement Good Practice Guide No.40 (2001, Issue 2, updated September 2014), Table 8(인쇄 p.56). https://eprintspublications.npl.co.uk/2043/1/mgpg40.pdf .

| 불확도 예제 입력/결과 | 값 / 주의 |
|---|---|
| 10회 반복, 각 극단 위치에서의 반복성 SD | 0.5 µm |
| 표시 간격 | 2 µm |
| Grade 1 블록 각각의 교정 확장불확도 | 0.1 µm |
| 온도차 | 0.5 °C |
| 길이 및 CTE 예시 | 25 mm; 11×10⁻⁶/K |
| 결합 표준불확도 / 확장불확도 | 0.943 / 1.885 µm (k=2, traverse의 불확도 예제) |

위 수치는 모두 Table 8의 작업 예로서, 독립 측정한 특정 제품의 반복값이나 라인 전체 정확도 사양이 아니다. 개별 10회 지시값과 해당 블록의 독립 실측 성적서: not found. 이 예제의 장점은 현장 마이크로미터의 불확도와 비교기의 nm 수준 불확도를 동일한 반복성 상수로 설정하면 안 된다는 점을 설명한다는 데 있다. https://eprintspublications.npl.co.uk/2043/1/mgpg40.pdf .

### 4.4 국가측정기관의 재료별 서비스 불확도

Taiwan National Measurement Laboratory, 2023년 기술성과 목록 보고 51/52, Federal 130B-24 비교기, 0.5–100 mm 블록(00, K, 0 등). https://www.nml.org.tw/en/laboratory-technology-2/achievement/report-in-2018/peports-in-year-2023.html .

공개된 확장불확도 식(k=2)의 재료별 사례:

| 재료 | U(L) [nm], L [mm] | L=10 mm [nm], 계산 |
|---|---|---:|
| 강 | sqrt(39²+(0.6L)²) | 39.46 |
| 세라믹 | sqrt(39²+(0.7L)²) | 39.62 |
| 크롬 카바이드 | sqrt(40²+(0.9L)²) | 41.00 |
| 텅스텐 카바이드 | sqrt(40²+(1.9L)²) | 44.28 |

이는 재료별 교정 능력에 관한 공개 식이지 Hertz K, 공정 산포 또는 한 번 접촉의 noise SD가 아니다. 교정 서비스의 장비별·재료별 불확도와 제품의 검사 공차를 나누어 설계하는 근거다. 개별 시편의 raw 반복값과 힘/온도 이력: not found. 출처: 위 NML 성과 목록.

### 4.5 데이터 등록 우선순위와 남은 결손

| 데이터 | 실측/원시성 | 독립 기준 및 불확도 | 사용 가능 범위 |
|---|---|---|---|
| NBS 149 Tables 20–21, Figs.12,20 | 실제 반복의 요약 및 그래프 | 독립 광학 프로세스와 불확실성 표 | 장기 반복·프로세스 closure. 힘 편향 단독 검증 불가. https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph149.pdf |
| NBS 163 Fig.18–21 / Appendix A | 실제 관리도 / 계산 예제(구분) | 기준물 설계, 반복성 통계; 전 접촉 U not found | 드리프트·반복 설계, 코드 검산. https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf |
| NPL GPG40 Table 8 | 불확도 계산 예제 | 표에 기준 블록 불확도·기기 반복성·온도 항 | uncertainty budget 구현 검산. https://eprintspublications.npl.co.uk/2043/1/mgpg40.pdf |
| NML 2023 보고 51/52 | 서비스 불확도 식 | 재료별 k=2 U | 교정능력 조건 확인. https://www.nml.org.tw/en/laboratory-technology-2/achievement/report-in-2018/peports-in-year-2023.html |
| 기존 T103의 Decker, Ulrich, Pekelsky (2008), NCSLI Measure, Table 5 p.39 | 실제 개별 반복 지시값 | 일부 장비 불확도, 해당 독립 절대 기준 및 힘 이력 not found | 동일 재료 반복성 검산에 한정. 중복 전재하지 않음. https://doi.org/10.1080/19315775.2008.11721445 |
| 신규 연질 시편/정비 개입 완전 공개 데이터 | not found | not found | 신규 독립 실험 필요. 기존 ABS 결과도 원시 반복·전체 U 부족. https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf |

광학 기준값도 추적성과 불확도·측정량 일치를 확인해야 한다. Theodore Doiron, Paul Everett, John Faust, Eric Stanfield, John Stoup (1998), The Case Against Optical Gauge Block Metrology, SPIE 3477, NIST 공개 서지는 밀착 및 광학 위상 등 계통오차 문제를 다룬다. https://www.nist.gov/publications/case-against-optical-gauge-block-metrology . 이는 모든 광학 교정의 부정이 아니라 독립 기준의 불확도를 0으로 두지 말라는 근거이다.

## 5. (e) 현장형 held-out 검증: 장비 프로필 변경과 기준물 재승인

이 절은 아직 시행하지 않은 사전 등록 계획이다. 공개 표에서 이미 확인한 값으로 허용오차를 맞춘 검증이라고 주장하지 않는다. 실제 봉인된 관측값 및 판정: not found / 미실시.

### 5.1 케이스 P1 — 장비의 측정력 변경이 차등 접촉 편향에 미치는 영향

가설: 동일 참 길이의 강 기준물 대비 카바이드 시험물의 원시 비교 지시는 접촉력이 큰 프로필에서 더 양(+)의 편향을 보인다. 실제 힘·기하가 §3.3의 가정과 일치할 때에만 약 +75 nm와 +39 nm라는 계산값이 출발점이다. 장비 프로필 자체는 Mitutoyo 문서에서 가져오되, 제품 물성과 팁의 등급을 독립 확인한다. https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf ; https://www.mitutoyo.com/webfoo/wp-content/uploads/7012-Gage-Blocks1.pdf .

| 항목 | 사전 계약(제안) |
|---|---|
| 측정량과 기준 | 공칭 10 mm 강 기준 블록, held-out 강/카바이드 블록. 별도 시리얼, 추적 가능한 독립 광학 교정값 L20 및 U, 밀착 정의와 방향 일치. |
| 훈련/검증 분할 | 개발 장비·시편으로 q, 교정 오프셋, repeatability와 재료 입력의 계산 절차 고정. 검증용 블록 시리얼·다른 측정일·독립 기준물은 적합에 미사용. |
| 독립 입력 | 팁 실제 R_top/R_bottom 및 형상, E/ν/α 성적서, 상하 F(t), 제품·기준물 온도 로그, 장비 calibration_id, SW의 보정 플래그. |
| 힘 이력 | 두 실제 장비의 승인된 명목 프로필 1.0/0.6 N과 0.4/0.2 N. 제조사가 허용하는 조정 또는 별도 비교기로만 구현하고 무단 힘 변경 금지. 각 접촉의 실제 정착 힘 사용. |
| 시간 이력 | 목표 20±0.1 °C(연구 제안); 기준물 A와 시험물 B를 ABBA 또는 BAAB로 교대. 조건당 독립 순서 12블록을 사전 설정. 정착·해제 시각과 실제 하중/온도를 기록. 장비 조건에 따라 접촉시간을 시험 시작 전 확정(보편 정착시간 not found). |
| 상태 기록 | 보정 전 raw, 보정항 목록, 보정 후 reported를 별도 채널로 취득. raw 접근 불가능하면 물리 force-bias 시험을 별도 시험기로 수행하거나 corrected 잔차 검증으로 목적 변경. |
| 교정 / 비교 | 두 장비에서 기준물 교정 절차를 먼저 시행하되 held-out 제품 지시로 오프셋을 다시 맞추지 않는다. 두 장비 차이는 접촉력만이 아니라 장비 교정·팁·시간 차이도 포함하므로 대조군 및 불확도 항을 둔다. |
| 예측 봉인 | 물성·입력 이력·코드 및 설정 해시, 예측 파일, 허용오차 및 제외 기준 봉인 후 관측 데이터 공개. 결과 확인 뒤 C_s/K/σ를 수정하면 새로운 검증 ID. |

예측 관측량: 조건 c의 원시 비교 길이차 d_hat,c [m], 힘 프로필 간 contrast Δd_hat [m], 보정 길이와 독립 기준의 차 [m], 상하력·해제 후 영구변형 [m]. 동일 재료 대조군은 고정 오프셋 및 온도/장비 영향을 가늠하는 별도 시험이다. NBS 비교 설계의 근거 https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf ; NPL 일정 힘과 온도 관리 https://eprintspublications.npl.co.uk/2043/1/mgpg40.pdf . 실제 held-out raw 결과 not found.

### 5.2 케이스 P2 — 정비 효과와 검사 계획 효과의 라벨 분리

현장 프로토콜 제안: 제조사 허용 팁 청소·교체, 힘 교정 또는 스타일러스 재qualification 중 하나만 변경하고, 정비하지 않은 대조 장비/시간 구간을 유지한다. 같은 제품·독립 기준 블록을 정비 전후 검사한다. 독립 광학/교정 기준은 정비 전후의 제품 상태 변화도 확인한다. 교정된 장비에서 가공품의 측정값이 달라졌다는 사실만으로 실제 제조품이 개선되었다고 판정하지 않는다. Renishaw MH20의 헤드 위치 변경 후 qualification 및 충돌 등 점검 상황: https://www.renishaw.com/cmmsupport/knowledgebase/en/mh20-operation--29260 ; OIML D10 §4–6 재교정 주기와 중간 점검 https://www.oiml.org/en/publications/documents/en/files/pdf_d/d010-e22.pdf .

검사 계획 개입(반복수, 검사율, 측정 방향, 장비 모듈 변경)은 제조 상태를 고정한 별도 팔에서 시험한다. 연질 시편의 두께 측정은 동일 표준 압력·발·정착시간을 유지하고 독립 비접촉 자유 길이와 하중 하 변위를 각각 비교한다. 표준 압력을 변경하는 팔은 측정량의 정의도 바뀔 수 있으므로 사전 라벨로 남긴다. https://www.elastocon.com/various-testing-equipment/thickness-gauge-ev-01 ; https://www.iso.org/standard/70323.html .

### 5.3 오차 단위, 분모, 허용오차의 봉인

조건별 반복 평균을 관측량으로 사전 선정하고, nm 단위의 오차를 다음처럼 정의한다.

$$
e_c=10^9(\hat d_c-\bar d_{obs,c}),\quad
RMSE=\sqrt{\frac{1}{N_c}\sum_{c=1}^{N_c}e_c^2},\quad
MAE=\frac{\sum_{c=1}^{N_c}|e_c|}{N_c}.
$$

e_c, RMSE, MAE [nm], d [m], N_c는 사전에 정한 독립 평가 조건 수. 반복 관측 수가 많은 조건을 사후 임의로 더 가중하지 않는다. 평균의 차이/contrast의 u_e [nm]는 기준물 공유와 교정 계수의 공분산을 포함한다.

$$
u_e^2=u_{pred,input}^2+u_{obs}^2-2\operatorname{cov}(\hat d,d_{obs}).
$$

제안 판정 계약: 실제 제품 공차 W 및 검사 오판 비용으로 허용 모델 오차 B를 정하고, 관측 결과를 열기 전 봉인한다. 예를 들어 W=1 µm인 가상의 제품에서 폭의 5%를 모델 예산으로 지정하면 B=50 nm이다. 이는 ISO/VDA의 규범값이 아니라 예시이며 실제 제품에서 적용할 수 있다는 근거는 not found. 확장불확도 U_e=k u_e를 사전 정의하고, 모든 조건에 대해 |e_c|+U_e≤B이고 RMSE≤B일 때 PASS. |e_c|−U_e>B인 조건이 있으면 FAIL, 나머지는 INCONCLUSIVE. 이는 ILAC 판정 규칙 개념의 응용으로 특정 표준의 규범 산식 자체가 아니다. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://doi.org/10.59161/JCGM106-2012 .

사전 능력 검토에서 §3.3의 36 nm 힘 프로필 차이는 개별 장비의 제조사 정확도 약 33 nm에 가까우며 기준물·온도 영향까지 추가된다. 따라서 B=50 nm로 통과할 만큼 독립 측정 능력이 있는지 먼저 확인하고, 없다면 더 나은 비교 설계/기기 또는 더 적절한 용도의 오차 예산이 필요하다. 결과를 확인한 후 B를 느슨하게 바꾸어 합격 처리하지 않는다. 사양 근거: https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf .

## 6. 현장 정비·검사 관리에서 공장 시뮬레이터로 옮겨야 할 것

### 6.1 정비 주기는 상수가 아니라 상태와 교정 증거의 함수

ILAC G24/OIML D10:2022는 고정된 보편 최적 교정주기를 제시하지 않고, 위험·사용빈도·환경·이력·중간 점검 등을 고려하며 여러 재교정 주기 결정 방법을 설명한다(§4–6). https://www.oiml.org/en/publications/documents/en/files/pdf_d/d010-e22.pdf .

| 관리 방법(실무 지침) | 시뮬레이터 설계 제안 |
|---|---|
| 달력식 주기 / 단계 조정 | due_date와 이전 교정 합격·이탈 이력을 저장. 적합한 경우 승인된 주기 조정 규칙을 적용. |
| 관리도 | 기준물 잔차와 반복성의 장기 기록을 저장. 이상 신호 시 계획된 점검·재교정 실행. |
| 사용시간/횟수 | 팁 접촉 횟수, 운전시간을 누적. 사용시간과 무관한 보관 중 드리프트는 별도 달력 상태. |
| 중간 확인 / black box | 기준물 검사 및 사전 정의 한계에 따라 교정 상태 유지 또는 격리. |
| 통계 기반 주기 선정 | 실제 이력·비용·오판 위험으로 여러 정책을 비교. 이력이 없는 기기에 정밀한 최적 주기를 만들어내지 않음. |

출처: https://www.oiml.org/en/publications/documents/en/files/pdf_d/d010-e22.pdf (Methods 1–5). 해당 공장의 실제 시간당 마모율, 정비시간 분포, 재교정 비용 및 최적 주기: not found.

### 6.2 장비 상태와 생산 상태를 분리한 원장

SEMI E10의 공개 개요는 상호 배타적인 여섯 설비 상태와 신뢰성·가용성·정비성 지표를 다룬다. SEMI의 E10/E79 교육도 장비 성능, 이용률 및 OEE를 연결한다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics .

아래는 프로젝트의 설계 정의이며 SEMI 규범식의 전사본이 아니다. 장비별 생산/측정, 대기, 계획정비, 비계획정지, 비계획시간 등 상태를 상호 배타적으로 부여한다. 실제 E10 상태로 보고하려면 정식 전문에 맞춰 별도 매핑한다.

$$
T_m=\sum_t I_{maintenance,t}\Delta t,\quad
A=1-\frac{T_{unavailable,scheduled}}{T_{scheduled}},\quad
Q=\frac{N_{completed}}{T_{scheduled}}.
$$

Δt [s], T_m 및 T [s], T_unavailable,scheduled는 계획 시간 안의 비가용 시간 합집합, A 무차원, Q [개/s]. 분모가 0이면 NA. 검사기 정비는 해당 자원을 차단하고 버퍼·대기열에 따라 생산량 영향이 발생하도록 시뮬레이션한다. 정비를 생산 손실과 직접 비용으로 모두 이중 계상하지 않도록 원장 정의를 고정한다. 정비 종료 시 즉시 READY로 바꾸기보다 qualification 통과 후 READY로 바꾸도록 설계한다. 재qualification의 벤더 근거: https://www.renishaw.com/cmmsupport/knowledgebase/en/mh20-operation--29260 .

필수 개입 레코드(프로젝트 제안):

- 제품 ID, 독립 기준값 및 U, 기준 측정방법, 실제 공정·재료 상태.
- gauge_id, tip_id, 모듈, 자격확인 ID, 물리/유효 반경, 실제 힘·온도, raw/corrected 구분, 교정 ID, 불확도 버전.
- intervention_id, 유형(팁 청소/교체, 교정, qualification, 검사율/반복수 변경, 생산설비 정비), 대상, 시작/종료 시각, 점유 자원, 재승인 결과, 전후 입력 성적서.
- 사전 판정 규칙, 참 적합성 또는 기준 측정의 불확정 상태, 검사 합격·불합격·보류, 생산완료·출하·재작업·폐기 수량.
- 제안 실험에서 시뮬레이션 seed 및 관측 난수 스트림, 체크포인트, 미완료 검사/정비 상태 저장. 검사 정책을 바꿔도 제품 생성 난수 스트림은 독립적으로 유지.

메타데이터의 현장 근거: NIST check standard database https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm ; VDA 5 백서 https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-VDA-5-EN.pdf ; OIML D10 https://www.oiml.org/en/publications/documents/en/files/pdf_d/d010-e22.pdf .

### 6.3 검사와 제조 성과의 분리

프로젝트 지표 정의:

| 지표 | 분자 / 분모 |
|---|---|
| 제조 참수율 | 독립 기준 적합으로 분류된 생산 완료 제품 수 / 참 상태 평가 가능한 생산 완료 제품 수 |
| 기준 상태 불확정률 | 독립 기준 불확정 제품 수 / 독립 기준 평가 대상 수 |
| 검사 합격률 | 검사 합격 수 / 검사 판정 대상 수(보류 처리 명시) |
| 불량 오합격률 | 참 불량이면서 검사 합격 수 / 참 불량 검사 제품 수 |
| 양품 오불합격률 | 참 양품이면서 검사 불합격 수 / 참 양품 검사 제품 수 |
| 검사 커버리지 | 검사한 제품 수 / 전체 생산 완료 제품 수 |
| 검사·정비 시간 손실 | 계획시간 내 비가용/점유 시간 [s] / 해당 리소스 계획시간 [s] |
| 출하 불량률 | 참 불량 출하 수 / 참 상태 평가 가능한 출하 수; 전체 출하 중 참 상태 미평가율도 보고 |

모든 비율 분모 0은 NA이며 표본선택의 변화와 보류를 숨기지 않는다. 실제 공장에서 독립 기준 판정이 불확정인 제품을 시뮬레이터의 알려진 참 상태와 동일 취급하지 않는다. 판정 위험 관리의 근거: https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://doi.org/10.59161/JCGM106-2012 . 비용 함수와 원장 구조는 프로젝트 제안이며 실제 검사·재작업·정비·유출 비용의 공개 현장계수는 not found. 동일 제품·고장 발생 시드에서 기존 정책과 개입 정책을 비교하고, 제조 품질, 검사 정확도, 경제성을 각각 판정해야 한다.

## 7. 학술 모델과 실무 사이의 간극 및 승인 상태

| 이론에서 쉬운 가정 | 실무에서 확인된 문제 | 구현 상태 |
|---|---|---|
| R,F,E,ν가 알려짐 | 벤더는 명목 사양을 제공하지만 actual 팁 재료 등급, 개별 힘 이력, 로트 물성은 별도 계측 필요. https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf ; https://www.mitutoyo.com/webfoo/wp-content/uploads/7012-Gage-Blocks1.pdf | 입력 스키마 및 계산 채택, 물성 교정 전 조건부. |
| 원시 측정값은 변형된 길이 | 보정 SW가 이미 Hertz/온도 항을 계산할 수 있음. https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf | raw/reported 스키마 필수. 중복 보정 차단. |
| 단일 K로 모든 탐침 설명 | 트리거 모듈의 방향별 힘/속도, 유효 반경, 자격확인. 평면 두께계는 규정 압력. https://www.renishaw.com/cmmsupport/knowledgebase/en/tp20-probe-modules--13937 ; https://www.elastocon.com/various-testing-equipment/thickness-gauge-ev-01 | 세 어댑터로 분리. |
| 반복 SD가 정확도 | 기기·기준물·환경·교정·시간 영향은 다르다. https://eprintspublications.npl.co.uk/2043/1/mgpg40.pdf ; https://www.nml.org.tw/en/laboratory-technology-2/achievement/report-in-2018/peports-in-year-2023.html | 불확도 예산 및 GRR 분모 별도. |
| 기준값은 완전한 참값 | 광학도 계통영향·시간 변화, 비교 프로세스 closure 검토 필요. https://www.nist.gov/publications/case-against-optical-gauge-block-metrology ; https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph149.pdf | 독립 기준 및 U 포함. |
| 정비하면 즉시 정상 복귀 | 장비 상태 변경 후 재qualification, 주기 결정과 중간 점검. https://www.renishaw.com/cmmsupport/knowledgebase/en/mh20-operation--29260 ; https://www.oiml.org/en/publications/documents/en/files/pdf_d/d010-e22.pdf | 재승인 전 READY 금지, 점유시간 계상. |

확인한 것은 장비 사양·공개 표준 범위·계산 예제·공개 비교 측정의 증거이다. 새로운 측정 모델의 정확도를 독립적으로 입증한 것이 아니다. 특히 원문 표준의 유료 규범 수치, 일부 PDF 이미지, 완전한 공개 원시 데이터, 실제 held-out 및 경제적 개입 결과의 결손을 남긴다. 첫 배포는 계산 검산 및 모드 분류까지, 물리 정확도 승격은 §5의 봉인 검증 이후, 생산 적용 승격은 현장 품질과 비용 검증 이후로 분리할 것을 권고한다.

## 8. 이번 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고 | 직접 근거 URL |
|---|---|
| P01. 정적 구면 비교기, 트리거 CMM, 평면 가압 두께계의 세 관측 어댑터 | https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf ; https://www.renishaw.com/cmmsupport/knowledgebase/en/tp20-probe-modules--13937 ; https://www.elastocon.com/various-testing-equipment/thickness-gauge-ev-01 |
| P02. 명목 R/F와 실제 R/F, 유효 반경·교정 상태를 구분; 보정 중복 방지 | https://doi.org/10.6028/NBS.TN.962 ; https://www2.mitutoyo.co.jp/eng/support/service/catalog/09/E12001.pdf ; https://www.renishaw.com/resourcecentre/download/%280007792fbc734d3ca943d95c104d971a%29?userLanguage=en |
| P03. 조건별 계수만 허용하고 벤더 대표 물성은 검산용; 실제 lot 계측 요구 | https://www.mitutoyo.com/webfoo/wp-content/uploads/7012-Gage-Blocks1.pdf ; https://store.astm.org/standards/e111 |
| P04. 반복성, 장비 정확도, 기준물 U 및 검사능력 분리 | https://www.iso.org/standard/89276.html ; https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-VDA-5-EN.pdf ; https://eprintspublications.npl.co.uk/2043/1/mgpg40.pdf |
| P05. NBS 장기 비교 및 광학 closure 자료를 보조 검증 라이브러리에 추가하고 원시 힘 실험과 구별 | https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph149.pdf ; https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf |
| P06. 재료별 교정불확도와 독립 기준의 불확실성을 검증 예산에 포함 | https://www.nml.org.tw/en/laboratory-technology-2/achievement/report-in-2018/peports-in-year-2023.html ; https://www.nist.gov/publications/case-against-optical-gauge-block-metrology |
| P07. 실제 입력 이력, 별도 블록·날짜의 held-out, 사전 판정 허용오차 및 INCONCLUSIVE 계약 | https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://doi.org/10.59161/JCGM106-2012 |
| P08. 속도/모듈/헤드 변경·충돌·정비 이후 자격확인, 검증 전 사용 금지 | https://www.renishaw.com/cmmsupport/knowledgebase/en/tp200-probe-operation--13628 ; https://www.renishaw.com/cmmsupport/knowledgebase/en/mh20-operation--29260 ; https://www.iso.org/standard/73431.html |
| P09. 교정 주기·중간점검을 개입 레버로 만들고 증거 기반으로 비교 | https://www.oiml.org/en/publications/documents/en/files/pdf_d/d010-e22.pdf ; https://www.iso.org/standard/10012 |
| P10. 검사기/생산 설비의 점유시간, 제조 수율·오판·경제 평가를 별도 원장으로 관리 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |
