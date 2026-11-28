---
id: S112-webgpt-data
question_id: S112
domain: semiconductor-processes
source: webgpt-data
title: 뒷면 연삭의 두께 편차와 냉각수 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_BACKGRIND 행의 공정 모델·실측 연결 한계
---
# S112 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 웨이퍼 백그라인딩의 최종 두께 편차: 재사용 가능한 검증 증거와 벤치마크 설계

조사일: 2026-11-29. 대상: TAKT 이산시간 제조 시뮬레이터 및 공통 물리 엔진의 공정 모델 검증 라이브러리.

## 0. 결론과 기존 조사와의 차이

기존 일반 조사 S112를 master에서 직접 읽었다. 기준 파일: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S112/webgpt.md (확인한 blob SHA: e854710f32407a0af876a7f1fd322fbd4fe9d7a2). 기존 보고서는 반경별 기하 한계면, 탄성 컴플라이언스와 스파크아웃 지연을 조합하고 SSD(subsurface damage)를 별도 상태로 관리하는 설계를 권고했다. 본 보고서는 그 결론을 다시 문헌 조사하지 않고, **어떤 재사용 가능한 입력·정답·계수·프로그램을 확보하여 어느 수준의 검증을 실행할 수 있는가**에 집중한다.

- **직접 공정의 추가 검증 자료**: Zhu 등(2021)의 외주 링 보존형 백그라인딩(BGWOR) 반경 두께 실험, Yin 등(2022)의 SSD 광학-파괴 계측 비교, Yun·Lim(2025)의 숫돌 결합재 물성 시험, Choi 등(2024)의 초박형 Si 후공정 물성 비교. 각각의 증거 범위가 다르다. https://doi.org/10.1177/16878140211050488 ; https://doi.org/10.1016/j.mssp.2022.106570 ; https://doi.org/10.3390/ma18214890 ; https://doi.org/10.3390/ma17225529 .
- **공개 다운로드 데이터**: 연삭 NC 로그와 가공물 계측을 연결한 센터리스 연삭 자료, 강재의 실험계획표, 웨이퍼 CMP 경진대회는 데이터 구조·수치 처리·분할·마모 추적의 좋은 대조 자료이지만 Si 백그라인딩의 물리 정확도를 보증하지 않는다. https://zenodo.org/records/18632870 ; https://doi.org/10.5061/dryad.pr7kk52 ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ .
- **공개 데이터의 핵심 빈칸**: 동일한 실제 Si 웨이퍼에 대해 초기/최종 절대 두께 좌표 맵, 실제 축 이송·스핀들·척 회전·숫돌 상태·냉각수 시계열, 힘/변위, SSD 위치 및 추적 가능한 계측 불확도를 일괄 제공하는 다운로드 가능한 원시 데이터 세트: **not found**. 이러한 데이터를 포함한 전용 공개 경진대회, 오픈소스 백그라인딩 시뮬레이터와 실측 데이터가 함께 있는 독립 재현 패키지: **not found**.
- 따라서 설계 채택과 외부 실험 검증 통과를 분리한다. 현 단계에서는 기하/관측 연산과 수치 적분을 검증할 수 있고, 장비 계수와 독립 물리 정확도는 보류해야 한다.

### 0.1 조사 범위와 증거 분류

일반 웹 검색만 사용했다. 검색 범위: Si wafer backside/back grinding, BGWOR, radial thickness profile, wheel bond stiffness, SSD/PLS/TEM, data availability, supplementary materials, Zenodo, Dryad, Figshare, GitHub, 공개 연삭 실험, PHM competition 및 계측 도구. 기존 S112의 URL 목록과 비교하여 신규 출처를 우선했다. 같은 출처를 사용할 때에는 교차 참조 또는 모델 구현에 필요한 정의로만 사용했다. 저널 HTML, 출판사 색인, 저자 기관 공개 PDF, 데이터 저장소 메타데이터, 공식 도구 페이지를 조회했다. 일부 MDPI/PMC/Zenodo/Figshare 본문 요청은 403/429, 캡차 또는 캐시 실패였으며 그 경우 조회 가능한 검색 색인·초록·대체 공식 기록에 제한했다. Yin(2022) 저자 공개 PDF는 텍스트를 직접 읽었으나 0-based 페이지 2, 3, 5 스크린샷은 캐시 오류로 실패했다. 그림 좌표를 수치화하지 않았으며 별도 데이터 파일 전체 다운로드·압축 해제·모델 실행을 완료한 것은 아니다. 체계적 전수조사가 아니다.

[확립]은 정의 및 지정 실험에서 보고된 관측, [관행]은 계측·데이터 처리 방식, [제한/논쟁]은 모형 가정, 관측의 결함, 전이 불확실성, [제안]은 우리 엔진 검증 계약이다. not found는 이번 조사에서 확인하지 못한 항목이며 0 또는 부재의 증명이 아니다.

가정: 단결정 Si (100) 원판의 회전 인피드 다이아몬드 연삭, 공정 출력은 Si 자체의 두께이고, 링 보존형·연삭연마 복합 휠·SiC는 별도의 모델 모드/대조군이다. 전면 보호 테이프·척 지지 상태를 계측 계약에 포함한다. 수치는 출처의 조건을 유지하며 프로젝트에서 미제공된 장비 설정을 사실로 가정하지 않는다.

증거 타입(우리의 분류):

| 등급 | 필요한 내용 | 이 등급으로 승인할 수 있는 것 |
|---|---|---|
| A | 동일 대상 재질·공정, 원시 입력 이력+독립 전후 관측+계측 불확도, 버전과 라이선스 | 사전 계약의 물리 오차 검증 |
| B | 동일 공정 공개 논문의 실측 표/그림, 제한된 조건 또는 불확도 | 해당 조건의 부분 재현, 상대 추세·형상 검증 |
| C | 타 연삭 형상/소재, CMP 등 유사 공정의 실험 데이터 | 수치 처리 및 데이터 계약, 전이 가설 시험 |
| D | 해석해·합성 자료·공개 소프트웨어 | 코드 검증, 보존·좌표·적분·재현성 |
| X | 초록만 확인, 요청형 자료, 출처/권리 불명 | 조사 후보, 승격 전까지 근거 수치로 사용 금지 |

A급 일괄 데이터는 not found; B~D급을 각각 다른 이름으로 관리한다. 논문에서 모델 계산이 실측과 비교되었다는 사실과 다른 팀의 독립 블라인드 검증이 수행되었다는 사실을 동일시하지 않는다.

## 1. 직접적인 신규 공개 근거: 반경 두께와 제거 형상

### 1.1 BGWOR 반경 프로파일: 그림에서 검증 사례를 만들 수 있는 최우선 신규 자료

Zhu, Xianglong; Yao, Weihua; Guo, Xiaoguang; Kang, Renke; Ahmad, Muhammad Jawad (2021), *The effect of the chuck shape on the wafer topography in back grinding of wafer with outer rim*, Advances in Mechanical Engineering 13(10). https://doi.org/10.1177/16878140211050488 ; 공개 전문 https://journals.sagepub.com/doi/full/10.1177/16878140211050488 .

[확립/해당 실험] 300 mm Si (100)과 척을 사용한 링 보존형 시험이다. 실험 절의 입력 및 Figure 12–13이 핵심이다. Figure 13의 세 패널은 척 드레싱 축 각도가 다른 각각의 실험과 계산을 비교한다. 외주 링은 약 3 mm이므로 전체 원판 백그라인딩과 다른 경계 조건이다.

| 항목 | 공개 조건 또는 자료 위치 |
|---|---|
| 공정 경계 | GP300 장비, BGWOR; Si 제거 깊이 100 µm |
| 숫돌/웨이퍼 회전 | 2400/120 rpm |
| 웨이퍼 연삭 명령 feed | 20 µm/min |
| 척 드레싱 회전 및 feed | 2400/120 rpm, 10 µm/min |
| 냉각 | 20 °C DI수; 실제 L/min 이력 not found |
| 스파크아웃 | 5 s |
| 웨이퍼 연삭 축 기울기 | αW=0.0151°, βW=0.0015° |
| 척 드레싱 각도 A | αC=0.0141°, βC=0.0039° |
| 척 드레싱 각도 B | αC=0.0106°, βC=−0.0015° |
| 척 드레싱 각도 C | αC=0.0073°, βC=−0.0065° |
| 측정 위치 | 20, 40, 60, 80, 100, 120, 140 mm, 각각 중심 기준으로 여러 방향 측정 후 평균 |
| 관측 | Fig. 12의 척/웨이퍼 상면 상대 높이 차를 이용한 두께 산출; Fig. 13(a–c)의 실측점과 계산선 |
| 저자 보고 모형 편차 | 최대 4 µm, 대부분 2 µm 미만 |
| 실제 개별 측정점 표, 정확한 방향별 반복수 및 측정 불확도 | not found |

표 전체 출처: https://journals.sagepub.com/doi/full/10.1177/16878140211050488 (실험 절, Fig. 12–13). 논문의 실험은 링 보존형이고, 7개 반경 × 3조건 = 21개 반경-조건 조합(보고된 위치 개수로 계산한 명목 개수, 원시 표본 수 아님)을 제공한다. 원시 x/y/각도 맵이 아니다.

획득: SAGE HTML의 Fig. 13에서 실측점과 모형선을 따로 내려받고 패널마다 축을 캘리브레이션한다. 저자 논문 페이지에서 그림을 열 수 있다. 라이선스: 해당 기사 권리 절에 CC BY 4.0 명시(https://creativecommons.org/licenses/by/4.0/); 출처와 디지털화 변환을 표시한다. 원시 CSV 및 MATLAB 소스 코드는 not found; 그림 수치 추출은 이번 조사에서 실행하지 않았다.

[계측과 한계] GT2-S5 접촉 변위 센서를 사용했다. 현재 제조사 사양에는 측정 범위 5 mm, 분해능 0.1 µm, 지시 정확도 1 µm(P-P), 하향 접촉력 1 N, 기계 응답 20 Hz가 나와 있다. 해당 정확도의 각주 조건과 설치 온도·위치를 확인해야 한다. 사양 URL: https://www.keyence.com/products/measure/contact-distance-lvdt/gt2/models/gt2-s5/ ; 한국어 https://www.keyence.co.kr/products/sensor/positioning/gt2/models/gt2-s5/ . 논문 실험의 교정 성적서, 지지된 얇은 웨이퍼의 접촉 하중 처짐 및 반복별 확장불확도는 not found. 제조사 분해능이나 P-P 정확도를 실험 전체의 표준불확도 u=0.1 µm로 바꾸어 사용하면 안 된다.

[제안] 논문은 중심 기준 척 표면과 웨이퍼 상면의 높이 차이를 사용하므로 관측 연산을 맞춘다. 동일한 z 양의 방향이 위쪽이라면 다음과 같다.

$$
d(r)=[z_W(r)-z_W(0)]-[z_C(r)-z_C(0)]=h(r)-h(0).
$$

z_W,z_C는 같은 지지 상태에서 얻은 상면 높이 [µm], h는 Si 두께 [µm], r은 반경 [mm]이다. 실험의 축 부호를 확인해 반전할 수 있다. 중심 절대 두께가 없으면 h(0)을 추정하여 정답으로 만들지 않는다. 관측 가능한 것은 d(r) 및 표본 범위 max d−min d [µm]이다. 절대 평균 두께·전체 맵 TTV·링 자체 두께는 이 자료만으로 검증 불가. 출처 및 모델의 측정 원리: 위 Zhu(2021) Fig. 12–13.

특히 이 사례는 기존 일반 S112의 Liu 등(2022) 실험(https://doi.org/10.3390/ma15124230)과 중복되지 않는 다른 가공 경계이다. 일반형 모델을 BGWOR에 자동 전이하지 말고 ring_mask와 wheel_contact_geometry를 명시하고 범위 외 오류로 처리한다. 논문 저자들이 보고한 오차를 우리 모델의 제품 허용 오차로 채택할 수 없다.

### 1.2 고전 웨이퍼 DOE 및 독립 기하 구현 후보

| 자료(저자/연도/학술지) | 접근·크기·위치 | 사용 가능 범위 / 제한 |
|---|---|---|
| Pei, Strasbaugh (2001), International Journal of Machine Tools and Manufacture 41, 659–672, Fine grinding of silicon wafers | https://doi.org/10.1016/S0890-6955(00)00101-2 ; 출판사 공개 색인, Fig. 6은 힘의 반복 변화, Fig. 8은 노즐 위치 실험 배치. 전체 원시 수열 not found; 데이터 라이선스 not found | 숫돌 자생작용, 냉각수 위치/유량을 단순 상수로 두는 가정의 점검. 예시의 반복 정상력 정점 140–180 N은 특정 고속 조건이며 보편 강성/힘 범위 아님 |
| Pei, Strasbaugh (2002), International Journal of Machine Tools and Manufacture 42, 395–404, Fine grinding of silicon wafers: designed experiments | https://doi.org/10.1016/S0890-6955(01)00123-7 ; 3인자 2수준 완전요인 설계(8개 요인 조합, 반복 수와 실제 행수 not found), §2–3; Strasbaugh 7AF, 280 mm #2000 휠. 구독 전문/원시 데이터 재사용 권리 not found | 휠/척 회전과 feed의 교호작용 점검. 응답은 힘, 스핀들 전류, 사이클 시간, Ra, 연삭흔. 완전한 입력 이력이나 절대 두께 맵 not found |
| Sun, Pei, Fisher (2004), International Journal of Machine Tools and Manufacture 44, 707–716, Fine grinding of silicon wafers: a mathematical model for the wafer shape | https://doi.org/10.1016/j.ijmachtools.2004.02.012 ; §3–4 기하식과 파일럿 실험, Fig. 8 기준면. 무료 소스/원시 표/라이선스 not found | 척 연삭 시 축과 웨이퍼 연삭 시 축 설정이 같은 기하 이상조건의 독립 구현 후보; 실제 두께 제어에는 동적 계수가 별도로 필요 |
| Gao, Ren, Kang, Zhang, Li (2024), Surface Technology 53(3), 22–27, 46 | https://www.surface-techj.com/EN/10.16490/j.cnki.issn.1001-3660.2024.03.002 ; 저널 페이지 PDF 2174 KB 제공, 원시 파일/라이선스 not found. 본 조사에서 초록만 확인 | 탄성 grind-polishing wheel의 속도비 5에서 표면 PV 실측 2.12 µm, 예측 2.38 µm. PV와 두께 TTV를 동일시하지 않고 특정 휠의 비교 사례로만 사용 |
| Xin, Sun, Pei (2003), Proceedings LEM21, 303–308, Grinding of 300 mm Silicon Wafers: Finite Element Analysis of Waviness Removal | https://www.jstage.jst.go.jp/article/jsmelem/2003/0/2003_303/_article/-char/en ; 무료 PDF 779 KB, FEM 해석 논문, 모델 파일·원시 실험·라이선스 not found | 두께/파장/soft pad의 경계 민감도 가설. FEM 계산을 새로운 실측 증거로 승격하지 않음 |

모두 신규 탐색 자료이다. 일부는 출판사 초록/섹션 색인까지만 확인했으므로 X 또는 제한 B/D 후보이다. 그림 번호가 확인되지 않은 정량 데이터의 위치는 not found로 둔다. 과거 논문의 해석 코드가 MATLAB에서 작성되었다는 설명만으로 오픈소스라고 분류하지 않는다.

## 2. SSD의 추가 측정 자료: 실제 손상 깊이와 센서 신호를 분리

### 2.1 Yin 등(2022): 공개 저자 PDF의 정량적 관측 모델

Jingfei Yin, Qian Bai, Bi Zhang (2022), *Sensitivity of polarized laser scattering detection to subsurface damage in ground silicon wafers*, Materials Science in Semiconductor Processing 144, 106570. https://doi.org/10.1016/j.mssp.2022.106570 . 저자 기관의 7쪽 여부 등 파일 정확한 바이트/페이지 수는 별도 확인하지 않았으며, 공개 PDF 원문 텍스트는 다음 URL에서 확인했다: https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022120615105283.pdf .

| 공개 데이터 위치 | 관측·입력 | 검증 대상 |
|---|---|---|
| §2, Table 1 (PDF 표기 3쪽) | 초기 575 µm, 지름 200 mm, (100) Si, 50 µm thinning; wheel 2399 rpm, chuck 120 rpm; feed 90/20/10/3 µm/min, mesh #400/#600/#3000/#5000/#20000, spark-out 0/10 s, DI수 | 지정 시험의 조건 목록. feed와 mesh 전체 교차 실험이라고 간주하지 않음; 실제 쌍별 레시피 원시 표 not found |
| Fig. 3–4 (PDF 표기 4쪽) | TEM 사진 및 SSD 깊이 분포; #400 약 10 µm, #600 약 5 µm, #3000/#5000/#20000 1 µm 미만 | 미세 균열과 비정질/전위 손상을 별개 상태로 구분 |
| Fig. 5–7 (PDF 표기 5–6쪽) | #600의 spark-out 유무에 따른 비슷한 SSD 깊이 약 5.5 µm와 Ra 차 약 30%; 두 조건 SSD 11.3 vs 5.5 µm 비교 | SSD와 표면 거칠기의 독립 비교, 센서 응답의 부분 확인 |
| Fig. 8–9 및 §3 | 광학 정규화 신호의 스캔 위치별 변화, SSD-신호 곡선 적합 | 센서 관측 연산, 결함 처리, 계측 보정 |
| §2 | 914 nm laser, 15 mW, 검출기 최소 신호 80 nW, 스폿 약 10 µm | 장치 설정의 재현; 센서 최소 검출 깊이와 불확도 구분 |

모든 수치 출처: 위 논문 PDF의 해당 절/그림, https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022120615105283.pdf . 공개 PDF의 저작권 표시는 Elsevier all rights reserved. 열람 가능하다고 CC BY인 것은 아니다. 공개 원시 배열, 개별 깊이 표 및 전용 코드의 재사용 라이선스: not found. 본 보고서는 저자 설명과 제한적인 수치만 요약하며 전체 그림이나 원시 값을 복제하지 않는다.

[확립/해당 계측] 저자들이 보고한 경험적 센서 곡선은 다음과 같다.

$$
y=1.86(\delta/1\,\mu\mathrm m)^{0.25},\qquad R^2=0.94.
$$

y는 연마된 기준 웨이퍼 광학 신호로 정규화한 무차원 PLS 신호, δ는 SSD 깊이 [µm]. 논문에서 수치 δ를 µm 단위로 입력한 관계를 차원적으로 표기했다. 역변환을 사용할 경우:

$$
\widehat{\delta}=(y/1.86)^4\,\mu\mathrm m.
$$

이는 **깊이를 생성하는 연삭 재료 제거 법칙이 아니라 계측 관측 연산**이다. 기울기 dδ/dy=4y³/(1.86⁴) µm이므로 신호 오차가 역변환에 확대될 수 있다. 작은 오차의 상대 1차 전파는 uδ/δ≈4uy/y (계수 고정 가정). 계수 1.86 및 지수의 공분산·외부 교정 정확도 not found. R²는 사용한 실험 자료에 대한 적합도이지 예측 독립 오차가 아니다. 식과 보고값 출처: https://doi.org/10.1016/j.mssp.2022.106570 ; https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022120615105283.pdf Fig. 9.

[중요한 공개 결함] Fig. 8의 스캔 거리 증가에 따른 공통 신호 감쇠를 저자들은 기계 설치의 기울기 오차로 설명했다. 스폿 크기가 바뀌어 조사 파워 밀도가 변화했기 때문이다. 따라서 원 신호를 반경별 실제 손상 변화라고 그대로 학습하지 않는다. Fig. 6 캡션은 같은 SSD/다른 Ra라고 적힌 반면 본문에는 SSD가 11.3과 5.5 µm로 다르고 Ra가 비슷하다고 설명되어 있다. 실제 사진·축·원시 기록으로 확인하기 전에는 자동 정답화하지 않는다. 이는 공개 자료에 포함된 내부 불일치 및 관측 결함이며, PDF 텍스트에서 확인한 사항이다. https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022120615105283.pdf (Fig. 6, Fig. 8, §3).

[제안] 센서 보정용 모형을 yobs(r)=a(r)ytrue(r)+b(r)+ε(r)로 정의한다. a는 거리별 무차원 감도, b는 무차원 영점, ε는 계측 오차; 별도 표준 시편으로 a,b를 결정해야 한다. SSD≈0.1 µm 최소 검출 깊이는 보고된 검출 한계이지 표준불확도나 정답 정밀도가 아니다. 그 미만은 left-censored로 저장하고 정확히 0으로 바꾸지 않는다. Fig. 4/8의 좌표가 본 엔진의 r 및 결정방향에 대응하는지 그림·저자 원자료로 확인하기 전에는 radial SSD 맵이라고 이름 붙이지 않는다. 반복 수/개별 관측 uncertainty 및 각 반경 원시 SSD 표: not found.

### 2.2 다른 손상 지표를 분리해주는 공개 논문과 보조 파일

| 자료 | 획득, 라이선스와 규모 | 관측 위치 및 검증 한계 |
|---|---|---|
| Chen, De Wolf (2003), Semiconductor Science and Technology 18, 261, Study of damage and stress induced by backgrinding in Si wafers | https://doi.org/10.1088/0268-1242/18/4/311 ; 기관 기록 https://imec-publications.be/entities/publication/2e2ed9ac-2d98-45c9-abb6-39000161fe58 ; 공개 초록, 원시 표/공개 데이터 라이선스 not found | 비정질층 30–80 nm, Raman 추정 다결정층 약 0.5 µm, 하부 변형 결정층을 구별. 응력 및 균열 깊이와 같은 지표로 사용 불가. 그림 위치/불확도 not found |
| Choi, Kim, Noh, Kang, Jung (2024), Materials 17(22), 5529 | https://doi.org/10.3390/ma17225529 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11595813/ ; 공개 기사 색인, 데이터 파일·실험별 raw licence not found. 3개 두께×3가지 thinning 경로의 비교 설계; 실제 반복 수 not found | Table 1 공정, Fig. 2 SEM, Fig. 4 Ra/Rt/Rz, Fig. 5–7 Raman, Fig. 8–9 굽힘. 60/90/120 µm 조건. Fine/poly/polishing과 후속 화학 처리 구분; SSD 절대 µm나 TTV 정답이 아니다 |
| Bian, Cui, Hu, Li, Lin, Lu, Xu (2022), Figshare, DataSheet1_Mueller Matrix Ellipsometric Characterization of Nanoscale Subsurface Damage of 4H-SiC Wafers: From Grinding to CMP | https://doi.org/10.3389/fphy.2021.820637.s001 ; https://frontiersin.figshare.com/articles/dataset/DataSheet1_Mueller_Matrix_Ellipsometric_Characterization_of_Nanoscale_Subsurface_Damage_of_4H-SiC_Wafers_From_Grinding_to_CMP_DOCX/19167341 ; NLM catalog https://datasetcatalog.nlm.nih.gov/dataset?q=0002803377 에 CC BY 4.0 명시. DOCX 보충자료, 파일 크기/행수 not found, Figshare 직접 열람 403 | SiC 손상층 광학 모델과 TEM/XPS 비교의 보조 자료 후보. Si의 계수로 대입 불가, DOCX가 원시 수치 표인지 미확인. 직접 획득/검사 전 X 등급 |

Choi 등(2024)의 Table 1에 따르면 초기 780 µm, 거친 연삭 후 500 µm, 거친 단계 mesh 1000 / 1700 rpm / 0.1–2 µm/s, 정밀 연삭 단계 mesh 5000 / 2500 rpm / 0.2–1 µm/s, poly-grinding의 mesh 8000 조건과 추가 화학 처리 경로가 있다. 원문의 공정 표에 따라 경로를 분리한다. https://www.mdpi.com/1996-1944/17/22/5529 . 숫돌 상태, 유량 이력, SSD의 공간별 원시 깊이 및 Raman 피크 교정 불확도 not found. Raman 파수 [cm⁻¹], FWHM [cm⁻¹], I480/I520 [무차원], 굽힘 파괴 하중 [N 또는 원문 kgf]은 별도 관측이다. 힘을 응력(MPa)으로 변환하려면 단면/지지 거리 및 시험 형상을 명시해야 한다. 논문 표의 힘 단위를 그대로 저장하되 응력으로 바꾸지 않는다.

## 3. 계수의 독립 측정 자료와 적용 가능 범위

### 3.1 결합재·웨이퍼 물성: Yun·Lim(2025)

Joong-Cheul Yun, Dae-Soon Lim (2025), Materials 18(21), 4890, *Experimental Study on the Role of Bond Elasticity and Wafer Toughness in Back Grinding of Single-Crystal Wafers*. https://doi.org/10.3390/ma18214890 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12609232/ ; https://pubmed.ncbi.nlm.nih.gov/41227849/ . 출판사 Table 1, §2, Fig. 5–8 및 Data Availability Statement가 재사용 핵심이다. 4개 소재×5개 결합재 조건 = 20개 명목 물성 조합(실제 유효 실험 행수 및 반복수 not found).

| 물리량 | 논문 공개 수치 | 단위와 해석 |
|---|---|---|
| Si 시편 크기 | 4 inch, 유효 면적 81.07 | cm²; Si (100) |
| Si 탄성률 | 135 ± 15 | GPa, 시편 물성; ±의 통계적 정의/추적 가능한 불확도는 확인 범위에서 not found |
| Si 파괴인성 | 0.63 ± 0.024 | MPa·m^0.5, 압입 기반 소재값 |
| Si Vickers 경도 | 1050 ± 113 | 원문 kg/mm²; 변환하려면 원문 하중 단위와 시험 조건 확인 |
| 5개 휠 결합재 탄성률 | 95.24–131.38 | GPa, Cu-Sn계 결합재에 Co 함량을 조절하여 제작 |
| 전체 연구의 두께 제거율 | 555–1546 | µm/h, 소재/휠 조건을 합친 관측 범위; Si 전용 제거율 아님 |
| 전체 연구의 Ra | 0.486–1.118 | µm, 여러 소재/휠 관측 범위 |

출처: https://www.mdpi.com/1996-1944/18/21/4890 (Table 1, Abstract, §2, Fig. 5–7). 이 값은 해당 시험의 측정 조건이지 웨이퍼 백그라인딩 범용 파라미터 한계가 아니다. Fig. 7은 휠 결합재 탄성률 대 연삭 부하·제거율, Fig. 5는 돌출 높이 대 Ra·잔해 크기, Fig. 8은 SiC 내부 균열 자료이다. 측정한 Si 물성 및 휠 결합재 탄성률을 장비 루프 강성 N/µm로 직접 변환할 수 없다. 그 값은 재료 물성(GPa), 구조 강성은 실제 하중 경로·접촉면·조립 강성에 의존하는 별도의 파라미터다.

논문은 돌출 높이와 결합재 탄성률 및 파괴인성의 경험식(§2 이후)을 적합한다. 개념형(본 보고서의 변수 표기):

$$
h_p=a+b\ln(E_b/E_0)+c\sqrt{K_0/K_{IC}}.
$$

h_p는 돌출 높이 [µm], E_b와 E_0는 결합재 탄성률 [GPa], K_IC와 K_0는 파괴인성 [MPa·m^0.5], a,b,c는 [µm]. 이 식의 정확한 회귀계수 전부와 공분산, 소재별 실측 반복 원시 행은 이번 조사에서 직접 확인하지 못했으므로 not found로 표시한다. 논문은 조건별 평균·분산을 이용한 가중최소제곱과 bootstrap을 설명한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC12609232/ .

[제한/내부 확인 필요] 초록의 SiC 관련 돌출 높이 9.0→1.2 µm 서술은 'raised'라는 증가 표현과 수치 방향이 상충한다. 본문과 Fig. 4–7을 대조하기 전에는 방향성 자동 학습을 금한다. 122.07 GPa 부근의 최적점은 SiC에 관한 결론이지 Si에 적용되는 보편 최적 강성이 아니다. https://pubmed.ncbi.nlm.nih.gov/41227849/ . Data Availability Statement에서 원시 자료는 저자 요청 방식이라고 명시한다. 즉시 다운로드 가능한 원시 자료/소프트웨어/데이터 라이선스 not found. 논문 열람 권리와 데이터 배포 권리는 분리한다.

### 3.2 모델에 넣을 계수와 얻는 방식

아래 식은 기존 S112의 축약 형태를 검증 가능하게 재정의한 제안이다. 반경 구간 i, 시간 k를 둔다. h_i [µm]는 실제 Si 두께, g_i [µm]는 무부하 형상/축 위치로 결정되는 가공 한계 두께, v_i [µm/s]는 실제 제거속도다. 접촉 중 단순화한 컴플라이언스 관계:

$$
F_i=B_i v_i,\quad d_i=C_iF_i,\quad \tau_i=C_iB_i,\quad
v_i=\max(0,(h_i-g_i)/\tau_i).
$$

F_i [N]는 구간에 배분한 유효 정상력, B_i [N·s/µm]는 제거저항, C_i [µm/N]는 유효 컴플라이언스, τ_i [s]. 접촉 없는 경우 v_i=0. 각 구간 힘을 실제 힘으로 해석하려면 접촉 분배 및 상호 결합이 맞는지 확인한다. 하나의 공유 스핀들에 구간별 독립 스프링을 임의 배치해 힘을 중복 계상하지 않는다. 이 모델의 물리 아이디어는 기존 일반 S112와 Hashimoto·Iwashita(2020), Inventions 5(4), 62의 타 연삭 형상 결과(https://doi.org/10.3390/inventions5040062 )에 근거하지만 동일 웨이퍼에서 검증된 수식 세트는 아니다.

g_i가 상수이고 h_i≥g_i인 스파크아웃 동안,

$$
h_i(t+\Delta t)=g_i+(h_i(t)-g_i)\exp(-\Delta t/\tau_i).
$$

g가 선형 하강하고 f≥0 [µm/s], x=h−g≥0라면 접촉 중

$$
x_{k+1}=f\tau+(x_k-f\tau)\exp(-\Delta t/\tau),\quad
g_{k+1}=g_k-f\Delta t,\quad h_{k+1}=g_{k+1}+x_{k+1}.
$$

이는 미분식 dx/dt=f−x/τ의 해(본 보고서 유도). 접촉 시작/해제, lift, 단계 전환에서 내부 시간 스텝을 분리한다. h가 g보다 얇으면 비접촉이고 가상 재료 증가는 허용하지 않는다. 기하 모드와 두께 관측 연산은 Zhu(2021)와 Sun 등(2004)으로 별도 검증한다: https://doi.org/10.1177/16878140211050488 ; https://doi.org/10.1016/j.ijmachtools.2004.02.012 .

| 계수/상태 | 독립 측정과 필요한 입력 | 이번에 얻은 공개 수치와 전이 제한 |
|---|---|---|
| E_b, E_Si, K_IC | 별도 재료 시편 압입/탄성률 시험, 결정면·온도·결합재 기록 | Yun·Lim의 위 수치. 대상 휠이 같은 재료·결합재일 때 초기 가설로만: https://doi.org/10.3390/ma18214890 |
| C=Δz/ΔF [µm/N] 또는 K=1/C [N/µm] | 연삭을 하지 않는 정적 하중 스윕; 척, 테이프, 웨이퍼, 숫돌 및 스핀들 조립 상태를 기록 | 독립 공개 BG 조립체의 대응 시계열·계수 범위 not found; 재료 GPa 값으로 대신하지 않음 |
| B=ΔF/Δv [N·s/µm] | 별도 유효 제거율 v와 정상력 F, 여러 feed·휠 상태에서 회귀; 힘 영점·부하 지연을 따로 측정 | 공개 Si DOE 후보: https://doi.org/10.1016/S0890-6955(01)00123-7 ; 원시 쌍 및 대상 장비 범위 not found |
| τ [s] | feed 중지 후 h−g 또는 힘의 감쇠를 독립 시계열로 추정; ln[(h−g)/(h0−g)] 대 t의 기울기 −1/τ | Yin(2022) 0/10 s와 Zhu(2021) 5 s는 유지시간일 뿐 τ가 아니다. 실제 h(t),F(t) 원시 로그·장비 공통 τ not found |
| 휠 마모 W [µm] / 연삭비 G=V_Si/V_wheel [무차원] | 가공 전후 숫돌 부피/형상, 누적 가공 부피, 드레싱/교체 이력 | Pei(2001) 반복 힘 변화는 상태의 필요성을 지지하나 W(t) 원시 자료 not found: https://doi.org/10.1016/S0890-6955(00)00101-2 |
| 냉각수 효과 q,T | 노즐 위치, 실제 유량·온도, 열 변위와 힘을 따로 수집 | 동일 휠·feed·지지 조건에서 독립 q→C,B,열 오프셋 계수 범위 not found; https://doi.org/10.1016/S0890-6955(00)00101-2 |

최종 두께 데이터 하나만으로 C와 B를 동시에 식별할 수 없다. 단순 모델에서 τ=C B이므로 C를 λ배, B를 1/λ배 바꿔도 동일 h(t)를 얻는다(수식에서 직접 유도). 따라서 독립 C 시험과 실제 힘 자료가 필수다. 전체 원판에 동일한 단순 식이 실패할 수 있는 경우: 링 보존/부분 접촉, 방위각 불균일, 휠 로딩/드레싱 전환, 열 변형, 테이프/척 지지 변화, 재료 파괴 모드 변화, 엔코더/두께계가 다른 물리량을 보고하는 경우. 각각의 보편 수치 실패 임계점은 not found. 근거 사례: https://doi.org/10.1177/16878140211050488 ; https://doi.org/10.1016/S0890-6955(00)00101-2 ; https://doi.org/10.1016/j.mssp.2022.106570 ; https://doi.org/10.3390/ma18214890 . 실제 운용 범위는 우리 장비의 교정 시험 envelope로 정의한다.

## 4. 실제 다운로드 가능한 데이터와 경진대회: 간접 대조군

### 4.1 자료 목록 및 적합성

| ID / 작성자, 연도, 배포처 | 획득 및 규모 | 라이선스/결함 | 무엇을 검증할 수 있고 무엇은 불가능한가 |
|---|---|---|---|
| DATA-C01 Pentakota, Bianchi, Leonesio, Papananias, 2026, Zenodo, Experimental Centreless Grinding Dataset | v1 https://zenodo.org/records/18632870 : 총 305.2 MB. NC 데이터/가공물 계측 ZIP 304.4 MB, 파라미터 xlsx 30.1 kB, 보조 ZIP 770.4 kB. 파일명으로 개별 실험을 매칭. Mitutoyo RT2200 계측. | 공개 레코드이지만 Rights 항목의 구체적 라이선스 문자열은 조회 결과에서 not found. v2 https://zenodo.org/records/19389542 에 오류 수정 보조 ZIP 539.4 kB만 별도 게시; 반드시 v1과 v2 관계 및 수정 내용 확인. 행수·실험수·불확도 not found. | 실제 NC 시계열→가공 후 형상 관측 매칭, 실험 단위 train/test, 데이터 품질 점검. 센터리스 가공의 원형도/치수 관측이며 Si 두께·SSD·휠/척 물리 계수 아님 |
| DATA-D01 Marco Leonesio, 2024, Zenodo, Centerless grinding dataset | https://zenodo.org/records/13838987 : 448.3 kB, Centerless_DataSet.xlsx 340.6 kB, Readme.pdf 107.7 kB | HiFi 모델 생성 합성값. 라이선스/행수 not found. | 저차 모델과 고차 모델의 소프트웨어 비교, 입력·출력 메타데이터. 실제 공정 검증으로 승격 불가 |
| DATA-C02 Patel, Goyal, Pabla, 2018, Dryad / Royal Society Open Science | https://doi.org/10.5061/dryad.pr7kk52 ; https://doi.org/10.1098/rsos.171906 ; https://datadryad.org/dataset/doi%3A10.5061/dryad.pr7kk52 : 68.48 KB, DOCX 5개(기계 사양, Ra 계측기 사양, 원통/평면 연삭 Taguchi L32 표 각 1개, 시편 정보) | 실제 EN8 강 연삭. 구체 데이터 라이선스 이번 조회에서 not found; 파일 내부는 미검사. 원시 반복값의 유무 not found. | 실험계획표 import, 소재/휠 grade/속도/깊이/feed의 입력 계약, Ra 분석. Si 제거/두께/SSD 불가 |
| DATA-C03 산업 원통 plunge grinding, 2026, Data in Brief 논문 및 GitHub/Zenodo | https://pmc.ncbi.nlm.nih.gov/articles/PMC13068645/ ; https://github.com/Matheuscp98/Grinding ; https://doi.org/10.5281/zenodo.18602410 . 30개 RSM 실험×4개 잡음 조합(명목 120 조합). 휠 인피드, 드레싱 속도/깊이, 원주속도, 척 형태, 링 위치. 전체 저자명·파일 크기 not found. | Zenodo 직접 요청은 실패. GitHub 저장소 설명과 논문 색인에서 확인, 데이터 라이선스 및 반복수 not found. | 요인·잡음 분리, 강건 공정 모형의 평가 패턴. 마르텐사이트 회주철 피스톤 링이므로 웨이퍼 TTV/SSD 및 Si 계수와 다름 |
| DATA-C04 Kevin Dunn 제공, 2011(2018 갱신), OpenMV | https://www.openmv.net/info/silicon-wafer-thickness ; CSV https://www.openmv.net/file/silicon-wafer-thickness.csv : 184개 배치×9개 위치 | 사이트 usage restrictions None 명시; 원 산업 출처 미상, 비밀 유지를 위해 중심화/스케일 변환. 정확한 공간좌표 및 물리 단위 not found. | 9점 배열, 이상치, missing mask, 행별 범위 계산 파이프라인 시험. CVD 후 자료이며 Si 자체 백그라인딩/µm TTV의 검증 자료가 아님 |
| DATA-C05 PHM Society 2016, CMP Data Challenge | https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; 공식 페이지에 training/test/validation 및 정답 링크. 25개 시계열 컬럼, wafer ID+stage별 평균 제거율 라벨. 전체 ZIP 바이트 및 직접 다운로드 성공 여부 not found | 대회 종료, 검증 정답 공개; 명시 데이터 라이선스 not found. 실제 raw 파일은 미다운로드. CMP이지 backgrinding 아님. | 시간-웨이퍼 키 join, 수명/소모재 상태 추적, 학습-테스트-검증 분리, rate 예측. 위치별 두께/SSD/연삭 저항값 검증 불가 |

위 파일 크기는 각 원 출처가 표시한 다운로드 메타데이터이다. 실제 파일의 무결성 확인·전처리·실험 실행이 끝났다는 의미가 아니다. DATA-C03의 실험 조합 수는 저장소 설명의 30×4를 계산한 값이며 중복/결측이 제거된 표본 수는 아니다. 타 공정 자료를 메인 라이브러리에 넣을 때 type=analogue 또는 synthetic으로 고정한다.

### 4.2 PHM 2016 공식 대회에서 배울 수 있는 점

대회 주관은 PHM Society(2016), challenge chairs Nicholas Propes와 Justinian Rosca이다. 공개 과제는 CMP 도구의 소모성 pad/dresser 상태가 달라질 때 평균 재료 제거율을 예측하는 것이다. 25개 필드의 시간열과 wafer ID, stage로 연결되는 결과 라벨이 있고 최종 평가에서 MSE 정확도 90%, 물리 기반 모델링 10%를 반영했다. test와 별개로 마지막 validation 자료를 1회 평가했으며 이후 정답도 공개했다. 출처: 위 공식 대회 페이지의 Data Description, Scoring, Validation Test Data.

공식 설명은 두께 전후 측정으로 평균 제거율을 정의한다. 우리 엔진의 단위 계약 예:

$$
\bar v_j=(\bar h_{j,0}-\bar h_{j,1})/T_j,\quad
\mathrm{MSE}=\frac{1}{N}\sum_{j=1}^N(\hat{\bar v}_j-\bar v_j)^2.
$$

j는 wafer-stage 조합, N은 평가한 유효 조합 수, h는 두께 [µm], T는 지정 공정 구간 [s], 따라서 이 정의에서 v는 µm/s, MSE는 (µm/s)². 대회 라벨의 실제 단위가 확인되지 않았으면 원문 데이터 단위를 보존하고 자동 변환하지 않는다. 위 식은 공정 데이터 표준화 제안이며 대회 공식 정규화 최종 점수를 복제한 것이 아니다.

공개 미러의 스키마 예: https://github.com/akangel0307/PHM-Data-Challenge/blob/master/data/2016%20PHM%20Data%20Challenge/2016%20PHM%20DATA%20CHALLENGE%20CMP%20VALIDATION%20DATA%20SET/validation/CMP-validation-000.csv (1,814행 표시, 헤더 포함, 379 KB, 미러 자체 라이선스 not found). 공식 사이트와 구별하고, 데이터의 최초 배포 조건을 확인한다. 공개되어 있다는 이유만으로 GitHub 미러를 라이선스 확정 자료로 삼지 않는다.

[공개 결함 보고 후보] *Temporal probabilistic soft sensing and constrained Bayesian recipe screening for semiconductor CMP processes* (2026, 출판사 기록 https://doi.org/10.1080/21642583.2026.2753948 ; 이 조사에서 전체 저자·학술지명 확인 not found)에서 training mirror 672,744 센서 레코드/1,981 라벨 조합에 대해 1,819 완전 중복행과 4개 비정상적으로 큰 제거율 라벨을 보고한다. 4개 이상치의 원인은 데이터에서 확정되지 않았다고 기술한다. 이는 제3자의 감사 결과이며 우리 쪽에서 파일을 재계산한 수치는 아니다. 처리 전후 행수, 원래 라벨, 이유와 권한을 기록하고 사전 정의된 규칙 없이 이상치를 삭제하지 않는다.

이 대회를 backgrinding 벤치마크라고 명명하지 않는다. 화학·기계 연마 공정에는 pad, slurry, 접촉 조건이 별개이며, 실제 숫돌 연삭의 기하/컴플라이언스/SSD를 보정할 수 없다. 가져올 것은 자료 분할·시간 로그와 결과 분리·소모재 상태 관리 방식이다. 대상 공정 전용 공개 대회: not found.

## 5. 공개 소프트웨어와 벤치마크 재현 도구

| 도구 | 획득 / 라이선스 / 크기 | 역할 및 알려진 제한 |
|---|---|---|
| Ankit Rohatgi, WebPlotDigitizer | https://github.com/automeris-io/WebPlotDigitizer ; https://github.com/automeris-io/WebPlotDigitizer/blob/master/LICENSE ; https://automeris.io/docs/ . frontend AGPL-3.0, 전체 빌드 크기 not found. README에 Docker compose 및 npm build/test 절차 | 논문 그림 좌표 추출. AI Assist/cloud backend는 비공개 코드. 픽셀·축·색·겹친 점 추출 오차가 추가됨. 버전을 고정하고 원 그림의 권리 확인. 그림을 원시 데이터로 명명하지 않음 |
| Gwyddion | https://gwyddion.net/ ; https://gwyddion.net/download.php ; https://gwyddion.net/documentation/user-guide-en/licensing.html . GPL, stable 2.71 source xz 5.31 MB/gzip 9.18 MB(배포 페이지 표시). 예시 chip.gsf 352 kB, chip.gwy 703 kB, samples.gwy 4.5 MB | 높이맵 및 프로파일 처리, 파일 import 회귀 테스트. 예시 데이터의 개별 재배포 권리는 not found. 단면 높이/AFM 조도는 두께가 아니다. leveling/filter가 중심-외주 기울기·TTV를 인위 제거하지 않도록 원본과 처리본 분리 |
| SciPy 개발팀, SciPy | https://projects.scipy.org/scipylib/faq.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html . BSD 라이선스, 설치 wheel 크기는 플랫폼/버전에 따라 다르므로 이번 조사에서 not found | 연속 ODE 기준해, event, bounds, residual/Jacobian 기반 추정. 국소 최소값과 식별 불가능성을 숨기지 말 것. 공개 Si 전용 모델/계수는 제공하지 않음 |
| Zhu 등(2021)의 MATLAB 계산 및 Sun 등(2004)의 기하 모형 | https://doi.org/10.1177/16878140211050488 ; https://doi.org/10.1016/j.ijmachtools.2004.02.012 . 논문 모델 수식은 확인 가능, 실행 소스/테스트 데이터/라이선스/코드 크기 not found | 독립적으로 수식을 구현해 결과 비교하는 후보. 오픈소스 재현 패키지로 판정하지 않음 |

도구는 코드 검증에만 사용한다. 외부 프로그램 자체가 실측 정확도의 보증이 아니다. 폐쇄망 또는 라이선스가 중요한 프로젝트에서는 AGPL/GPL 도구를 무조건 엔진 코어로 복사하지 말고 독립 실행과 교환 파일을 우선하고, 배포 형태에 따른 라이선스 검토를 한다. BSD 솔버는 별도 참조 구현의 후보이다. 이는 라이선스 법률 판단이 아닌 구현 권고다.

### 5.1 그림 디지털화의 재현 계약

[제안] B급 그림 확보 절차:
1. 원 출처 DOI, 그림 번호·패널, 원 이미지 URL, 라이선스, 접근일, 바이트 해시를 저장한다. 제3자 그림은 원저작권 확인.
2. x축/r [mm], y축/h 또는 d [µm]의 눈금 좌표 및 축 방향(선형·로그)을 지정한다. 색상 및 마커의 실측/계산/오차막대 구분, 축에 보이지 않는 데이터를 보간해 관측값으로 채우지 않는다.
3. 서로 다른 두 사람이 독립 추출한다. 원 좌표와 반올림 전 값, 제외 점, 축 스케일 및 오차를 함께 보관한다. 도구 권고 근거: https://github.com/automeris-io/WebPlotDigitizer .
4. 같은 반경의 각 방향 평균을 다시 계산할 원시 표본이 없다면 논문 평균을 관측량으로만 사용한다.
5. 원시 수치 데이터가 확보되면 그림 디지털화본과 별도의 dataset_id를 부여한다.

픽셀 간격 p_y [µm/pixel]의 1픽셀 정량화가 균등분포라는 가정 하에 u_pix=p_y/√12 [µm]. 이것은 최소 정량화 모델이며 실제 그림 읽기 오차에는 두꺼운 마커·축 캘리브레이션·왜곡 및 판독자 차이를 포함한다. 두 번의 독립 판독 차이를 통해 u_extract를 별도 추정한다. JCGM 100 원리: https://www.iso.org/sites/JCGM/GUM-introduction.htm . 이번 조사에서 실제 그림 좌표/픽셀 오차 계산은 실시하지 않았으므로 모두 not found로 둔다.

## 6. (a) 실제 측정 입력 데이터 계약: 원자료가 부족한 부분을 정확하게 정의

장비의 레시피 명령과 실제 측정 신호를 분리한다. 형상 검증 시작 전의 지지면과 초기 두께, 스파크아웃 종료 후의 관측 상태를 기록한다. 문헌상 직접 계측 후보는 Zhu(2021)의 척/웨이퍼 위치별 높이 측정, Pei(2001/2002)의 숫돌/회전/feed/냉각/힘 DOE, Yin(2022)의 손상 측정이다. https://doi.org/10.1177/16878140211050488 ; https://doi.org/10.1016/S0890-6955(00)00101-2 ; https://doi.org/10.1016/S0890-6955(01)00123-7 ; https://doi.org/10.1016/j.mssp.2022.106570 .

| 파일(제안, 이번에 생성하지 않음) | 필수 컬럼 및 측정 단위 | 측정·검증 |
|---|---|---|
| run_manifest.json | run_id, wafer_id, lot_id, tool_id, wheel_id, tape_id, stage, Si orientation, radius_mm, wheel_radius_mm, geometry_mode, calibration_id, uncertainty_id, licence | 레시피와 외부 증거 버전 고정. 링 보존/일반형, 전면 지지 상태 구분 |
| input_history.csv | t_s, z_command_um, z_encoder_um, wheel_rpm, chuck_rpm_signed, coolant_L_min, coolant_C, vacuum, contact_flag, stage | 엔코더/회전계/교정 유량계/온도계. f=(z_enc,k+1−z_enc,k)/Δt [µm/s], 방향 보존. RPM이 아니라 rad/s 입력이면 ω=2πn/60 |
| wheel_state.csv | wheel_id, time_s, dressing_id, mesh, grit_size_distribution, bond, E_b_GPa, cumulative_removed_mm3, wheel_axial_wear_um, runout_um | 숫돌 ID와 이력, 독립 실제 마모/형상 계측, 새 휠과 드레싱 후 상태를 재설정 |
| mechanical_calibration.csv | load_N, deflection_um, location, support, temperature_C, calibration_id, repeat_id | 가공 이외 별도 하중 시험 및 제거저항 시험. 같은 최종 두께로 모든 계수를 동시에 적합하지 않음 |
| output_history.csv | t_s, measured_normal_force_N, tangential_force_N, idle_corrected_power_W, inline_thickness_um | 결과로 분리. 동력이나 전류에서 힘을 추정할 때 독립 교정 필수 |
| thickness_map.csv | wafer_id, pre_or_post, r_mm, theta_rad, h_um, support_state, temperature_C, gauge_id, u_um, repeat_id, valid | 전후 동일 노치 기준, Si 두께와 표면 높이 분리. 센서·표면 상태/엣지 제외, 기준면, 좌표 마스크 기록 |
| damage_map.csv | wafer_id, r_mm, theta_rad, orientation, measurement_type, depth_um, detection_limit_um, censored, raw_signal, u_um, repeat_id | 파괴 단면/TEM 및 PLS, 비정질·균열·전위·Raman 구분. PLS 보정 독립 시험 |
| references.json | URL, DOI, file_name, sha256, figure, evidence_grade, license, known_issue, transform, original_unit | 라이선스와 계측 정보 공백은 not found, 합성/그림 추출/원시 실험 분리 |

보존 및 단위 처리(제안):

$$
A_i=\pi(r_i^2-r_{i-1}^2)\ [\mathrm{mm}^2],\quad
\Delta V_{\rm Si}=10^{-3}\sum_i A_i(h_{i,k}-h_{i,k+1})\ [\mathrm{mm}^3],
\quad V_{\rm water}=\sum_k q_k\Delta t_k/60\ [\mathrm L].
$$

h [µm], r [mm], Δt [s], q [L/min]. 실제 비접촉 때 제거량=0. 링/부분 접촉에서는 해당 영역의 면적만 사용하고, 공정 종료 전후의 좌표 및 마스크를 일치시킨다. 단위 환산과 면적 적분의 수학식이다. 링 경계의 실험 근거: https://doi.org/10.1177/16878140211050488 . 냉각 조건의 독립성: https://doi.org/10.1016/S0890-6955(00)00101-2 .

표준 참조는 일반 S112의 SEMI MF1530/MF533를 유지하되 적용범위와 최신 유료 전문을 확인하지 않은 항목은 not found. https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers . 이 표준은 원시 검증 데이터 다운로드 제공처가 아니다.

## 7. (e) 독립 홀드아웃 및 수치 벤치마크 실행 설계

### 7.1 S112-D0: 정답이 해석적으로 정해진 합성 벤치마크

제안한 지배식의 자체 코드 검증용이며 실측 시험이 아니다. 시각 s, h,g [µm], τ [s]로 설정한다.

| 케이스 | 입력/기준 출력 | 비교 규칙 |
|---|---|---|
| D0-1 스파크아웃 | h0=102, g=100, τ=2, 유지 4 s. 정답 h=100+2exp(−2)≈100.270670566 | µm 절대 수치 오차; 예시 수치 허용 10⁻⁶ µm는 산술 테스트에만 적용 |
| D0-2 일정 feed | h0=g0=110, f=0.5 µm/s, τ=2, 8 s. g=106, x=1−exp(−4), h=107−exp(−4)≈106.981684361 | 큰 틱에서 정확해/이벤트 분할, 미세 스텝 해와 비교 |
| D0-3 두 구간 면적 | 반경 경계 0, 10, 20 mm; 두 구간 각각 2,1 µm 제거 | ΔV=10⁻³π(100×2+300×1)=0.5π mm³. 등 가중 평균을 잘못 쓰지 않음 |
| D0-4 비접촉 및 리프트 | h0=100, g=101 또는 lift_flag=true | 제거 0, h 불변; h 증가 금지 |
| D0-5 스냅샷 | D0-2를 3 s 실행 후 복원하여 8 s까지; 같은 입력/계수/접촉 상태 사용 | 연속 실행과 동일 결과, 버전 및 float 허용 오차를 명시 |

수치와 정답은 위 수식에서 유도한 연구 설계값이다. 별도의 ODE 참조 구현을 SciPy solve_ivp로 작성하고 실제 비교 결과와 버전·적분 옵션을 저장할 수 있다. https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html . 이번에 실행한 실제 테스트는 없음.

### 7.2 S112-D1: 공개 형상 데이터의 제한된 홀드아웃 재현

Zhu(2021) Fig. 13(a,b)를 훈련/설정 검토용으로 선택하고 Fig. 13(c)를 신규 분석자의 보류 정답으로 삼는다. 본 보고서 작성자는 문헌의 요약 오차와 조건을 이미 열람했으므로 진정한 미지 실험이 아니라 **공개 분할 재현**이다. 별도 담당자가 (c) 실측점을 숨기고 모델 담당자에게 입력만 전달해야 한다.

- 입력: §1.1의 300 mm (100) Si, GP300 링 보존 기하, 웨이퍼 wheel/chuck 2400/120 rpm, 20 µm/min, 20 °C DI수, 공칭 제거 깊이 100 µm, spark-out 5 s, αW=0.0151°/βW=0.0015°, c 조건 αC=0.0073°/βC=−0.0065°. 실제 encoder/time series, 초기 절대 맵, 유량 L/min, 자세별 강성 not found. 100 µm를 명령 이송으로 간주한 일정 feed 가상 이력의 길이는 300 s이지만 이는 추정이며 실험 실제 시간이 아니다.
- 예측: r=20,40,60,80,100,120,140 mm의 중심 대비 상대 두께 d(r) [µm], 표본 범위 [µm]. 원문 Figure 13(c)의 y축과 관측 연산을 확인한 뒤 평가한다. 절대 h, full TTV, spark-out transient, SSD는 승인하지 않는다.
- 오차: MAE/RMSE/최대절대오차 [µm] 및 표본 범위 차 [µm], 계획 분모 7점, 실제 유효점 수 별도 보고. 비교 시뮬레이션 선을 정답으로 선택하지 않는다.
- 허용 오차: 논문 그림의 저자 보고 오차 4 µm는 우리 계약의 허용치가 아니다. 그림 판독 오차, GT2-S5 실제 실험 불확도, 우리 사용처의 형상 허용치를 독립적으로 확정한 뒤 정한다. 본 사례의 계측 전체 u가 not found이므로 현재 합격 기준 확정 및 합격 판정 보류. 출처: https://doi.org/10.1177/16878140211050488 ; https://www.keyence.com/products/measure/contact-distance-lvdt/gt2/models/gt2-s5/ .

### 7.3 S112-D2: 신규 실험의 실제 홀드아웃 (실험 미수행)

[제안] 기존 S112의 일반형 실험과 달리 공개 계측 논문에서 보고한 명목 조건의 일부를 선택하고, 새로운 웨이퍼 ID를 이용한 실험을 설계한다. Yin(2022)의 200 mm, (100), #600/#3000 등의 구분과 속도조건, Zhu(2021)의 실제 입력 및 상대 높이 측정 방식을 참고한다. 다만 여기서의 명목 입력은 논문과 동일한 실험 결과를 주장하는 것이 아니다. https://doi.org/10.1016/j.mssp.2022.106570 ; https://doi.org/10.1177/16878140211050488 .

검증은 안전하고 장비에서 승인된 레시피 범위 내에서만 실제 실행한다. 다음 수치는 테스트 설계 예이며 안전 운전 권고나 장비 제조사 사양이 아니다.

| 구간 | 명목 입력 이력(제안) | 실제 입력 파일 |
|---|---|---|
| 접촉 전 | Si 200 mm (100), 초기 약 120 µm로 준비하되 실제 h0 맵 계측; 일반형 전면 보호/척 지지, #3000 휠; 기준 온도 및 영부하 설정 | 초기 절대 두께 맵, chuck/테이프 형상, 실제 접촉 영점, 휠/지지 상태 |
| 0≤t<60 s | 명목 feed 20 µm/min=1/3 µm/s, 2399/120 rpm, DI수 20 °C 및 사전 교정 q0 | 엔코더, 두 회전 속도 및 signed direction, q(t) [L/min], T(t) [°C], 접촉 상태 |
| 60≤t<70 s | feed 0, 회전·냉각 유지, 10 s spark-out | 실제 시간 경계/정상력/인라인 두께 |
| t≥70 s | 제조사 승인 안전 리프트, 정지·세정·건조, 지정 지지/테이프 상태에서 계측 | 리프트/냉각 종료 이력, 최종 절대 두께 맵, SSD 위치/손상 유형 |

총 명목 인피드 20 µm이며 초기 두께 약 120 µm 대비 목표 100 µm이지만 실제 제거를 20 µm로 강제하지 않는다. 실제 냉각 유량 q0, wheel radius, tape/chuck 사양, 자세 및 계수 값은 실험 전 승인된 값으로 입력하고, 이번 조사에서는 not found(대상 장비 자료 미제공). 과거 연구의 두께/재질이 달라 전이를 자동 승인하지 않는다.

교정 데이터: 다른 웨이퍼 ID에서 실제 힘-변위 C 시험, force/removal-rate B 시험, 다양한 승인된 feed·spark-out 길이와 마모/유량 조건. C와 B는 별도 시험으로 확인하고 τ는 별도 감쇠에서 교차검증. 신규 lot 또는 시간 블록을 홀드아웃으로 정한다. 같은 웨이퍼의 다른 반경/틱을 무작위로 train/test로 나누지 않는다. 실제 장비/제품 승인에 필요한 반복 수는 not found; 목표 통계 위험 및 독립 실험의 반복성에 따라 사전에 산정한다.

검증 담당자가 최종 h 및 SSD와 힘 이력을 보류하고 모델 담당자는 외부 입력(z_encoder, rpm, coolant 등)만 받는다. 실제 두께계로 폐루프 제어된 레시피라면 z_encoder 자체에 두께 정보가 간접 포함될 수 있으므로 예측 범위를 '조건부 실제 이력 재현'과 '명령 기반 사전 예측'으로 나눈다. 결과가 포함된 피드백을 모델에게 입력하여 독립 예측이라고 부르지 않는다.

### 7.4 지표, 계측 불확도 및 사전 판정 계약

유효 측정점 집합 Ω, 그 크기 N, 예측 hhat_j, 관측 hobs_j [µm], e_j=hhat_j−hobs_j:

$$
\mathrm{RMSE}_h=\sqrt{\frac{1}{N}\sum_{j\in\Omega} e_j^2},\quad
\mathrm{MAE}_h=\frac{1}{N}\sum_{j\in\Omega}|e_j|,\quad
E_{\max}=\max_{j\in\Omega}|e_j| .
$$

$$
\mathrm{TTV}_\Omega=\max_{j\in\Omega}h_j-\min_{j\in\Omega}h_j,\qquad
E_{\rm TTV}=|\widehat{\mathrm{TTV}}_\Omega-\mathrm{TTV}^{\rm obs}_\Omega|,\qquad
\bar h_A=\frac{\sum_i A_i h_i}{\sum_i A_i}.
$$

모든 두께 오차 단위 µm, A_i [mm²], h_A 분모는 유효 구간 면적의 합이다. 전체 맵과 반경 평균의 TTV는 이름을 달리한다. SSD RMSE는 동일 손상 정의/좌표의 깊이 [µm], 분모는 유효 SSD 표본 수로 따로 계산한다. censoring된 깊이는 0으로 채우지 않는다. 정상력 RMSE는 동일 시간 표본 분모의 N 단위이다. 제품별 엣지 제외 및 측정 상태를 미리 고정. 표준 범위: https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers ; SSD 관측 근거 https://doi.org/10.1016/j.mssp.2022.106570 .

동일 위치에서 차이 d=z_W−z_C를 계측하는 경우, 불확도는 독립이라고 단정하지 않는다.

$$
u_d^2=u_W^2+u_C^2-2\,\mathrm{cov}(z_W,z_C).
$$

중심값까지 차감한 상대 두께는 네 개 관측의 전체 공분산 행렬 Σ를 이용하여 u²=aᵀΣa로 계산한다. a는 각 관측의 ±1 계수 벡터. TTV는 max/min 위치가 바뀔 수 있으므로 동일 오차 공분산을 샘플링하는 방식 등으로 uncertainty를 평가한다. 독립 예측 수치 오차, 관측 u, 그림 추출 u의 관계도 명시한다. 근거: JCGM 100:2008, https://www.iso.org/sites/JCGM/GUM-introduction.htm .

[제안] 합격 문턱은 결과를 보기 전에 정한다. 사용자가 제품별 요구를 제공하지 않았으므로 아래 수치는 계약 예시일 뿐이다. 예를 들어 모델 오차 예산 E_allow를 평균 두께 0.5 µm, full-map TTV 0.3 µm, 점 최대오차 0.75 µm로 배정할 수 있으나, 제품 규격과 공정 사용 목적 및 실제 계측 능력이 뒷받침할 때만 적용한다. 현재는 수치 예시를 승인 기준으로 등록하지 않는다. 각각의 차이에 대해 합성 확장불확도 U_diff [µm]와 포함 확률/산출 방식을 명시한다.

$$
E+U_{\rm diff}\le E_{\rm allow}\ \Rightarrow\ \text{pass};\quad
E-U_{\rm diff}>E_{\rm allow}\ \Rightarrow\ \text{fail}.
$$

그 사이 및 입력/불확도 부족은 indeterminate. 사용처가 허용하는 거짓 합격 위험에 맞춰 guard band를 사전 확정한다. 기준: JCGM 106:2012, https://www.bipm.org/en/doi/10.59161/JCGM106-2012 . 제품 합격과 모델 검증 합격은 별도. SSD의 깊이 종류/허용값이 지정되지 않았다면 SSD 승인 not found.

### 7.5 패키지 및 판정 이력(제안)

데이터 수집 후 생성할 독립 패키지 구조(이 보고서에는 설계만 기록):
- manifest.json: 공개/사내, raw/digitized/synthetic, source URL, DOI, 파일 해시, 라이선스, 소재/장비/경계 모드, known issues.
- input_history.csv, initial_map.csv, geometry.json, wheel_state.csv, independent_coefficients.csv.
- truth_final_map.csv, truth_damage.csv, truth_force.csv(홀드아웃 담당자가 보관).
- split.json: wafer/lot/machine/time 단위 그룹, 공개 자료 열람 범위.
- model_version.json: 엔진 commit, solver 버전/단위, 상태 초기화 및 event split.
- judging_contract.json: 관측 연산, mask, 오류 분모, tolerance, uncertainty, 사전 확정 날짜/해시.
- predictions.csv + sha256, result.json, residual plots, known_issues.md.

재현 절차: 원자료와 수정본을 분리하고 직접 다운로드 바이트와 SHA-256 기록, 컬럼 단위 변환·누락 행수 감사, 실험 블록 분할, 고정 모델로 예측/저장 후 정답 공개, 판정, 실패 원인 기록, 다른 홀드아웃에서 다음 모델 평가. 이 패턴의 외부 사례: PHM 2016 공식 분리 검증 https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; 수정 자료의 버전 예 https://zenodo.org/records/19389542 ; 불확도 계약 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

## 8. 조사 한계, 최종 판정 및 라이브러리 채택 범위

| 필요한 증거 | 조사 결과 | 권고 |
|---|---|---|
| Si 실제 반경별 최종 두께 | 신규 Zhu(2021) Fig. 13, 기존 Liu(2022) Fig. 16–17 | B급, 디지털화 후 독립 형상 부분 재현 |
| radial SSD/광학 신호 | Yin(2022) Fig. 3–4, 8–9; Fig. 8 장치 감쇠; Fig. 6 캡션-본문 불일치 | B급, 관측기 교정과 깊이 생성 모델 분리. 각도 및 반경 좌표 원자료 not found |
| 독립 휠/소재 물성 | Yun·Lim(2025) Table 1 및 결합재 시험 | B급 물성, 원시 자료 요청 필요, 시스템 강성 전이 금지 |
| 실제 feed/회전/유량/힘의 전 구간 로그 + 전후 절대 두께/SSD | not found | 신규 대상 장비 계측으로 확보 |
| 공정 전체의 공개 오픈소스 재현 코드 및 정답 | not found | 해석해·공개 기하 수식의 독립 구현, 수치 검증만 먼저 |
| Si 백그라인딩 전용 공개 경진대회 | not found | CMP PHM 분할 및 평가 방식을 참고하되 C급 |
| 모든 계수의 보편 operating window 및 독립 uncertainty | not found | 소재·장비·휠·지지 모드별 실험 범위와 불확도 등록 전 탐색적 사용만 |

출처: https://doi.org/10.1177/16878140211050488 ; https://doi.org/10.3390/ma15124230 ; https://doi.org/10.1016/j.mssp.2022.106570 ; https://doi.org/10.3390/ma18214890 ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ .

최종 판정: **공개 자료를 이용한 관측 및 기하·수치 검증 설계는 채택 권고, 대상 장비의 독립 물리 정확도 승인은 보류.** 신규 공개 문헌은 확보했지만 원시 파일을 전부 다운로드·검증하거나 그림을 디지털화하거나 시뮬레이터를 실행하지 않았다. 라이선스가 확인되지 않은 자료, 접근 차단된 페이지, 전이 불가능한 공정 및 확인하지 못한 수치를 표시했다. 기존 일반 조사와의 중복은 모델과 계측 계약의 연결에 필요한 최소 범위로 한정했다. 소스 파일을 직접 배포할 권리가 불명확하면 URL·수치 출처·획득 절차만 등록한다.

## 9. 이 시각이 우리 사례에 바꾸는 것 → 근거 URL (최종 권고표)

| ID | 우리 모델/연구 라이브러리 변경 권고 | 직접 근거 URL |
|---|---|---|
| S112-D-R01 | 일반형과 외주 링 보존형 geometry_mode 및 mask를 분리하고 상대 반경 두께 검증 패널을 추가 | https://doi.org/10.1177/16878140211050488 ; https://doi.org/10.1016/j.ijmachtools.2004.02.012 |
| S112-D-R02 | 논문 그림에서 정답을 추출할 경우 raw가 아닌 digitized, 그림/패널/권리/판독 불확도 기록 | https://github.com/automeris-io/WebPlotDigitizer ; https://www.iso.org/sites/JCGM/GUM-introduction.htm |
| S112-D-R03 | GT2-S5의 사양과 실제 실험 uncertainty를 분리, 절대 TTV 대신 대응 상대 높이 검증 | https://www.keyence.com/products/measure/contact-distance-lvdt/gt2/models/gt2-s5/ ; https://doi.org/10.1177/16878140211050488 |
| S112-D-R04 | SSD와 Ra/Raman/PLS/균열 깊이를 별도 저장하고 스캔 감쇠 및 캡션 오류를 데이터 결함으로 관리 | https://doi.org/10.1016/j.mssp.2022.106570 ; https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022120615105283.pdf ; https://doi.org/10.3390/ma17225529 |
| S112-D-R05 | 결합재 물성 E_b와 장비 컴플라이언스 C를 구별하고 C/B/τ는 독립 실험으로 계수화 | https://doi.org/10.3390/ma18214890 ; https://doi.org/10.3390/inventions5040062 ; https://doi.org/10.1016/S0890-6955(01)00123-7 |
| S112-D-R06 | 실제 냉각 유량과 노즐 위치, 휠 누적 가공/드레싱 상태를 별도 입력 파일로 남김 | https://doi.org/10.1016/S0890-6955(00)00101-2 |
| S112-D-R07 | 유사 공정 공개 데이터는 C급, 고차 모델 합성값은 D급, 수정 버전과 원본을 분리 | https://zenodo.org/records/18632870 ; https://zenodo.org/records/19389542 ; https://zenodo.org/records/13838987 ; https://doi.org/10.5061/dryad.pr7kk52 |
| S112-D-R08 | 공개 CMP 대회의 wafer-stage 분할, 보류 정답, 평가 계약을 재사용하되 CMP 계수 전용 금지 | https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ |
| S112-D-R09 | 공개 수치 도구와 해석해의 독립 구현으로 event split/보존/저장복원 검증; 물리 정확도와 분리 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html ; https://gwyddion.net/download.php |
| S112-D-R10 | 새 웨이퍼 실측 홀드아웃에서 입력과 정답 분리, 오차 단위·분모·불확도 및 판정 문턱을 결과 공개 전 봉인 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.1016/j.mssp.2022.106570 ; https://doi.org/10.1177/16878140211050488 |
