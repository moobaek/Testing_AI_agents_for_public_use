---
id: S110-webgpt-adjacent
question_id: S110
domain: semiconductor-processes
source: webgpt-adjacent
title: 열처리 이력에 따른 불순물 확산 깊이
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIFFUSION 행의 공정 모델·실측 연결 한계
---
# S110 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 열처리 후 도펀트 접합 깊이 — 이웃 분야의 축약모델·실험 설계·검증과 2021–2026년 동향

조사일: 2026-11-29. 시각: adjacent fields & recent advances. 본 문서는 S110 일반 조사에 대한 **추가 연구**이며, 일반 조사의 재작성이나 기존 결론의 독립 재현 보고서가 아니다.

## 0. 결론과 조사 범위

**최우선 권고는 기존의 1차원 확산 모델을 유지하면서, 표면 공급과 고체 내부 수송을 분리하고, 계수의 식별 가능성 및 사용 목적별 검증 게이트를 추가하는 것이다.** 인접 산업에서 가져올 핵심은 새로운 만능 확산계수가 아니라 모델의 경계조건을 선택하는 방법, 물성의 독립 계측, 시간 이력을 설계하는 방법, 그리고 모델의 신뢰도가 적용 범위 밖에서 자동으로 승격되지 않도록 하는 검증 절차다.

| 이웃 분야 | 이번 조사에서 추가되는 것 | 판정 |
|---|---|---|
| 자동차용 철강 침탄 | 표면 유입률과 농도 의존 확산계수의 분리, 공급 단계와 확산 단계의 최적화, 단면 조성의 독립 측정 | 구조 채택. 탄소 계수는 전용 금지. https://doi.org/10.2320/matertrans.MT-M2025025 |
| 리튬이온전지·제어 | 단일 응답곡선의 비식별성, 다중 실험, Fisher 정보 기반 실험 선택 | 방법 채택. 배터리 전기화학 계수는 전용 금지. https://doi.org/10.1007/s10800-021-01579-5 ; https://link.springer.com/article/10.1007/s11081-026-10076-7 |
| 태양전지·광전자 SOI | 유한막·계면·다중 계측과 선량 손실; 전기 측정에서 역추정된 확산계수 | 새 자료 및 challenge test. 벌크 희박계수와 혼합 금지. https://doi.org/10.1016/j.solmat.2024.112730 ; https://doi.org/10.1021/acsami.2c01801 ; https://doi.org/10.1088/1361-6528/abbdda |
| 첨단 반도체 열처리 | FLA/RTA 비교, 활성화와 확산의 분리, ms 이력 및 비평형 현상 | 범위 밖 감지와 별도 모델의 필요성. https://link.springer.com/article/10.1557/s43580-025-01167-1 |
| 과학 ML | PDE 기반 순방향·역방향 계산의 벤치마크와 PINN 보정 | 실험용 대체 솔버로 제한. TCAD 재현은 물성 실측이 아님. https://proceedings.neurips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html ; https://doi.org/10.1016/j.jocs.2025.102695 |
| 의료기기 신뢰성 평가 | 사용 목적, 모델 의존도, 오류의 결과에 따른 검증 수준 | 방법론 차용. 의료기기 인증을 반도체에 적용한다는 뜻은 아님. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |

### 0.1 선행 조사와 중복 관리

GitHub 플러그인으로 master의 기존 S110 일반 보고서를 읽었다. 기준 파일은 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S110/webgpt.md (조회 당시 blob SHA: 948b6ab38cc6beef088e3cd093638e6c88beb574). 그 보고서의 Naganawa/Haddara/Ural 등 독립 평형 계수, NBS/Crank 확산식, ISO SIMS 및 NIST 기준물질, DS1–DS5, H1–H4, 검증 오차 정의를 반복 나열하지 않는다. 그중 물리 기준선 및 비교용 H1을 명시적으로 참조하는 부분만 예외다. 나머지 출처는 기준 파일의 URL 목록에 없던 자료를 우선 선택했다.

조사는 일반 채팅의 웹 검색으로 수행했다. 검색어는 silicon dopant diffusion annealing SIMS, epitaxial Si:P flash lamp annealing, TOPCon poly-Si dopant, carburizing concentration-dependent diffusivity, lithium-ion parameter identifiability/optimal experimental design, PDEBench/PINN, FDA model credibility 등이다. 영어·일본어 철강 연구, 출판사 원문, 대학 공개 원문, 학회 프로시딩과 정부 자료를 비교했다. Yamamoto–Nishimoto, Ueno, Laue, Petrocchi의 공개 HTML 본문 및 Barri, Yamaguchi, Fırat의 공개 논문 텍스트를 확인했다. 일부 PDF 그림의 스크린샷은 캐시 오류로 확보하지 못했으므로 그림 번호·캡션·저자의 본문·수치 표로 확인한 범위까지만 보고하며, 이미지에서 추정한 숫자를 원시 실측값으로 제시하지 않는다. Lee 2025와 Tang 2022의 출판사 전문은 직접 열람 제한이 있어 공개 초록/섹션 미리보기 수준으로 구분한다. not found는 본 검색에서 확보하지 못했다는 뜻이다.

증거 표기:
- **확립**: 가정이 명시된 보존 법칙과 수학적 귀결.
- **실험 보고**: 특정 논문·장비·시편에서 관측되었다는 의미. 보편 성능을 뜻하지 않는다.
- **관행/방법**: 해당 분야의 검증·실험 설계 절차로부터 차용하는 방식.
- **가설/논쟁/한계**: 원인 해석이 아직 해당 결과로 유일하게 확정되지 않거나 모델 적용 조건에 의존하는 부분.
- **제안/유도**: 본 보고서에서 우리 엔진을 위해 설계하거나 계산한 것이며 출판된 성능 수치가 아니다.

범위 및 가정: 벌크 단결정 Si의 평면 공정을 기본으로 하고, 기판 법선 좌표 x, 실제 물리 시간 t를 사용한다. SOI, 다결정막, 산화막, 고농도·결함 비평형, 광열 펄스의 경우에는 별도 영역 또는 모델 상태를 허용한다. 모델은 제조 공정 간 재료 상태를 넘기는 축약 물리 모듈로 사용하며, 공장 이벤트 시간이 곧 열 적분 시간 간격이라는 가정은 하지 않는다. 공통 엔진의 실제 구현 변경이나 장비 검증을 이번 연구에서 수행한 것은 아니다.

## 1. (a) 공정 경계: 철강과 태양전지에서 배우는 공급량·내부 확산의 분리

### 1.1 철강 침탄은 왜 좋은 비교 대상인가

[실험 보고] Ryosuke Yamamoto, Akio Nishimoto (2025), “Prediction of Carbon Concentration in Steel by Ultra Rapid Carburizing above Eutectic Temperature,” Materials Transactions 66(8), 1052–1058, DOI https://doi.org/10.2320/matertrans.MT-M2025025 ; 공개 원문 https://www.jstage.jst.go.jp/article/matertrans/66/8/66_MT-M2025025/_html/-char/en . 일본어 초판은 2023년 Journal of the Japan Institute of Metals and Materials 87(5), 179–185, https://www.jstage.jst.go.jp/article/jinstmet/87/5/87_J2022046/_article/-char/en ; 2025년판과 독립 재현으로 세지 않는다.

연구 대상은 SCM420 강, 메탄/질소 분위기에서의 고속 침탄이다. 표면으로 유입되는 탄소율과 내부 Fick 확산을 별도 모델로 두고, EPMA 단면 농도와 비교했다. Fig.6에서 1523 K, 1080 s, CH4 10 vol% 조건으로 후보 확산계수를 선택한 다음 Fig.7에서 1473/1523/1573 K 조건을 비교했다. §5에서는 공급 구간과 공급 중단 후 확산 구간을 분리하여 목표 조성 깊이와 처리시간의 관계를 다룬다. 탄소 질량분율 0.3 mass%에 대응하는 깊이 0.8 mm를 목표로 설정했다. 출처: 위 논문 §2–5, Fig.4–10. 독립적인 블라인드 교차검증이나 해당 시편의 불확도 전체 자료가 확인된 것은 아니다. 특히 Fig.10–11 캡션의 온도/가스 조건과 §5.2 및 Fig.12에 적힌 최적조건이 서로 달라 최적 레시피의 정확한 값은 전재하지 않는다.

[확립/유도] 이 비교에서 보존식만 공통이다. 단일 종, 평면, 반응 생성/소멸이 없다고 할 때

$$
\partial_t C=-\partial_x J,\quad J=-D(C,T)\partial_x C,\quad Q(t)=\int_0^L C(x,t)\,dx,
$$

$$
\frac{dQ}{dt}=J(0,t)-J(L,t).
$$

Si에는 C [atoms/cm³], x,L [cm], D [cm²/s], J [atoms/(cm²·s)], Q [atoms/cm²], t [s], T [K]를 쓴다. C는 동일 종의 총 농도 또는 일관되게 배경을 차감한 농도이며 임의의 전기적 활성 농도를 넣으면 안 된다. C를 철강 질량분율로 나타내려면 밀도 및 몰질량 환산까지 필요하다. 보존식의 물리 참고: Yamamoto–Nishimoto §3, https://doi.org/10.2320/matertrans.MT-M2025025 ; 기준 확산식 C. F. Gibbon (1970), NBS SP 337 §1.1, https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf .

[제안] 이웃 산업의 침탄기와 우리 웨이퍼의 공통 인터페이스는 “표면 도달량/막 잔류량 → 경계 통과량 → 고체 안의 총량 → 형상·깊이 지표”다. 서로 다른 재료를 같은 파라미터로 계산하자는 의미가 아니다. 장비의 가스 농도, 유량, 램프 전력은 표면 공급 농도와 별개의 변수로 남긴다.

### 1.2 표면 공급원까지 포함한 계측 계약

| 필요한 입력/출력 | 독립 측정 또는 기록 권고 | 전용 불가능/누락 처리 및 근거 |
|---|---|---|
| 초기 농도 C(x,0), atoms/cm³; 깊이 nm; 초기 선량 Q0, atoms/cm² | 대응 시편의 열처리 전 SIMS, 좌표 원점과 막/기판 경계 기록. 막과 기판을 별도 적분 | 명목 주입량·에너지만으로 초기 배열을 확정하지 않는다. 태양전지의 as-implanted 자료: https://www.sciencedirect.com/science/article/pii/S0927024824000424/pdf |
| 표면 공급원 상태 | 공급막 두께 h [cm], 조성 및 농도 Cr [atoms/cm³], 저장량 qr [atoms/cm²], 공급 ON/OFF와 제거 시각, 외부 유량과 분위기 | 침탄의 메탄 공급법을 Si 가스반응 속도로 이식하지 않는다. 유한 a-Si/poly-Si/oxide 층 자료: https://doi.org/10.1016/j.solmat.2024.112730 ; https://doi.org/10.2320/matertrans.MT-M2025025 |
| 실제 시편 온도 T(x,t) [K], 시간 [s] | 램프 상승·유지·하강을 계측, 장비 설정값과 실제 웨이퍼 온도를 분리. 빠른 펄스는 독립 타임스탬프와 계측 대역폭 필요 | FLA의 ms 열처리를 1 s 또는 공장 틱으로 올림하는 것은 금지. FLA 장비 온도 도식: https://link.springer.com/article/10.1557/s43580-025-01167-1 ; 독립 온도교정 기준(기존 보고서) https://www.nist.gov/publications/calibration-radiation-thermometers-rapid-thermal-processing-tools-using-si-wafers-thin |
| 재료·표면 구조 | 결정상, 기판 종류, 산화막 유무/두께, 표면 손상·결함의 선행 공정, 필요한 경우 단면 공간 분포 | 같은 평면 평균 농도여도 국소 계면 통과 경로가 다를 수 있음. https://doi.org/10.1021/acsami.2c01801 |
| 전기 출력 | 별도 활성농도/캐리어 깊이 프로파일(ECV 등), 면저항 Ω/□, 필요한 경우 Hall 계측 | SIMS 총 농도에서 전기적 활성화를 자동으로 얻지 않는다. https://doi.org/10.1088/1361-6528/abbdda ; https://doi.org/10.1016/j.solmat.2024.112730 |
| 후처리 | 냉각, 산화, 공급원 제거, 수소화 등 계측 전 추가 처리의 이력 | 계측 종료점이 열처리 종료점과 다르면 합성 공정 검증으로 분류. https://www.sciencedirect.com/science/article/pii/S0927024824000424/pdf |

[실험 보고] Meriç Fırat, Lennaert Wouters, Pieter Lagrain et al. (2022), ACS Applied Materials & Interfaces 14(15), 17975–17986, https://doi.org/10.1021/acsami.2c01801 ; 저자 공개본 https://documentserver.uhasselt.be/handle/1942/37591?mode=simple . 이 연구는 태양전지 poly-Si/SiOx/c-Si 구조를 대상으로 TCAD의 국소 확산과 5–10 nm/pixel SSRM 단면 영상을 비교했다. 핀홀 부근에서는 멀리 떨어진 곳보다 깊은 국소 도핑 영역이 나타났다. 5–10 nm/pixel은 영상 표본 간격이며, 접합 깊이의 절대 계측 불확도 또는 공간 분해능 보증값으로 치환할 수 없다.

[제안] CAD/구조 판정에 따라 homogeneous_1d, layered_1d, lateral_nonuniform 등의 topology flag를 두고, 마지막 경우에는 국소 최대 깊이와 면적평균 농도 깊이를 구분한다. 핀홀이 있는 구조에 평면 평균 1D 결과만 제공할 수는 있으나 그 값으로 국소 최악 깊이를 보증하지 않는다. 핀홀의 보편 크기/밀도와 Si 계면 전달률의 독립적 공정별 수치 표: not found.

## 2. (b) compact model의 계층 — 해석해보다 중요한 경계조건의 전환

### 2.1 최소 기준선은 유지

[확립/기존 기준선 요약] 다음 두 해만 기존 일반 조사와 동일한 물리적 인터페이스 확인을 위해 적는다. 상세 유도와 문헌별 물성값은 기존 보고서를 참조한다. 근거: C. F. Gibbon (1970), NBS SP 337 §1.1, 위 NBS 원문 URL ; J. Crank (1975), The Mathematics of Diffusion, 2nd ed., https://staff.bath.ac.uk/ensdasr/PAPERS/Crank-The-Mathematics-of-Diffusion.pdf .

$$
D(T)=D_0\exp[-E_a/(k_BT)],\qquad \Theta(t)=\int_0^tD(T(s))\,ds.
$$

D0 [cm²/s], Ea [eV], kB [eV/K], Theta [cm²]. D는 종과 재료별 계수이며 균일 온도·농도 독립·결함 평형에서만 이 단일 누적량으로 축약한다.

- 일정 공급: 반무한 영역, 초기 초과농도 0, 표면 초과농도 Cs 일정 → $C(x,t)=C_s\operatorname{erfc}(x/(2\sqrt{\Theta}))$.
- 초기 표면 유한 선량: 초기 Q0가 얇은 표면층에 있고 이후 외부 교환이 없는 경우 → $C(x,t)=Q_0/\sqrt{\pi\Theta}\exp[-x^2/(4\Theta)]$.

실제 초기 주입 배열이 있는 경우에는 위 표면 delta 해 대신 초기 배열을 확산시키며, 원래 보고서의 이미지 커널 또는 보존형 1D 솔버를 사용한다. 초기 공급량이 표면막에 남아 있는 경우는 두 번째 해의 가정과 다르다. 출력 $x_{C^*}$는 사전 지정한 화학 농도 C* [atoms/cm³]의 깊은 쪽 하강 교차이며, 전기적 p-n 접합 $x_j$는 활성 도너와 활성 억셉터의 순 농도가 부호를 바꾸는 위치다. 후자는 별도의 활성 상태 및 배경농도 없이는 미정이다.

### 2.2 이웃 산업에서 가져올 유한 저장고/저항 경계

[유도/제안] 막 내부 혼합이 빠르고 계면 반응을 선형화할 수 있는 경우, 일정한 표면농도와 완전 차단 경계 사이에 다음 저차원 모델을 추가한다.

$$
J_s=h_m(K C_r-C(0,t)),\qquad C_r=q_r/h_r,
$$

$$
\dot q_r=J_{\mathrm{ext}}-J_s-J_{\mathrm{loss}},\quad
\dot Q=J_s-J(L,t),
$$

$$
\frac{d}{dt}(Q+q_r)=J_{\mathrm{ext}}-J_{\mathrm{loss}}-J(L,t).
$$

| 기호 | 정의 | 단위 |
|---|---|---|
| h_m | Si 쪽 등가 계면 전달계수 | cm/s |
| K | 저장고 농도에 대한 Si 평형 농도의 분배 비율 | 무차원 |
| hr | 공급막 두께(이 근사에서 일정) | cm |
| qr | 공급막의 면적당 원자 재고 | atoms/cm² |
| Cr | 공급막 평균농도, qr/hr | atoms/cm³ |
| J_s | 막에서 Si로 향하는 양의 플럭스; 역방향도 모델이 허용하는 경우 가능 | atoms/(cm²·s) |
| J_ext, J_loss | 외부→저장고 공급, 저장고→외부 손실 | atoms/(cm²·s) |
| Q | 고체 측 동일 종 면적당 적분량 | atoms/cm² |

이 수식은 철강의 표면 플럭스와 내부 확산을 분리한 구조(https://doi.org/10.2320/matertrans.MT-M2025025) 및 Si 다층의 계면 자료(https://doi.org/10.1016/j.solmat.2024.112730 ; https://doi.org/10.1021/acsami.2c01801)에서 착안한 우리 모델 제안이다. 위 논문에서 이 특정 Si 계면 선형식의 계수까지 검증한 것은 아니다.

단순 모델의 극한: h_m→0이면 실질적으로 차단, h_m→∞이며 Cr가 외부 공급으로 고정이면 Dirichlet 일정 공급에 접근한다. qr이 유한하면 총 공급 가능한 양에 상한이 있고, 계면을 역방향 이동하는 현상을 포함할 수 있다. 수치 적분에서는 qr≥0과 C≥0을 보장하고 공급 소진 시 이벤트를 분할한다. 플럭스만 잘라내고 반대편 재고에 반영하지 않는 방식은 보존을 깨뜨린다.

[유도] 무차원 모델 선택 후보:

$$
\ell_D=\sqrt{\Theta},\qquad
Bi_m=\frac{h_m\ell}{D},\qquad Fo=\frac{\Theta}{L^2},\qquad
\Lambda=\frac{q_r(0)}{C_{\rm ref}\ell}.
$$

ell은 관심 깊이 [cm], L은 고체 층 두께 [cm], C_ref는 계면 농도 척도 [atoms/cm³]. Bi_m은 내부 수송 저항에 대한 계면 교환의 상대 크기, Fo는 두께 대비 확산 열 예산, Lambda는 필요한 고체 저장량 척도 대비 공급량이다. 시간에 따른 D 및 h_m 변화가 크면 순간값 또는 구간별 평가가 필요하다. Fo가 충분히 작지 않으면 반무한 해 대신 유한층 경계를 고려하고, Lambda가 작으면 일정 공급 가정을 의심한다. 어느 값에서 반드시 정확하다는 보편적인 Si 임계값: not found. 실제 게이트는 사용 목적에서 허용하는 깊이 오차를 기준으로 단순/상세 모델의 차이를 계산해 사전 결정한다. 철강/배터리의 무차원수로 얻은 수치 임계값을 그대로 쓰지 않는다.

### 2.3 비평형과 활성화의 선택적 상태

[제안, 검증 전] 농도 의존성 또는 결함을 무시할 수 없을 때는 다음 개념적 확장만 허용한다.

$$
D_{\mathrm{eff}}(T,C,z)=D_{\mathrm{eq}}(T,C)\,g(z,T,C),\qquad
\dot z=f(z,T,C,\text{prior process}),
$$

$$
C_{\mathrm{active}}=a C_{\mathrm{total}},\quad
\dot a=k_{\mathrm{on}}(1-a)-k_{\mathrm{off}}a,\quad 0\le a\le1.
$$

z는 결함 관련 별도 상태 벡터(각 변수의 단위 별도 지정), g는 양의 무차원 배율, a는 활성 비율, k_on/k_off는 s⁻¹의 유효 속도이다. 이 a 식은 단일 가역 활성화 모델의 후보일 뿐 실제 Si 클러스터 생성/해리, 농도·전하상태별 반응을 대표한다는 검증은 없다. 활성 도너·억셉터의 이온화까지 필요하면 별도의 조건을 명시한다. 근거가 되는 현상은 Ueno et al. (2025)의 열처리 후 면저항과 농도 프로파일 차이 및 Lee et al. (2025)의 결함 결합 PDE 접근: https://link.springer.com/article/10.1557/s43580-025-01167-1 ; https://doi.org/10.1016/j.jocs.2025.102695 . 범용 a(t), g(z), 독립 k_on/k_off의 Si 계수 범위와 충분한 측정 조건: not found. 데이터 부족 시 가상의 계수를 기본값으로 넣지 않고 unsupported 또는 calibration_only로 둔다.

[관행/제안] 모델 복잡도는 목적과 관측량에 맞게 올린다. 0단계 erfc/Gaussian, 1단계 임의 초기 프로파일/유한 1D 보존형, 2단계 유한막·계면 전달, 3단계 농도 의존·결함/활성화, 4단계 lateral/다중물리 TCAD. 상위 단계가 더 정확하다는 판정을 자동으로 부여하지 않는다. 복잡한 배터리 모델의 계수 비식별성 사례와 FDA의 사용 목적 중심 접근이 근거다: https://doi.org/10.1007/s10800-021-01579-5 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

## 3. (c) 계수 범위: 물성, 역추정치, 공정 성능을 혼합하지 않는다

### 3.1 새 계수 후보 및 수치 비교

아래 숫자의 범위는 서로 다른 종의 물성을 하나로 합친 통계 범위가 아니다. 모든 수치의 조건과 출처를 열에 기록한다.

| 자료 | 공개 수치 | 조건·측정 및 증거 수준 | 우리 모형에 쓰는 법 |
|---|---|---|---|
| Chiara Barri, Erfan Mafakheri, Luca Fagiani et al., Nanotechnology 32(2), 025303 (2021권, 2020-10-20 온라인 공개), https://doi.org/10.1088/1361-6528/abbdda ; 공개 PDF https://research.tudelft.nl/files/86337476/Barri_2021_Nanotechnology_32_025303.pdf | P 유효 D: 860°C 1.73e-14, 880°C 3.15e-14, 900°C 7.10e-14, 915°C 9.13e-14, 920°C 1.34e-13 cm²/s. Arrhenius Ea=3.88 eV | SOD/SOI 125 nm 층. 4-probe 기반 농도의 시간 변화로 역추정; 일정 계면농도 3.5e20 atoms/cm³ 가정; 전기 활성농도의 균일분포를 가정하여 하한으로 취급. 원문 §3 식(7)–(8), Fig.4,6. 별도 ToF-SIMS Fig.5. | 계측 방법이 다른 간접 유효치. bulk intrinsic D로 등록 금지. 동일 구조에서 새 SIMS 데이터와 비교하는 후보. |
| Yamamoto–Nishimoto, Materials Transactions (2025), https://doi.org/10.2320/matertrans.MT-M2025025 | §3 Eq.(1)의 표면 침투율 $F=4.04\times10^{-11}\exp(0.012T)$, 저자 정의 mol/(m²·s), T[K]. Eq.(3) 농도 의존 탄소 D 모델의 인용 온도범위 1023–1573 K, 해당 침탄 비교는 1473–1573 K | SCM420, EPMA 단면의 탄소농도; 문헌 계수 선택에 특정 실험을 사용. 원문 일부 D 단위 표기 불일치가 있으므로 계수의 실제 수치 환산은 원 계수 문헌 확인 후. | 확산계수와 공급률의 분리만 전용. 이 F와 탄소 D 숫자는 Si에 사용 금지. |
| Yuma Ueno, Hideaki Tanimura, Kazuhiko Fuse, Katsuhiro Mitsuda, Shinichi Kato (2025), MRS Advances 10, 238–243, https://link.springer.com/article/10.1557/s43580-025-01167-1 | FLA 1050°C/1150°C, 2 ms에서 화학 임계깊이 증가 0.1/1.8 nm; RTA 900°C/1000°C, 1 s에서 3.1/27.2 nm. 1200°C, 2–9 ms 별도 시리즈에서 약 0.8 nm/ms의 제어 기울기 | 1.7e21 cm⁻³ Si:P epi, 500°C 30 min 비활성화 후 재활성화. Fig.2c,4. | **길이 및 길이/시간은 D가 아니다.** 평형계수 독립 측정 아님. 고농도 비평형 도메인. |
| Sungyeop Lee, Jisu Ryu, Young-Gu Kim, Dae Sin Kim, Hiroo Koshimoto, Jaeshin Park (2025), Journal of Computational Science 92, 102695, https://doi.org/10.1016/j.jocs.2025.102695 ; 공개 미리보기 https://www.sciencedirect.com/science/article/pii/S1877750325001723 | B/점결함 결합 모델을 TCAD 1 μm, 1100°C, 10 min 데이터에서 학습·역추정 | 공개 미리보기 §Experiments; 물리 실측 계수 표 및 독립 실측 검증 원자료 not found | simulation_calibration으로만 분류. |
| 기준 S110 기존 독립 벌크 자료 | Naganawa et al. (2008)의 B/P/As 평형 계수, Haddara et al. (2000) 등 | 기준 보고서 3절에 계수·온도·경계조건 등록. https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ; https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf | 동일 종과 실험 경계에 한해 기준값 사용; 본 조사에서 재보정하지 않음. |

신규 2021–2026년 공개 논문 중, 동일한 희박 평형 벌크 Si 조건에서 B/P/As 세 종의 D0, Ea, 공분산 및 측정불확도를 독립 측정해 공통 표로 공개한 자료: not found. Barri의 전기적 역추정값을 최근 문헌이라는 이유로 기준 벌크 계수의 대체값으로 채택하면 안 된다. 보정 계수와 독립 실험 물성을 따로 유지하는 설계가 필요하다.

### 3.2 배터리 분야의 식별성: 좋은 적합도는 좋은 물성 측정이 아니다

[실험·방법] Vincent Laue, Fridolin Röder, Ulrike Krewer (2021), “Practical identifiability of electrochemical P2D models for lithium-ion batteries,” Journal of Applied Electrochemistry 51, 1253–1265. https://doi.org/10.1007/s10800-021-01579-5 ; 공개 본문 https://link.springer.com/article/10.1007/s10800-021-01579-5 . 개방전위와 C-rate 측정만으로는 특정 반응계수 및 전도계수를 분리할 수 없었고, 세 전극 및 임피던스 실험을 포함한 다단계 식별 절차가 필요했다. 우리 문제에 전극 전위·전도율 자체는 전용하지 않는다. 관측량의 종류를 늘려 상쇄되는 계수를 분리하는 전략만 채택한다.

[유도] 단일 등온 열처리의 모든 출력이 $D(T)t$의 함수일 때 Arrhenius 계수의 구조적 비식별성은 정확히 보일 수 있다.

$$
\alpha=\ln(D_0/D_{\mathrm{ref}}),\quad
\ln(D(T)/D_{\mathrm{ref}})=\alpha-\frac{E_a}{k_BT}.
$$

D_ref는 동일 단위의 고정 기준계수 [cm²/s]; alpha는 무차원이다. 임의 Ea'에 대하여

$$
\alpha'=\alpha+\frac{E_a'-E_a}{k_BT_0}
$$

로 놓으면 동일한 T0에서 D(T0)는 같다. 따라서 그 조건에서 후속 프로파일의 점을 수천 개 측정해도 alpha와 Ea를 각각 독립적으로 구분할 수 없다. 한 온도에서 시간이 여러 개여도 D(T0) 측정 정밀도는 향상될 수 있지만 Arrhenius 두 계수의 구조적 분리는 되지 않는다. 두 개 이상의 구별되는 온도가 필요하되, 표면 공급률과 온도 교정 등 다른 계수도 불확실하면 그것만으로 충분하지 않을 수 있다. 이 결과는 위 식에서 직접 유도한 것이며 특정 Si 실험의 수치 성능은 아니다. 다중 실험으로 식별성을 해결하는 방법론 근거는 Laue et al. 위 원문 및 아래 Petrocchi et al.이다.

[제안] 계수 레지스트리에 measurement_kind = direct_tracer/profile_broadening/electrical_inverse/simulation_inverse, source_dataset_ids, fit_temperature_set, covariance, initial_profile_origin, boundary_mode, material_phase, activation_assumption, independent_of_validation를 둔다. 같은 자료에서 얻은 D와 그 자료에 대한 좋은 예측은 calibration fit이지 independent validation이 아니다.

### 3.3 2026년 실험 최적 설계(OED) — 반도체에 전용할 내용

Andrea Petrocchi, Matthias K. Scharrer, Franz Pichler, Stefan Volkwein (2026), “Optimal experimental design for large-scale inverse problems for battery models via PDE-Constrained optimization,” Optimization and Engineering, 2026-02-24, https://doi.org/10.1007/s11081-026-10076-7 ; 공개 HTML https://link.springer.com/article/10.1007/s11081-026-10076-7 .

[실험 보고] Fisher 정보 기반 입력 설계를 배터리 단입자 모델에 적용해 모의 및 실제 셀 데이터를 분석했다. 관측 가능한 정보가 서로 다른 입력을 모아 추정에 활용하며, 실제 데이터에선 모델 형태 오차 때문에 설계 효과가 제한될 수 있음을 확인했다. 연속 입력으로 준비/휴지 단계의 반복 부담을 줄이는 방법도 제시했다. 데이터는 논문 보충자료, 코드는 proprietary라고 명시되어 있다. 이 결과는 Si 공정에 대한 OED 검증이 아니다.

[수학적 정의/전용 제안] 레시피 후보 r마다 관측 벡터 y_r(깊이, 선량, 프로파일, 별도 전기 지표)를 예측하고 무차원화한 파라미터 p에 대한 Jacobian을 계산한다.

$$
S_r=\frac{\partial \mu_r(p)}{\partial p},\quad
\mathcal I=\sum_r S_r^\top\Sigma_r^{-1}S_r,\quad
\kappa=\frac{\lambda_{\max}(\mathcal I)}{\lambda_{\min}(\mathcal I)}.
$$

mu_r는 r의 예측 관측량 벡터, Sigma_r는 관측오차 공분산(각 행/열 단위는 대응 관측량 단위의 곱), p는 기준값으로 무차원화한 파라미터, I는 이 정규화에서 무차원 Fisher 정보 근사다. 서로 다른 실험의 관측오차가 상관되면 합 대신 전체 블록 공분산을 사용한다. lambda_min=0이면 kappa를 유한값으로 보고하지 않는다. 전제는 국소 선형화와 적절한 오차모형이며 전역 식별성을 보장하지 않는다.

$$
r^*=\arg\max_{r\in\mathcal R_{\mathrm{valid}}}
\left[\log\det(\mathcal I_{\rm old}+\mathcal I_r+\lambda I)-\gamma\,c_r/c_{\rm ref}\right].
$$

이 식은 우리 프로젝트에 제안하는 비용 고려 D-optimal 점수의 한 형태다. lambda>0은 계산용 무차원 정규화; I는 단위행렬; gamma는 무차원 비용 가중치, c_r는 해당 실험 비용(원 또는 장비 점유초 중 일관된 단위), c_ref는 기준비용. 이미 알지 못하는 파라미터 주변에서 local design을 수행하므로 시작점·prior에 따라 달라질 수 있다. 정규화된 determinant가 좋아도 원래 정보행렬의 rank 결손을 숨기면 안 된다. 출처(실험 설계 원리): Petrocchi et al. §2–4, https://link.springer.com/article/10.1007/s11081-026-10076-7 .

| 파라미터/구분 문제 | 추가 실험 제안 | 관측 및 통제 |
|---|---|---|
| D0, Ea | 적용창 내부 복수의 등온 조건, 각기 다른 유지시간, 동일 초기 프로파일 | 초기·후속 폭 변화/깊이, 실제 T 이력과 단위 |
| h_m, K, qr | 공급막 두께 변화 및 공급 ON/OFF 구간 비교 | 막/기판 잔류 선량, 표면 농도, 경계 교환량 |
| D(C)와 평형 D | 서로 다른 초기 선량/피크 농도, 같은 열 이력 | 전체 농도 깊이 배열, 특히 꼬리와 피크 |
| 활성화와 확산 | 열처리 전후의 SIMS 및 별도 ECV/전기 측정 | 총 농도, 활성 농도, Rs; 활성도 단독 계수 식별에 충분한지 확인 |
| 결함 기억 효과 | A→B와 B→A 순서만 변경하고 누적 열 예산을 같게 구성 | 순서 효과 및 회복 여부, 다른 경계·초기 상태 교란 통제 |
| 국소 횡방향 효과 | 동일 평균막 두께에서 계면 상태를 구분한 단면 측정 | 평균 깊이와 국소 분포, 단면 계측 오차 |

표의 레시피는 신규 측정 설계 제안이다. 문헌에서 동일 실험 전체를 우리 모형에 대해 수행한 것은 아니다. 원리는 https://doi.org/10.1007/s10800-021-01579-5 ; https://link.springer.com/article/10.1007/s11081-026-10076-7 ; Si 계면/열처리 근거 https://doi.org/10.1021/acsami.2c01801 ; https://link.springer.com/article/10.1557/s43580-025-01167-1 .

## 4. (c 계속) 실제 적용창 — 최근 사례가 축약모델을 벗어나는 조건

### 4.1 고농도 에피층의 밀리초 열처리

[실험 보고] Ueno et al. (2025), MRS Advances 10, 238–243, https://link.springer.com/article/10.1557/s43580-025-01167-1 . 이 연구는 첨단 Si:P 에피층에서 FLA와 RTA가 비슷한 면저항 개선을 가져오더라도 화학 임계깊이와 형상이 다를 수 있음을 보여준다. Fig.2c의 RTA 고농도 부근 이상 확산에 대해 저자는 선행 비활성화로 생긴 transient interstitial 가능성을 제시했다. 원인을 유일하게 확증한 결과로 확대하지 않는다. Fig.4의 1200°C 펄스 폭에 대한 깊이 제어 기울기는 해당 공정의 관측 결과이지 농도 독립 확산 방정식의 보편 선형 관계가 아니다.

[유도] 일정 공급으로 $x_{C^*}=a_0\sqrt{\Theta}$인 특수 조건에서, $a_0=2\operatorname{erfc}^{-1}(C^*/C_s)$는 무차원이다. 일정 T이면 깊이 자체는 sqrt(t)에 비례한다. 선행 폭이 있는 임의 프로파일의 “증가량”은 이 식과 다르다. Ueno의 nm/ms 숫자를 cm²/s로 바꿔 D를 얻을 수 없다. 별도 활성상태와 농도 의존/결함 모델 없이 면저항과 깊이를 동시 예측한다는 주장도 보류한다.

[부분 열람·실험 보고] “Solid-phase epitaxial regrowth of phosphorus-doped silicon by nanosecond laser annealing,” Materials Science in Semiconductor Processing 186 (2025), 109043, https://doi.org/10.1016/j.mssp.2024.109043 ; 공개 초록 https://www.sciencedirect.com/science/article/pii/S1369800124009399 . 저자 전체 목록 및 상세 표는 이번 열람에서 not found. 초록은 미리 비정질화된 Si에서 펄스 에너지의 단계적 조절로 재결정화와 활성화를 시도했음을 보고한다. 해당 자료의 원시 데이터는 공유 권한이 없다고 명시되어 있다. 이 경우 결정화 경계·열 이력·활성화를 생략한 평형 확산만으로 모델을 완결할 수 없다는 추가 challenge 사례로만 기록한다.

### 4.2 태양전지의 다층·계면

[실험 보고] Fırat et al. (2022), 위 ACS 논문과 공개 저자본 https://documentserver.uhasselt.be/bitstream/1942/37591/2/Local%20Enhancement%20of%20Dopant%20Diffusion%20From%20Poly-Si%20Passivating%20Contacts%20-%20Unmarked%20Revised.pdf , Table 1, Fig.4 등: 산화막과 재료 구조가 있는 샘플에서 단면 SSRM을 이용했다. 표의 여러 샘플은 공정 조건과 구조가 함께 달라 하나의 제어변수 효과로 단순 환원하지 않는다. 계면의 국소 경로는 표면 공급 모형 또는 공간 차원을 선택하는 데 중요한 근거다.

[초록 수준] Lu Tang, Wang Li, Yahui Tian, Fei Xue, Zengnian Xin, Qianshao Jiang, Shengjiang Pan (2022), Materials Science in Semiconductor Processing 138, 106316, https://doi.org/10.1016/j.mssp.2021.106316 . 다결정 Si 태양전지 emitter의 650–750°C 후열처리에서 면저항 변화가 고온 인 확산에서 기대하는 단순 방향과 다름을 보고했다. 상세 프로파일의 계측법/불확도와 원시 자료는 전문 접근 제한으로 not found. 이 초록은 활성화·표면 변화에 대한 진단 후보이지 정량 모델 검증 자료는 아니다.

### 4.3 운영창을 엔진의 입력 검증으로 바꾼다

| 물리적 조건 | 결과를 허용하는 게이트(제안) | 반대 조건에서 처리 | 근거 |
|---|---|---|---|
| 균일 벌크, 낮은 농도, 평형 결함 | 계수에 명시된 온도 및 경계창 내이고 초기/후속 배열과 일치 | 범위 밖 경고 및 상세 모델/실험 요구 | https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf |
| 표면막 저장고 유한, 외부 공급 존재 | 막 두께, 저장량, 계면 계수의 근거 등록 | 공급 경계 unknown → 수치 깊이를 검증된 값으로 제공하지 않음 | https://doi.org/10.1016/j.solmat.2024.112730 |
| 고농도/비평형 열처리 | 별도 활성 및 결함 상태 모델의 데이터 확보 | equilibrium_unsupported, SIMS/전기 출력 분리 | https://link.springer.com/article/10.1557/s43580-025-01167-1 |
| 핀홀·비균일 계면 | lateral morphology 또는 검증된 균질화 모델 | 국소 최대 접합 깊이 보증하지 않음 | https://doi.org/10.1021/acsami.2c01801 |
| 극단적으로 짧은 열 펄스 | 계측된 온도 이력, 물리 하위 적분, 경계 이벤트 분할 | 실제 T 미확보 시 nominal_only, 순간상태 모델의 검증 필요 | https://doi.org/10.1016/j.mssp.2024.109043 ; https://link.springer.com/article/10.1557/s43580-025-01167-1 |

공통으로 적용 가능한 농도·결함·막 두께·램프 속도 보편 수치 한계: not found. 위 표는 원문의 조건에 근거한 엔진 정책 제안이지 검증을 끝낸 모델의 인증표가 아니다.

## 5. (d) 새 공개 계측 자료 목록 — 그림, 원시값, 불확도를 구분

### 5.1 새 자료 카탈로그

| ID/자료, 저자·연도·venue | 입력 및 전후 관측 | 원시 표/그림의 위치 | 계측 및 제한/불확도 |
|---|---|---|---|
| A-DS1: Noboru Yamaguchi, Ralph Müller, Christian Reichel, Jan Benick, Shinsuke Miyajima (2024), Solar Energy Materials and Solar Cells 268, 112730, https://doi.org/10.1016/j.solmat.2024.112730 ; https://www.sciencedirect.com/science/article/pii/S0927024824000424/pdf | PIII B 또는 P의 주입 전처리 상태 대비 925°C 30 min, N2:O2=9:1 및 후속 수소화(425°C 25 min FGA 포함) 후 상태 | PDF Fig.4(B), Fig.5(P); Table 1 주입 조건; Table 3 선량 적분값; Fig.6–7 ECV 활성농도 및 Fig.8 면저항 | SIMS+ECV+4-probe. 전후는 다른 배치로 a-Si 두께가 다름. 숫자 배열, 점별 불확도, 실제 램프의 시계열 not found. 전후 동일 시편 단일 열처리 시험으로 표기 금지. |
| A-DS2: Ueno et al. (2025), MRS Advances 10, 238–243, https://link.springer.com/article/10.1557/s43580-025-01167-1 | Si:P epi 선행 비활성화 500°C/30 min, 재활성화 없음 대 FLA/RTA; 별도 FLA 2/7/9 ms series | Fig.1 온도 schematic; Fig.2c SIMS 초기 대 후속; Fig.2d Rs-Xj; Fig.4a–c 시간별 농도·깊이 | PHI ADEPT1010 SIMS, 4-probe, HR-XRD. 원시 배열은 저자에게 합당한 요청 시 제공한다고 기술. 공개 다운로드 CSV/점별 깊이 오차/전체 T(t) not found. |
| A-DS3: Barri et al. (2021권), Nanotechnology 32, 025303, https://research.tudelft.nl/files/86337476/Barri_2021_Nanotechnology_32_025303.pdf | SOI spin-on dopant, 900/915°C에서 5/10/20 s RTA 시간별 프로파일 | Fig.4 전기 계측 적합, Fig.5 ToF-SIMS 화학 프로파일, Fig.6 Arrhenius fit, Table 3 Hall 측정 | 전기 계측으로 D 추정, SIMS는 다른 관측량. 열처리 전 정량 배열과 시료별 공분산 및 교정된 점별 농도 불확도 not found. 시간 조건별 데이터이며 완전 전후쌍 아님. |
| A-DS4: Fırat et al. (2022), ACS AMI 14, 17975–17986, https://doi.org/10.1021/acsami.2c01801 ; https://documentserver.uhasselt.be/handle/1942/37591?mode=simple | 다층 태양전지 열처리 결과 및 TCAD 단면 분포 | Table 1, Fig.4 등 SSRM 단면, Supporting Information | 5–10 nm/pixel을 깊이 표준불확도로 간주하지 않음. 완전 전후 정량 배열, raw image와 점별 깊이 불확도 not found. lateral challenge. |
| A-DS5: Lee et al. (2025), Journal of Computational Science 92, 102695, https://www.sciencedirect.com/science/article/pii/S1877750325001723 | B/결함 TCAD 1100°C 10 min 순방향 및 역추정 | 공개 미리보기 §Experiments; 전문 표/그림 원시 배열 not found | 실측이 아닌 수치모델 자료. 실측 SIMS·계측오차 not found. 코드 검증 후보와 구별. |

A-DS1, A-DS2는 기존 S110의 DS1–DS5에 없던 추가 전후 그림 후보이며, 둘 다 범위 밖 사례의 관측이다. A-DS3은 계수의 다른 관측법, A-DS4는 공간 차원, A-DS5는 시뮬레이터 대 시뮬레이터용이다. 공개 그림이 있다는 사실과 독립 수치 검증이 가능하다는 사실을 동일시하지 않는다.

### 5.2 새로 확보한 직접 공개 숫자 표: 선량 수지

A-DS1의 Table 3에는 SIMS 프로파일 적분으로 계산된 면적당 농도가 공개되어 있다. 아래 B/P 두 종은 논문 수치를 그대로 옮긴 것이며 잔류율과 차이는 본 보고서의 산술 결과다. 출처: Yamaguchi et al. (2024), Table 3, https://www.sciencedirect.com/science/article/pii/S0927024824000424/pdf .

| 종 | 전 Q0 [atoms/cm²] | 후 Qf [atoms/cm²] | Qf/Q0 (계산) | Qf−Q0 [atoms/cm²] (계산) |
|---|---:|---:|---:|---:|
| B | 5.2e14 | 2.5e14 | 0.4808 | −2.7e14 |
| P | 3.8e15 | 2.3e15 | 0.6053 | −1.5e15 |

분모 Q0는 논문의 해당 원소 전처리 SIMS 적분값이고, 명목 주입량이나 전체 웨이퍼 원자 수가 아니다. 저자는 외부 확산 가능성을 제시한다. 단, 전후 다른 배치/막 두께 및 수소화까지 포함되므로 이 표만으로 손실 기구 또는 단위 면적당 경계 플럭스를 유일하게 확정할 수 없다. 적분 깊이·배경·계측 공분산과 정확한 매칭은 독립 검증 전에 확보해야 한다. 차이를 모두 Si 내부 확산계수 조정으로 설명하려는 모델은 최소한 폐쇄 경계의 보존 가정과 이 관측을 동시에 설명하지 못한다.

[제안] 범위 밖 시험에서 폐쇄 보존 모델이 예측하는 Qf/Q0=1과 이 값의 차이를 경계 정보 부족을 검출하는 신호로 활용한다. 단, 불확도/배치 차이의 정량 상한이 없으므로 실측 통계적 fail 판정이나 특정 손실량의 원인 확정은 보류한다.

### 5.3 계측 방정식과 접합 깊이 오차

[유도/제안] 기존 ISO SIMS 표준과 기기 교정(기존 보고서 5절)을 보완하여 계측 forward operator를 모형 출력에 둔다.

$$
y_i=g_c\int_0^L R_i(x-x_i-\delta_x) C(x)\,dx+b_i+\epsilon_i.
$$

yi [atoms/cm³]는 정량 계측농도; gc는 농도 축의 무차원 보정계수; R_i [cm⁻¹]는 적분 1로 정규화한 깊이응답함수(측정점 근방, 실제 기기별 교정); delta_x [cm]는 깊이 원점 오차; bi 및 eps_i [atoms/cm³]는 배경·잡음이다. 계측 응답은 실제 장비와 매질에 따라 별도 확인한다. 모형의 실제 원자 농도와 장비 응답을 포함한 관측 예측을 함께 보관하고, 결과를 맞추기 위해 깊이축을 임의 이동하지 않는다. 정량 SIMS 기준은 https://www.iso.org/standard/65114.html ; 깊이 분해능에 관한 기존 근거 https://www.iso.org/standard/41867.html . 이 특정 계측 방정식은 본 보고서의 일반화된 관측 모델 제안이며 A-DS1/2 장비 응답함수를 실측한 결과가 아니다.

임계 농도에서 하강 교차가 단순하고 local slope가 존재할 때

$$
g(x)=\log_{10}(C(x)/C^*),\quad
\delta x \simeq -\frac{\delta g(x_*)}{g'(x_*)},\quad
u_x^2\simeq u_{\mathrm{axis}}^2+\frac{u_g^2}{|g'(x_*)|^2}.
$$

깊이를 nm로 환산하면 g'는 decade/nm, ug는 decade, ux는 nm이다. 독립인 작은 오차를 가정했다. 상관, 완만한 교차, 검출한계 근처라면 전체 공분산 또는 구간/비선형 전파를 사용한다. JCGM 100:2008의 불확도 전파 원칙 https://doi.org/10.59161/JCGM100-2008E (기존 보고서와 중복하는 표준은 수식의 기준으로만 사용).

[산술 예시] Ueno 논문이 특정 FLA 프로파일에 대해 보고한 2.3 nm/decade의 abruptness를 단순한 국소 역기울기라고 가정하고, 농도오차 0.10 decade라는 가상의 계측 입력을 쓰면 농도축의 깊이 기여는 0.23 nm이다. 0.10 decade는 실측 불확도가 아니며 전체 깊이축 오차·분해능·배치 차이를 제외한 예시다. 따라서 이 예시를 이용해 0.1 nm 변화의 통계적 유의성을 주장할 수 없다. 실제 기울기 출처: https://link.springer.com/article/10.1557/s43580-025-01167-1 . 실제 A-DS2의 계측오차 구성 및 추정치: not found.

[제안] 원시 배열 대신 그림만 있을 때 figure_id, axes_unit, digitized_by, digitization_error, detection_limit, replicate_count, depth_origin, concentration_calibration, uncertainty_scope를 등록한다. 미측정값을 0 또는 다른 장비 불확도로 대체하지 않는다. 그림에서 추출한 데이터와 원시 실측 테이블을 별도 evidence type으로 둔다.

## 6. (e) 홀드아웃: 최근 제어·통계 및 의료기기 검증 방법을 적용한다

### 6.1 위험도 기반 검증

[공식 지침] US FDA (2023-11), “Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions,” https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . 2024년 공개 실무 도구 “Workflow for Assessing the Credibility of Patient-Specific Modeling in Medical Device Software,” RST24CM01.01, https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/workflow-assessing-credibility-patient-specific-modeling-medical-device-software . 이 분야는 사용 목적과 결과의 위험도에 따라 필요한 기계적 모델 신뢰성 증거를 다르게 설정한다. 의료기기 규정 자체를 이 제조 도구에 적용한다는 뜻은 아니며, 독립 ML에 대한 FDA 물리모델 지침의 인증 주장도 하지 않는다.

[제안] S110의 사용 목적을 아래처럼 구분한다. 동일 모델 파일에 무조건 verified라는 전역 상태를 붙이지 않는다.

| COU (context of use) | 사용 방식 | 통과에 필요한 증거 |
|---|---|---|
| COU-G | 게임에서 열처리 개념과 상대적인 방향 표현 | 해석해/보존 수치 검증, 모델 가정 공개, 실제 장비 정확도 문구 없음 |
| COU-E | 공정 탐색·레시피 상대 순위, 측정할 조건 추천 | 해당 구조/온도창에서 독립 프로파일 비교, 순위 및 불확도 검사 |
| COU-Q | 접합/활성 농도에 관한 공정 품질 판정 | 제품 요구 오차, 동일 경계·계측·활성 상태, 독립 홀드아웃, 검증 범위, 불확도 및 수치 수렴 충족 |
| COU-X | 미확인 고농도/새로운 적층/레이저 공정 | 실험 우선 또는 상세모델의 신규 검증, 결과는 unsupported 또는 exploratory |

이는 COU를 기준으로 검증 근거를 관리하는 내부 정책 제안이다. 실제 제품 사양과 손실함수, 비용/위험 등급별 의사결정 기준: not found. FDA 방법 차용 근거는 위 공식 URL.

### 6.2 공개 자료를 이용한 새 독립 평가 후보: H-A1

[제안: 범위 외 시험, 미실행] A-DS2 Ueno 논문의 별도 FLA 시간 조절 시리즈(Fig.4)를 이용해 9 ms 조건을 잠근 평가로 구성한다. 논문 공개 조건을 이미 읽었기 때문에 이 보고서 자체는 엄밀한 블라인드 실험이 아니며, 이후 역할 분리/새 복제 시편으로 실행해야 한다.

| 항목 | H-A1 사전 계약 |
|---|---|
| 공정 | 1.7e21 cm⁻³ epi-Si:P; 선행 500°C 30 min 비활성화; FLA assist 750°C, peak 1200°C, 명목 9 ms. 출처 https://link.springer.com/article/10.1557/s43580-025-01167-1 §Experimental, Fig.4 |
| 입력 | 비활성화 후 대응 시편의 초기 SIMS 프로파일, 실제 T(t) 전 구간, 표면 상태/막, 초기 활성농도(전기 출력 예측에 필요). 논문 Fig.2c의 비재활성화 대조는 별도 실험 계열이므로 Fig.4에 그대로 재사용할 때는 매칭 확인. 위 자료의 완전 원시 배열/실제 T(t) not found. |
| 개발 자료 | 2 ms 및 7 ms의 대응 곡선만 사용 가능. 9 ms에 맞춘 계수, 모델 선택, 오차 조정은 금지. 학습한다면 별도 fitted_surrogate 분류. |
| 독립 계수 | 벌크 평형 모형의 계수는 기존 S110의 독립 출처로 고정(예 https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ). 고농도 에피 재활성화의 독립 결함/활성화 계수 not found. FLA 프로파일을 통해 역추정한 D는 독립 물성으로 승격하지 않음. |
| 예측 관측량 | 9 ms 후 $x_{10^{19}}$ [nm] 및 초기 대비 깊이 변화 [nm]; 전체 SIMS 배열; 가능한 경우 Rs [Ω/□] 별도. 전기적 xj가 아닌 화학 임계농도임을 명시. |
| 평가 자료 | 9 ms Fig.4a,4c의 곡선/깊이 및 Fig.4b Rs. raw/계측 불확도 not found. |
| 예상 판정 흐름 | 기준 희박 모델은 입력의 고농도/활성 상태로 applicability gate를 통과하지 못할 수 있다. 이 경우 정상 동작은 검증 보류/범위 외 반환이지 관측 깊이를 임의로 맞추는 것 아님. 상세 모형으로의 승격은 새 독립 측정 후. |
| 엄밀한 평가 | 예측과 허용오차 계약을 고정한 뒤 독립 담당자가 9 ms 자료를 공개, 새 복제 실험으로 검증하는 것을 우선. 본 연구의 실제 예측값/hold-out 오차/합격 여부: not found. |

참고: 이 H-A1은 최근 공정의 공개 실험에 대한 challenge 설계다. 기존 일반 조사의 H1(평형 자료 간 교차 검증)과 목적이 다르므로 기본 물리 정확도의 실증을 대신하지 않는다.

### 6.3 H-A2: 순서 교환 시험으로 누락된 상태 검출

[제안/유도: 신규 실험, 미실행] 동일 초기 프로파일을 가진 별도 시편을 A→B와 B→A 열 이력에 배정한다. 공급·손실이 없고 동일 경계이며 D(T)만 시간에 따라 변한다면

$$
\Theta_{AB}=D(T_A)t_A+D(T_B)t_B=\Theta_{BA},
$$

$$
C_{AB}(x,t_f)=C_{BA}(x,t_f).
$$

이는 동일 확산 연산자가 시간 스칼라를 통해서만 변하기 때문에 유도되는 결과다. 실제 램프 구간도 포함해 Theta_AB=Theta_BA가 되도록 설계하고, 공간별 온도 차이와 경계 변화가 없어야 한다. 순서 효과는 이러한 조건의 위반 또는 별도 기억상태의 존재를 시사할 수 있으나 단독으로 특정 결함 메커니즘을 증명하지 않는다. 근거: 기존 NBS Fick 식 https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; Ueno의 선행 열처리 의존 사례 https://link.springer.com/article/10.1557/s43580-025-01167-1 ; 입력 설계 원칙 https://link.springer.com/article/10.1007/s11081-026-10076-7 .

구체 계획: 실제 장비 가능 여부를 확인한 후, 명목 A=900°C 1800 s, B=1000°C 600 s (본 보고서의 신규 계획값, 실측 레시피 아님), 동일 벌크 Si 종/산화막 조건, 각 팔 초기 동일 로트 대응 시편과 무열처리 대조를 사용한다. 범위 내 독립 계수(예 Naganawa 계수의 해당 종 및 온도 조건을 확인 후)를 고정하고, 실제 온도 기록·선량 및 경계 정보로 입력을 동결한다. 열 이력을 등가 Theta로 맞춘 뒤 AB/BA의 화학 임계깊이 차이 Δx_order [nm], 적분 선량 차이 [atoms/cm²], 농도 프로파일 차이 [decade]를 관측한다. 예측은 ideal model에서 Δx_order=0 nm이다. 실제 AB/BA 짝 데이터와 실측 온도 기록 및 계측 불확도: not found. 장비 운전 승인 또는 제품 공정 사양으로 제시하는 것이 아니다.

의사결정: 순서효과의 관측오차와 남은 열예산 불일치의 영향을 포함한 사전 허용범위를 넘어 차이가 확인되면, 모델의 단일 Theta 상태가 해당 조건에서 부족하다는 증거로 등록한다. 실제 시험 전후의 두 모델이 같은 계수/초기조건/경계인지 확인한다. 순서 교환이 의미 없는 고정상태 모델에 불필요한 결함 파라미터를 먼저 추가하지 않는다.

### 6.4 H-A3: 기준선의 독립 양성 시험을 유지

기존 H1의 Naganawa B 900°C/12 h 명목 유지 실험 및 독립 Haddara 계수를 사용한 비교는 기준 S110에서 이미 정의되었다. 입력 초기 배열·램프·표면경계와 독립 계수, 화학 깊이 및 선량, log-RMSE를 고정하는 구조는 유지한다. 출처: https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf ; https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; 기존 계약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S110/webgpt.md . 이번 연구는 H1을 반복해 실측값을 추출하지 않았다. 공개 그림만 존재하고 실제 T(t)/불확도 등이 결측인 문제는 여전히 남는다. 신규 A-DS의 음성/범위 외 증거와 기존 양성 후보를 별도 폴더/시험 유형으로 유지하는 것이 변화점이다.

### 6.5 판정 공차를 결과 열람 전 정한다

[제안/정의] 다음은 모델 사용 목적을 실제 판단 계약으로 옮긴 것이다. 깊이 허용오차를 임의 산업 표준으로 정하지 않는다.

$$
e_x=x_{\rm pred}-x_{\rm obs}\quad[\mathrm{nm}],\qquad
e_Q=\frac{Q_{\rm pred}-Q_{\rm obs}}{Q_{\rm obs}},
$$

$$
E_{\log C}=\sqrt{\frac{1}{N}\sum_{i=1}^N
[\log_{10}(C_{\rm pred,i}/C_{\rm obs,i})]^2}\quad[\mathrm{decade}].
$$

Q_obs는 관측된 같은 깊이 구간·동일 배경 정의의 면적당 선량, e_Q는 무차원(×100이면 %); 0이면 미정의. N은 검출한계·격자·교차 규칙을 사전 정한 유효 대응점 수이고 독립 웨이퍼 수가 아니다. e_x는 서명 오차이며, 절대오차는 |e_x| nm. 반복 실험 m개가 있으면 RMSE_x = sqrt(sum(e_x,k²)/m) nm; m은 독립 평가 가능한 시편 수다. 단일 프로파일 점들을 독립 실험처럼 세지 않는다.

사용 목적의 허용 상한 tau_app [nm]을 먼저 정한다. 품질 기준까지의 거리, 구분해야 하는 최소 레시피 간 깊이 차이, 실제 계측 분해능, 거짓 합격/불합격 비용을 근거로 삼는다. tau_app 자체는 측정값의 오차가 크다는 이유로 늘리지 않는다. 전체 불확도는 u_exp, u_input, u_num을 독립으로 볼 수 있는 경우 제곱합으로 하고, 공유 교정 등은 공분산을 포함한다. U=k u_val [nm]는 정해진 coverage의 확장 불확도. 출처: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; FDA 사용 목적 및 위험도 지침 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

$$
\begin{cases}
\mathrm{pass}, & |e_x|+U\le\tau_{\rm app}\\
\mathrm{fail}, & |e_x|-U>\tau_{\rm app}\\
\mathrm{inconclusive}, & \text{otherwise or missing inputs}
\end{cases}
$$

예시로 COU-E에서 tau_app=5 nm라고 가정하고 수치 수렴 허용분을 0.5 nm로 배정할 수 있다. 관측 전의 가상 계약이며 산업 기준/우리 제품에서 확정된 값이 아니다. 예시 |e_x|=3 nm, U=1 nm이면 pass; |e_x|=5 nm, U=1 nm이면 inconclusive; |e_x|=7 nm, U=1 nm이면 fail. 불확도 자료 자체가 없으면 세 경우 모두 판정을 보류할 수 있다. 0.1 nm 수준의 FLA 제어를 검증하는 COU-Q에는 이 예시 공차를 그대로 적용할 수 없다. 실제 제품에 적합한 tau_app: not found. 화학적 깊이를 맞췄다는 이유로 전기적 활성이나 수지 보존 실패를 통과시키지 않는다.

순서 효과 시험에는 사전 정의한 $\tau_{\rm order}$ [nm]와 $U_{\rm order}$ [nm]를 별도로 설정한다. 독립성의 근거가 없거나 T(t) 차이가 충분히 통제되지 않으면 inconclusive. H-A1/H-A2/H-A3의 자료 준비, 예측 코드, 계수, 허용오차, 데이터 분할, 관측 정의, 해시를 사전 동결한다. 한 번 결과를 보고 수정한 모델은 해당 자료에 대해 보정 상태로 남기고 새로운 시험을 확보한다.

## 7. 2021–2026 과학 ML: 가속기와 검증 대상의 구분

### 7.1 직접 도펀트 PINN 연구

[부분 열람] Lee et al. (2025), Journal of Computational Science 92, 102695, https://doi.org/10.1016/j.jocs.2025.102695 ; 출판사 공개 섹션 https://www.sciencedirect.com/science/article/abs/pii/S1877750325001723 . 논문은 도펀트와 점결함의 결합 PDE를 PINN으로 풀고 TCAD를 활용하여 계수를 역추정·후보정하는 방법을 제시했다. 이 연구의 실험이라는 표현이 실제 웨이퍼 계측으로 얻은 독립 물성을 뜻한다고 확대하면 안 된다. 공개 §Experiments에서 사용한 학습/평가 데이터는 TCAD 모의자료로 설명된다. 정확도 숫자 전체, 독립 SIMS 실측, 재현용 소스·원시 데이터, 학습비와 실장비 비용을 포함한 속도 비교: not found.

[제안] 우리 공통 물리 엔진에서 ML을 채택하더라도 물리 솔버의 상태·경계 API와 근거 레지스트리 밖에서 단독으로 깊이만 출력하는 방식은 우선순위가 낮다. 제안하는 학습 손실의 예:

$$
\mathcal L=w_d L_{\rm data}+w_p L_{\rm PDE}+w_b L_{\rm BC}+w_q L_{\rm balance}.
$$

각 손실은 그에 해당하는 농도, 잔차, 플럭스, 선량 기준값으로 무차원화한다. w는 사전 명시하는 무차원 양의 가중치. 예를 들어 $L_{\rm balance}=[(Q_f-Q_0-\int(J_s-J_L)dt)/Q_{\rm ref}]^2$이며 Q_ref>0 [atoms/cm²]. 이것은 우리 설계 예시이지 Lee 논문의 정확한 손실함수 전재가 아니다. Soft penalty가 작은 것만으로 보존·양수·경계 조건의 절대 만족을 보증하지 않는다.

### 7.2 SciML의 검증 벤치마크

Makoto Takamoto, Timothy Praditia, Raphael Leiteritz, Daniel MacKinlay, Francesco Alesiani, Dirk Pflüger, Mathias Niepert (2022), “PDEBench: An Extensive Benchmark for Scientific Machine Learning,” NeurIPS 35, Datasets and Benchmarks Track, https://proceedings.neurips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html ; 코드 https://github.com/pdebench/PDEBench . 데이터/생성기와 FNO, U-Net, PINN, gradient-based inverse baselines 등으로 다양한 PDE와 초기·경계조건을 비교하는 사례다. 물리 데이터는 수치 계산 벤치마크이며 Si 실측 프로파일의 대체가 아니다.

Aditi S. Krishnapriyan, Amir Gholami, Shandian Zhe, Robert M. Kirby, Michael W. Mahoney (2021), “Characterizing Possible Failure Modes in Physics-Informed Neural Networks,” NeurIPS 34, https://papers.nips.cc/paper_files/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html . 여러 PDE 시험에서 일반 PINN의 학습이 물리 손실항의 최적화 문제로 실패할 수 있으며 점진적 정규화 및 순차 예측 개선책을 제안했다. 이 논문은 단순 Fick 1D 모델에 PINN이 무조건 실패함을 뜻하지 않는다. 우리 엔진의 비용·오차에 대한 실측 비교가 필요하다.

[제안] 벤치마크를 다음 4종으로 분리한다.

| 비교 모드 | 기준 | 채택 규칙 |
|---|---|---|
| analytic | 일정 공급/유한량/선형 열예산 정확해 | 수치 구현 오류 및 상태복원 |
| reference solver | 수렴한 보존형 1D 또는 적합한 다층/결함 모델 | 솔버 간 오차; 실험 정확도 주장 금지 |
| calibration | 개발에 사용한 실측 레시피/TCAD | 보정 상태로만 표기 |
| independent physical | 완전히 분리된 로트·온도·경계의 실측 | 목적별 검증 게이트 충족시에만 실측 accuracy 승격 |

추천 지표: 최종 깊이 nm, 전체 형상 decade, 선량 잔차 atoms/cm², 경계조건 위반, positivity, 복원 재현성. 가속률 $S=t_{\mathrm{base}}/t_{\mathrm{candidate}}$ (무차원)는 같은 하드웨어, 정확도 조건, 입력/출력 범위, 데이터 준비·후처리 포함 여부를 맞춰 측정한다. 학습 비용 amortization까지 포함하면 $t_{\mathrm{candidate,total}}=t_{\mathrm{train}}+n\,t_{\mathrm{infer}}$, $t_{\mathrm{base,total}}=n\,t_{\mathrm{base}}$이며 각 t는 s, n은 실행 요청 수다. t_base>t_infer일 때 손익분기 실행수 $n>t_{\mathrm{train}}/(t_{\mathrm{base}}-t_{\mathrm{infer}})$; 준비/교정/메모리 비용이 있으면 별도 포함한다. 이 식은 비용 회계 유도이고 어떤 속도 수치도 실측하지 않았다. 보존형 1D 대비 PINN/FNO의 S110 엔진 내 속도 및 실제 접합 깊이 정확도: not found.

권고: 기본 1D 해가 이미 저렴한 상황에서는 ML을 먼저 개발할 경제적 이유가 확인되지 않았다. 반복적인 다층·결함 TCAD 또는 역추정에서만 후보로 올리고, 위 비교를 수행한다. 출처(벤치마크 및 학습 한계): https://proceedings.neurips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html ; https://papers.nips.cc/paper_files/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html ; https://doi.org/10.1016/j.jocs.2025.102695 .

## 8. 제조 시뮬레이터 적용: 시간·경계·검증 자료를 하나의 기록으로

### 8.1 물리시간 스케줄

[유도/제안] 1D 선형 평형모델에서는 공장 이벤트의 물리 구간 [tn,tn+1]에 대하여

$$
\Theta_{n+1}=\Theta_n+\int_{t_n}^{t_{n+1}} D(T(t))dt.
$$

온도·경계가 바뀌는 이벤트에서 구간을 분할한다. 임의 공급/농도 의존/계면 저장고가 있으면 현재 C 배열, qr, 내부 상태를 저장하여 다음 구간의 초기값으로 넘긴다. 균일 간격 유한체적의 업데이트 예:

$$
C_i^{n+1}=C_i^n+\frac{\Delta t}{\Delta x}
(J_{i-1/2}^n-J_{i+1/2}^n).
$$

Delta t [s], Delta x [cm], J [atoms/(cm²·s)]. 이는 명시 업데이트 예시이며 실제 강성, 비선형 경계 및 양수성에 따라 안정한 하위 적분/암시 기법을 선택한다. 상수 D, 균일 1D 격자, 표준 FTCS interior에서 D Delta t/Delta x²≤1/2가 안정 조건이라는 수학적 기준을 적용할 수 있으나 실제 경계·비선형 모델의 충분조건이라고 보장하지 않는다. 계산은 예를 들어 푸리에 모드의 증폭인자 $G=1-4(D\Delta t/\Delta x^2)\sin^2(k\Delta x/2)$에서 |G|≤1을 요구해 얻는다(k는 파수 [cm⁻¹]). 실험 안정성/모델 정확도는 수치 안정성과 별도다. 수송·경계 이산화의 참고: https://doi.org/10.2320/matertrans.MT-M2025025 ; 기본 확산식 https://staff.bath.ac.uk/ensdasr/PAPERS/Crank-The-Mathematics-of-Diffusion.pdf .

### 8.2 레지스트리 및 판정 상태

| 모듈 | 추가할 필드 |
|---|---|
| material_state | species, crystal_phase, depth_origin, film_regions, topology_flag, C_total[], C_active[]/null, background, damage_state/unknown |
| source_boundary | mode = Dirichlet / closed / flux / finite_reservoir / layered / unknown; qr, hr, K, hm, source_history; coefficient_source |
| thermal_history | actual T(t) 또는 nominal_only, clock_source, segment_events, units, uncertainty |
| coefficient_registry | species, phase, temperature_window, concentration_window, boundary_window, measurement_kind, parameter_covariance, fit_dataset_id, evidence_grade |
| model_selection | assumptions_checked, out_of_domain_reason, higher_fidelity_route, model_version |
| observations | chemical_threshold_depth, net_active_junction_depth_or_null, dose, Rs, profile, metrology_operator, uncertainty |
| evaluation | COU, independent_dataset_id, split_role, frozen_input_hash, prediction_hash, tolerance, num_convergence, verdict |

다음 상태값을 분리하는 것이 핵심이다: math_verified, calibrated, experimentally_validated_for_COU, unsupported, inconclusive. 코드 구현이 존재하거나 모형이 하나의 데이터와 맞았다고 experimentally_validated로 승격하지 않는다. 이 구조는 Laue의 계수 식별성과 FDA 신뢰성 방법의 전용 설계다. https://doi.org/10.1007/s10800-021-01579-5 ; https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/workflow-assessing-credibility-patient-specific-modeling-medical-device-software .

### 8.3 신규 구현·실험 순서(우선순위는 연구자 제안)

1. 기존 선형 모델과 해석해, 단위·수지·열예산·복원 시험을 유지한다.
2. finite_reservoir/layered 경계 인터페이스와 화학/활성 출력 분리를 추가한다. 실제 계수가 없으면 미검증 상태로 둔다.
3. 새 자료 A-DS1–5를 증거 유형과 함께 등록하고, 기존 H1에 필요한 실제 계측 자료를 확보한다.
4. 독립 계수 레지스트리에서 벌크와 SOI 전기 역추정치, TCAD 보정치를 분리한다. 두 온도 이상과 공급량·결함 조건 분리를 우선해 식별성을 확인한다.
5. H-A1 범위 외 시험과 H-A2 순서 시험을 수행한다. 그 결과가 요구하는 상태만 추가한다.
6. 실제 계산 비용이 병목일 경우에만 TCAD/PINN surrogate를 동일 기준으로 벤치마크하고, 실측 검증 증거는 별도로 관리한다.

이는 시뮬레이터의 현재 코드 상태나 완료를 주장하지 않는 작업 순서다. 참조 근거: https://doi.org/10.2320/matertrans.MT-M2025025 ; https://doi.org/10.1007/s10800-021-01579-5 ; https://link.springer.com/article/10.1007/s11081-026-10076-7 ; https://doi.org/10.1016/j.jocs.2025.102695 .

## 9. 연도별 연구 동향과 전용 금지선

| 연도 | 이 조사에서 확인된 연구 | 우리에게 전달되는 내용 |
|---|---|---|
| 2021 | Laue et al. J Appl Electrochem https://doi.org/10.1007/s10800-021-01579-5 ; Krishnapriyan et al. NeurIPS https://papers.nips.cc/paper_files/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html ; Barri et al. 2021권 https://doi.org/10.1088/1361-6528/abbdda | 물성 식별의 실패 조건, ML 학습 한계, 전기 추정치와 SIMS의 구별. Barri는 2020 온라인 선출판. |
| 2022 | Fırat et al. ACS AMI https://doi.org/10.1021/acsami.2c01801 ; Takamoto et al. NeurIPS https://proceedings.neurips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html ; Tang et al. https://doi.org/10.1016/j.mssp.2021.106316 | 국소 계면 효과, 표준화된 수치 벤치마크, 전기 응답이 확산 깊이와 동일하지 않음. |
| 2023 | Yamamoto–Nishimoto 일본어 철강 연구 https://www.jstage.jst.go.jp/article/jinstmet/87/5/87_J2022046/_article/-char/en ; FDA 최종 지침 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions | 표면 플럭스/고체 확산 분리, 위험 기반 credibility. |
| 2024 | Yamaguchi et al. Solar Energy Materials and Solar Cells https://doi.org/10.1016/j.solmat.2024.112730 ; FDA workflow https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/workflow-assessing-credibility-patient-specific-modeling-medical-device-software | 다층 전후 선량 비교와 독립 검증 절차의 사용 목적 구분. |
| 2025 | Ueno et al. MRS Advances https://link.springer.com/article/10.1557/s43580-025-01167-1 ; Lee et al. J Comput Sci https://doi.org/10.1016/j.jocs.2025.102695 ; Yamamoto–Nishimoto 영어판 https://doi.org/10.2320/matertrans.MT-M2025025 | ms 제어, 재활성화, 물리 기반 보정, 공급/확산 최적화. 철강 영어판은 2023 초판의 별도 독립 실험이 아니다. |
| 2026 | Petrocchi et al. Optimization and Engineering https://link.springer.com/article/10.1007/s11081-026-10076-7 | 최적 입력 설계, 모의와 실제 데이터의 괴리 고려. 2026년의 독립 벌크 B/P/As 물성 및 실측 홀드아웃을 모두 갖춘 새로운 완전 세트: not found. |

이 표는 이번에 확인한 최근 논문의 선별된 연표다. 출판물 전수조사, 분야 전체의 증가율, 산업 표준으로의 채택률을 주장하지 않는다.

## 10. 남은 공백 및 연구자의 결정 공개

| 요청 항목 | 이번 관점에서 추가된 것 | 아직 부족한 것 |
|---|---|---|
| (a) 경계·초기/열 측정 | 막 재고, 계면 topology, 실제 펄스 시계열, 전기 출력 분리 | 실제 장비별 T(t), 공급 플럭스 및 막 매칭 자료 not found |
| (b) 식과 compact model | 유한 저장고와 계면 전달, 농도/결함 상태 확장, 무차원 진단 | Si 계면 전달식 및 단일 활성 상태의 독립 검증 not found |
| (c) 계수와 운영창 | SOI의 전기 역추정 D 범위, ms FLA 성능, OED로 구분할 계수 | 최신 독립 평형 B/P/As의 전체 표·공분산, 범용 계면/활성 계수 not found |
| (d) 공개 전후 데이터 | A-DS1 Fig.4–5/Table 3, A-DS2 Fig.2c/4, 추가 시간/공간 비교 자료 | 모두의 원시 배열, 실제 온도 시계열, 점별 깊이/농도 불확도 not found |
| (e) hold-out | H-A1 FLA 범위 외, H-A2 순서 교환, 기준 H1 유지 및 COU 별 판단 | 새 독립 물리 홀드아웃을 실제 실행한 예측/오차/합격 결과 not found |

이번 연구에서 임의로 결정한 것은 우선순위, 유한 저장고의 선형화 구조, 가상의 활성화 상태, OED 점수, COU 등급, H-A1의 평가 데이터 구분, H-A2의 계획 온도/시간, 5 nm/0.5 nm 공차 예시다. 이 값들은 측정값 또는 인증된 조건이 아니며 프로젝트 담당자가 확인해야 한다. 원시 데이터 추출 및 시뮬레이션 실행은 하지 않았다. 일부 PDF 이미지 요청 및 출판사 전문 접근이 실패했으므로 해당 출처의 열람 가능 범위를 위에 적었다. 독립 실측 정확도를 달성했다고 판정하지 않는다. 이웃 분야의 물성 숫자, 기계학습 성능, 규제 지침의 권위를 Si 공정 보증값으로 옮기지 않는다.

## 11. 최종: 이 관점이 우리 경우에 바꾸는 것 → 근거 URL

| 변경 권고 | 출처 |
|---|---|
| 표면 공급/저장고/계면 전달과 고체 확산을 분리하고 경계 모드를 전환 | https://doi.org/10.2320/matertrans.MT-M2025025 ; https://doi.org/10.1016/j.solmat.2024.112730 |
| 평균 1D 모델의 국소 깊이 적용 제한; 계면 topology gate 추가 | https://doi.org/10.1021/acsami.2c01801 |
| 독립 물성, 전기 역추정 유효값, TCAD 보정을 서로 다른 레지스트리 유형으로 저장 | https://doi.org/10.1088/1361-6528/abbdda ; https://doi.org/10.1007/s10800-021-01579-5 ; https://doi.org/10.1016/j.jocs.2025.102695 |
| 여러 온도·공급·초기농도·순서에 대해 식별성을 검사하고 비용 고려 실험 설계 | https://doi.org/10.1007/s10800-021-01579-5 ; https://link.springer.com/article/10.1007/s11081-026-10076-7 |
| A-DS1 전후 선량 및 A-DS2 FLA SIMS/면저항을 새 범위 외 시험으로 등록 | https://www.sciencedirect.com/science/article/pii/S0927024824000424/pdf ; https://link.springer.com/article/10.1557/s43580-025-01167-1 |
| 활성농도/화학농도 및 물리 ms 펄스/공장 이벤트 시계를 구분 | https://link.springer.com/article/10.1557/s43580-025-01167-1 ; https://doi.org/10.1016/j.mssp.2024.109043 |
| H-A1, H-A2를 추가하되 기존 H1의 독립 양성검증과 분리; 실측 미확보시 보류 | https://link.springer.com/article/10.1557/s43580-025-01167-1 ; https://link.springer.com/article/10.1007/s11081-026-10076-7 ; https://www.appi.keio.ac.jp/Itoh_group/publications/pdf/MNJJAP08.pdf |
| 모델 검증 결과를 사용 목적별로 부여하고 공차·불확도·분할을 사전 봉인 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/workflow-assessing-credibility-patient-specific-modeling-medical-device-software ; https://doi.org/10.59161/JCGM100-2008E |
| PINN/신경연산자를 실측 대체가 아닌 벤치마크된 가속·보정 후보로 제한 | https://doi.org/10.1016/j.jocs.2025.102695 ; https://proceedings.neurips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html ; https://papers.nips.cc/paper_files/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html |
