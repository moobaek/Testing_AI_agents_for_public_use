---
id: M112-webgpt-data
question_id: M112
domain: manufacturing-processes
source: webgpt-data
title: 금속 열처리의 냉각 곡선과 경도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — HEAT_TREATMENT 행의 공정 모델·실측 연결 한계
---
# M112 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M112 연구 보고서 — 담금질 후 경도 모델의 공개 검증 자산, 재현 패키지 및 도입 계약

조사일: 2026-11-29. 대상: TAKT 금속가공 공정과 공통 물리 엔진. 조사 범위는 기존 M112 일반 보고서의 재작성이나 전체 열처리 이론 리뷰가 아니라 **독립 실험과 재사용 가능한 코드·데이터의 입수, 권리, 검증 가능 범위, 실패 조건 및 평가 프로토콜**이다. 일반 채팅에서 웹 검색과 원문 열람으로 조사했으며 Deep Research는 사용하지 않았다.

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M112/webgpt.md (blob f4cb70fe9792792302f08593d9a308e9d74385c4)를 GitHub 플러그인으로 읽었다. 기존의 Tajima S45C, Ariza 1045/4140/4340, 42CrMo4 팽창계, Liščić 41Cr4 및 Fernandes–Prabhu 사례를 다시 나열하지 않는다. 다만 일반 보고서에서 언급만 한 Collins 데이터의 실제 버전·파일·라이선스·코드를 구체화한다. 표준 및 핵심 수식은 새 자산을 해석하는 데 필요한 만큼만 반복한다.

공개 페이지와 데이터 파일의 내부 확인을 구분하였다. Zenodo 기록의 파일명·크기·라이선스 및 논문의 실험 조건은 확인했지만 실제 ZIP/XLSX 내부의 모든 수치·행 수·체크섬을 다운로드하여 재분석한 것은 아니다. Mendeley 데이터 페이지의 파일 목록은 웹 열람에 표시되지 않았고 공개 API 요청도 실패했다. 일부 PDF 스크린샷은 성공했고 일부는 cache miss였다. 논문 그래프를 정밀 수치화하거나 소프트웨어를 실제 빌드·실행하거나 독립 검증을 통과했다고 주장하지 않는다. 확인되지 않은 항목은 not found로 기록한다.

## 0. 결론 — 데이터와 코드가 있다고 해서 물리 모델 전체가 검증된 것은 아니다

권고 모델은 **단면 열전도 + 온도/위치 의존 냉각 경계 + 재료별 경화 관측식**이다. 공개 근거 관점에서 단일 보편 경도식보다, 다음 세 개의 독립 시험을 연결하는 구조가 유리하다.

1. 열전달: 비변태 AISI 304 프로브의 9조건 실험 및 C# FEM 참조 구현으로 열경계 역추정과 전진해석을 검증한다. (Hrnjica & Behrem, 2022, Advances in Production Engineering & Management 17, 16–32, https://doi.org/10.14743/apem2022.1.418 ; https://github.com/bhrnjica/quenching_simulation)
2. 상변태·경도: Collins의 실제 팽창계·경도·화학 조성 공개 묶음과 Müller의 공개 CCT 원자료를 먼저 확보한다. (Collins et al., 2023, Metals 13, 1168, https://doi.org/10.3390/met13071168 ; https://zenodo.org/records/7770264 ; Müller et al., 2024, Journal of Materials Research and Technology 31, 3661–3674, https://doi.org/10.1016/j.jmrt.2024.07.066 ; https://zenodo.org/records/15124281)
3. 결합 시험: Hasan 등의 실제 52 mm 직경 시편에서 작은 프로브의 열전달계수를 이전해 냉각곡선과 단면 경도를 예측한 결과를 활용한다. Brito의 공개 오일 냉각 자료와 논문의 단면 경도도 후보로 추가한다. (Hasan et al., 2011, Heat and Mass Transfer 47, 315–321, https://doi.org/10.1007/s00231-010-0721-4 ; https://www.phase-trans.msm.cam.ac.uk/2011/transfer_Hasan_2011.pdf ; Brito et al., 2019, Journal of Cleaner Production, 230–238, https://doi.org/10.1016/j.jclepro.2019.01.194 ; https://data.mendeley.com/datasets/ccrkcx7hkx/2)

이 세 시험은 각각 다르다. FEM 대 FEM 일치는 소프트웨어 검증이고, 실제 온도/경도 대 예측 비교는 물리 유효성 검증이다. 동일 실험에서 추정한 계수로 그 실험을 다시 맞추는 것은 보정이다. 생산 배치의 계측 불확도까지 포함하여 독립적으로 예측 정확도를 입증한 완전한 공개 turnkey 패키지(조성·로트·형상·욕의 유동/온도·다점 원시 냉각곡선·단면 경도 반복값·교정 성적·고정 홀드아웃 포함)는 이번 조사에서 not found.

## 1. 재사용 자산 목록 및 증거의 종류

등급은 본 연구의 분류이다. A: 저장소에 수치 파일이 공개되어 있음(행 단위 검수와는 별개), B: 원문에 측정 표/그림이 있음, C: 계산 코드/계산 결과, D: 접근 가능한 색인·상용 도구 또는 범위 밖 자료. 동일 자산에 복수 등급을 부여할 수 있다. A 등급은 정확도나 사용권 합격을 뜻하지 않는다.

| ID | 자산/저자·연도 | 취득 위치와 크기 | 권리 | 검증 가능한 것 | 못 하는 것 |
|---|---|---|---|---|---|
| E01 | Brito, Ramos, Resende, de Faria (2018), Mendeley Data v2 | https://data.mendeley.com/datasets/ccrkcx7hkx/2 ; Download All; 2강종 × 3종 오일 × 4욕 온도(실험 설계상 24조합, 실제 파일 수/반복수 not found) | CC BY 4.0 | 온도 이력, 오일/욕 온도 차이 | 독립 h·단면 경도 파일 동시 포함 여부, 계측 교정 not found |
| E02 | Riza, Ilman (2022), Mendeley Data v2 | https://data.mendeley.com/datasets/5z9h2wj8zm/2 ; Download All; 나노탄소 3농도, 논문의 증류수 대조군 포함; 실제 파일 크기/행 수 not found | CC BY 4.0 | S45C 표면 냉각과 담금질 후 경도 비교 | 중심 온도·단면 분포·범용 냉각제 관계 |
| E03 | Collins, Piemonte, Taylor, Fellowes, Pickering (2023), Zenodo v1 | https://zenodo.org/records/7770264 ; Supplementary Material.zip, 231.4 MB | CC BY 4.0 | 실제 팽창계, 냉각 후 조직/미소경도, 조성·결정립, 여러 예측기의 비교 | 실제 침지 욕의 열경계나 부품 단면 냉각 |
| E04 | Mueller, Goulas, Hensel (2025), Zenodo v1 | https://zenodo.org/records/15124281 ; xlsx 2.1 MB + opju 1.1 MB, 합계 3.2 MB | CC BY 4.0 | HSLA 냉각률·CCT·경도, DED 열이력 자료 | 액체 담금질 h, 다른 강종/로트의 정답 |
| E05 | Hasan, Peet, Jalil, Bhadeshia (2011), Heat and Mass Transfer | https://www.phase-trans.msm.cam.ac.uk/2011/transfer_Hasan_2011.pdf ; 14쪽 저자 원고; 6강종 프로브, 1 대형 원통, Table 1–2와 Fig.3–4,7–9 | 열람 가능, 원고/그림/원시자료 재배포 라이선스 not found | 열경계 이전과 실제 단면 경도 | 완전한 수치 원시 파일, 시험기 교정 |
| E06 | Hrnjica, Behrem (2022), APEM + C# 코드 | https://github.com/bhrnjica/quenching_simulation ; 9개 시뮬레이션, 4센서/조건, data 폴더; 압축 크기와 실측 데이터 파일 명세 not found | 코드 MIT; 논문 CC BY 4.0 | 전진/역열전도, 다른 센서 위치의 온도 | 상변태/경도, 탄소강으로 자동 이전 |
| E07 | Collins et al. (2023), Steel-CCT-Predictor | https://github.com/JoshUoM/Steel-CCT-Predictor ; 핵심 Python 파일 1개, 예제 그림·README·LICENSE | MIT | CCT 및 상분율의 코드 비교, 재료별 모델 | 임의 T(t) 직접 적분, 부품 열전도 및 경도 자체 |
| E08 | Hasan, Peet, Cambridge/NPL MAP | https://www.phase-trans.msm.cam.ac.uk/map/data/materials/thermaldata.html ; CSV 4개 및 스프레드시트 | 공개 다운로드; 자료별 상업 재배포 조건 not found | k(T,조성) 예측과 독립 물성 비교 | 욕 h, Cp·잠열·경도 |
| E09 | arthursn/transformation-diagrams, Li 등 모델의 재구현 | https://github.com/arthursn/transformation-diagrams ; Python 스크립트 묶음; 정확한 바이트·공식 버전 not found | 명시 라이선스 not found | 비교용 CCT·HV 계산 방식 | 독립 실험 및 상용 통합 권리 |
| E10 | NIMS MatNavi CCTD 및 용접 CCT Atlas | https://mits.nims.go.jp/en/ ; https://mdr.nims.go.jp/filesets/8b1c7d65-f361-4fae-ad7c-28796ce9e873/download ; Atlas II 59개 도표(37+22) | 데이터베이스 로그인, 재배포 허가 not found | 조성–냉각–조직–경도에 대한 용접 데이터 | 일반 담금질의 균일 오스테나이트 초기조건 |
| E11 | Ovako Steel Navigator | https://www.ovako.com/en/services/digital-tools/steel-navigator ; 공급사 설명 약 100,000 경화능 포인트, 10,000 이상 템퍼링 포인트 | 공개 열람 도구; 원시 데이터 및 모델 라이선스 not found | 예상 강종 경화능의 외부 비교 | 독립 실측 정답, 오픈소스, 학습/시험 분리 |

표의 수량은 각각 해당 저장소 또는 후술 논문에서 확인된 수량이다. E01의 24는 공개된 조건 수의 곱이며 24개의 유효 실험 파일을 확인한 숫자가 아니다. E11의 포인트는 독립 시편의 수가 아니다. E10 Atlas PDF는 색인/검색 결과에서 범위만 확인한 것으로 이번 조사에서는 개별 도표를 분석하지 않았다.

## 2. (a) 공정 경계 및 데이터 계측 계약 — 공개 자산의 입력과 출력의 대응

담금질 입구는 확인된 오스테나이트화 상태의 부품, 출구는 지정 냉각 이력 완료 후 시험 온도에서 측정된 경도이다. 열처리 가열 및 이후 템퍼링은 별도 단계로 구분한다. 실제 오일 담금질의 예는 E01 연계 논문 https://doi.org/10.1016/j.jclepro.2019.01.194, 실제 시편·프로브의 예는 E05 https://doi.org/10.1007/s00231-010-0721-4. DED의 재가열 이력이나 용접 HAZ 데이터는 같은 초기 상태가 아니므로 별도 시험군으로 처리한다(https://doi.org/10.1016/j.jmrt.2024.07.066 ; https://mits.nims.go.jp/en/).

| 필요한 항목 | 계측·단위·분모 | 공개 자산에서 확인되는 범위 | 보충해야 할 항목 |
|---|---|---|---|
| 합금 | 로트별 실제 조성 wt% = 원소 질량/시료 질량 ×100, OES 등 성분시험; 오스테나이트 결정립 ASTM 번호 또는 μm(측정법 함께) | E05 Table 1, E03 화학 분석 및 PAG; ASTM E415 https://store.astm.org/e0415-21.html ; E112 https://store.astm.org/standards/e112 | E01/E02 실제 로트별 조성, 불확도 및 조직은 파일 점검 전 not found |
| 형상 | 직경/두께/길이 mm, CAD와 실측, 센서 좌표 r,z, 표면으로부터 거리 mm, 표면 상태 | E05 원통과 프로브, E06 Fig.5·Table 2 | E01/E02 센서 부착 방식과 좌표, 거칠기 |
| 욕 | T_b(t) °C, 침지·이송 시각 s, 교반 rpm/상대 유속 m/s, 액량 L 또는 kg, 농도 wt% | E01 욕 25/40/60/80°C; E02 농도 및 액량; E06 고정 40°C 상향 유동 | 실제 욕 변동, 유속, 기포 상태, 냉각기·펌프 전력은 원시 데이터에서 확인 전 not found |
| 온도 이력 | 시각 s, 열전대 T °C, 냉접점/교정, 지연, 위치·침지 기준 | E05 K형 열전대, E06 4점, E02 표면 센서, E03/E04 팽창계 | 교정 성적, 동적 불확도, 원시 파일 행 단위 동기화 |
| 경도 | HV 시험력과 위치, HRC는 별도 척도, 반복 압흔 및 평균/산포, 시험면 | E05 Table 2와 Fig.8b, E01 논문 단면 Vickers, E03 미소경도, E02 담금질 후 경도 | 압흔 원시 대각선, 기준 블록 교정, 시편 식별자 |
| 유틸리티 | kW, 실제 작동 시간 s, 냉각수 유량 kg/s 및 온도차 K, 물 사용량 L/부품 | E06 전기로 및 순환 냉각욕 설명; 수치 전력 파일 not found | 배치별 전력계, 펌프/칠러 분리, 욕 열수지, 배분 규칙 |

계측 표준 참고: ASTM A255 경화능 https://store.astm.org/standards/a255 ; E92 Vickers https://store.astm.org/standards/e92 ; E384 미소압입 https://store.astm.org/e0384-26.html ; E18 Rockwell https://store.astm.org/e0018-25.html ; E220 열전대 비교 교정 https://store.astm.org/e0220-25.html ; D6200 오일 냉각곡선 https://store.astm.org/standards/d6200. 표준의 공개 설명만 이용했고 유료 전문의 상세 시험 절차나 기기 허용오차를 대신 제시하지 않는다.

단위 계약: Vickers 숫자는 시험력 F[N]와 평균 압흔 대각선 d[mm]를 사용한 $HV=0.1891F/d^2$로 나타낸다. 하중을 표시하는 HV1/HV30 등의 척도를 보존한다. HRC는 압입 깊이 척도이며 HV로 임의 변환하지 않는다(재료별 근사 변환 표준 ASTM E140 https://store.astm.org/e0140-26.html). $t_{8/5}=t(T=500^\circ C)-t(T=800^\circ C)$ [s] 및 $\bar v_{8/5}=300/t_{8/5}$ [K/s]는 둘 다 하강 통과 시각으로 정의하며 재가열·정체 시 단순 지표만으로 T(t)를 대체하지 않는다. E10 용접 CCTD의 냉각시간·경도 대응 자료는 용접용임을 유지한다(https://www.jstage.jst.go.jp/article/dsj/2/0/2_0_136/_article).

공장 유틸리티는 $E_{\rm elec}=\sum P_{\rm elec}[{\rm kW}]\Delta t[{\rm s}]/3600$ [kWh], $Q_w=\int\dot m_wc_{p,w}(T_{\rm out}-T_{\rm in})dt$ [J]로 따로 산출한다. 공장 배치당 측정값을 완료 부품 수로 나눌 때 분모·재작업·공유 설비 배분 기준을 기록한다. 이는 열수지와 차원에 따른 자체 장부 설계이다. E01/E02/E05/E06에 펌프 kW로부터 실제 국소 h를 독립 예측할 수 있는 보편 계수: not found. 냉각수에서 제거한 열량과 칠러 전력의 동일시 금지.

## 3. (b)(c) 공개 데이터와 맞물리는 최소 모델, 계수 범위 및 결함

### 3.1 비정상 열전도와 역추정

부품의 열상태를 위치별로 보유한다. 보존식 및 경계의 기본 형태(Hasan 2011 §1–3, Hrnjica 2022 §2, 기존 M112와 동일 물리):

$$
\rho c_p(T,\mathbf f)\partial_t T
=\nabla\cdot(k(T,\mathbf f)\nabla T)+\sum_j L_j^{(v)}\partial_t f_j,\qquad
-k\nabla T\cdot\mathbf n=h(T_s,T_b,u,\chi,z)(T_s-T_b).
$$

$\rho$ kg/m³, $c_p$ J/(kg K), $k$ W/(m K), $t$ s, $T$ K 또는 °C(차이는 K), $f_j$ 국소 전체 체적에 대한 상분율(무차원), $L_j^{(v)}$ J/m³(단위 변태분율당 방출잠열, 양수), $\mathbf n$ 외향 단위법선, $h$ W/(m² K), $T_s$ 표면 및 $T_b$ 욕 벌크 온도, $u$ m/s, $\chi$ 냉각제·비등 및 표면 상태, z 위치(m). 비변태 프로브라면 잠열 항은 0이다. 단면 열망은 면별 전도열을 서로 상쇄되도록 저장하며 아래와 같이 이산화한다(공학적 유한체적 제안).

$$
\rho_i c_{p,i} V_i (T_i^{n+1}-T_i^n)/\Delta t
=\sum_j G_{ij}(T_j^{n+1}-T_i^{n+1})
-\sum_b A_b h_b(T_{s,b}-T_b)
+V_i\sum_j L_j^{(v)}\Delta f_{j,i}/\Delta t,
$$

$G_{ij}=A_{ij}/(\delta_i/k_i+\delta_j/k_j)$ [W/K], $A$ m², $V$ m³, $\delta$ m. 표면 열전달과 셀 내부 전도저항을 직렬로 처리한다. 물리 서브스텝을 공장 이벤트 시간과 분리한다. 출처: https://doi.org/10.14743/apem2022.1.418 ; https://doi.org/10.1007/s00231-010-0721-4 ; https://doi.org/10.2355/isijinternational.54.1396 .

작은 프로브가 거의 등온이고 변태열을 별도로 취급하지 않는 조건에서 E05 Eq.1에 대응하는 h 역산은

$$
h_{\rm app}(T)=\frac{-\rho Vc_p(T)\,dT/dt}{A(T-T_b)}.
$$

$dT/dt$ K/s는 온도의 시간 미분, h는 양의 외부 열유출 계수. $Bi=h(V/A)/k$ (무차원)는 집중열용량 후보의 선별 지표이다. 변태열을 실제 모델에서 별도로 포함할 경우 위 h_app가 이미 잠열을 흡수한 유효계수인지 확인한다. 변태열이 무시될 수 없는 경우 양의 잠열 방출이 더해진 열수지로 식별해야 하며 단순 h_app를 곧바로 독립 경계값으로 저장하지 않는다. E05의 h도 계산한 Cp와 측정 곡선에 의존한다. 출처: https://www.phase-trans.msm.cam.ac.uk/2011/transfer_Hasan_2011.pdf .

다점 데이터 E06에는 역열전도의 별도 회귀 문제를 설정한다. 예를 들어,

$$
\hat{\boldsymbol h}
=\arg\min_{\boldsymbol h\ge 0}\left\{
\sum_{i\in{\rm fit}}\sum_n w_{in}
[T_{i,n}^{\rm calc}(\boldsymbol h)-T_{i,n}^{\rm obs}]^2
+\lambda\|D_2\boldsymbol h\|^2
\right\}.
$$

i는 보정에 쓰는 센서, n은 시점, $w$는 무차원 가중치로 둔 경우 첫 항 단위 K², $D_2$는 노드별 이차 차분(무차원 행렬), $\lambda$는 두 항을 K²로 맞추는 가중계수. 정규화·비음수 제약은 TAKT의 제안이며 논문 알고리즘과 동일하다고 주장하지 않는다. 논문의 다목적 Levenberg–Marquardt 방식과 비교해 센서별 잔차와 관측하지 않은 위치의 오차를 확인한다. 출처: Hrnjica & Behrem §2.4–3 https://apem-journal.org/Archives/2022/APEM17-1_016-032.pdf .

### 3.2 경도까지 연결하는 추가 축약 옵션: quench factor analysis (QFA)

기존 일반 보고서의 Jominy/상분율 경도 모델에 더해, E05의 실험과 직접 연결되는 QFA를 비교 모델로 등록한다. 계산 상태 하나 Q를 누적하므로 시간전진과 복원에 적합한 후보이다. Hasan et al. 2011 Eq.2:

$$
Q=\int_{t_o}^{t_f}\frac{dt}{t_C(T)},\quad
Q_{n+1}=Q_n+\Delta t/t_C(T_n^*),\quad
\widehat H=H_{\min}+(H_{\max}-H_{\min})\exp(k_1Q).
$$

$t_C(T)$ [s]는 정해진 변태 분율의 임계 시간(재료별 TTT), $Q$ 무차원, $k_1<0$ 무차원, $T_n^*$ 하위스텝 대표 온도, H는 같은 시험 조건의 경도 숫자이다. E05는 반응 개시 곡선의 0.05 분율을 사용하고 그 로그를 $k_1$로 연결한다. 일반화하지 말고 원문 정의 그대로 버전 관리한다. 변태 시간의 의미가 바뀌면 k1을 같이 바꿔야 한다. E05 steel D의 별도 처리에서 보고된 끝점 Hmax=731 HV, Hmin=185 HV(본문 ±1 HV 산포 언급)는 해당 소재·시험에만 적용한다. 단면 그림의 시험 하중 불일치는 §4.1을 참조. 출처: https://doi.org/10.1007/s00231-010-0721-4 ; https://www.phase-trans.msm.cam.ac.uk/2011/transfer_Hasan_2011.pdf .

QFA는 경도 관측값을 압축한 경험 모델이다. 열적 재가열, 템퍼링, 상경쟁, 잔류 오스테나이트의 전체 이력까지 보존하는 상태방정식의 대체물이 아니다. 별도 상분율을 출력하려면 기존 M112의 JMAK/Scheil과 KM 경로 또는 E07 코드의 계수에 기반한 재료별 모델을 비교한다. 상변태 기준식:

$$
X_j=1-e^{-b_j(T)t^{n_j}},\quad
S_j=\sum_n\Delta t/\tau_{s,j}(T_n^*),\quad
\Delta f_M=f_A^n[1-e^{-\alpha_M(s_{n+1}-s_n)}],\quad
s_n=\max(s_{n-1},M_s-T_n,0).
$$

$X_j$는 등온에서 변태 가능한 분율 중 변화량, $b_j$ s$^{-n_j}$, $n_j$ 무차원, $\tau_s$ s, S 무차원, $s$ 과냉도 K, $M_s$ °C, $\alpha_M$ K⁻¹, $f_A$ 국소 전체 체적 대비 잔류 오스테나이트. 경쟁 시 $\sum f_j=1$ 및 비음수 제약을 지킨다. 고정 Ms와 확산반응 이후의 단조 냉각을 가정한 KM 증가량은 자체 이산화다. 상별 HV 혼합 $\widehat H=\sum f_j H_j$는 비교용 경험 근사이며 각 상의 H_j는 독립 자료로 식별해야 한다. 기존 M112의 근거: Koistinen & Marburger, 1959, Acta Metallurgica 7, 59–60, https://doi.org/10.1016/0001-6160(59)90170-1 ; Collins et al. 2023 https://doi.org/10.3390/met13071168 ; Khan & Gautham 2018 https://doi.org/10.1007/s40192-018-0107-x . E03은 경도·조직·팽창계 관측으로 이 근사를 시험하는 자료이며 단순 CCT 그림을 TTT 잠복 시간으로 변환하는 보편 규칙은 not found.

### 3.3 새롭게 확인한 정량 자료와 적용 범위

| 항목 | 공개 근거의 값 및 측정 조건 | 해석 및 실패 경계 | 출처 |
|---|---|---|---|
| E05 steel D 물 담금질 h_app | Fig.3b 그림상 최대 약 4–5 kW/(m² K), 대략 400°C 부근; 100°C 미만 미분 노이즈로 사용하지 말라는 원문 경고 | Fig.3 스크린샷으로 확인한 대략의 그래프 읽기이며 정확한 표/신뢰구간 not found. 합금·표면·센서와 Cp 가정에 종속 | https://www.phase-trans.msm.cam.ac.uk/2011/transfer_Hasan_2011.pdf |
| E05 프로브 조건 | 850°C 5분, K형 1 mm 센서, 초당 1000회, 각 조건 최소 3회, 냉각속도 산출에 11점 이동평균; 저자 가정 밀도 7858 kg/m³ | 평활화 전후 피크 이동을 점검, 샘플링 속도는 온도 정확도가 아님 | https://doi.org/10.1007/s00231-010-0721-4 |
| E05 잠열 비교 | alloy C의 Ms=202°C에서 4600 J/mol, 다른 강종 6000–7000 J/mol (열역학 계산) | 실측 잠열 범위가 아니며 질량/체적 단위 변환 시 해당 합금의 몰 질량 및 밀도가 필요. 물성 실측 불확도 not found | https://www.phase-trans.msm.cam.ac.uk/2011/transfer_Hasan_2011.pdf |
| E06 비변태 경계 | AISI 304, 850°C 가열, 40°C 욕, 물/5% aquatensid/isorapid, 지름×길이 25×100, 50×150, 75×225 mm(Table 2) | 비변태 열전도 검증; 다른 합금의 잠열 및 경도 검증 불가. 위치별 h 필요, 치수 표기 오류 주의 | https://doi.org/10.14743/apem2022.1.418 |
| E04 CCT | 0.2–100°C/s, 100°C/s 가열, Tmax=900°C, 유지 180 s(Fig.6); Ms 396°C는 조성식 계산값 | DED-Arc용 고강도 강선의 시험 범위. Ms 실측값으로 오인 금지; 냉각욕 실험이 아님 | https://doi.org/10.1016/j.jmrt.2024.07.066 ; https://zenodo.org/records/15124281 |
| E01 오일 욕 | AISI 1045 및 4340, 대두·해바라기·광유, 25/40/60/80°C | 그 사이 보간도 별도 검증, 다른 오일이나 강종 전용 금지. 수치 h 원시표 not found | https://data.mendeley.com/datasets/ccrkcx7hkx/2 |
| E02 나노유체 | 증류수 100 mL, 탄소입자 0.1/0.3/0.5 wt%; 연계 논문은 1000°C 1 h 열처리 | 나노유체와 일반 대형 욕의 스케일링 계수 not found | https://doi.org/10.17632/5z9h2wj8zm.2 ; https://doi.org/10.4028/www.scientific.net/KEM.833.13 |

확립: 에너지 보존과 시험법. 일반 실무: 열전대 역산, 온도 의존 경계와 CCT/TTT 기반 변태 계산. 조건부/논쟁적: h_app의 합금 독립성, QFA 또는 단일 냉각시간으로 경도를 대표하는 범위, 경도 혼합과 탄소 재분배 근사. E05 자체에서 저온 신호 노이즈와 대형 시편 표면 곡선 불일치가 나타나며 E06에서도 비등 구간의 제어 센서 잔차가 크다. 이를 단순히 외란으로 삭제하지 않는다. 출처: https://doi.org/10.1007/s00231-010-0721-4 ; https://doi.org/10.14743/apem2022.1.418 .

## 4. (d) 새 공개 냉각곡선·단면 경도 및 원시 자료 상세

### 4.1 E05 — 동일 합금의 작은 프로브와 대형 시편을 연결하는 시험

H. S. Hasan, M. J. Peet, J. M. Jalil, H. K. D. H. Bhadeshia (2011), Heat and Mass Transfer 47, 315–321, https://doi.org/10.1007/s00231-010-0721-4 . 저자 페이지 https://www.phase-trans.msm.cam.ac.uk/2011/Hasan.html 와 공개 PDF https://www.phase-trans.msm.cam.ac.uk/2011/transfer_Hasan_2011.pdf . 학위 논문 https://www.phase-trans.msm.cam.ac.uk/2010/Hala_Thesis.pdf 는 추가 위치 탐색 후보이다(학위 초록의 시편 60×20 mm와 저널 §4의 52×20 mm를 동일 시험으로 합치지 않는다).

- Table 1의 steel D 조성(wt%): C 0.55, Si 0.22, Mn 0.77, Ni 0.15, Mo 0.05, Cr 0.20. 표의 대시를 미검출 또는 정확한 0으로 간주하지 않는다.
- Fig.3/4: 작은 시편의 T(t), 냉각률 및 역산 h(T). 약 100°C 아래의 h 추정치는 원문에서 배제 권고. Table 2는 프로브 경도와 별도 최대 경도 측정.
- §4 실제 대형 원통 직경 52 mm, 길이 20 mm. 축 방향 깊이 10 mm의 1 mm 구멍에 열전대 세 개를 설치(중심, 반경 중간, 표면에서 약 0.5 mm 내부). Fig.7c는 측정 온도곡선, Fig.7a는 계산곡선. 센서 0.5 mm 위치를 물리 경계 표면 온도와 구분한다.
- Fig.8a는 계산 TTT 및 계산 냉각곡선(독립 실측 TTT 아님). Fig.8b는 실제/계산 경도 대 거리(mm) 그래프, Fig.9b는 서로 다른 프로브에서 얻은 h로 예측한 결과 비교.
- Table 2의 steel D 프로브 경도 728±13 HV, 별도 최대경도 731±1 HV. 본문은 최소 3압흔 평균과 30 kg 하중을 명시한다. ± 값은 교정된 확장 불확도라고 확인되지 않는다. Fig.8b 축은 HV50 kg이라고 표시되어 본문의 30 kg 하중 설명과 충돌한다. 따라서 해당 그림의 하중은 원저자 확인 전 metrology-conflict로 표기하고 HV30/HV50 통합 판정을 보류한다.

위 위치·수치는 공개 원고 §2–4, Table 1–2 및 성공한 PDF 스크린샷(원고 p.10 Fig.3, p.13 Fig.7–8)에 근거한다. https://www.phase-trans.msm.cam.ac.uk/2011/transfer_Hasan_2011.pdf . Table 1·2 및 Fig.7–9의 원시 수치 파일, 측정 좌표별 개별 경도 반복값, 열전대 교정·확장 불확도, 대형 시편의 완전한 욕 이력: not found. 이 자료는 큰 형상에서 작은 프로브 h의 이전을 시험하는 귀중한 B 등급 사례지만, 디지타이징 및 메타데이터 해결 전 양산 정확도 검증 합격은 금지.

### 4.2 E01 — 식물성 오일과 광유의 기계 판독 가능 냉각 자료

Pedro Brito, Pedro Ramos, Leandro Resende, Douglas de Faria (2018), Mendeley Data V2, DOI https://doi.org/10.17632/ccrkcx7hkx.2 ; https://data.mendeley.com/datasets/ccrkcx7hkx/2 . v1과 v2가 존재하고 라이선스는 두 버전 모두 CC BY 4.0이다(https://data.mendeley.com/datasets/compare/ccrkcx7hkx?new=2&old=1). 연계 출판물은 P. Brito, P. A. Ramos, L. P. Resende, D. A. de Faria, O. K. Ribas (2019), Journal of Cleaner Production, 230–238, https://doi.org/10.1016/j.jclepro.2019.01.194 .

데이터 레코드는 1045/4340의 대두유·해바라기유·광유와 네 욕 온도에서 얻은 냉각곡선을 명시한다. 출판사 공개 초록은 각 조건의 단면 Vickers 미소경도 프로파일과 XRD 잔류응력 실험도 보고한다. 그러나 공개 데이터 페이지에서 경도 원시 파일의 존재가 확인되지는 않았으며 논문 전문 열람은 403으로 실패했다. 따라서 데이터 자체의 정확한 파일명/바이트/열/행·센서 좌표, 단면 경도 그림 번호, 시험 하중, 측정 불확도는 not found. 출판사 초록 https://www.sciencedirect.com/science/article/pii/S095965261930215X ; 원시 냉각 자료의 위치는 위 Mendeley의 Download All이다.

**활용:** 먼저 T(t) 재생과 오일/욕 조건 차이에 대한 열 모델 검증. 연계 논문에서 실제 경도 위치/하중과 동일 실험 조건 매칭을 얻은 경우만 결합 시험으로 승격한다. 별도 온도·경도 시험 시편이면 동일 workpiece ID라고 만들지 않는다. 식물성 오일의 보고된 상대적 잔류응력이나 경화깊이 결과를 다른 오일·재료로 전용하지 않는다. 독립 열전달계수 측정 자료가 없는 경우 한 조건에서 맞춘 h를 다른 온도/치수/강종에 고정해 시험해야 한다. 논문 접근·데이터 내부 감사가 끝나지 않아 E01은 후보 상태이다.

### 4.3 E02 — S45C 표면 냉각과 경도를 함께 제공한다고 명시한 데이터

Ramzul Irham Riza, Kholqillah Ardhian Ilman (2022), Mendeley Data V2 https://doi.org/10.17632/5z9h2wj8zm.2 ; https://data.mendeley.com/datasets/5z9h2wj8zm/2 . CC BY 4.0. 연계 논문 R. I. Riza, W. N. Putra, S. Harjanto (2020), Key Engineering Materials 833, 13–17, https://doi.org/10.4028/www.scientific.net/KEM.833.13 ; https://www.scientific.net/KEM.833.13 . 논문과 데이터 저자 목록이 다르므로 인용을 각각 유지한다.

레코드에 표면에 연결된 온도 로거의 냉각 자료와 담금질 뒤 경도값이 포함되었다고 명시되어 있다. 논문은 증류수 대조군과 탄소 나노입자 0.1, 0.3, 0.5 wt%의 100 mL 용액을 설명한다. 시편의 전처리는 1000°C 1 h로 보고된다. 재료 성분·치수·경도 하중·시편별 쌍 ID·시험 횟수·센서 정확도·데이터 크기/원시 행 위치는 공개 페이지에서 not found(파일 열람 실패).

TAKT용으로는 실제 파일 확보 후 냉각 이력을 입력으로 하는 경도 관측 모델을 검토한다. 동일 표면 T(t)만 보고 중심 경도를 예측할 수 있는 자산은 아니다. 작은 액량과 나노입자 농도를 일반 산업 수조의 보편 h로 취급하지 않는다. 순수수 대조군 데이터의 실제 포함 여부도 파일 수준에서 확인한다. 근거는 위 데이터 기록과 논문 공개 초록이다.

### 4.4 E03 — CCT 상변태·경도 재현 패키지

Joshua Collins, Martina Piemonte, Mark Taylor, Jonathan Fellowes, Ed Pickering (2023), Metals 13(7), 1168, https://doi.org/10.3390/met13071168 . 데이터 https://doi.org/10.5281/zenodo.7770264 ; https://zenodo.org/records/7770264 (2023-06-22 v1). 개념 DOI 7770263은 일반 보고서에서 이미 인용했으나 실제 v1은 7770264로 확인했다. Supplementary Material.zip 231.4 MB, 레코드 표기 MD5 1dbed38c2a9c6cd5f8d59735d8c42cff, CC BY 4.0. MD5를 직접 재계산하지 않았다.

저장소 설명은 실제 및 분석한 팽창계 데이터, 냉각 후 광학 조직 사진, 미소경도, 이전 오스테나이트 결정립 크기, 전체 화학 분석, SA-540 EPMA 및 조성 불균일 모델, 자체/상용(Thermo-Calc, JMatPro) 계산 CCT의 동시 수록을 명시한다. 이 중 실측과 계산을 서로 다른 테이블로 수입한다. 상용 계산 결과는 실측 정답이 아니다. ZIP 내부의 파일명·정확한 행 수·기기 확장 불확도 및 개별 시편 키는 not found. 논문 전체 페이지 열람은 요청 제한(429)으로 일부 제한되었고 저장소 및 코드 원문을 확인하였다.

권고 파이프라인: 화학 분석/PAG -> 팽창계 실제 T(t) 및 길이 변화 -> 변태 개시·종료와 가능한 상분율 -> 별도로 기록된 경도. 1차 평가는 팽창계 시편 단위, 2차 평가는 강종/로트 단위의 완전 홀드아웃이다. 저자 개발 모델이 동일 실험으로 보정되었을 수 있으므로 저자 코드와 저자 데이터 일치는 외부 독립 검증으로 계산하지 않는다. 관련 모델의 검증 강종과 개발/검증 구분은 논문 및 ZIP에서 직접 감사 후 고정할 필요가 있다. 출처: https://zenodo.org/records/7770264 ; https://github.com/JoshUoM/Steel-CCT-Predictor .

### 4.5 E04 — DED-Arc이지만 실제 CCT 원자료가 제공되는 독립 자료

Johanna Müller, Constantinos Goulas, Jonas Hensel (2024), Journal of Materials Research and Technology 31, 3661–3674, https://doi.org/10.1016/j.jmrt.2024.07.066 ; 공개 PDF https://ris.utwente.nl/ws/portalfiles/portal/481154279/1-s2.0-S2238785424016193-main.pdf . 데이터 v1 (2025-04-02) https://doi.org/10.5281/zenodo.15124281 ; https://zenodo.org/records/15124281 . CC BY 4.0.

| 공개 파일 | 크기 | 출처 레코드 MD5 |
|---|---:|---|
| Dataset_for_figures.xlsx | 2.1 MB | 74d7c1645130773842fee532703e10f5 |
| Figure_6_CCT-Diagramm_Tmax900_thold180s.opju | 1.1 MB | 2e0061d063bc84de93f54fb3dd07b39e |

데이터 설명은 그림 번호를 시트명으로 대응시킨다. 논문 Fig.6은 0.2–100°C/s CCT, 900°C/3분 조건, Fig.7은 냉각 중 잔류 오스테나이트 분율 추정, Appendix A/B에는 DED 시편 냉각률/추가 이력 그림이 있다. §2.4 열화상 장치의 명목 정확도 ±1°C, 분해능 약 0.02 K, 0.1 Hz 전체 프레임, 실험 범위 250–1200°C가 보고되어 있다. 이는 열화상의 사양/설정이며 팽창계 센서 또는 경도기의 교정 불확도는 아니다. 아크 영향과 상한 초과 온도의 한계도 원문에 명시되어 있다. 출처: 위 논문 §2.4, §3, Fig.6–8. PDF p.5 스크린샷 요청은 실패하여 본문/그림 캡션과 파일 기록을 근거로 했다. 시트 내부의 원시 행 및 경도 하중/반복별 불확도는 not found.

액체 급랭 모델에 이 데이터의 열화상 기반 냉각 경계를 가져오지 않는다. 대신 단조 CCT 시편의 재료 변태·경도 시험을 독립 활용하고, DED의 재가열 이력은 단조 냉각 모델이 UNKNOWN을 반환해야 하는 범위 밖 테스트에 활용한다.

## 5. 오픈소스 코드 및 벤치마크 입수·검수

### 5.1 E06 — 열전도 역문제 참조 구현

Hrnjica & Behrem (2022), APEM 17(1), 16–32 https://doi.org/10.14743/apem2022.1.418 ; 공개 논문 https://apem-journal.org/Archives/2022/APEM17-1_016-032.pdf ; CC BY 확인 https://dk.um.si/IzpisGradiva.php?id=97127&lang=eng . 코드 MIT https://github.com/bhrnjica/quenching_simulation .

입수 및 실행은 README 기준: git clone https://github.com/bhrnjica/quenching_simulation.git ; .NET 6 환경에서 dotnet restore qs-linux.sln, dotnet build qs-linux.sln, dotnet run --50x150 --aquatensid5% --project qs-linux.csproj. Windows 프로젝트도 제공된다. 실제 명령 실행 및 의존 패키지 고정 버전 검수는 not found. data, axisymm, bc, solvers 등의 폴더를 열거한 README/레포 트리는 확인했으나 data 폴더 원시 파일 목록 열람은 실패했다. 각 파일 크기, 데이터별 라이선스 고지, CI 재현 결과 not found. 코드 MIT가 제3자 실측 데이터까지 자동으로 허용하는 것은 아니다.

시험: AISI 304 비변태 프로브에 4점 열전대, 0.5 s 기록 간격, 850°C 전기로에서 40°C 상향 흐름 냉각욕으로 이송. 논문 §3.2는 3센서를 역문제에 사용하고 대칭축 Tm3을 제어점으로 둔다. Table 2의 지름×길이 25×100, 50×150, 75×225 mm × 물/5% aquatensid/isorapid의 9조건. Table 3의 위치별 절대오차 예:

| 케이스 | 제어점 Tm3 최대 절대온도오차 K | 평균 절대온도오차 K | 사용 |
|---|---:|---:|---|
| NS1 (25×100 물) | 9.2 | 3.8 | 소형 기준 |
| NS2 (50×150 물) | 50.6 | 11.5 | 실패/비등 스트레스 |
| NS3 (75×225 물) | 33.6 | 6.2 | 큰 시편 전이 |

이는 저자 코드의 비교 결과이지 TAKT의 계산 결과나 계측 불확도가 아니다. Table 3에서 NS2의 다른 센서 최대오차는 약 1.6–2.0 K인 반면 보정에 쓰지 않은 Tm3은 크게 다르다. 같은 시편의 센서 홀드아웃은 별도 로트/욕/치수 홀드아웃보다 좁은 의미의 독립성이다. 원문 §4는 비등 시점의 국소 잔차를 지적한다. 공개 원문 Table 1/2 및 §3.2는 R과 직경 기호, 220/225 mm 높이 표기가 서로 맞지 않으며 README의 bath 400C 표기는 논문 40°C와 불일치한다. Table 2의 직경과 논문의 40°C를 우선 해석하되 실제 치수 입력 파일과 대조 전 자동 실행 결과 확정 금지. 출처: https://apem-journal.org/Archives/2022/APEM17-1_016-032.pdf ; https://github.com/bhrnjica/quenching_simulation . PDF 스크린샷 요청 실패, 본문 표 사용.

TAKT에서는 이 코드를 기본 엔진으로 바로 통합하기보다 별도 실행되는 수치 참조기로 사용한다. FVM 1D와 축대칭 FEM의 동일 열경계 해를 비교하고, 끝면 냉각을 무시했을 때 얼마나 차이나는지 평가한다. 측정값 사용 시 센서 위치/시간을 일치시킨다. 직접 검증할 수 없는 기능: 변태 분율·경도·잔류응력·균열.

### 5.2 E07 — MIT 저합금강 CCT 모델

https://github.com/JoshUoM/Steel-CCT-Predictor (MIT 표시 확인). 핵심 원문 https://raw.githubusercontent.com/JoshUoM/Steel-CCT-Predictor/main/steel_cct_predictor.py . 연계 논문/실험 DOI는 §4.4.

README의 입출력은 comp (원소별 wt%), G (ASTM 오스테나이트 결정립 번호), rates (°C/s). Steel_CCT_Calculator(comp,G,rates) -> 변태온도 데이터, CCT_Plotter -> 그림, CCT_Fractions -> 상분율. 예제의 0.1/1/10/100°C/s와 G=10은 실행 예시이지 독립 검증된 범위가 아니다. numpy/scipy/pandas/matplotlib를 사용하는 Python 코드이며 배포 파일 크기/고정된 의존 버전 not found.

코드 열람에서 확인된 주의점:

- 온도 진행이 1°C 간격이며 냉각률로 시간간격을 계산한다. 즉 기본 실행은 일정 냉각률의 CCT 생성이고 임의 욕의 시간별 T(t) 이력을 직접 적분하는 인터페이스가 아니다.
- 상분율은 0.01 단위 사건을 세는 방식으로 구성되어 있다. CCT_Fractions의 잔류 A 계산에서 0.99가 사용된다. 1% 미만의 정밀도나 전체 분율 보존을 그대로 보증하지 않으므로 합계 검사, 극한 냉각 및 격자 민감도 시험이 필요하다.
- 소스는 입력 dict에 없는 원소를 0으로 추가하고 경고 일부를 숨긴다. 공통 엔진에는 미측정과 실제 0을 별개로 두고 NaN, 경고 및 질량 합 오류를 명시적으로 검증해야 한다.
- SciPy integrate.trapz 호출 등은 현재 의존성에서 실행 호환성을 별도 확인한다. 실제 오류 재현 결과는 not found.

위 사항은 코드 직접 열람에 따른 정적 검토이며 버그의 실험 입증은 아니다. 코드를 외부 독립 시편과 비교한 결과 없이 계수의 범용 적용을 승인하지 않는다. 출처: 위 소스 URL 및 README.

### 5.3 E08/E09 — 열물성과 별도 경도 참조기

MAP_DATA_THERMAL (Hasan, Peet, Cambridge): https://www.phase-trans.msm.cam.ac.uk/map/data/materials/thermaldata.html . CSV archive, 개별 취합 CSV, ODS/XLS 다운로드 제공. 4 CSV는 취합본, 훈련용 정리본, 사후 독립 시험본, 모델 committee 예측 비교본으로 문서화되어 있다. 물성 열은 원소 wt%, T°C, 열전도율 W/(m K), 출처를 포함한다. 공개 페이지에는 committee 파일을 gamma-prime 격자값이라고 쓰는 설명과 하단의 열전도 비교 열 설명이 서로 충돌한다. 실제 열을 읽어 스키마를 확인해야 한다. 크기·정확한 유효 행수·원자료 재배포 권리 not found. 자료 자체도 MatWeb/핸드북 등에서 수집되었으므로 출처별 권리를 확인한다.

MAP_STEEL_THERMAL/THERMAL10의 Fortran/C 신경망 물성 모델 설명 및 소스: https://brearley.msm.cam.ac.uk/map/steel/programs/thermalmodel.html ; https://brearley.msm.cam.ac.uk/map/steel/programs/thermalmodel10.html . MAP의 'validation'은 예제 입력에서 예제 출력 재현 및 문서 확인이라는 프로젝트 자체 정의이다(https://brearley.msm.cam.ac.uk/map/backg.html). 생산 시편의 물성 정확도 보증이 아니다. 제시된 프로그램은 오래된 OS/실행 환경을 전제로 하므로 최신 환경 포팅과 권리 확인 필요. 모델의 온도·조성별 독립 오차 분포와 현 공장 로트의 측정값은 not found.

arthursn/transformation-diagrams: https://github.com/arthursn/transformation-diagrams . M. V. Li, D. V. Niebuhr, L. L. Meekisho, D. G. Atteridge (1998), Metallurgical and Materials Transactions B 29, 661–672의 모델을 Python으로 구현한다고 설명한다. README에 Maynier 계열 Vickers 경도 예측과 CCT/TTT 및 상분율 그림이 있으며, 상변태에 따른 오스테나이트 조성 변화를 무시한다고 명시한다. Python 3 및 numpy/scipy/pandas/matplotlib 등 요구. 독립 원시 실험 자료 및 명시적 오픈소스 라이선스는 not found. 공개 코드라는 이유로 복제·수정·배포 권리를 추정하지 않고 수식/결과 비교용 후보로 보류한다.

### 5.4 공개 도구와 데이터 규모를 과대평가하지 않기

NIMS MatNavi CCTD는 용접 CCT 자료를 제공하고 로그인 경로가 있다(https://mits.nims.go.jp/en/). Fujita, Yurioka 편집 Atlas II(2008년 서문) https://mdr.nims.go.jp/filesets/8b1c7d65-f361-4fae-ad7c-28796ce9e873/download 는 59개 도표를 설명한다. 각 강종의 CCT, 냉각시간별 경도/조직 면적분율과 조직 사진의 구조를 활용하되 용접 HAZ의 열 이력·초기 상태를 균일 오스테나이트화 부품에 전용하지 않는다. NIMS 연구 Minamoto, Tsukamoto, Kasuya, Watanabe, Demura (2022), Science and Technology of Advanced Materials: Methods 2, 402–415, https://doi.org/10.1080/27660400.2022.2123262 는 용접 HAZ 예측으로 구분한다. 개별 강종 원시 파일·공개 API·재배포 라이선스 not found.

Ovako는 Jominy 및 봉 중심 경도를 예측하는 도구를 제공하지만 자체 소개에 기술된 약 100,000 경화능 데이터 포인트와 10,000 이상 템퍼링 포인트를 다운로드 가능한 독립 실험으로 오인하지 않는다. 계산 도구의 참조 비교만 가능하며 원시파일·훈련 분할·라이선스 not found. https://www.ovako.com/en/services/digital-tools/steel-navigator .

별도 대규모 Jominy 자료의 공개 여부도 조사했다. https://www.mdpi.com/2075-4701/14/9/1076 의 조성 역설계 논문은 13 거리의 경도와 조성을 사용하는 자료를 기술하나, 이번 검색에서 완전한 원시 데이터 다운로드·라이선스는 not found. 상용·산업 자료의 양이 크다는 주장을 공개 재현 자산으로 분류하지 않는다.

담금질 후 단면 경도·냉각곡선·동일 로트 및 불확도를 정답으로 제공하고 공개 리더보드에서 평가하는 독립 경쟁/competition은 not found. ASM 등의 열처리 및 quench distortion 학회 사례(예: https://doi.org/10.31399/asm.cp.qde2025p0016 )는 공개 경쟁 데이터셋과 구분한다. 본 조사에서 모든 분야의 대회가 없다고 단정하는 것은 아니다.

## 6. (e) 결과를 보기 전에 고정할 홀드아웃 계약

공개된 결과를 이미 논문에서 보았으므로 이 보고서 자체는 실제 블라인드 시험의 사전등록이 아니다. 독립 담당자가 데이터 값을 격리하고 코드를 동결한 다음 실행한다. 아래는 시험 설계 제안이며 현 TAKT의 실행/합격 결과 not found.

### B1 — 가장 먼저 실행할 열전도 독립 센서 시험

E06 NS2(50×150 mm 물)에서 실제 입력은 AISI 304, 850°C 가열, 40°C 상향 흐름 욕 및 계측 이송 이력, Fig.5 센서 좌표, Tm1/Tm2/Tm4의 0.5 s 측정 이력이다. 정확한 유속, 이송 시각/온도와 좌표 원시 파일을 확인하지 못했으면 시험 PENDING. Tm3 데이터는 계수 보정과 격자/dt 선택에서 완전 격리한다. 예측 대상은 Tm3의 전체 T(t) 및 미리 정의한 냉각구간의 통과시각. 오차 단위 K, s. 참고: https://doi.org/10.14743/apem2022.1.418 ; https://github.com/bhrnjica/quenching_simulation .

추가 B1b: NS1/NS2 또는 동일 냉각제의 다른 직경에서만 h(T,z)를 보정하고 NS3 전체 시편의 4센서 모두를 홀드아웃한다. 이때 크기 효과를 포함하는 새 계수의 도입은 검증 이전에 고정한다. 독립 시편 예측이 기존 센서 홀드아웃과 다르다는 것을 결과 표에 표시한다.

### B2 — 실제 냉각 이력을 입력으로 경도만 예측

E03 v1에서 한 강종/로트의 팽창계 냉각 이력과 미소경도 전체를 지정한다. 시험 입력은 해당 실측 조성, PAG, 완전 오스테나이트화 메타데이터, 해당 시편의 실제 T(t) [°C, s]; 출력은 동일 시편의 HV 척도·하중과 최종 상분율, 변태 개시/종료 온도(자료가 있을 경우). 예측 전 훈련 로트의 결과만 사용하고 검증 시편의 상분율·경도·변태 온도는 가린다. E03의 ZIP 내부 시편 ID/실제 파일 이름/유효 경도 하중 not found로 B2의 특정 case-id는 PENDING이다. 출처: https://zenodo.org/records/7770264 ; https://doi.org/10.3390/met13071168 .

대체 B2b: E04 Fig.6 0.2–100°C/s 중 사전에 지정한 중간 냉각률 전체의 CCT 시편을 제외한다. 예를 들어 10°C/s가 원자료에 실제 존재하면 그 조건을 지정하고, 없으면 목표를 확인하기 전에 독립 평가자가 등록된 냉각률 가운데 로그 중앙에 가장 가까운 조건을 선택한다. 가열 100°C/s, 900°C 180 s 후 측정/명목 냉각 이력, 시편 조성 및 종료 온도 입력. 경도 값이 같은 시편에 있는지 확인한다. 10°C/s 존재·경도 단위는 파일 검사 전 not found. 출처 https://zenodo.org/records/15124281 ; https://doi.org/10.1016/j.jmrt.2024.07.066 . 학습에 쓰인 냉각곡선의 일부 시간점을 임의 분할하지 않는다.

### B3 — 실제 단면 경도 결합 시험: E05 steel D

보정용: E05 Fig.3/4의 작은 steel D 프로브 곡선으로 h(T) 추정(또는 저자 h 도표 고정), Table 1 조성, 독립 Hmin/Hmax 및 사전에 고정한 TTT 모델. 검증용: 직경 52 mm, 길이 20 mm, 중심·중간 반경·표면 아래 약 0.5 mm에 센서를 둔 대형 시편. 중심 및 모든 측정 T(t)(Fig.7c)와 경도(Fig.8b)를 검증 전에 숨긴다. Fig.7a 및 Fig.8a는 모델 계산 결과이므로 측정 정답으로 사용하지 않는다. 대형 시편은 길이/직경 비가 작으므로 1D 방사 방향 모델의 적용 가능 여부 자체를 검증한다. 정확한 대형 시편 초기 온도·유지 시간·욕 온도 및 이송 시간은 원문 추가 확인 또는 저자에게 자료 요청 후 입력 동결; 현재 not found. 작고 긴 프로브에 대한 850°C/5분 조건을 자동으로 큰 시편에 대입하지 않는다.

두 가지 모드로 구분한다.
- B3-T: 실제 욕·이송 조건에서 T(t)를 예측, Fig.7c의 관측만 사용. 물성·h를 수정하지 않는다.
- B3-H: 실제 T(t)를 주고 QFA 및 상변태 기반 경도 모델로 해당 센서 위치의 경도를 예측. 경도 좌표와 열전대 좌표를 검증 전에 정확히 맞춘다. 하중 표기 충돌 또는 위치 매칭 미확인 시 PENDING. 별도 B3-Joint는 입력에서 실제 T(t)까지 숨긴 열–경도 전체 모델이다.

관측 및 단위: 온도 MAE/RMSE/최대오차 K, 냉각시간 오차 s, 같은 하중 Vickers 경도 숫자 오차, 중심→표면 경도 프로파일의 최대오차와 최소경도 오차. 경도 Fig.8b 원시 표, 기기 교정, 욕 이력 not found. Fig.7/8 그래프를 두 담당자가 독립 판독하여 디지타이징 불확도를 분리한다. 출처 https://www.phase-trans.msm.cam.ac.uk/2011/transfer_Hasan_2011.pdf .

### B4 — 실제 냉각욕 변경의 외삽 시험: E01

실험 매트릭스에서 AISI 4340/광유/80°C의 모든 반복을 홀드아웃으로 미리 지정하고 25/40/60°C만으로 같은 모델을 보정한다. 원본 파일에 해당 조건과 위치별 시계열이 있는지 검증 전 확인하고, 없으면 B4 PENDING으로 둔다. 입력은 실제 로트, 실측 치수, 초기 열 이력, 욕 온도와 유동 설정. 출력은 센서별 T(t), 단면 경도(논문 원자료 확보 및 매칭 성공 시) 및 그 오차. 욕 온도 범위 외 예측 시험이지 25–80°C 전 범위 독립 보증이 아니다. 파일·경도 원시표·장비 불확도는 현 조사에서 미확인. 출처 https://data.mendeley.com/datasets/ccrkcx7hkx/2 ; https://doi.org/10.1016/j.jclepro.2019.01.194 .

### 6.1 수치 오차와 계측 불확도 및 사전 허용값

모델-실측 잔차 $e_i=\hat y_i-y_i$ (K, s, HV, HRC, mm, 분율 중 한 단위); $MAE=N^{-1}\sum |e_i|$, $RMSE=\sqrt{N^{-1}\sum e_i^2}$, $Bias=N^{-1}\sum e_i$, $E_{\max}=\max|e_i|$. N은 사전 고정된 유효 관측점 수. 동등한 시간 간격이나 고정 시간 가중치와 위치별 점수를 사용하며 센서 샘플 N을 독립 시편 N으로 보고하지 않는다. 온도, 경도, 분율을 하나의 RMSE에 혼합하지 않는다. 지표는 정의이며 자체 평가 계약이다.

열전대의 불확도는 교정, 냉접점, 동특성, 위치, 반복, 디지타이징을 구분한다. 센서 위치 오차에 의한 온도 표준불확도 예는 $u_{T,x}\simeq|\partial T/\partial x|u_x$, 시간 지연 오차 예는 $u_{T,t}\simeq|dT/dt|u_t$ (두 항 모두 K)이다. 독립 불확도 항은 $u_c^2=\sum_j(\partial y/\partial x_j)^2u^2(x_j)$, 상관 시 공분산 포함. $U=k_cu_c$로 확장 불확도를 계산한다. 근거 NIST TN 1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

경도기의 하중/압흔 길이의 1차 전파는 독립 가정에서 $u_{HV}/HV=\sqrt{(u_F/F)^2+4(u_d/d)^2}$이다. 실제로 기준 블록·표면·반복성 등 별도 항 필요. E05 Table 2의 ±값과 E06 Table 3 오차, E04 열화상 정확도는 같은 종류의 불확도가 아니다. 결측값을 0으로 처리하지 않는다. ASTM E92/E384 및 NIST https://store.astm.org/standards/e92 ; https://store.astm.org/e0384-26.html ; https://www.nist.gov/pml/nist-technical-note-1297 .

허용오차는 공개 자료의 잔차를 본 뒤 맞추지 않는다. 품질 요구의 경도 여유와 제어 결정에 필요한 구별 능력으로 먼저 정한다. 예를 들어 사용자가 승인한 요구 경도 Hreq와 안전 여유 M이 있고 목표 범위가 사전에 정해졌다면 그 여유보다 작은 예측 허용오차 B_H를 지정한다. 온도 허용 B_T는 독립 감도 계산으로 경도/변태 결정에 미치는 영향을 확인한다. 보수적 합격 제안은 $E_{\max}+U_{\rm comparison}+E_{\rm numerical}\le B$이다. B는 사전에 등록된 제품 허용값, U는 비교의 확장 불확도, 수치 오차는 격자/시간스텝 수렴으로 별도 확보. 비교 불확도 또는 제품 허용값이 없으면 INCONCLUSIVE. 단순 예비 CI에서 온도 20 K, 경도 30 HV 같은 임시 수치를 사용할 경우 그것은 별도 엔지니어링 목표이지 표준값이 아니며 공개 데이터의 합격 선언에 사용하지 않는다. 이번 연구에서는 제품이 허용할 경도/온도 오차의 확정 값 not found.

## 7. 재현 가능한 근거의 도입 사양과 실행 순서

다음은 TAKT용 설계 결정이며 외부 표준이 아니다.

1. 다운로드한 원본은 수정하지 않고 데이터 버전 DOI/URL, 라이선스, attribution, 다운로드 시각, SHA-256(제공 MD5는 별도), 원본 이름, 파서 버전, 읽은 시트/표/그림/단위/보정 정보를 manifest에 저장한다. 데이터 레코드가 CC BY여도 연계 논문의 저작권이 다를 수 있다. CC BY 4.0의 권리와 조건은 https://creativecommons.org/licenses/by/4.0/ ; MIT 코드의 해당 LICENSE는 각 레포에서 고정 커밋으로 확보한다.
2. 원시 측정과 계산은 source_kind=measured/raw, measured/processed, figure_digitized, predicted, fitted_parameter로 구분한다. 센서 좌표는 m, 온도 °C, 시간 s, 조성 wt%, 상분율 0–1, 경도 척도와 시험 하중 별도. 원문 결측과 '0'이 구별되어야 한다. 시편 키는 heat_id, specimen_id, experiment_id, run_id, sensor_id를 유지한다.
3. E06 코드의 data/ 및 license·의존성, E03 ZIP, E04 xlsx, E01/E02 Download All을 먼저 확보한다. 각 레코드에서 공개된 파일 크기/MD5와 실제 획득 결과를 대조한다. 원본 해시 변경은 새 버전으로 기록. E05 그림 디지타이징은 라이선스가 불명확할 때 원본 도표 재배포 대신 출처/위치와 허용된 추출 범위를 우선 검토한다.
4. 실제 측정 T(t)·경도 행의 대응을 검사한다. 동일 연구의 그래프와 다른 파일을 연결할 경우 재료/로트/냉각제/온도/치수/좌표/시험 하중/배치 모두 확인한다. 짝 연결이 불가능하면 thermal_only 또는 kinetics_only 상태를 유지한다.
5. 열방정식 수렴, 에너지 보존, 초기/경계 정의, h_app와 잠열의 중복 방지, 상분율 합계, Q의 누적과 단조 경도 범위, 중간 상태 저장/복원 후 동일 결과를 단위테스트로 둔다. B1–B4와 독립 사용자 시편으로 유효성 시험을 분리한다.
6. 입력 범위 밖 상태는 OUT_OF_DOMAIN; 필요한 데이터/하중/교정 없는 경우 UNKNOWN 또는 PENDING; 코드와 데이터가 있지만 미실행은 AVAILABLE_UNVERIFIED; 사전 시험을 완료한 경우만 VALIDATED_FOR_SCOPE. 단계별 성공 수를 보고하되 분모는 시편/케이스의 수, 유효한 센서 수 및 관측점을 각각 구분한다.
7. 기존 일반 보고서의 독립 시험 H1–H3와 결합할 때 동일 논문/원본 데이터로부터 생성한 두 모델 결과는 두 독립 실험으로 세지 않는다. 새 공개 자료를 추가하는 것과 실제 실험 범위를 넓히는 것은 별개의 일이다.

남은 결손: (i) E01/E02 원시 파일 내부 감사, (ii) E03/E04 실제 시트·시편 키·하중 확인, (iii) E06 실제 빌드와 실측 data 출처·라이선스, (iv) E05 HV30/HV50 및 형상/욕 메타데이터 해결, (v) 모든 데이터의 독립 기기 교정과 현장 계측, (vi) 허용오차의 제품 책임자 승인. 이들에 대해 not found 또는 미실행을 유지한다. 제안 모델의 양산 정확도·공장 유틸리티-경도 연계 검증 및 독립 경진대회 자료 역시 not found.

## 8. 이번 관점이 우리 사례에서 바꾸는 것 — 최종 근거 대응표

| 우선 | 변경할 결정 | 근거 URL | 현재 판정 |
|---|---|---|---|
| 1 | AISI 304의 실제 다점 온도와 MIT FEM 참조기를 먼저 붙이고 h 추정/미관측 센서 예측을 분리 | https://doi.org/10.14743/apem2022.1.418 ; https://github.com/bhrnjica/quenching_simulation | 열 계층만, 실행 전 |
| 2 | Collins v1 ZIP의 실측 팽창계·경도·PAG·조성을 각각 수입하고 계산 CCT와 분리 | https://zenodo.org/records/7770264 ; https://doi.org/10.3390/met13071168 | CC BY, 내부 감사 전 |
| 3 | MIT CCT 코드의 1°C/1% 이산화와 입력 누락 처리 검토; 임의 경로 상태 모델과 별도 비교 | https://github.com/JoshUoM/Steel-CCT-Predictor ; https://raw.githubusercontent.com/JoshUoM/Steel-CCT-Predictor/main/steel_cct_predictor.py | 정적 확인, 실행 미실시 |
| 4 | QFA 경도 누적 상태를 단순 후보로 추가하고 동일 합금 대형 시편 단면으로 시험 | https://doi.org/10.1007/s00231-010-0721-4 ; https://www.phase-trans.msm.cam.ac.uk/2011/transfer_Hasan_2011.pdf | 그래프, 하중 충돌 및 원시 자료 not found |
| 5 | 다른 욕 온도와 재료를 홀드아웃하기 위해 오일 원자료와 단면 논문 연계 | https://data.mendeley.com/datasets/ccrkcx7hkx/2 ; https://doi.org/10.1016/j.jclepro.2019.01.194 | 원시 파일 및 경도 매칭 확인 전 |
| 6 | S45C 표면 냉각–경도 데이터의 쌍 여부를 감사, 중심 경도 검증과 분리 | https://data.mendeley.com/datasets/5z9h2wj8zm/2 ; https://doi.org/10.4028/www.scientific.net/KEM.833.13 | CC BY, 파일 내부 not found |
| 7 | HSLA CCT 수치 원자료로 독립 재료 검증; DED 재가열은 범위 밖 테스트 | https://zenodo.org/records/15124281 ; https://doi.org/10.1016/j.jmrt.2024.07.066 | CC BY, 액체 욕 검증 아님 |
| 8 | 열전도율 자료를 독립 물성 검증군으로 등록, 라이선스와 열 스키마 충돌을 확인 | https://www.phase-trans.msm.cam.ac.uk/map/data/materials/thermaldata.html ; https://brearley.msm.cam.ac.uk/map/backg.html | 권리/행수 not found |
| 9 | 공개 상용/용접 CCT 도구를 실측 정답으로 카운트하지 않음 | https://mits.nims.go.jp/en/ ; https://www.ovako.com/en/services/digital-tools/steel-navigator | 비교/색인용 |
| 10 | 계측 불확도, 디지타이징 및 제품 의사결정의 허용오차를 사전에 동결하고 열/조직/경도 및 유틸리티를 따로 판정 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://store.astm.org/standards/e92 ; https://store.astm.org/e0220-25.html | 합격 결과 not found |
