---
id: X045-webgpt-critic
question_id: X045
domain: manufacturing-processes
source: webgpt-critic
title: 금속 적층 제조의 잔류응력과 변형
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #22 — 다른 제조 산업에서도 축약 물리 모델이 실측 잔류응력과 형상 오차를 예측하는지 시험할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X045 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# LPBF 층별 열·기계 축약 모델의 반증 보고서

**조사일:** 2026-11-28. **대상:** 공장 시뮬레이터의 레이저 분말베드융합(LPBF) 공정 어댑터. **질문:** 층별 열 이력과 비가역 변형을 축약해 잔류응력과 부품 변형을 예측할 때, 어떤 조건에서 그 모델의 답을 믿으면 안 되는가?

## 0. 결론 — 성공 사례보다 먼저 정의할 기각 조건

고유변형률(inherent strain, IS)은 빠른 부품 변형 계산의 유력한 방법이다. 그러나 **한 캔틸레버의 처짐을 거의 완벽하게 맞춘 고유변형률이 다른 형상의 처짐이나 내부 응력까지 맞힌다는 결론은 성립하지 않는다.** Hassila 등의 IN718 연구에서는 보정 지점 상대오차가 0.5% 미만이었으나 브리지 최대 처짐의 IS 예측 오차는 스캔 방향에 따라 27%, 18%였다. 층 전체를 균일하게 가열한 열·기계 모델은 두 스캔 방향의 차이를 사실상 소거했다. 한편 트랙 수준 모델도 모든 방향의 응력에서 우월하지는 않았다. (Hassila et al., 2024, Materials 17, 6265, https://doi.org/10.3390/ma17246265 ; https://uu.diva-portal.org/smash/get/diva2%3A1953803/FULLTEXT01.pdf )

따라서 우리 엔진의 최초 채택 조건을 '하나의 시편에서 맞음'이 아니라 **'형상이 다른 미사용 시편에서 독립 응력과 변위를 모두 맞힘'**으로 바꿔야 한다. 열 이력의 사전 입력이 없는 모델에 공정조건 최적화 권한을 주지 않고, 응력 검증을 통과하지 않은 변위 모델은 형상 스크리닝 전용으로 제한하는 것이 이 보고서의 권고다. 근거: 위 Hassila 연구 및 표면 아래 응력을 놓친 MIS 연구, Molavi-Zarandi et al., 2025, Journal of Materials Research and Technology 37, 1257–1275, https://doi.org/10.1016/j.jmrt.2025.06.062 .

| 반증 대상 | 관측되거나 수학적으로 가능한 반례 | 우리 엔진의 판정 |
|---|---|---|
| 캔틸레버 보정 성공 = 일반 형상 성공 | IN718 IS의 브리지 18–27% 최대 처짐 오차. https://doi.org/10.3390/ma17246265 | 별도 형상 검증 없이는 전이 미검증 |
| 표면 처짐/응력 일치 = 내부 응력 일치 | MIS가 표면 응력은 맞추나 깊이 방향 인장 응력과 최대값을 놓침. https://doi.org/10.1016/j.jmrt.2025.06.062 | 내부 응력 관측을 필수 항목으로 |
| 열량 합계 일치 = 같은 열 이력 | 스캔 순서를 잃은 층 모델과 방향 의존 실측의 불일치. https://doi.org/10.3390/ma17246265 | 동일 에너지 지표로 레시피 동등 처리 금지 |
| 작은 계산층 = 참값으로 수렴 | 묶음층 두께 변경이 IS의 공간적 분포도 바꿔 단조 수렴을 보장하지 않음. https://doi.org/10.1007/s40964-026-01860-z | 공간/시간 이산화와 모델 형식 오차를 분리 |
| 응력 저감 = 품질 향상 | 재용융 응력 감소와 공극, 표면 개선과 인장응력 증가의 동시 관측. https://doi.org/10.1016/j.matdes.2022.110386 ; https://doi.org/10.3390/ma13153348 | 응력만 최적화하지 않음 |
| AM-Bench 수상 = 모든 측정량 검증 | 2022 RS는 두 방향 회절 탄성변형률 과제이며 전체 응력장이 아님. https://doi.org/10.1007/s40192-024-00388-w | strain, stress, deflection 등급 분리 |

### 0.1 조사 범위와 근거 등급

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X045/webgpt.md (GitHub에서 master의 blob 3e7b17b495c7b1d483182c999db066ab9117c2eb 열람)을 먼저 확인했다. 그 보고서의 열수지·IS/MIS·입력 목록·기준 데이터 안내를 그대로 다시 쓰지 않고, 보정에서 예측으로 넘어갈 때 실패한 사례, 음의 결과와 잘못된 해석을 우선 조사했다. Hassila, Molavi-Zarandi, AM-Bench 2018·2022 종합 평가, 스캔 전략 및 재용융 반례, 에너지 지표의 한계는 이 관점에서 추가한 핵심 문헌이다. NIST 공식 과제와 기존 문헌 일부는 반례의 정확한 의미를 확인하는 데 필요한 만큼 재사용했다.

- **[확립]** 보존식, 소변형 연속체 평형, 선형 역문제에서의 수학적 비식별성. 해당 식의 가정 안에서 성립하며 실제 LPBF의 정확도를 자동으로 증명하지 않는다.
- **[실무]** 층 묶음, IS, 블록 열원, 온도 의존 물성, 응력 해방 후 변위 비교 등 사용되는 축약 방법. 적용 사실과 성공 여부는 별개다.
- **[관측 반례]** 원 연구의 실측 비교에서 실제로 나타난 오차, 놓친 효과 또는 서로 상충하는 경향. 원 논문의 대상과 분모를 명시한다.
- **[논쟁/미확인]** 모든 형상·합금·스캔 조건으로의 일반화, 보편적 정확도·속도, 공개 파일 미확보. 문헌을 찾지 못한 것은 부존재의 증명이 아니다.
- **[제안]** 본 엔진의 상태 계약, 검증 규칙, 수식으로 구성한 반례, 임시 허용오차. 논문의 공인 기준인 것처럼 인용하지 않는다.

가정: 먼저 정상 융합이 이루어진 금속 LPBF의 거시적 잔류응력 및 형상변형만 고려한다. 첫 재현 대상은 IN718이고, 응력의 기준 상태는 적층 완료 및 냉각 후 기판 결합 상태, 변위의 기준은 명시된 부분 절단 후이다. 균열·좌굴·키홀·용융풀 유동·재료 상변태·기공·후열처리가 중요한 조건은 축약 모델의 별도 자격 검증 대상으로 둔다. 이러한 범위 설정은 프로젝트 제안이다. 기존 조사에서 명시한 공정 경계와 일치한다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X045/webgpt.md .

이번에는 실제 해석 실행, 원시 바이너리 전체 다운로드 및 파싱, A/B 실측을 수행하지 않았다. 계산한 수치는 공개된 표의 산술 재계산 또는 명시한 수학적 예제뿐이다. 논문 상세 표나 PDF 그림에서 확인하지 못한 수치, 불확실성, 계산조건은 not found로 남긴다. 일부 공개 PDF의 웹 페이지 이미지 확인은 실패했으나 접근 가능한 텍스트와 출판사/기관의 원문을 구분하여 이용했다.

---

## 1. 가장 강한 반례: 보정된 IS의 형상 전이 실패

### 1.1 IN718 캔틸레버에서 브리지로 — Hassila et al. (2024)

C. Hassila, A. Malmelöv, J. Andersson, J. Hektor, M. Fisk, A. Lundbäck, U. Wiklund (2024), Materials 17(24), 6265. 원문 및 저자 공개 원문: https://doi.org/10.3390/ma17246265 ; https://uu.diva-portal.org/smash/get/diva2%3A1953803/FULLTEXT01.pdf .

이 연구의 중요성은 서로 다른 논문들의 평균 정확도를 비교한 것이 아니라 동일 연구에서 IS, 층 단위 열·기계 모델, 해치 단위 열·기계 모델을 실측과 대조했다는 점이다. IN718 캔틸레버의 방향별 변형을 보정한 후 브리지 형상과 벽의 응력으로 확장하였다. 다만 사전등록된 완전 블라인드 연구임을 확인할 수는 없으므로 **형상 전이 실험**이지 독립적인 블라인드 검증의 완성이라고 부르지 않는다. 출처: 위 원문.

| 보정 조건 및 수치 | 의미 |
|---|---|
| Simufact Additive 2022.1, 0.5 mm voxel | 이 연구의 특정 도구·이산화 조건. 보편 메시 크기 아님 |
| 스캔 방향별 캔틸레버 3개, 자유단에서 5 mm 지점 평균 처짐: XX 2.8 mm (SD 0.13 mm), YY 2.4 mm (SD 0.073 mm) | 보정 데이터의 개체 변동을 보여줌. SD는 확장 측정불확실성이 아님 |
| Newton–Raphson 보정의 보정점 상대오차 0.5% 미만 | 학습/보정 오차이지 외삽 정확도가 아님 |
| IS의 스캔 방향 성분 −0.011, 횡방향 −0.007, 전단 0 가정 | 해당 조건에서 식별한 무차원 값. 모든 IN718 물성으로 복사 금지 |
| 두께 방향 성분은 캔틸레버 보정에서 직접 식별하지 못함 | 응력의 세 방향 성분에 대한 정보 부족 |

위 표 전체 출처: Hassila et al. (2024), IS 보정 방법 및 결과, https://doi.org/10.3390/ma17246265 ; https://uu.diva-portal.org/smash/get/diva2%3A1953803/FULLTEXT01.pdf .

다른 형상인 브리지의 최대 처짐은 다음과 같다. 원 논문 Table 3의 값이며 상대오차는 실측 최대 처짐을 분모로 한 저자 보고 반올림 값이다.

| 스캔 | 실측 최대 (mm) | 해치별 해석 (mm; 오차) | 층별 해석 (mm; 오차) | IS 해석 (mm; 오차) |
|---|---:|---:|---:|---:|
| XX | 1.84 | 1.65; 10% | 1.05; 43% | 1.35; 27% |
| YY | 1.31 | 1.06; 19% | 1.05; 20% | 1.07; 18% |

출처: https://doi.org/10.3390/ma17246265 (Table 3) ; https://uu.diva-portal.org/smash/get/diva2%3A1953803/FULLTEXT01.pdf .

이 표는 전체 변위장 RMSE, 평균 표면 변위, 응력 RMSE가 아니다. 측정량 $d=\max_{\mathcal S}|u_z|$ [mm]를 원 연구의 비교 방향 및 측정 영역 $\mathcal S$에서 정의할 때, 표의 오차는

$$
e_{\mathrm{rel}}=100\frac{|\hat d-d|}{|d|}\ [\%].
$$

(원 논문 결과의 지표를 설명하기 위한 표현이며 측정 영역·기준축은 원 논문을 따라야 한다.)

동일 표에서 본 보고서가 추가 계산한 반례:

| 지표 | 실측 | 해치별 | 층별 | IS |
|---|---:|---:|---:|---:|
| XX 최대 처짐의 절대오차 (mm) | — | 0.19 | 0.79 | 0.49 |
| YY 최대 처짐의 절대오차 (mm) | — | 0.25 | 0.26 | 0.24 |
| 방향 간 최대 처짐 차이 $d_{XX}-d_{YY}$ (mm) | 0.53 | 0.59 | 0 | 0.28 |
| 실측 방향 차이 대비 예측 방향 차이 | 100% | 약 111% | 0% | 약 53% |

산술 근거: 위 Table 3, https://doi.org/10.3390/ma17246265 . 차이의 비율은 개별 해석의 총 정확도가 아니며 이 두 스캔의 처짐 대비 효과만 나타낸다.

**반대 결론:** 방향 민감도 자체가 제거되는 축약법이라면 정확도가 조금 나쁘다는 것보다 더 큰 문제다. 스캔 방향 변경 레버의 효과가 모델에서는 0이 되어 의사결정 순위를 잘못 내릴 수 있다. IS의 방향 텐서를 회전시켜도 차이 크기는 과소예측될 수 있다. 실측 목적이 방향 선택이라면 평균 처짐의 적합도가 아닌 방향 간 차이를 별도 검증해야 한다.

### 1.2 더 세밀한 모델이 모든 응력 성분에서 우월하지 않다

같은 연구의 벽 응력 비교에서는 길이 방향 $\sigma_{xx}$의 경향을 여러 방법이 상당 부분 재현하지만 IS의 두께/적층 관련 $\sigma_{zz}$ 예측은 부정확하고, 일부 $\sigma_{zz}$ 비교에서 층별 방식이 해치별 방식보다 가까웠다. 브리지 변위에서는 해치별 방식이 층별 방식보다 대체로 낫더라도 응력에 대해 단순히 그 정확도 서열을 옮길 수 없다. 실측 회절의 두께 방향 평균과 모델의 중간면 값을 비교한 경우 등 측정 연산자 차이도 살펴야 한다. 출처: Hassila et al. (2024), https://doi.org/10.3390/ma17246265 .

- 전 응력장 절대 RMSE [MPa], 동일 공분산을 사용한 신뢰구간, 각 형상의 최대 처짐 확장불확실성: **not found** (이번에 확인한 원문 부분 기준).
- 따라서 위 표의 0.19 mm를 새 제품의 0.1 mm 공학 허용오차와 비교하는 것은 명목상 경고의 예가 될 수 있으나 측정불확실성을 반영한 공식 기각이라고 선언할 수는 없다.
- 독립 형상 재현을 다른 연구팀이 완전히 같은 파일·레시피로 다시 수행한 논문: **not found**. 확인된 것은 해당 연구의 실측 반례다.

### 1.3 깊이 방향 응력: 표면만 맞는 MIS

Molavi-Zarandi, Bonakdar, Mohammadtaheri, Bagheri, Sedaghati (2025), Journal of Materials Research and Technology 37, 1257–1275, https://doi.org/10.1016/j.jmrt.2025.06.062 ; https://www.sciencedirect.com/science/article/pii/S223878542501484X .

IN625의 10 × 10 × 10 mm 쿠폰에 대해 공정변수와 깊이별 잔류응력을 비교한 연구다. 제시한 수정 고유변형률 접근은 표면에서 양호한 일치를 보이나 표면 아래 인장응력을 작게 예측했고, 실측에서 나타난 약 1000 µm 깊이의 응력 최대를 충분히 재현하지 못했다. 이 연구의 계산층은 물리층 7개를 묶은 조건이며, 조사한 공정 조건은 다음과 같다.

| 광출력 P (W) | 스캔 속도 v (mm/s) | P/v (J/mm; 본 보고서 계산) |
|---:|---:|---:|
| 200 | 1500 | 0.1333 |
| 200 | 1000 | 0.2000 |
| 200 | 750 | 0.2667 |
| 100 | 1000 | 0.1000 |

출처: 위 논문 https://doi.org/10.1016/j.jmrt.2025.06.062 . P/v는 명령 광출력/이동속도의 선 에너지이며 흡수율·빔·해치 간격을 포함하지 않는다. 비교 깊이 0, 1, 2, 3 mm에서 XRD 결과를 제시한다. 실제 깊이별 독립 오차의 공통 RMSE, 개별 확장불확실성, 동일 조건 계산 시간: **not found**. IN625 결과를 IN718의 수치적 오차 한계로 옮기지 않는다.

이 반례는 모든 MIS 변형식의 실패라는 결론을 지지하지 않는다. 오히려 **표면 맞춤에 유리한 보정점만 가진 실험이 깊이별 응력 추정의 잘못을 감지하지 못할 수 있음**을 지지한다. 표면과 깊이의 관측 종류를 따로 요구하라.

---

## 2. 왜 표준 축약 모델이 실패하는가 — 가정으로부터 직접 도출한 반증

아래 수식은 기존 X045에서 정의한 연속체 방정식을 전부 복제하는 대신, 그 식이 제거하는 정보를 찾아내는 최소 구성이다. 물리적 근거 문헌은 다음과 같다. 순차 열원과 방향 효과: Hassila (2024) https://doi.org/10.3390/ma17246265 ; Bayat et al. (2020), Additive Manufacturing 36, 101508, https://doi.org/10.1016/j.addma.2020.101508 . 비탄성 이력/보정: Dong et al. (2021), Additive Manufacturing 47, 102345, https://doi.org/10.1016/j.addma.2021.102345 ; Ganeriwala et al. (2019), Additive Manufacturing 27, https://doi.org/10.1016/j.addma.2019.03.034 . 수학적 예제는 그 문헌의 실측 수치가 아니라 본 보고서가 만든 검증 문제이다.

### 2.1 열수지와 순서 소거의 반례

[확립된 방정식, 가정: 고정 기준밀도, 전도 지배, 정상 융합, 잠열은 엔탈피에 포함]

$$
\partial_t H_v(T)=\nabla\cdot[k(T)\nabla T]+q_v,\qquad
H_v(T)=\int_{T_0}^{T}\rho c_p(\vartheta)d\vartheta+\rho L_f f_l(T).
$$

$H_v$ [J/m³], $T,T_0$ [K], $t$ [s], $k$ [W/(m K)], $\rho$ [kg/m³], $c_p$ [J/(kg K)], $L_f$ [J/kg], $f_l$ [무차원 액상분율], $q_v$ [W/m³]. 고정 밀도 엔탈피는 증발이나 질량이동에 의해 질량수지가 크게 바뀌는 경우에 대한 완전 모델이 아니다.

이동 표면 Gaussian 열원:

$$
q_L(\mathbf x,t)=\frac{2\eta(t)P(t)}{\pi r_b^2}
\exp[-2|\mathbf x-\mathbf x_L(t)|^2/r_b^2].
$$

여기서 $q_L$ [W/m²], $P$ [W 광출력], $\eta$ [무차원 유효 흡수율], $r_b$ [m, 1/e² 반경], $\mathbf x,\mathbf x_L$ [m, 표면 좌표]. 무한 평면 적분은 $\eta P$ [W]이며 유한 부품 영역의 적분은 이에 못 미칠 수 있다. 이 레이저를 체적 $q_v$로 동시에 중복 공급하지 않는다. 원리 및 열원/축약 방법 근거: Goldak et al. (1984), Metallurgical Transactions B 15, 299–305, https://doi.org/10.1007/BF02667333 ; Hassila (2024) https://doi.org/10.3390/ma17246265 .

열 경계(외향 법선 $\mathbf n$):

$$
-k\nabla T\cdot\mathbf n =
h(T-T_g)+\epsilon_r\sigma_{\rm SB}(T^4-T_{\rm sur}^4)-q_L .
$$

$h$ [W/(m² K)], $T_g,T_{\rm sur}$ [K], $\epsilon_r$ [무차원 방사율], $\sigma_{\rm SB}$ [W/(m² K⁴)]. 기판·분말·지지체 간 접촉 열경로도 이와 별도의 열컨덕턴스 $G_{ij}$ [W/K]로 나타낸다. 근거: https://doi.org/10.3390/ma17246265 ; https://doi.org/10.1016/j.addma.2020.101508 .

[반증용 최소 예제] 위 방정식을 열용량 $C$ [J/K], 주변과의 열컨덕턴스 $G$ [W/K]를 갖는 한 노드로 줄이면

$$
C\dot\theta=-G\theta+Q(t),\quad \theta=T-T_g,\quad
\theta(t_1)=\theta(t_0)e^{-(t_1-t_0)/\tau}
+\frac{1}{C}\int_{t_0}^{t_1}Q(s)e^{-(t_1-s)/\tau}ds,\quad
\tau=C/G.
$$

$\theta$ [K], $Q$ [W], $\tau$ [s]. 초기 온도차가 0일 때 에너지 $E$ [J]가 시작 즉시 투입되는 이상적 펄스와 종료 직전에 투입되는 펄스는 적분 열량이 같지만 종료 온도차가 각각 $(E/C)\exp(-\Delta t/\tau)$와 $E/C$이다. $G>0,\Delta t>0$이면 두 답은 다르다. 이것은 외부 계수 없이도 성립하는 해석적 반례다. 여러 공간 노드로 확장하면 에너지의 위치별 투입 순서까지 기억해야 한다.

**결론:** 한 층의 총 흡수 에너지를 보존했다고 해서 층간 온도·최대 온도·냉각속도·비가역 열 이력을 보존한 것이 아니다. 검증에서 반드시 스캔 순서 변경과 층간 대기 변경을 독립 레버로 시험할 필요가 있다. 실측 방향 차이와 층 모델 실패의 근거: https://doi.org/10.3390/ma17246265 .

### 2.2 체적 에너지 밀도의 동등성 오용

[실무 지표] $E_V=P/(v h_s\Delta z)$ [J/m³], $v$ [m/s], $h_s$ [m, 해치 간격], $\Delta z$ [m, 물리층 명목 두께]. 이는 공정변수 요약이지 상태방정식이 아니다.

Bertoli et al. (2017), Materials & Design 113, 331–340은 레이저 적층에서 체적 에너지 밀도만으로 동일한 트랙 형상·공정 안정성을 설명할 수 없음을 직접 분석하였다. 출처: https://doi.org/10.1016/j.matdes.2016.10.037 .

[수학적 반례] $(P,v)\mapsto(aP,av)$에서 양수 $a$가 어떻든 $E_V$와 $P/v$는 유지된다. 하지만

$$
t_{\rm int}\sim \frac{r_b}{v},\quad
\alpha_{\rm th}=\frac{k}{\rho c_p},\quad
{\rm Pe}=\frac{v r_b}{\alpha_{\rm th}}
$$

는 각각 빔 상호작용 시간 [s], 열확산계수 [m²/s], 무차원 Peclet 수이다. 같은 $r_b,k,\rho,c_p$를 가정해도 $t_{\rm int}$는 $1/a$배, Pe는 $a$배가 된다. 즉 $E_V$를 일정하게 두는 것만으로 국소 열 확산과 속도 효과를 같게 할 수 없다. 본 수식은 정의에 따른 산술·차원 분석이다. 근거: Bertoli et al., https://doi.org/10.1016/j.matdes.2016.10.037 .

광학·전력·흡수열도 분리한다.

$$
E_{\rm wall}=\int P_{\rm wall}dt,\quad E_{\rm opt}=\int P_{\rm opt}dt,\quad
E_{\rm abs}=\int\eta P_{\rm opt}dt .
$$

세 값은 [J]이며 $P_{\rm wall}$은 설비 전력계 [W], $P_{\rm opt}$는 실제 레이저 광출력 [W], $\eta$는 열모델 경계 안의 유효 흡수율이다. 하나를 다른 두 개의 직접 실측으로 취급하지 않는다.

Simonds et al. (2024), Integrating Materials and Manufacturing Innovation 13, 175–184의 AM-Bench 흡수/결합 과제 종합에서는 스캔 조건에서 키홀 이전의 결합 추세와 변동성을 예측들이 제대로 재현하지 못했고, 주기적 진동을 맞힌 제출도 없었다. 해당 연구는 베어 금속 Al 및 Ti 합금의 레이저 상호작용 과제이므로 IN718 분말층의 응력오차라고 외삽할 수 없다. 하지만 흡수열을 단일 상수로 두는 축약의 반대 증거다. https://doi.org/10.1007/s40192-023-00336-0 .

별도 공개 NIST IN718 베어 단일 트랙 결합 데이터(mds2-3842, 2025)는 스폿·속도·출력에 따른 반사 전력 시간열을 제공한다. 레이저 결합 지표는 $C_L=1-P_{\rm ref}/P_{\rm app}$ (무차원, 동일 W 단위의 반사/인가 광출력)로 나타낼 수 있다. 이 측정은 분말층의 부품에 흡수된 열량 그 자체가 아니며, 플룸 등과의 상호작용을 배제한 직접 열량계 값으로 간주하지 않는다. 원시 데이터는 이번에 다운로드하지 않았고 완전한 불확실성 예산은 not found. 공개 데이터: https://data.nist.gov/od/id/mds2-3842 ; https://catalog.data.gov/dataset/dynamic-laser-coupling-of-scanned-single-tracks-on-bare-in718-with-varying-beam-diameter-s ; https://data.nist.gov/od/ds/mds2-3842/dynamic_laser_coupling_data.zip .

### 2.3 IS가 제거하는 이력과, 온도를 실제로 풀어도 남는 문제

[확립된 식, 소변형 준정적 평형]

$$
\boldsymbol\varepsilon(\mathbf u)=\tfrac12(\nabla\mathbf u+\nabla\mathbf u^T),\quad
\boldsymbol\sigma=\mathsf C(T):[\boldsymbol\varepsilon-\boldsymbol\varepsilon^{th}-\boldsymbol\varepsilon^p-\boldsymbol\varepsilon^{other}],
\quad \nabla\cdot\boldsymbol\sigma+\mathbf b=0.
$$

$$
\boldsymbol\varepsilon^{th}=\int_{T_{\rm ref}}^T\alpha(\vartheta)d\vartheta\,\mathbf I .
$$

$\mathbf u$ [m], 모든 $\boldsymbol\varepsilon$ [무차원], $\boldsymbol\sigma,\mathsf C$ [Pa], $\mathbf b$ [N/m³], $\alpha$ [K⁻¹], $\mathbf I$ [단위 텐서]. $T_{\rm ref}$ [K]는 무응력 기준온도이며 활성화 시의 참조형상/응력 상태와 일관되게 정의한다. 소성, 회복, 상변태 등 비가역 상태는 별개이다. 기판/지지체 구속과 견인력 경계가 평형에 필요하다. 근거: Ganeriwala et al. (2019) https://doi.org/10.1016/j.addma.2019.03.034 ; Dong et al. (2021) https://doi.org/10.1016/j.addma.2021.102345 .

예를 들어 등방 $J_2$ 열탄소성에서는

$$
f=\sqrt{3\mathbf s:\mathbf s/2}-\sigma_y(T,\bar\varepsilon^p)\le 0,\quad
\mathbf s=\boldsymbol\sigma-\tfrac13\mathrm{tr}(\boldsymbol\sigma)\mathbf I,\quad
\Delta\boldsymbol\varepsilon^p=\Delta\lambda\,\partial f/\partial\boldsymbol\sigma .
$$

$\mathbf s,\sigma_y,f$ [Pa], $\bar\varepsilon^p,\Delta\lambda$ [무차원]. 실제 LPBF의 높은 온도에서 점소성·회복·재용융 초기화가 중요할 수 있으므로 이 예제의 소성 규칙은 최소 모델이지 완전 물성식이 아니다. Ganeriwala et al. (2019)의 변형률 속도 및 annealing 처리, https://doi.org/10.1016/j.addma.2019.03.034 ; Dong et al. (2021)의 고온 중간 단계, https://doi.org/10.1016/j.addma.2021.102345 .

[실무 축약] 냉각 후 IS를 $\boldsymbol\varepsilon^*$로 나타내는 선형 탄성 근사:

$$
\boldsymbol\sigma=\mathsf C_0:(\boldsymbol\varepsilon(\mathbf u)-\boldsymbol\varepsilon^*),\quad
\boldsymbol\varepsilon^*_{k,g}=\mathbf R_{k,g}\boldsymbol\varepsilon^*_{\rm loc,k,g}\mathbf R_{k,g}^T,\quad
\mathbf K_k\mathbf u_k=\mathbf f_k+\sum_{e\in\Omega_k}\int_{\Omega_e}\mathbf B_e^T\mathsf C_0\boldsymbol\varepsilon_e^*dV.
$$

$k$는 계산층, $g$는 면내 구역, $e$는 요소, $\mathbf R$은 스캔 좌표 회전 [무차원], $\Omega$ [m³ 영역], $\mathbf B$ [m⁻¹], $\mathbf K$ [N/m], $\mathbf f$ [N]. $\mathsf C_0$ [Pa]는 냉각 기준 온도의 탄성행렬이다. Chen et al. (2019), Additive Manufacturing 28, 406–418, https://doi.org/10.1016/j.addma.2019.05.021 ; Hassila et al. (2024) https://doi.org/10.3390/ma17246265 .

[수학적 반증] 고정된 참조형상, 선형 탄성, 동일 최종 $\mathbf K,\mathbf f,\boldsymbol\varepsilon^*$에서 구속을 적용해 해가 유일하다면, 활성화 순서가 달라도 이 최종 방정식의 해는 동일하다. 따라서 경로에 따라 변하는 실제 응력을 계산하고 싶다면 최소한 $\boldsymbol\varepsilon^*$의 생성/갱신, 참조형상, 구속 이력, 비선형 구성식 중 필요한 정보를 별도로 보존해야 한다. 계산층을 늘리는 것만으로 잃은 정보가 돌아오지는 않는다.

MIS에서 이미 열수축이나 다른 비탄성 효과를 포함해 동정한 유효변형률을 쓰면서 같은 냉각 수축을 $\varepsilon^{th}$로 다시 넣으면 중복 계산이 된다. 반대로 비탄성 변형만을 의미하는 국소 계수를 써놓고 실제 열수축을 누락할 수도 있다. 이 경고는 위 구성식으로부터 도출한 엔진 구현 검증 항목이다. 방법의 추출 시점과 적용 규약에 관한 근거: https://doi.org/10.1016/j.addma.2021.102345 ; https://doi.org/10.1007/s40964-026-01860-z .

**반례용 단위시험:** 균일 IS $\varepsilon^*=-a$를 갖는 길이 $L$의 1D 균일 막대($a>0$ 무차원, $L$ [m], 탄성계수 $E$ [Pa])에서 자유 수축이면 $\Delta L=-aL$, $\sigma=0$. 양단 완전 구속이면 $\Delta L=0$, $\sigma=Ea$이다. 동일한 물성·동일 IS라도 구속에 따라 응력이 완전히 다르다. 두 경우 중 하나라도 실패하면 층 활성화/참조 변형/구속 구현을 수정하기 전 실측 보정 금지.

### 2.4 표면 변위의 비식별성 — 다른 응력장이 같은 처짐을 만들 수 있음

[수학적 반증: 본 보고서의 보 검증 예제] 단면이 대칭인 균질 직사각형 보에서 길이 방향의 고유변형률을 $\varepsilon^*(z)$라 하고 Euler–Bernoulli 단면 변형률을 $\varepsilon_0+\kappa z$라 하자. 두께 $h$ [m], 단면 좌표 $z\in[-h/2,h/2]$ [m], $\varepsilon_0$ [무차원], $\kappa$ [m⁻¹], $E$ [Pa]. 자유 보의 축력 및 모멘트 조건은

$$
\sigma(z)=E[\varepsilon_0+\kappa z-\varepsilon^*(z)],
\quad \int_A\sigma dA=0,\quad \int_A z\sigma dA=0.
$$

따라서

$$
\varepsilon_0=\frac{\int_A\varepsilon^* dA}{A},\qquad
\kappa=\frac{\int_A z\varepsilon^*dA}{I_A},\qquad I_A=\int_A z^2dA .
$$

$A$ [m²], $I_A$ [m⁴]. 이제 $\varepsilon^*$에 다음 함수를 더한다.

$$
\Delta\varepsilon^*(z)=a\frac{z^2-h^2/12}{h^2}.
$$

$a$ [무차원]는 임의의 작은 값이다. 직사각형 대칭 단면에서 $\int_A\Delta\varepsilon^*dA=0$과 $\int_A z\Delta\varepsilon^*dA=0$이므로 $\varepsilon_0,\kappa$ 및 이 보 모델의 처짐은 변하지 않는다. 그러나 잔류응력은 $\Delta\sigma(z)=-E\Delta\varepsilon^*(z)$만큼 바뀐다. 즉 같은 표면 형상/곡률이라도 내부 응력장은 유일하지 않다.

이 예제는 특정 논문의 실측 결과가 아니라 앞선 평형식에서 유도한 식별성 반례이다. 실제 논문에서 처짐 보정의 전이 실패 및 표면 아래 응력 예측 실패가 이 경고의 필요성을 뒷받침한다. https://doi.org/10.3390/ma17246265 ; https://doi.org/10.1016/j.jmrt.2025.06.062 .

**실무 결론:** 자유단 처짐 한 개만 맞추려고 여러 텐서 성분, $\eta$, 접촉 열저항, $E(T)$, 항복응력, 회복계수까지 모두 자유롭게 보정하면 내부 응력 추정의 유일성이 확보되지 않는다. 보정 파라미터 수와 독립 관측 방향을 명시하고, 독립 응력 관측 없이 stress-validated를 부여하지 않는다.

---

## 3. 층 시작 전에 알고 있는 것과, 나중에야 알 수 있는 것

[제안] 층별 데이터 계약에서 입력의 **물리 의미**와 **시점**을 분리한다. 특히 실측 결과로 과거 모델을 역보정한 뒤 미래 예측인 것처럼 점수를 계산하는 것을 금지한다. NIST AMB2022-01의 실제 CAD, XYPT 제어로그, 기판/챔버 온도, 부분 절단 조건에 대한 근거: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://doi.org/10.18434/mds2-2607 .

| 층 k 실행 직전에 기록할 값 | 가정이 깨지는 상황 | 모델의 대응(제안) | 근거 |
|---|---|---|---|
| 슬라이스, 실제 CAD·지지체·기판 연결, $\Delta z$ [m], 형상 해상도 | 명목 두께와 실제 단면·가공/구속 차이 | 형상 해시 및 측정 기준점 없으면 외삽 경고 | https://doi.org/10.18434/mds2-2767 ; https://doi.org/10.1007/s40964-026-01860-z |
| 계획 XYPT, 빔 중심, $P(t)$ [W], $v(t)$ [m/s], 스캔 on/off, 해치 간격과 방향 | 방향·섬 순서를 지운 동등 에너지 | 스캔 효과를 출력할 때 순서 민감도 시험 강제 | https://doi.org/10.3390/ma17246265 ; https://doi.org/10.1016/j.matdes.2016.10.037 |
| 층 k−1까지의 온도장, 비탄성 상태, 층간 실제 대기 [s], 기판 온도 [K] | 계산층 시작마다 실온/무응력으로 부당한 초기화 | 전체 상태 저장, 초기화는 명시적 재용융/회복 규칙에서만 | https://doi.org/10.1016/j.addma.2019.03.034 ; https://doi.org/10.1016/j.addma.2021.102345 |
| 분말 lot/고체/기판 물성, $k(T),c_p(T),E(T),\alpha(T),\sigma_y(T)$ 및 회복 계수의 출처 | 다른 합금, 열처리 상태, 분말 특성을 고정 IS로 동일시 | 미확인 물성은 불확실 입력·적용범위 제한 | https://doi.org/10.1016/j.jmrt.2025.06.062 ; https://doi.org/10.1007/s40964-026-01860-z |
| 장비 광출력 교정, $\eta$, 스폿 및 가스 조건 | 명령 W를 흡수열 또는 전력계 W로 사용 | 광출력·전기·흡수열 장부 분리 | https://doi.org/10.1007/s40192-023-00336-0 ; https://data.nist.gov/od/id/mds2-3842 |
| 기판 체결, 접촉 열경로, 절단/지지 제거 계획 및 시점 | 기판 부착·부분 절단·완전 분리 혼동 | 각 상태별 평가, 새 자유도에서 다시 평형 | https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://doi.org/10.1007/s40192-023-00310-w |
| 이전 층까지 실제 센서 로그(타임스탬프 포함) | 사후 로그/열화상/회절을 미래 예측 입력에 사용 | prediction/replay/calibration 모드 분리 | https://doi.org/10.18434/mds2-2607 ; https://doi.org/10.18434/mds2-2715 |

층 k의 계획 입력과 k의 실제 관측은 다른 객체이다. 예측 실행은 계획과 k−1까지의 관측으로만 진행한다. 층 k 종료 후 실제 로그를 받아 필터 또는 재보정하면 **동화/재현**으로 기록한다. 절단 후 CMM, 잔류응력 회절/contour 결과는 별도의 검증 라벨이다. 이는 이 보고서의 누출 방지 규칙이지 NIST 과제 자체의 소프트웨어 구현 규정은 아니다.

확인된 부족 자료: AMB2022-01 모든 분말 lot의 전 온도구간 독립 실측 물성곡선·고온 회복 계수·실제 층별 흡수열 및 전력계 전체 사용량의 완전한 데이터 세트 **not found**. 입력 카탈로그와 NIST 열화상에 존재하는 자료와 미확인 자료를 구분한다. https://doi.org/10.18434/mds2-2607 ; https://doi.org/10.18434/mds2-2715 .

---

## 4. 실패 사례 지도 — 무엇을 바꾸면 결론이 뒤집히는가

### 4.1 스캔 전략에 대한 상반된 결과

Ganeriwala, Strantza et al. (2019), Additive Manufacturing 27, https://doi.org/10.1016/j.addma.2019.03.034 ; NIST 기관 요약 https://www.nist.gov/publications/evaluation-thermo-mechanical-model-prediction-residual-stress-during-laser-powder-bed .

Ti6Al4V의 적층 잔류응력을 예측하는 열·기계 모델에서 층 묶음과 고온 소성/annealing를 도입했으며 일반적인 실측 응력 경향과의 일치에도 불구하고 island 패턴에서 관측된 높은 변형률 효과를 충분히 재현하지 못했다. 따라서 고정 IS만 실패하고 더 복잡한 열탄소성은 모두 성공한다는 이분법도 지지되지 않는다.

Strantza et al. (2021), Additive Manufacturing 45, 102003, https://doi.org/10.1016/j.addma.2021.102003 ; https://pure.psu.edu/en/publications/effect-of-the-scanning-strategy-on-the-formation-of-residual-stre/ .

Ti6Al4V 브리지에서 island 및 연속 스캔과 방향을 비교한 회절 연구는 island에서 특히 가장자리 응력이 높아지는 결과를 보고하였다. 일부 가장자리 적층 방향 잔류응력은 항복강도의 약 1/2–3/4 수준으로 기술된다(항복강도를 분모로 한 응력 크기이지 모델 오차율이 아니다). 앞의 연구와 저자/실험 계열이 겹치므로 이 두 연구를 서로 독립적인 복제 실험 두 건이라고 세지 않는다.

Goel et al. (2020), Materials & Design 195, 109045, https://doi.org/10.1016/j.matdes.2020.109045 .

IN718에서 chessboard 전략이 bidirectional 전략보다 잔류응력을 낮추는 방향의 관측을 보고하였다. 응력 없는 격자간격의 처리 방법도 응력 평가에 영향을 준다. 이 결과와 Ti6Al4V island 결과는 대상 합금, 구속, 형상, 공정 레시피가 달라 직접적인 동일 조건 반증은 아니다. 그렇지만 '섬 방식이면 항상 응력이 감소한다' 또는 '항상 증가한다'라는 보편적 레버 효과를 등록할 수 없다는 점은 지지한다.

| 근거 | 반대 결과의 의미 | 등록할 제약 |
|---|---|---|
| Ti6Al4V island 응력 증가와 모델의 효과 과소재현 | 스캔 구획화가 항상 유리하지 않다 | 패턴, 방향, 공간 열경로별 재검증. https://doi.org/10.1016/j.addma.2019.03.034 ; https://doi.org/10.1016/j.addma.2021.102003 |
| IN718 chessboard 응력 저하 | 반대 방향 사례도 존재한다 | 효과 부호를 합금/형상 조건과 함께 저장. https://doi.org/10.1016/j.matdes.2020.109045 |
| 동일한 합금·형상·장비에서 두 연구의 결과를 독립 재현한 공개 쌍 | not found | 두 결과를 엄밀한 복제 실패라고 부르지 않음 |

### 4.2 응력이 낮아져도 품질이 나빠지는 경우

Pant et al. (2022), Materials & Design 214, 110386, https://doi.org/10.1016/j.matdes.2022.110386 . IN718 L형 형상에서 재용융 전략을 기존 전략과 비교하여 표면 잔류응력이 약 25% 낮아지는 결과를 보고했다. 동시에 단면의 계면에 50 µm보다 큰 공극이 관찰되는 경우가 있었다. 응력 감소율의 분모는 해당 연구의 기존 공정 응력이며 모든 응력 성분·전 부피 평균의 25%라는 뜻은 아니다. 이 사례에서 응력 저하를 제품 건전성 향상으로 단독 판단할 수 없다.

Artzt et al. (2020), Materials 13(15), 3348, https://doi.org/10.3390/ma13153348 . Ti6Al4V의 contour 공정 조건에서 면적 산술평균 거칠기 $S_a$가 약 30→13 µm로 개선되는 조건 변화에 대해 적층 방향 잔류응력이 약 340→800 MPa로 상승한 사례와 실제 로켓 인젝터 형상의 균열을 제시했다. 해당 거칠기와 응력의 수치는 논문의 특정 조건이며 모든 코팅·재용융 전략에 적용되는 인과 계수가 아니다.

정의: $S_a=(1/A)\int_A|z(x,y)|dA$ [m 또는 µm]는 기준 표면으로부터 높이 편차 $z$의 면적 평균 절대값, $A$는 측정 면적 [m²]이다. 응력과 거칠기의 단위·분모가 다르므로 평균해서 하나의 물리 오차를 만들지 않는다. 원 연구 https://doi.org/10.3390/ma13153348 .

[제안] 공장 시뮬레이터의 레버 평가에서 응력·변형 최적화를 제품 합격 판정과 분리한다. 기공/균열/용융 품질이 검증 범위 밖이면 결과에 not-validated 표시. 독립 품질 기준을 만족하지 않는 레시피는 변형을 낮춘다는 이유만으로 추천하지 않는다. 위 두 실측 연구가 이 판단의 근거다.

### 4.3 형상이 바뀌면 IS가 물성처럼 유지되지 않는다

Markovic et al. (2026), Progress in Additive Manufacturing, https://doi.org/10.1007/s40964-026-01860-z . 기존 X045가 인용한 문헌이지만 여기서는 놓치기 쉬운 반증 조건을 보강한다. Hastelloy X의 여러 두께 캔틸레버(1.2–9.6 mm, 물리층 40–320개)에서 IS와 block-dump 방식을 비교하였다. 2.4 mm 미만의 얇은 캔틸레버에서 IS가 변형을 과대예측하는 문제가 있었고, 층 묶음 두께를 줄이는 조작이 단순한 이산화 오차의 수렴과 동일하지 않았다. 이 연구의 특정 IS 추출값으로 conventional, modified, fitted 면내 변형률은 각각 약 −0.28%, −1.36%, −0.72%로 서로 다르다. 같은 합금 이름을 가진 모델에서도 추출법/보정 목적이 다른 값임을 보여준다. 이 수치를 IN718 기본값으로 사용할 수 없다.

또한 높은 소성 발생 조건에서 block-dump의 활성화 온도 변경에 대한 민감도가 낮아지는 결과가 있다. 이를 '활성화 온도의 실측 정확도와 무관하다'는 일반 결론으로 바꾸지 않는다. 특정 결과가 파라미터 변화에 둔감할 때 그 관측만으로 파라미터를 식별하기 어렵다는 뜻이기도 하다. 표별 정확한 오차/시간 셀의 전체 재확인 및 원시 공개 데이터: **not found**. 위 원문 URL.

[수학적/실무 구분] 요소 크기 $h_{\rm mesh}$ [m]를 줄이는 것은 동일한 연속체 문제의 이산화 개선일 수 있다. 반면 묶음층 수 $m=\Delta z_{\rm calc}/\Delta z_{\rm phys}$ [무차원]를 바꾸면서 적용하는 IS의 공간적 분포, 활성화 시각, 열이력도 바꾸면 서로 다른 축약 모델의 해를 비교하게 된다. $m\to1$에서 실제 물리가 회복된다는 보장은 없다.

### 4.4 기존 축약 비교에서 이미 확인된 실패의 재해석

다음은 기존 일반 보고서의 문헌을 반복 설명하기 위한 표가 아니라, 실패를 승인 차단으로 연결하기 위한 표이다.

| 원 연구 | 원 연구가 보고한 한계 | 이번 관점의 추가 판정 |
|---|---|---|
| Bayat et al. (2020), Additive Manufacturing 36, 101508. https://doi.org/10.1016/j.addma.2020.101508 | Ti6Al4V 전체 층 가열 방식의 최소 처짐 크기 46.2% 과대예측; 순차 띠폭 15→1.5 mm에서 해당 편차 35.7→1.19%, 시간 9.3→65 h | 오차/시간 선택곡선은 특정 형상·변위 지표의 것. 최고 정확도 지점은 공장 의사결정 지연 예산과 양립하지 않을 수 있음 |
| Dong et al. (2021), Additive Manufacturing 47, 102345. https://doi.org/10.1016/j.addma.2021.102345 | 기존 MIS의 응력 과대예측, 고온 중간 단계 추가로 개선 | 종래 IS의 '검증됨'을 수정 알고리즘에 그대로 승계하지 않음 |
| Psihoyos & Lampeas (2022), AIMS Materials Science 9, 455–480. https://doi.org/10.3934/matersci.2022027 | 브리지·다리형 형상의 일부 응력 성분/극값 불일치 | 분포의 정성적 경향이 맞아도 중요 위치의 부호·크기 오차를 별도 기각 조건으로 |
| Bugatti & Semeraro (2018), Additive Manufacturing 23, 329–346. https://doi.org/10.1016/j.addma.2018.05.041 | IS 보정 및 적용의 공정·형상 의존성 | 캔틸레버 학습값의 범용 전이 금지 |

이 네 연구의 서로 다른 측정량과 분모를 합쳐 'LPBF 축약의 평균 오류율'을 만들지 않는다. 해당 오차율의 모집단 추정치와 재현 실패율의 체계적 메타분석: **not found**.

---

## 5. 정확도–속도 교환: 빠른 해가 틀린 경우와 느린 해도 틀리는 경우

Hassila et al. (2024)의 원 연구에서 벽 형상에 대한 대표 해석시간은 IS 약 10분(별도 보정 약 2시간), 층별 약 24시간, 해치별 약 1주일로 기술되어 있다. 사용 CPU는 Intel Xeon Gold 6248R 3 GHz. 또 브리지 YY 해치별 해석은 약 20일 걸린 것으로 보고하였다. 벽과 브리지의 시간, 보정 전후 비용을 한 분모로 혼합하면 안 된다. 출처: https://doi.org/10.3390/ma17246265 ; https://uu.diva-portal.org/smash/get/diva2%3A1953803/FULLTEXT01.pdf .

| 비교 | 시간 | 산술 속도비(벽, IS 대비) |
|---|---:|---:|
| IS 평가만 | 약 10 min | 1 |
| IS 보정+1회 평가 | 약 130 min | 평가만 비교와 분리 |
| 층별 | 약 24 h | 약 144배 |
| 해치별 | 약 7 d | 약 1008배 |
| 브리지 YY 해치별 | 약 20 d | 다른 형상, 비교 비율 산출 안 함 |

산술값은 위 논문 근사 시간 기준이다. 보정을 첫 평가 비용에 포함하면 층별/IS 약 11배, 해치별/IS 약 78배로 낮아진다. 이 비율은 동일 CPU/코어·메모리 및 동일 정확도에서 전처리와 입출력까지 맞춘 엄격한 성능 시험이 아니다. 모든 방식의 실제 코어 수, 벽 이외 형상의 IS wall-clock, 공통 MPa RMSE-시간 곡선: **not found**. 10분이라는 수치도 실시간 한 층/레버 평가의 보장이 아니다.

공장 DES를 위해 별도 속도계약을 둔다(제안).

$$
T_{\rm cold}=T_{\rm pre}+T_{\rm local}+T_{\rm fit}+T_{\rm eval}+T_{\rm IO},\qquad
\bar T_N=\frac{T_{\rm pre}+T_{\rm local}+T_{\rm fit}}{N}+T_{\rm eval}+T_{\rm IO}.
$$

모든 $T$는 벽시계 [s]. $N$은 **동일 적용범위 안에서** 보정/전처리를 재사용하는 평가 횟수. 스캔/형상/물성 변경으로 로컬 모델이나 보정을 다시 실행해야 하면 그 비용을 해당 후보에 계상하고 $N$을 부당하게 늘리지 않는다.

$$
S_N=T_{\rm ref,N}/\bar T_N
$$

는 동일 형상·동일 계산 목표·동일 하드웨어의 기준 해석 1회당 시간 $T_{\rm ref,N}$을 분모가 아니라 분자로 둔 무차원 속도 향상비. 결과에는 반드시 각 모형의 오차/신뢰등급을 함께 기록한다. 빠른 모델이 지정 오차를 넘으면 빨리 실패한 것이지 성능 합격이 아니다.

속도/정확도 반증을 뒷받침하는 근거: Hassila https://doi.org/10.3390/ma17246265 ; Bayat https://doi.org/10.1016/j.addma.2020.101508 ; Markovic https://doi.org/10.1007/s40964-026-01860-z .

---

## 6. AM-Bench가 보여준 부정적 결과와 과제 정의의 함정

### 6.1 실제 공개 비교에서 얼마나 잘 맞지 않았는가

Levine et al. (2020), Integrating Materials and Manufacturing Innovation 9, 1–15, AM-Bench 2018 종합 평가, https://doi.org/10.1007/s40192-019-00164-1 ; 저자 공개 PDF https://escholarship.org/content/qt3261t4pd/qt3261t4pd_noSplash_29bb6dd8450b8105ab75d2632db44fc6.pdf .

2018 IN625의 blind 잔류응력 과제는 6개 제출 중 2개가 정성적 결과 평가에서 수상할 정도였고, 일부 성분/영역에서는 예측과 실측의 100% 수준 편차가 흔했다고 종합 보고하였다. 이는 전체 도메인 RMSE가 100%였다는 뜻이 아니다. 처짐 제출은 대략 절반이 과대, 나머지가 과소였고 주최자의 평가 기준을 만족하는 제출이 없었다. 이 처짐 평가 기준은 제출 이후 정해진 평가이며 본 프로젝트의 사전 선언 공학 허용오차와 같지 않다. 용융풀 형상 과제의 10개 제출도 처음에는 만족스럽지 않았으며 이후 실측 레이저 출력 및 스폿 크기 입력 차이가 드러났다. 주최자가 전 과제에서 집계한 46개 제출과 위 개별 과제 분모를 혼동하지 않는다. 출처: 위 종합 평가.

이 사례는 '코드 자체가 틀렸다'는 결론만을 지지하지 않는다. **독립 비교가 좋지 않았을 때 입력 교정, 물성, 모델 형식, 수치 오차를 분리하여 진단해야 한다**는 근거도 된다.

Levine et al. (2024), Integrating Materials and Manufacturing Innovation 13, 598–621, AM-Bench 2022 종합 평가, https://doi.org/10.1007/s40192-024-00372-4 .

2022 전 과제에서 138개 제출이 집계되었으며, 최상위 잔류 탄성변형률 제출은 측정 공간패턴과 가까워졌다. 평균 차이 및 평균 제거 후 RMS 계열 지표를 포함해 비교한 결과이다. 상위 두 결과 사이 약 10% 차이라는 보고를 곧바로 '전체 3D 응력의 10% 오차'라고 읽으면 안 된다. 별도의 Phan et al. 회절 논문에서 언급되는 평균 보정 후 상대 RMS 수치 역시 분모/측정 연산자 확인이 선행되어야 한다. 공통 MPa RMSE로 변환하는 데 필요한 수치: **not found**. https://doi.org/10.1007/s40192-024-00372-4 ; https://doi.org/10.1007/s40192-024-00388-w .

2018과 2022는 합금·과제·측정·참가 방법이 다르다. 따라서 이 자료를 동일 조건의 정식 복제 성공 또는 실패로 세지 않는다. 2018의 실패를 근거로 모든 현재 모델이 실패한다고 주장하는 것도, 2022 일부 성공을 근거로 보편적 전이를 인정하는 것도 모두 잘못이다.

### 6.2 씨앗 출처 및 실제 파일 식별

사용자가 준 세 링크를 공식 출처에서 확인하였다.

| 링크 | 반증에 필요한 정보 |
|---|---|
| https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance | 정식 데이터 DOI와 참조 규칙 |
| https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results | 과제별 결과 및 대상 차이 |
| https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for | 측정 배포 목록의 실제 파일명 |

공식 상세 정의: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

| 파일/데이터 | 실제 검증 가능성 또는 제한 | 원본 URL |
|---|---|---|
| mds2-2607 입력 패키지 | 레시피·기판·CAD 및 로그. 실제 흡수열/완전 물성 측정과 다름 | https://doi.org/10.18434/mds2-2607 |
| AMB2022-01-AMMT-PartCAD.STEP | 브리지 CAD. 동일 형상의 여러 시편을 다른 형상으로 세지 않음 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/CAD_Geometry/AMB2022-01-AMMT-PartCAD.STEP |
| AMB2022-01-AMMT-XYPT_v1.h5 | 빌드 명령 위치·출력·시간 이력. 계획과 실측의 차이 기록 필요 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Scan_Strategy/AMB2022-01-AMMT-XYPT_v1.h5 |
| RS submission template.csv | 측정 위치·제외점 및 제출 포맷; 평가 마스크 고정에 사용 | https://data.nist.gov/od/ds/ark:/88434/mds2-2607/ChallengeSubmissionTemplates/CHAL-AMB2022-01-RS%20submission%20template.csv |
| 열화상 | 열 관측 및 처리 코드. 절대 응력 정답 아님 | https://doi.org/10.18434/mds2-2715 |
| CT/단면 | 실제 형상·공극 경계의 확인용 | https://doi.org/10.18434/mds2-2767 |
| mds2-2711 | 측정 데이터의 DOI 및 버전 확인 | https://doi.org/10.18434/mds2-2711 |
| AMB22_EDD_results_V2.xlsx | RS의 수치 탄성변형률 | https://data.nist.gov/od/ds/ark:/88434/mds2-2711/Solution%20data%20for%20CHAL-AMB2022-01-RS_v1.0/AMB22_EDD_results_V2.xlsx |
| AMB22_EDD_results_V2.txt | 텍스트 형태 RS 수치 | https://data.nist.gov/od/ds/ark:/88434/mds2-2711/Solution%20data%20for%20CHAL-AMB2022-01-RS_v1.0/AMB22_EDD_results_V2.txt |
| AMB22_EDD_XXstrain.tif, AMB22_EDD_ZZstrain.tif | 그림은 수치 평가용 파일과 구분 | https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for |
| 측정 결과 v1.1 PDF (2023-04-27) | PD 표의 6개 처짐. 별도 추가 PD 데이터 파일은 이 데이터 출판에 없다고 명시 | https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf |
| mds2-2617 (AMB2022-02) | 스캔 전략 변형 입력. 2024 종합 보고서 당시 PD 측정 미완료 | https://doi.org/10.18434/mds2-2617 ; https://doi.org/10.1007/s40192-024-00372-4 |

공개 카탈로그 배포 목록에서 체크섬 파일이 따로 존재한다. 데이터 배포 항목 수를 서로 독립인 실험 수로 세면 안 된다. 위 파일 URL은 메타데이터/공식 설명에서 확인한 것이며 원시 HDF5/STEP/XLSX의 바이트·해시·행별 값을 이번 조사에서 로컬 검증하지 않았다. 동일 버전 여부와 실제 파싱 성공 여부: **not found**. 2022-02의 후속 완전 응력·PD 수치 공개 정답 파일도 이번에는 **not found**이며 2024 당시 미완료라는 기록을 현재까지 절대 미공개라고 일반화하지 않는다.

### 6.3 RS라는 이름을 실제 응력 측정으로 오해하지 않기

NIST CHAL-AMB2022-01-RS의 공식 공개 EDD 정답은 B7-P3 IN718 브리지의 기판 부착 상태에서 Y=2.5 mm 부근 XZ 평면을 대상으로 측정한 두 방향 XX, ZZ의 잔류 탄성변형률이다. 총 측정 위치 2248개와 실제 유효 평가점 수는 구분해야 한다. 분말이 섞이는 중공 다리 등 제외점은 템플릿에 따라야 한다. 공식 정의: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf .

Phan et al. (2025), Integrating Materials and Manufacturing Innovation 14, 14–24, https://doi.org/10.1007/s40192-024-00388-w .

회절 변형률의 정의와 모델 측정 연산자의 제안:

$$
\varepsilon^{\rm diff}=(d-d_0)/d_0,\qquad
\hat y_i=\frac{\int_{V_i}w_i(\mathbf x)\mathbf n_i^T
\boldsymbol\varepsilon^e(\mathbf x)\mathbf n_i\,dV}
{\int_{V_i}w_i(\mathbf x)dV}.
$$

$d,d_0$ [m 또는 동일 Å 단위], $V_i$ [m³ 게이지 체적], $\mathbf n_i$는 회절 방향 단위벡터, $w_i$는 상대 감도 가중함수. $\varepsilon^{\rm diff},\hat y_i$는 무차원, 1 µε = $10^{-6}$. 모델의 한 점을 실제 측정체적 평균과 같다고 간주하면 응력 구배가 큰 곳에서 다른 값을 비교하게 된다. 원 연구의 게이지 길이 중 긴 방향은 약 3.2 mm이며 측정 방향도 명목 X/Z와 작은 차이가 있다. 불확실성의 보수적 규모는 약 $10^{-4}$ strain (100 µε)이고, $d_0$ 등 공유 오프셋은 별도의 계통오차 원인이 된다. 출처: https://doi.org/10.1007/s40192-024-00388-w .

[반증] 등방 선형탄성이라는 더 강한 가정을 하더라도

$$
\sigma_{xx}=2G\varepsilon^e_{xx}+\lambda(\varepsilon^e_{xx}+\varepsilon^e_{yy}+\varepsilon^e_{zz}),\quad
G=E/[2(1+\nu)],\quad\lambda=E\nu/[(1+\nu)(1-2\nu)].
$$

$E,G,\lambda,\sigma$ [Pa], $\nu$ [무차원 포아송비]. 측정되지 않은 $\varepsilon_{yy}^e$를 $b$만큼 바꾸면 동일한 XX/ZZ 측정에서도 $\sigma_{xx}$와 $\sigma_{zz}$가 $\lambda b$만큼 변한다. 또한 실제 회절은 결정방향의 탄성특성·조직·무응력 기준격자 처리까지 영향을 받는다. $\varepsilon^e_{yy}=0$ 또는 $\sigma_{yy}=0$을 임의로 부여하면 다른 모델 가정을 검증하는 것이지 빠진 측정을 얻는 것이 아니다.

NIST 상세 과제는 중성자 및 contour 측정을 설명하고 2024 종합 논문에서도 관련 연구를 다루지만, 이 조사에서 2022-01의 독립 3방향 응력 또는 contour 응력 수치 배열과 위치별 확장불확실성의 완전 공개 파일은 **not found**. 데이터 카탈로그 제목에 residual stress가 들어 있는 것만으로 모든 성분의 응력 정답을 확보했다고 주장할 수 없다. https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://doi.org/10.1007/s40192-024-00372-4 ; https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for .

### 6.4 평균 제거 점수의 함정

NIST 종합 평가에서 평균 차이와 평균 보정 후 RMS를 별도로 고려한 것은 기준 격자 오차 등과 공간적 경향을 구분하기 위함이다. 이것은 목적에 맞는 과제 평가 방식이다. 하지만 엔진이 절대 응력을 출력하는 경우 평균 제거 점수만 사용하면 위험하다. 근거: https://doi.org/10.1007/s40192-024-00372-4 ; https://doi.org/10.1007/s40192-024-00388-w .

$$
e_i=\hat y_i-y_i,\quad b=N^{-1}\sum_{i=1}^{N}e_i,\quad
R=\sqrt{N^{-1}\sum e_i^2},\quad R_c=\sqrt{N^{-1}\sum(e_i-b)^2}.
$$

$N$은 사전 지정한 유효 대응 위치 수, $e,b,R,R_c$는 모두 관측량과 같은 단위(MPa, µε, mm 중 하나). 동일 마스크와 균등 가중이라면 항상 $R^2=R_c^2+b^2$이다. 모든 지점에서 일정한 $b=300$ µε만큼 틀린 가상의 모델은 $R_c=0$인데 $R=300$ µε이다. 이 수치는 가상의 수학적 예이지 AM-Bench 참가자의 오차가 아니다.

그러므로 평균 제거 점수를 사용하더라도 절대 bias와 절대 RMSE를 함께 공개해야 한다. 기준격자 계통오차가 검증 한계를 지배하면 응력 검증을 HOLD로 두고 독립적인 응력 없는 기준 측정으로 해소한다.

### 6.5 PD는 절단 후 기준면 상대 변위이다

NIST CHAL-AMB2022-01-PD: B7-P2의 EDM 부분 분리 전후, 기판 기준면에 대한 상부 리지 높이의 차이. B7-P3 RS와는 명목상 동일 형상이지만 다른 시편이다. 완전 분리된 형상과 비교하지 않는다. Praniewicz, Fox, Tarr (2023), Integrating Materials and Manufacturing Innovation 12, 386–396, https://doi.org/10.1007/s40192-023-00310-w ; 공개 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10895932/ .

$$
\delta_i=[z_i-z_{\rm datum}]_{\rm after}-[z_i-z_{\rm datum}]_{\rm before}
$$

$z_i,z_{\rm datum},\delta_i$ [mm], $i$는 평가할 리지 위치(6개)이며 실제 좌표와 기준면은 NIST의 측정 정의에 따른다. 측정 표의 6개 값은 −0.003, 0.016, 0.183, 0.523, 1.058, 1.809 mm, v1.1 문서의 확장불확실성은 0.004 mm(k=2, 반올림), 후속 계측 논문의 상세값은 4.3 µm(k=2)이다. 출처: https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf ; https://doi.org/10.1007/s40192-023-00310-w .

반례: 각 끝점에 가상의 동일 0.010 mm 오차가 있으면 첫 리지의 절대 실측을 분모로 한 상대오차는 약 333%, 마지막 리지는 약 0.55%다. 첫 리지에서 333%라는 숫자가 물리적으로 큰 절대오차인 것은 아니다. 위 실측 수치의 산술 예이다. near-zero 값에서는 상대오차를 합격 기준으로 쓰지 않는다.

공식 PD가 자유단 쪽에 큰 가중치를 두는 RMS임은 공식 과제에서 확인했다. 정확한 $\alpha_i$ 수치 및 정규화 수식 이미지는 이번 접근에서 **not found**. 임의의 가중치를 공식 점수라고 부르지 않는다. 내부 판정에는 사전 등록한 절대 RMSE와 중요점 최대 절대오차를 적용한다. https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

---

## 7. 실제 기각 가능한 모델 채택 실험

### 7.1 A/B의 독립성에 관한 사전 계약

[제안] 첫 모델을 동일 합금·장비·분말 lot·레시피에서 보정하는 이유는 형상 변화의 영향을 다른 변화와 구분하기 위함이다. 전이 실패가 관측된 Hassila의 캔틸레버→브리지와 Markovic의 두께 변화가 이 설계의 근거다. https://doi.org/10.3390/ma17246265 ; https://doi.org/10.1007/s40964-026-01860-z .

| 단계 | 허용되는 데이터 | 통과시키지 말아야 할 경우 |
|---|---|---|
| A: 한 보정 형상 | 캔틸레버 CAD/계측, 열 이력, 기판/지지 조건, 절단 전후 변위, 가능하면 독립 응력 및 깊이 정보 | 처짐 1점만 맞춰 3D 텐서/고온 물성까지 식별했다고 선언 |
| A 내부 반복 | 동일 형상 반복 제조, 독립 측정 및 lot/장비 변동 기록 | 반복 시편을 다른 형상으로 세거나 동일 센서 반복값을 독립 개체 수로 간주 |
| B: 다른 CAD | 브리지 또는 얇은 벽·다리의 실제 CAD와 사전 레시피/경계만 공개 | B의 측정 결과, 공개 정답 그래프, 사후 절단 변위로 파라미터 수정 |
| B 독립 채점 | 봉인된 예측과 B의 stress, elastic strain, deflection 관측 대조 | 한 관측 종류의 결측을 다른 종류의 통과로 대체 |
| 이후 C | 추가 조정한 모델은 새 미사용 형상에서 다시 평가 | B를 재보정한 후 같은 B를 계속 blind라고 부르기 |

A에서 사용한 모든 파라미터와 식별 가능한 성분을 기록한다. 실제 B에는 높이/두께/연결 또는 지지 조건에서 의미 있는 차이가 있어야 한다. 형상 변화와 합금 변화의 효과를 분리하려면 합금 전이는 별도 시험군으로 둔다.

AM-Bench 2022-01의 B7-P2/P3/P4는 명목상 같은 형상의 서로 다른 관측/시편이므로 같은 CAD 내 재현과 관측 검증에는 유용하나 독립 형상 B 검증이 아니다. 2018 IN625는 합금이 다르며 2022-02의 입력은 별도 스캔 전략 검증이 될 수 있지만, 후속 PD 정답 전체를 확인하지 못했다. 동일 IN718 장비·레시피의 다른 CAD에 대해 두 종류(독립 stress + deflection) 실측 파일을 모두 확보하여 바로 완전한 blind 검증이 가능한 공개 A/B 세트: **not found**. https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://doi.org/10.1007/s40192-024-00372-4 ; https://doi.org/10.1007/s40192-019-00164-1 .

특히 이번 조사에서 이미 공개된 AM-Bench 정답 수치를 열람했다. 이를 알고 모델을 설계하는 경우 이후 수치 재현은 **공개 benchmark replay**이지 처음 보는 답의 예측이라고 과장할 수 없다. 정식 blind 검증은 아직 분석자가 보지 않은 새 시편/결과를 평가 담당자가 관리하고 모델·설정·허용오차를 결과 공개 전에 고정해야 한다.

### 7.2 식별성 검사: 맞춘 값의 개수보다 관측 정보의 랭크

[제안] 물성 독립 측정값을 우선 고정하고, 조정할 $\boldsymbol\theta$를 최소화한다. 관측모델 $\mathbf g_A(\boldsymbol\theta)$와 측정 $\mathbf y_A$, 오차 공분산 $\Sigma_A$로

$$
\hat{\boldsymbol\theta}_A=\arg\min_{\boldsymbol\theta\in\Theta}
(\mathbf g_A(\boldsymbol\theta)-\mathbf y_A)^T\Sigma_A^{-1}
(\mathbf g_A(\boldsymbol\theta)-\mathbf y_A)+\lambda_R\|\mathbf L(\boldsymbol\theta-\boldsymbol\theta_0)\|^2 .
$$

$\boldsymbol\theta$는 단위가 있을 수 있는 보정 파라미터, $\Theta$는 사전 선언 허용범위, $\Sigma_A$는 각 관측 단위 곱의 공분산, $\lambda_R$ [무차원], $\mathbf L$은 파라미터를 무차원화하는 스케일, $\boldsymbol\theta_0$는 독립 측정 기반 사전값. 역행렬이 불안정하면 적절한 공분산 모형/정규화와 독립 측정 그룹을 사용한다.

무차원화한 감도행렬

$$
\mathbf J=\Sigma_A^{-1/2}\frac{\partial\mathbf g_A}{\partial\boldsymbol\theta'} .
$$

$\boldsymbol\theta'$는 무차원 파라미터. 작은 특이값/랭크 부족은 해당 관측 조합으로 구분하기 어려운 파라미터 방향을 나타낸다. 보정값 여러 조합을 허용하고 B 응력 예측의 변동성을 검사한다. 랭크 부족을 단지 최적화 반복 횟수 증가로 해결했다고 하지 않는다. 앞의 보 단면 수학적 반례와 실측 Hassila 및 Molavi-Zarandi가 이런 검사의 근거다. https://doi.org/10.3390/ma17246265 ; https://doi.org/10.1016/j.jmrt.2025.06.062 .

### 7.3 측정량별 오차 및 허용오차의 분모

[제안] B에서 같은 상태·좌표·방향·측정체적에 대응된 관측량만 비교한다.

$$
e_{mi}=\hat y_{mi}-y_{mi},\quad
{\rm RMSE}_m=\sqrt{\frac{\sum_{i\in I_m}e_{mi}^2}{N_m}},\quad
{\rm MAE}_m=\frac{\sum_{i\in I_m}|e_{mi}|}{N_m},
$$

$$
b_m=\frac{\sum_{i\in I_m}e_{mi}}{N_m},\quad
E_{\max,m}=\max_{i\in I_m}|e_{mi}|,\quad
c_m=N_m/N_{\rm required,m}.
$$

$m$은 응력 성분/깊이 경로, 탄성변형률 성분, 절단 후 처짐 등 독립 그룹. $I_m$은 사전 고정 마스크에서 유효 대응한 점 집합, $N_m=|I_m|$, $N_{\rm required,m}$은 사전 정의된 필수 대응 수, $c_m$은 무차원 커버리지. 모든 오차는 해당 그룹의 관측 단위(MPa, µε, mm)이다. missing 값을 0으로 넣거나 큰 오차 점을 사후 제거하지 않는다.

특정 구간의 응력 부호, 깊이 방향 최대값의 위치, 스캔 전략 간 변위 차이는 전체 RMS에 묻힐 수 있으므로 따로 검사한다.

$$
e_{\Delta}=(\hat d_B-\hat d_A)-(d_B-d_A).
$$

여기서 이 식의 A/B는 한 검증 형상에서 비교하는 두 스캔 전략을 의미하며 보정/홀드아웃 A/B와 구분하여 저장한다. $d$ [mm]는 동일 위치/정의 처짐. 방향 효과의 실측 불일치 근거: https://doi.org/10.3390/ma17246265 ; 깊이 효과 근거: https://doi.org/10.1016/j.jmrt.2025.06.062 .

### 7.4 측정불확실성에 맞춘 기각과 보류

측정의 표준불확실성 $u_y$, 수치 오차의 표준불확실성 $u_{\rm num}$, 정합/게이지 위치의 $u_{\rm reg}$, 독립 측정 물성의 전파 불확실성 $u_{\rm par}$를 동일 단위로 다룬다. 독립이면

$$
u_c^2=u_y^2+u_{\rm num}^2+u_{\rm reg}^2+u_{\rm par}^2,\qquad U=k_c u_c .
$$

독립이 아니면 감도와 공분산을 반영한다. 예를 들어 측정차 $\hat y-y$에서 공유 교정원이 있으면 $\mathrm{Var}(\hat y-y)=\mathrm{Var}(\hat y)+\mathrm{Var}(y)-2\mathrm{Cov}(\hat y,y)$를 고려한다. $U$ [관측량 단위]는 확장불확실성, $k_c$ [무차원]는 포함계수. 이미 k=2로 제공된 U를 다시 두 배 하지 않는다. 근거: NIST TN 1297 §5–6, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

[제안] $\tau$ [동일 단위]를 제품 용도에 따라 결과를 보기 전에 정한다. 단순 보수적 구간 판정:

$$
\begin{cases}
\mathrm{PASS} & |e|+U\le\tau,\\
\mathrm{FAIL} & \max(0,|e|-U)>\tau,\\
\mathrm{HOLD} & \text{그 외}.
\end{cases}
$$

이 규칙은 NIST의 LPBF 합격 규칙이 아니라 본 프로젝트에 제안하는 보호구간이다. 명목 공학 오차가 이미 허용오차를 넘는 경우 별도로 기록한다. 측정불확실성 때문에 경계에 걸치는 HOLD는 합격이 아니며 제품 후보에서 승격 금지. 모델이 틀릴 가능성을 임의로 큰 U에 숨겨 합격시키지 않는다. 개별 U의 동시 신뢰수준은 별도 문제이므로 아래 RMS 구간은 단순 산술 보수경계다.

$$
R_-=\sqrt{N^{-1}\sum\max(0,|e_i|-U_i)^2},\quad
R_+=\sqrt{N^{-1}\sum(|e_i|+U_i)^2}.
$$

$R_+\le\tau_R$일 때 그룹 통과, $R_->\tau_R$일 때 명확한 기각, 나머지 HOLD. 모델 구조 오차와 계측 오차를 혼합하여 U를 무한정 늘리지 않는다. 상관된 계통오차는 별도 민감도 분석 또는 공분산 모형으로 평가한다.

기존 X045의 제안 허용오차는 아직 승인되지 않은 값이다. 같은 기준을 임시 계약 예시로 가져오되 재료/제품에 공통인 공인 기준이라는 의미는 부여하지 않는다.

| B 검증 그룹 | 예시 사전 허용오차(내부 초안) | 반증 관점에서 추가할 요구 |
|---|---|---|
| 응력 | 각 성분 RMSE 100 MPa, 중요 위치 최대 150 MPa | 독립 응력 수치 및 U 필요. 깊이별 극값·부호를 별도 검사 |
| 탄성변형률 | 각 성분 RMSE 250 µε, 절대 bias 150 µε | 평균 제거 점수만으로 합격 금지. 게이지 평균과 d0 확인 |
| 처짐 | RMSE 0.05 mm, 중요 위치/자유단 최대 0.10 mm | 부분 절단 조건과 datum 동일. near-zero 상대오차 금지 |
| 커버리지 | 필수 유효 위치 100% | 관측 종류 결측 시 HOLD. 제외 마스크 사전 고정 |
| 수치 오차 | 두 해상도 비교에서 해당 허용오차의 20% 이내를 목표 | mesh refinement와 layer lumping/model 변경을 분리 |

초안 수치 출처: 기존 프로젝트 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X045/webgpt.md ; 실제 측정 불확실성 및 물리 반례 근거 https://doi.org/10.1007/s40192-024-00388-w ; https://doi.org/10.1007/s40192-023-00310-w ; https://doi.org/10.1007/s40964-026-01860-z . 허용오차 자체를 뒷받침하는 보편적인 산업 기준은 **not found**. 제품 소유자의 치수·수명·하중 요구와 계측 능력으로 확정해야 한다.

예를 들어 Hassila 브리지 IS의 최대 처짐 절대오차 0.49 mm 및 0.24 mm를 위 초안의 0.10 mm 중요점 기준과 명목 비교하면 두 조건 다 초과한다. 그러나 그 논문의 최대 처짐과 우리 중요점 정의가 같은지, 해당 U가 얼마인지 미확인이다. 따라서 이것은 위험 표시용 재계산이지 기존 논문 모델에 대한 정식 측정불확실성 반영 기각의 실행 결과가 아니다. 출처: https://doi.org/10.3390/ma17246265 .

### 7.5 블라인드 실행 절차 및 결과 상태

[제안] 평가용 해시 봉인 목록:

1. A/B CAD, 물성 및 장비/분말 lot, 좌표·단위·절단 상태.
2. 보정값, 추출 IS의 의미와 기준온도, model/solver/코드 버전, 계산층 정의.
3. 입력 레버의 물리 범위, 초기/경계 조건 및 측정 연산자.
4. B의 예측 배열 및 필수 측정 위치 마스크, 공학 허용오차, 불확실성 결합 방법.
5. B 결과의 공개 시각과 채점 코드, 전/후 wall-clock 및 계산 조건.

결과 상태: FAIL은 기각, HOLD는 관측부족 또는 측정분해능 부족으로 채택 금지, PASS는 사전 명시한 B의 검증 범위에서만 승인. B stress가 없고 strain만 통과하면 elastic-strain-validated, 변위만 통과하면 distortion-screening-only, 형상이 같으면 geometry-transfer-unverified. 독립 stress와 deflection 모두 통과한 경우에만 coupled-transfer-validated(해당 적용범위) 부여. 이 문자열은 내부 상태 제안이다.

실제 A 보정 수치와 B blind 예측 배열, B의 실측 응력·변위 비교 결과, 최종 판정: **not found / 미실행**. 본 보고서가 성공 또는 실패의 수치를 만들어 채우지 않는다. 공개 실측 반례들은 실험 설계에 대한 근거일 뿐 우리 엔진의 성능 측정이 아니다.

---

## 8. 공통 물리 엔진에 추가할 실패 감지 장치

기존 모델 계층 M0(고정 IS), M1(열 이력+IS/MIS), M2(층/띠 열탄소성), M3(국소 고충실도)의 구조를 없애지 않는다. 대신 각 계층의 출력 권한에 다음의 반증 장치를 붙인다. 기존 계층 정의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X045/webgpt.md .

| 반증 시험(제안) | 비교 | 실패 시 조치 | 실측 근거 |
|---|---|---|---|
| 레시피 민감도 | 동일 열량, 다른 P/v/순서/층간 대기 | 모델에 입력 레버가 전달되지 않으면 최적화 금지 | https://doi.org/10.1016/j.matdes.2016.10.037 ; https://doi.org/10.3390/ma17246265 |
| 방향 효과 | 동일 형상 XX/YY, 기판 상태 동일 | 효과 부호/크기 불일치 시 방향별 IS 재추출 또는 열모델 상향 | https://doi.org/10.3390/ma17246265 ; https://doi.org/10.1016/j.addma.2021.102003 |
| 형상 전이 | 보정 형상 vs 다른 두께/구속 CAD | A에서 잘 맞아도 B 실패면 새 형상 예측 승인 금지 | https://doi.org/10.1007/s40964-026-01860-z ; https://doi.org/10.3390/ma17246265 |
| 깊이 응력 | 표면 및 내부 관측의 독립 지표 | 표면만 맞으면 stress 등급 차단 | https://doi.org/10.1016/j.jmrt.2025.06.062 |
| 계측 연산자 | 절점 vs 실제 게이지/기준면 비교 | 좌표/측정상태 차이 해결 전 채점 보류 | https://doi.org/10.1007/s40192-024-00388-w ; https://doi.org/10.1007/s40192-023-00310-w |
| 층·공간 수렴 | mesh, 시간, lumping을 각자 변경 | 오차가 감소하지 않으면 단순 세분화로 신뢰등급 올리지 않음 | https://doi.org/10.1007/s40964-026-01860-z |
| 응력 완화 vs 품질 | 변형·응력 감소와 독립 공극/균열 상태 | 품질 관측 부족시 추천 보류 | https://doi.org/10.1016/j.matdes.2022.110386 ; https://doi.org/10.3390/ma13153348 |
| 비용의 은폐 | cold 및 amortized 시간과 오차의 동시 보고 | 목표 정확도에서 시간예산을 만족하지 않으면 캐시/계층 재설계 | https://doi.org/10.3390/ma17246265 ; https://doi.org/10.1016/j.addma.2020.101508 |

추가적인 엔진 자체 시험은 앞선 보존식에서 바로 유도한다. 이산화된 열 네트워크의 내부 컨덕턴스 교환은 $Q_{ij}=-Q_{ji}$가 되어야 하며 새 층의 초기 엔탈피 $H_{\rm new}$는 활성화 이벤트에서 한 번만 계상한다. 시간구간 $[t_a,t_b]$의 에너지 잔차를

$$
r_E=H(t_b)-H(t_a)-\int_{t_a}^{t_b}(Q_{\rm abs}-Q_{\rm loss})dt-H_{\rm new}+H_{\rm removed}
$$

로 정의한다. $H,H_{\rm new},H_{\rm removed},r_E$ [J], $Q_{\rm abs},Q_{\rm loss}$ [W]. 재료 이동과 열손실의 부호를 명시한다. 참조 열원이 같고 이산화 오차 외에 공급이 없으면 $r_E$가 허용 범위 안이어야 한다. 하지만 에너지 잔차가 작아도 2.1의 시간 순서 반례는 남는다. $\sum Q$를 맞춘 것만으로 온도·응력 검증을 승격하지 않는다.

재시작 시 레이저 시간 커서, 현재 층과 물리/계산층 구분, 온도 및 비탄성 이력, 구속 상태와 활성화 이벤트 적용 횟수를 저장한다. 열 네트워크와 역학 해석을 이어 붙인 뒤 같은 초기조건으로 재실행 시 결과가 일치하는지 확인한다. 이는 소프트웨어 검증이며 외부 계측에 대한 물리 검증과 별개다. 물리 보존/층 활성화 근거: https://doi.org/10.1016/j.addma.2019.05.021 ; https://doi.org/10.3390/ma17246265 .

### 8.1 적용범위 바깥을 감지하는 기준

[제안] 보정에 쓴 변수들의 최소·최대 범위만을 기록하는 것보다 합금/lot, 장비, 스캔 패턴, 두께/지지체/접촉, 기판온도, 측정 상태, 출력 종류의 결합으로 applicability envelope를 기록한다. 스캔 패턴이 바뀌거나 더 얇은 벽/오버행/재용융 조건이면 기존 합격 판정 자동 승계 금지. 해당 위험의 실증적 근거는 https://doi.org/10.1007/s40964-026-01860-z ; https://doi.org/10.3390/ma17246265 ; https://doi.org/10.1016/j.matdes.2022.110386 .

실제 적용범위의 수치 경계(예: IN718에서 물리적으로 허용되는 모든 최소 벽두께, 모든 흡수율과 IS 텐서 성분의 범위, 독립 측정 기반의 보편적 시간당 정확도)는 **not found**. HX의 2.4 mm 관측 경계를 IN718에 직접 적용하지 않으며 개별 연구의 수치를 범용 공정 창으로 승격하지 않는다.

---

## 9. 조사 공백과 반대 증거의 강도

| 질문 | 확인 결과 | 해석 |
|---|---|---|
| 동일 IN718 보정 후 다른 형상 예측 실패가 실제 관측됐는가 | Hassila 2024, IS 18–27% 브리지 최대 처짐 오차. https://doi.org/10.3390/ma17246265 | 직접 반례. 전체 응력 RMSE가 아님 |
| 표면 응력은 맞으나 내부가 틀리는 사례가 있는가 | Molavi-Zarandi 2025, IN625 깊이 방향. https://doi.org/10.1016/j.jmrt.2025.06.062 | 직접 반례, 다른 합금의 정량 전이는 미입증 |
| 여러 연구팀의 공식 blind 실패가 있는가 | AM-Bench 2018 종합. https://doi.org/10.1007/s40192-019-00164-1 | 직접 benchmark 사례, 2022 동일 시험 반복은 아님 |
| 2022에서도 모든 축약 모델이 실패했는가 | 아니오. 최상위 잔류 탄성변형률 성과 개선. https://doi.org/10.1007/s40192-024-00372-4 | 전면 부정의 반대 증거; 범용 stress 검증은 아님 |
| 동일 레시피/형상/코드의 독립 연구팀 재현 실패율, 정식 메타분석 | not found | 실패 사례와 체계적 복제 실패율을 구분 |
| 같은 합금의 완전한 blind A/B 공개 파일(다른 CAD, 독립 응력+처짐) | not found | 공개 RS/PD의 명목 동일 형상을 다른 CAD라고 오인 금지. https://doi.org/10.18434/mds2-2711 |
| AMB2022-01 완전한 3축 stress/contour 수치 및 위치별 U | not found | 데이터 제목과 실제 확보된 파일 구분. https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for |
| AMB2022-02 최신 완전 PD/RS 정답 수치 | not found; 2024 리뷰 당시 PD 미완료. https://doi.org/10.1007/s40192-024-00372-4 | 현재까지 절대 미공개라고 단정하지 않음 |
| PD 공식 가중치 이미지의 정확한 숫자 | not found (이미지 열람 제한) | 자체 가중치와 공식 점수 구분. https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems |
| 원시 측정 바이너리 파싱·체크섬 대조, 신규 물리 해석, 실제 프로젝트 A/B 합격 판정 | 미실행 / not found | 이번 작업의 범위 제한 |
| 논문 공통 MPa RMSE 및 동일 하드웨어/동일 정확도에서의 속도 비교 | not found | 서로 다른 지표의 평균 및 보편 속도배수 금지 |
| 우리 제품에 공인된 stress/deflection 허용오차 | not found | 기존 내부 초안 사용 여부를 승인해야 함 |

연구자 판단으로 정한 사항: 첫 적용범위를 정상 융합 IN718의 냉각 후/부분 절단 거시 상태로 제한했고, 기존 일반 조사에 제안된 허용오차를 잠정 예시로 사용했으며, PASS/FAIL/HOLD와 기능별 승인 권한을 별도로 제안했다. 모델 구현·공정 적합성·실제 허용오차 승인을 대신하지 않는다. 공개 PDF 그림 및 일부 상세 표 셀의 접근 제한, 원시 데이터 미파싱, 블라인드 실험 미실행으로 확인하지 못한 사항은 명시적으로 not found 처리했다.

## 10. 최종 권고 — 반대 증거가 우리 경우에 바꾸는 것

| 우리 경우의 변경 사항 | 근거 원문 URL |
|---|---|
| C01. 처짐 보정 성공을 다른 형상의 응력/변형 승인과 분리. 같은 합금에서 다른 CAD의 사전 봉인 B 시험 필수 | https://doi.org/10.3390/ma17246265 ; https://doi.org/10.1007/s40964-026-01860-z |
| C02. 표면 외에 깊이·내부 응력의 독립 관측을 추가하고, stress와 strain과 deflection을 별도 등급으로 | https://doi.org/10.1016/j.jmrt.2025.06.062 ; https://doi.org/10.1007/s40192-024-00388-w |
| C03. 고정 IS/층 전체 열원이 레버의 효과를 소거하면 그 레버의 최적화 권한 차단. 순차 열/방향별 모델 검증 | https://doi.org/10.3390/ma17246265 ; https://doi.org/10.1016/j.addma.2019.03.034 ; https://doi.org/10.1016/j.addma.2021.102003 |
| C04. 광출력·전기·흡수열 구분, 체적 에너지 하나로 레시피 동등화 금지 | https://doi.org/10.1016/j.matdes.2016.10.037 ; https://doi.org/10.1007/s40192-023-00336-0 ; https://data.nist.gov/od/id/mds2-3842 |
| C05. 응력 저하와 품질 합격을 분리. 기공/균열 등 검증하지 않은 변화의 품질 보증 금지 | https://doi.org/10.1016/j.matdes.2022.110386 ; https://doi.org/10.3390/ma13153348 |
| C06. IS 추출 정의/열수축 중복 검사. 계산층 묶음 수와 공간·시간 이산화의 수렴을 따로 확인 | https://doi.org/10.1016/j.addma.2021.102345 ; https://doi.org/10.1007/s40964-026-01860-z |
| C07. AM-Bench의 게이지 평균·부분 절단 datum·공통 오프셋 및 실제 공개된 정답 종류 그대로 채점 | https://doi.org/10.18434/mds2-2711 ; https://doi.org/10.1007/s40192-024-00388-w ; https://doi.org/10.1007/s40192-023-00310-w |
| C08. 독립 stress 파일/새 CAD 결과가 없으면 HOLD; 공개 정답을 본 replay를 blind라고 부르지 않음 | https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://doi.org/10.1007/s40192-024-00372-4 ; https://doi.org/10.1007/s40192-019-00164-1 |
| C09. 실제 제품 요구로 허용오차 확정, 절대오차/불확실성/커버리지와 사전 봉인 계약으로 기각 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://doi.org/10.3390/ma17246265 |
| C10. 보정·전처리·열·역학·I/O를 포함한 cold/warm 속도와 정확도 동시 기록, 느려도/빨라도 오차 실패는 실패 | https://doi.org/10.3390/ma17246265 ; https://doi.org/10.1016/j.addma.2020.101508 |
