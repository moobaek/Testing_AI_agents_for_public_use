---
id: M120-webgpt
question_id: M120
domain: manufacturing-processes
source: webgpt
title: 픽앤플레이스의 흡착 유지와 이송 성공률
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_PICK_PLACE 행의 공정 모델·실측 연결 한계
---
# M120 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M120 연구 보고서 — 가속 진공 이송 중 흡착 유지, 누설 및 미끄러짐의 축약 물리 모델

조사 기준일: 2026-11-28. 일반 채팅의 직접 웹 검색 및 원문 확인으로 작성. Deep Research 미사용.

## 0. 결론과 채택 범위

**권고: 컵 내부 절대압력의 집중정수 질량수지 + 유효 흡착력 + 가속도에 따른 법선·접선 하중 + 마찰 원뿔 + 이탈 상태기계를 결합한 모델을 채택한다.** 단일 컵, 강체 부품, 평탄하고 충분히 밀봉된 표면, 작은 변형 및 작은 편심에 대한 1차 모델이다. 다중 컵, 편심, 급격한 회전에는 힘·모멘트 분배를 추가한다. 흡착컵의 점탄성 변형, 박리 및 누설의 결합이 지배적인 조건은 별도 실험과 고차 모델 없이는 판정하지 않는다.

이 권고는 제조사 설계식, 진공 기체수지, 흡착 접촉의 마찰·모멘트 모델 및 실제 가속 이송 시험을 조합한 **본 보고서의 설계 제안**이며 하나의 표준 또는 논문이 통째로 검증한 모델이라고 주장하지 않는다. 근거:
- Schmalz, Theoretical Holding Force of a Suction Cup: https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup
- Leybold, How to Choose a Pump Size: https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size
- H. Pham, Q.-C. Pham (2019), IEEE ICRA: https://doi.org/10.1109/ICRA.2019.8794081 ; https://arxiv.org/pdf/1809.03151
- Y. Avigal, J. Ichnowski, M. Y. Cao, K. Goldberg (2022), WAFR, GOMP-ST: https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf

| 질문 | 판정 | 핵심 답변 |
|---|---|---|
| (a) 측정 경계 | 채택 | 부품 질량·질량중심, 컵의 유효면적, 컵 근처 압력, 실제 TCP/부품의 가속도를 동일 시간축으로 계측 |
| (b) 지배식 | 제한 채택 | 압력차×면적, 뉴턴 운동방정식, Coulomb 정지마찰 근사, 기체 질량수지 |
| (c) 독립 계수 | 부분 확보 | 마찰계수의 제조사 경험값 및 특정 실험값, 일부 표면·변형·압력 조건 확보. 범용 누설계수 및 모든 소재의 마찰 범위: not found |
| (d) 공개 시험 | 부분 확보 | 실제 가속 낙하, 강제 미끄러짐/밀봉 파괴, 측정 압력 이력의 공개 논문과 원시 데이터 후보 확보. 동일 시험의 완전한 압력·가속·낙하 라벨·추적 가능한 불확도를 모두 확인한 데이터: not found |
| (e) 보류 검증 | 설계 완료, 실행 미완료 | 공개 데이터의 보류 분할과 신규 실험 계약, 분석해 기반 회귀시험 명세. 독립 실험 오차 및 합격 판정: not found |

위 표는 조사 및 구현 권고의 요약이다. 근거와 결측 위치는 §1–§8에 상세히 기록하였다.

### 0.1 근거 등급과 검색 범위

- **확립**: 정의, 보존법칙, 힘·운동량 관계. 다만 특정 경계조건을 둔 축약식 자체의 정확성은 별개다.
- **통상 관행**: 제조사 선정식, 안전계수, 진공 스위치 운용 등. 보편적인 물성값이나 법적 요구조건으로 확대하지 않는다.
- **조건부 실험 결과**: 논문 또는 공개 데이터가 해당 장비·표면·시간조건에서 관측한 사실.
- **논쟁/불확실**: 단일 마찰계수, 면적, 누설율로 모든 컵과 표면, 급가속 이력을 일반화하는 문제. 특히 누설로 인한 밀봉 유지시간과 접촉 변형은 서로 결합한다. 근거: A. Tiwari, B. N. J. Persson (2019), Soft Matter, 15, 9482–9499, https://doi.org/10.1039/C9SM01679A ; https://arxiv.org/pdf/1906.01459 ; GOMP-ST, https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf
- **제안**: TAKT용 상태·입출력 계약, 이산화 및 검증 허용오차 방법. 문헌 수치와 본 보고서의 예시 수치를 구분한다.
- **not found**: 검색에서 접근·확인하지 못한 자료. 존재하지 않음을 뜻하지 않는다.

검색 축: vacuum suction cup holding force acceleration friction; suction cup tangential force torque slip experimental; suction cup leakage pressure time detachment roughness; vacuum gripper drop pressure sensor trajectory dataset; vacuum lifting EN 13155 ASME B30.20; dynamic suction grasp force wrench; pressure measurement uncertainty. 제조사 공식 기술문서, 규격 발행기관, HSE, 출판사, 저자 공개 원고, Zenodo를 우선하였다. 일부 PDF 그림 렌더링 및 데이터 ZIP 미리보기가 실패하여 해당 결과는 본문/캡션 확인까지만 인정한다. 원시 파일을 다운로드하고 수치 피팅한 조사나 체계적 문헌고찰은 아니다.

## 1. (a) 공정 경계 및 측정 계약

### 1.1 공정 경계

제안하는 공정 단계: 접근 → 컵 접촉 및 예압 → 진공 형성 → 유지 가능 판정 → 가속/감속·회전 이송 → 목표위치 정착 → 의도적 해제. 이 중 유지 모델의 계산 구간은 밀봉 상태를 획득한 시점부터 의도적인 해제 또는 비의도적인 흡착 실패까지다. 초기 밀봉 실패는 별도 사건으로 기록한다. 흡착 미끄러짐과 실제 낙하를 동일 사건으로 간주하지 않는다. 이러한 분리는 실제 압력 및 강제 밀봉 파괴를 관측한 Huh 등의 시험과 실제 급가속 운반 실패를 계측한 Avigal 등의 시험에 부합하는 설계다.
출처: https://goldberg.berkeley.edu/pubs/2021-IROS-Smart-Suction-Gripper-Submitted.pdf ; https://doi.org/10.1109/IROS51168.2021.9635852 ; https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf

가정: 외부 대기는 공통이고, 1차 모델은 공기·등온·집중정수·단일 압력 공간, 강체 부품·단일 컵·작은 변형·미미한 편심에서 사용한다. 펌프 및 밸브 동작은 입력이며, 공정 시간 간격은 초 단위 물리시간으로 표현한다. 공장 전체의 스케줄 틱과 접촉 물리의 세부 시간 간격을 분리한다. 이들은 구현 범위 설정이며 문헌의 규정값이 아니다.

### 1.2 입력, 계측 위치 및 단위

| 항목 | 기호 및 단위 | 계측/산출 방법 (제안) | 근거 또는 한계 |
|---|---|---|---|
| 부품 질량 | $m$ [kg] | 보정된 저울로 집어 올리는 전체 부품(부착물 포함) 측정; 컵과 로봇의 자중은 부품 질량에 합치지 않음 | 운동하중 모델: https://arxiv.org/pdf/1809.03151 |
| 질량중심, 관성 | $\mathbf r_G$ [m], $\mathbf I_G$ [kg m²] | CAD 질량속성 + 실제 질량 확인; 필요 시 균형·관성 측정 | 힘/모멘트 모델: https://arxiv.org/pdf/1809.03151 |
| 컵 기하 | $d$ [m], $A_{\rm nom}$ [m²], $\mathbf n$ [무차원] | 원형 컵 명목면적 $\pi d^2/4$; 법선은 부품에서 컵 방향 | 명목과 유효면적 구분: https://www.schmalz.com/en-kr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup |
| 유효 흡착면적 | $A_{\rm eff}$ [m²] | 압력과 저속 인장력 동시 측정, 일정 접촉 조건에서 유효 압력-힘 기울기 추정; 컵 립 내 유효 압력 경계와 대조 | https://doi.org/10.1007/s11740-020-00990-9 |
| 절대압력 | $p_c(t)$ [Pa abs], $p_a(t)$ [Pa abs] | 컵 공동 또는 컵 바로 근처 센서, 대기압 별도; 긴 호스·매니폴드의 센서는 위치 명시 | 실제 컵 근처 압력 센서 사례: https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf |
| 진공 크기 | $\Delta p=p_a-p_c$ [Pa], 양의 흡착 진공 | 절대압력과 게이지압 혼용 금지; 게이지압 $p_g=p_c-p_a=-\Delta p$ | https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup |
| 운동 | $\mathbf a_G$ [m/s²], $\boldsymbol\omega$ [rad/s], $\boldsymbol\alpha$ [rad/s²] | 로봇 엔코더 및 궤적, 실제 가속도계 또는 광학 계측; 자세와 시간 동기화, 수치 미분 필터 및 지연 공개 | https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf ; https://zenodo.org/records/17572045 |
| 접촉 및 표면 | $R_z,R_q$ [µm], 예압 [N], 변위 [m], 컵 재질, 오염·윤활·온도 | 부품 접촉부 표면계, F/T 계측, 컵 변형 관측. 표면 거칠기 지표 및 측정 길이 명시 | https://doi.org/10.3390/machines9080149 ; https://doi.org/10.1039/C9SM01679A |
| 마찰 | $\mu_s,\mu_k$ [무차원] | 동일 재질·예압·진공·표면 조건에서 접선력과 최초 미끄럼 및 운동마찰 측정 | https://doi.org/10.1016/j.mechmachtheory.2011.01.003 ; https://arxiv.org/html/2408.03498 |
| 공기계 | $V$ [m³], $C_l,S_p$ [m³/s], $p_u$ [Pa abs] | 배관/컵 체적, 밸브 상태, 공급압력·흡입유량·고립 누설 및 펌프다운 압력 이력 | https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size |
| 결과 | 접촉 상대변위 [mm], 이탈 시간 [s], 낙하 여부, 잔류 진공 [kPa] | 고속 카메라/변위계로 컵-부품의 상대운동, F/T, 압력 및 해제 신호를 동기화 | https://goldberg.berkeley.edu/pubs/2021-IROS-Smart-Suction-Gripper-Submitted.pdf ; https://arxiv.org/html/2408.03498 |

유효면적은 압력이 균일한 평면 밀봉에서 압력 경계 내부의 투영면적으로 접근할 수 있다. 변형과 탄성복원력이 있는 컵은 명목 지름을 그대로 쓰지 않는다. 측정용으로 저속 인장 시험에서 $F_{\rm pull}(\Delta p)\simeq A_{\rm eff}\Delta p+b$를 회귀하고 절편 $b$ [N] 및 잔차를 확인한다. 이때 파단점에서 역산된 $A_{\rm eff}$는 이미 밀봉 파괴·변형까지 포함한 경험적 계수일 수 있으므로, 아래의 물리적 흡착 면적과 별도 항목으로 저장한다. 출처: F. Gabriel 등 (2020), https://doi.org/10.1007/s11740-020-00990-9 ; Schmalz, 위 유효면적 설계문서.

회전하는 강체의 질량중심 가속도는 TCP 기준으로 다음과 같다(강체 운동학, 본 보고서 좌표계 표기).

$$
\mathbf a_G=\mathbf a_{\rm TCP}+\boldsymbol\alpha\times\mathbf r+
 \boldsymbol\omega\times(\boldsymbol\omega\times\mathbf r)
$$

$\mathbf r$ [m]는 TCP에서 부품 질량중심까지의 벡터다. 미끄러짐 이후에는 TCP에 고정된 $\mathbf r$ 가정이 깨진다. 로봇 좌표와 중력 벡터를 같은 프레임으로 변환한다. 근거: Pham & Pham (2019), 접촉 wrench 및 로봇 동역학, https://arxiv.org/pdf/1809.03151

가속도계의 specific force와 세계좌표의 운동학적 가속도를 혼동하지 않도록 센서 출력 정의를 저장한다. 본 모델의 $\mathbf a_G$는 운동학적 가속도이며 중력은 별도 항이다. 가속도계의 원시 출력으로 중력을 중복 가감하지 않는다. 실제 대상 로봇의 센서 오차·정렬·샘플 시각: not found.

### 1.3 유틸리티 및 부품 변화

제안 출력은 부품 위치·자세, 흡착 유지 상태, 상대 미끄럼, 이탈/낙하, 이송 시간, 에너지·압축공기 소비다. 고유한 재료 가공 변환이 없어도 부품의 위치 및 상태 변화가 측정 가능한 공정 결과가 된다.

압축공기 소비를 비교하려면 공급 측 표준 체적유량을 측정하고 기준 상태를 지정한다.

$$
V_{N,\rm pick}=\int_{t_0}^{t_1}q_N(t)\,dt,\qquad
E_{\rm elec,pick}=\int_{t_0}^{t_1}P_{\rm elec}(t)\,dt
$$

$q_N$ [Nm³/s, 기준 압력·온도 명시], $V_{N,\rm pick}$ [Nm³/회], $P_{\rm elec}$ [W], $E_{\rm elec,pick}$ [J/회]. 분모는 전체 시도한 pick 수(실패 포함)로 기본 보고하며 성공 pick당 소비도 별도 보고한다. 컴프레서 할당 전력을 측정하지 않았다면 압축공기 소비를 임의 전력계수로 전환하지 않는다. 공급압력과 컵 진공은 다르다. 에너지 산정의 근거: Gabriel, Baars, Römer, Dröder (2021), Machines 9(8), 149, https://doi.org/10.3390/machines9080149 ; Leybold, https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/flow-rate-and-types-of-flow

## 2. (b) 표준 참고 및 지배방정식

### 2.1 표준·실무 문헌의 적용 범위

| 발행기관/문서 | 확인 내용과 한계 | 원문 URL |
|---|---|---|
| Schmalz, 이론 유지력 및 컵 설계 | 압력차·유효면적, 운동 및 마찰, 안전계수 선정. 제조사 기술지침이지 국제 규격이나 파괴시험 데이터가 아님 | https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; https://www.schmalz.com/en-kr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup |
| HSE, Vacuum lifting equipment | 실제 사용을 고려한 동적 시험, 최대 가감속 및 안전작업하중(SWL) 고려. 최소 작동 진공에서 SWL의 두 배에 관한 일반 지침. 로봇 전용 보편 법률로 전용하지 않음 | https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm |
| EN 13155:2020+A1:2025 (AC:2026 별도) | 크레인 등의 비고정 하중 인양 부속기기 적용 범위. 개정본 전체 조항 검증: not found | https://store.uni.com/en-13155-2020-a1-2025 ; https://http.uni.com/en/en-13155-2020-a1-2025-ac-2026 |
| ASME BTH-1:2023 및 B30.20 | 후크 아래 인양기기의 설계 기준 및 안전 규정. BTH-1 공식 설명에서 진공 인양기기 관련 설계 사항 확인. 규격 원문 세부 수치 및 로봇 셀 직접 적용 여부: not found | https://www.asme.org/codes-standards/find-codes-standards/design-of-below-the-hook-lifting-devices |
| ISO 4414:2010 | 기계 공압시스템의 일반 규칙 및 안전 요구사항. 흡착 실패를 계산하는 전용 계수표 아님 | https://www.iso.org/standard/44790.html |
| JCGM 100:2008 (GUM) | 계측 불확도 평가 및 표현의 기준 문헌. 현장 센서 실제 불확도는 별도 확인 | https://doi.org/10.59161/JCGM100-2008E ; https://www.bipm.org/en/committees/jc/jcgm/publications/ |

규격은 적용 장비와 관할, 최신 판본 및 전문 검토를 거쳐 적용한다. 본 연구의 시뮬레이터 판정은 규격 적합성 평가, 실기 안전시험 또는 사람 위의 하중 이송 승인으로 대체될 수 없다.

### 2.2 압력-흡착력

**확립된 관계(균일한 압력·평면 투영의 경우)**:

$$
H=\Delta p A_{\rm eff},\quad \Delta p=p_a-p_c
$$

$H$ [N]는 컵이 만드는 흡착 인장력 규모. $1\ {\rm Pa}=1\ {\rm N/m^2}$. 비균일 압력의 평면 성분은 $\int_{A}(p_a-p(\mathbf x))\,dA$로 나타낼 수 있다. 컵 변형 및 곡면의 벡터 압력 하중은 별도 고려한다. 근거: Schmalz, https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; Tiwari & Persson, https://arxiv.org/pdf/1906.01459

컵 형상 또는 누설 보정이 필요한 경우의 실험적 방법: Gabriel 등(2020)의 Eq. (1)은 면적과 압력차, 컵 수 외에 변형 및 누설 관련 보정과 안전계수를 포함한다. 본 모델은 실제 공동 압력을 적분하므로 **이미 누설로 줄어든 압력에 같은 누설 보정을 중복 곱하지 않는다**. 압력 비균일성이 미계측이면 별도의 유효면적/분배 오차가 필요하다. 근거: https://link.springer.com/article/10.1007/s11740-020-00990-9

### 2.3 가속하중, 정상 유지 및 미끄러짐

법선 $\mathbf n$을 부품에서 컵을 향하는 단위벡터로 정의한다. $\mathbf g$는 중력 가속도 벡터 [m/s²]. $\mathbf F_{\rm ext}$ [N]는 중력 및 컵 접촉력 이외의 외력이다. 붙어 있는 상태에서 필요한 컵의 합력:

$$
\mathbf F_{\rm req}=m(\mathbf a_G-\mathbf g)-\mathbf F_{\rm ext}
$$

$$
h=\mathbf n\cdot\mathbf F_{\rm req},\quad
\mathbf t=\mathbf F_{\rm req}-h\mathbf n,\quad T=\|\mathbf t\|
$$

$h$ [N]는 부품을 컵 방향으로 당기는 데 필요한 signed 법선력, $T$ [N]는 필요한 접선력. 흡착에 의한 $H$와 립의 압축 반력 $C$ [N]을 분리한 준정적 접촉 근사:

$$
h=H-C,\quad C=H-h,\quad C\ge 0,\quad T\le\mu_s C
$$

따라서 $\mu_s>0$일 때 이상화한 유지 여유:

$$
M_{\rm ideal}=H-h-T/\mu_s
$$

이는 Newton 법칙과 Coulomb 마찰 접촉을 조합한 **본 보고서의 유도식**이다. 흡착력 전체를 마찰에 재사용하면 인장하중으로 이미 소모된 압축 반력을 이중 계상한다. 접촉력 분해의 문헌 근거: Pham & Pham, IEEE ICRA (2019), https://arxiv.org/pdf/1809.03151 ; Lee 등의 흡착 접촉 실험 Fig. 12–13, https://arxiv.org/html/2408.03498 ; https://doi.org/10.1109/TASE.2025.3629037

축약 엔진에서는 압축 증가를 통한 마찰력 증대를 검증하지 않은 경우 보수적으로 다음을 사용한다.

$$
D=\max(0,h)+T/\mu_s,\quad
M_{\rm phys}=H-D,\quad
M_{\rm design}=H-S_fD
$$

$D$ [N]는 환산 요구흡착력, $S_f$ [무차원]는 설계 안전계수. $R=H/D$ [무차원]는 $D>0$일 때만 정의한다. $D=0$이면 비율을 null로 저장하고 별도의 밀봉 여부를 검사한다. $\mu_s=0$이면 $T>0$에서 마찰 유지 불가, $T=0$에서 나눗셈을 생략한다.

- $C<0$: 압축반력이 음수가 되어 밀봉된 준정적 평형 불가. 법선 이탈 위험.
- $C\ge0$이나 $T>\mu_s C$: 정지마찰 평형 불가. 접선 미끄러짐 위험.
- $M_{\rm phys}\ge0$이나 $M_{\rm design}<0$: 이 축약 모델에서 유지 가능하지만 설계 여유 불충분.
- $M_{\rm design}\ge0$라도 미계측 박리·충격·편심·국부누설 위험이 있으면 안전 또는 유지 성공으로 확정하지 않는다.

경계의 등호는 임박 상태이며 측정 불확도 내에서는 미결정으로 처리한다. 위 판정은 접촉 모델의 결과이지 실제 낙하 시각을 보장하지 않는다. 동일 취지의 가속하중 및 설계계수: https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; 동적 실패의 한계: https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf

특수한 경우를 제조사 선정식과 대조한다(외력·회전 없음, 가속 방향은 표에 명시, $g=\|\mathbf g\|$).

| 상황 | 환산 요구력 $D$ [N] | 설계 조건 |
|---|---|---|
| 수평 흡착면, 위쪽 가속 $a_z$ | $m(g+a_z)$ (양의 인장 범위) | $H\ge S_fm(g+a_z)$ |
| 수평 흡착면, 수평 가속 $a_x$ | $m(g+|a_x|/\mu_s)$ | $H\ge S_fm(g+|a_x|/\mu_s)$ |
| 수직 흡착면, 위쪽 가속 $a_z$ | $m(g+a_z)/\mu_s$ (당겨지는 법선 하중 없음) | $H\ge S_fm(g+a_z)/\mu_s$ |

출처: Schmalz의 세 가지 load case, https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup

### 2.4 미끄러짐과 낙하의 상태기계

제안 상태: UNSEALED, EVACUATING, ATTACHED, LOW_MARGIN, SLIP_RISK, SLIDING, DETACH_RISK, DROPPED, RELEASED, UNKNOWN_OUTSIDE_ENVELOPE.

실제로 미끄러질 때의 상대변위까지 요구한다면 운동마찰 계수 $\mu_k$를 독립 계측하고, 컵 법선이 고정된 단순 병진 및 밀봉 유지 구간에서 다음 근사를 선택적으로 사용할 수 있다.

$$
m\dot{\mathbf v}_{rel,t}=-\mathbf t-\mu_k C
\frac{\mathbf v_{rel,t}}{\|\mathbf v_{rel,t}\|},
\quad \dot{\mathbf x}_{rel,t}=\mathbf v_{rel,t}
$$

$\mathbf v_{rel,t}$ [m/s]는 컵 기준 부품의 접선 상대속도, $\mathbf x_{rel,t}$ [m]는 상대변위. 속도 0에서 정지마찰 조건을 먼저 검사하고 초과 시 $-\mathbf t$ 방향으로 움직임을 개시한다. 운동마찰로 정지마찰 계수를 임의 대체하지 않는다. 컵의 변형, 이동에 의한 압력 경계 변경, 회전 및 박리와의 결합이 있으면 이 식만으로는 부족하다. 근거: Mantriota & Messina (2011), Mechanism and Machine Theory 46(5), 607–617, https://doi.org/10.1016/j.mechmachtheory.2011.01.003 ; Lee 등, https://arxiv.org/html/2408.03498

실제 낙하는 밀봉 파괴 또는 기구가 부품을 지지하지 못하게 된 사건이다. 손실 시점까지 정확히 예측할 독립 컵 변형/박리 계수와 동적 slip→drop 전이율: not found. 따라서 초기 버전은 미끄럼 개시의 위험 판정 및 유지 불가능 시점을 출력하고, 실제 낙하 예측은 검증된 분리 규칙을 가진 프로파일에만 허용한다. 의도적 RELEASED와 구분한다. 근거: https://goldberg.berkeley.edu/pubs/2021-IROS-Smart-Suction-Gripper-Submitted.pdf ; https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf

### 2.5 누설 및 진공 형성의 집중정수 모델

**확립**: 이상기체를 등온으로 보고 압력-체적 throughput으로 기체 유출입을 표현하면,

$$
\frac{d(p_c V)}{dt}=Q_{\rm in}-Q_{\rm out}
$$

$V$ [m³]는 공동, 연결된 호스 및 관련 매니폴드의 유효 내부체적. $Q$ [Pa m³/s]는 압력-체적 throughput(체적유량 [m³/s] 자체가 아님). 일정 체적이면 $V\dot p_c=Q_{\rm in}-Q_{\rm out}$. 밀폐 용기의 압력상승과 펌핑속도 관계의 근거: Leybold, https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size ; https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/flow-rate-and-types-of-flow

**제안하는 국소 선형 모델**:

$$
Q_l=C_l(p_a-p_c),\qquad Q_p=u S_p(p_c-p_u)
$$

$$
V\dot p_c=C_l(p_a-p_c)-uS_p(p_c-p_u)
$$

$C_l$ [m³/s]는 해당 조건에서의 등가 누설 컨덕턴스, $S_p$ [m³/s]는 컵에서 본 유효 펌핑속도, $u$ [무차원]는 펌프 연결 또는 차단 상태(0/1), $p_u$ [Pa abs]는 펌프의 유효 한계압력 또는 선형 근사의 절편이다. 이 식은 $p_c\ge p_u$의 동작 구간을 전제로 한다. 역류·체크밸브·벤트는 별도 유량 경로로 표현한다. 진공 제너레이터의 실제 성능맵이 있으면 $Q_p=f(p_c,p_{\rm supply},u)$로 대체한다.

계수 및 입력을 세부 시간 구간 동안 상수로 두면 정확한 지수 이산화:

$$
p_{\infty}=\frac{C_lp_a+uS_pp_u}{C_l+uS_p},
\quad \tau=\frac{V}{C_l+uS_p}
$$

$$
p_{c,k+1}=p_{\infty}+(p_{c,k}-p_{\infty})\exp(-\Delta t/\tau)
$$

$k$는 물리 시간 인덱스, $\Delta t$ [s], $\tau$ [s]. 두 컨덕턴스가 0이면 $p_{c,k+1}=p_{c,k}$이다. 펌프 연결이 차단되었으나 밀봉은 유지되고 $p_a,V,C_l$ 일정인 경우:

$$
\Delta p(t)=\Delta p_0\exp(-t C_l/V)
$$

독립 누설 시험에서

$$
C_l=-V\frac{d\ln\Delta p}{dt},\quad
Q_l=V\frac{dp_c}{dt}
$$

추정 가능하다. 일정 throughput 근사는 좁은 동작 범위에서 $p_{c,k+1}=p_{c,k}+Q_l\Delta t/V$로 표현할 수 있으나 대기압까지 같은 선형 기울기를 연장하지 않는다. 위 지수형은 Leybold 기체수지 및 펌프다운식에서 본 보고서가 유도한 축약식이다. 표면 누설이 압력차에 선형이라는 보편 명제는 아니다. 근거: https://www.leybold.com/en/knowledge/vacuum-fundamentals/vacuum-generation/calculating-pump-down-time ; https://doi.org/10.1039/C9SM01679A ; https://doi.org/10.3390/machines9080149

단위: $1$ mbar·L/s = $0.1$ Pa·m³/s (단위 환산). 기준 조건 $(p_N,T_N)$의 체적유량 $q_N$을 동일 몰유량의 기체수지에 적용할 때 이상기체 근사에서 $Q=p_Nq_N T/T_N$; 동일 온도에서 $Q=p_Nq_N$. 압력상승 기울기 [Pa/s]와 누설 throughput [Pa m³/s]를 비교할 때 체적을 반드시 기록한다.

컵 변형으로 체적이 변할 때 등온 식은 $V\dot p_c+p_c\dot V=Q_l-Q_p$다. 온도도 변하면 $d(p_cV/T)/dt$의 형태인 이상기체 몰수지를 사용해야 한다. 단순 누설 저항은 미세 접촉부 유로, 압력비, 거칠기·변형에 의존할 수 있다. Tiwari & Persson은 거칠기 기반 누설과 접촉 변형을 분석했으며 단일 상수로 모든 표면을 설명하지 않는다. 출처: https://arxiv.org/pdf/1906.01459

### 2.6 여러 컵 및 편심 하중

정상 부착과 균등 하중이 확인된 동일 컵은 $\sum_i H_i$로 축약할 수 있다. 그러나 컵마다 밀봉 상태·압력이 다르고 편심 모멘트가 존재하면 합력만으로 판정하면 안 된다. 다음 접촉 wrench 타당성 검사를 제안한다.

$$
\mathbf f_i=(H_i-C_i)\mathbf n_i+\mathbf t_i,\quad C_i\ge0,\quad
\|\mathbf t_i\|\le\mu_i C_i,\quad \mathbf n_i\cdot\mathbf t_i=0
$$

$$
\sum_i\mathbf f_i=m(\mathbf a_G-\mathbf g)-\mathbf F_{\rm ext}
$$

$$
\sum_i(\mathbf r_i\times\mathbf f_i+\boldsymbol\ell_i)=
\mathbf I_G\boldsymbol\alpha+\boldsymbol\omega\times(\mathbf I_G\boldsymbol\omega)
-\mathbf M_{\rm ext}
$$

$i$는 컵, $\mathbf r_i$ [m]는 질량중심에서 컵까지, $\boldsymbol\ell_i$ [N m]는 검증된 컵 자체의 접촉 모멘트, $\mathbf M_{\rm ext}$ [N m]는 외력 모멘트. 모든 벡터와 관성은 동일 프레임을 사용한다. 원뿔 제약의 보수적 다면체 근사 및 선형 타당성 검사, 또는 컴플라이언스가 포함된 최적화로 분배를 구한다. 자체 모멘트 능력은 무한대로 허용하지 않고, 모르는 경우 모델 밖으로 표시한다. 근거: Pham & Pham (2019), https://doi.org/10.1109/ICRA.2019.8794081 ; Mantriota & Messina (2011), https://doi.org/10.1016/j.mechmachtheory.2011.01.003 ; Avigal 등, https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf

## 3. (c) 공개 계수, 측정 조건, 유효 범위

### 3.1 마찰계수와 안전계수: 경험값과 실측값 구분

| 계수/값 | 조건 | 근거 등급 및 해석 | 원문 URL |
|---|---|---|---|
| $\mu=0.2$–$0.3$ | 젖은 표면 | Schmalz 선정 참고값. 해당 조합의 독립 실측 분포 아님 | https://www.schmalz.com/en-kr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup |
| $\mu=0.5$ | 목재·금속·유리·석재 등 | 같은 제조사 경험값, 소재군을 포괄하는 보증값 아님 | 같은 문서: https://www.schmalz.com/en-kr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup |
| $\mu=0.6$ | 거친 표면 | 참고값. 거칠수록 밀봉 및 유지가 반드시 좋아진다는 뜻 아님 | https://www.schmalz.com/en-kr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup |
| $\mu=0.1$–$0.3$ | 일반 컵으로 기름 묻은 표면 | 제조사 경험값; 실제 기름 종류 및 막 두께에 대한 분포는 not found | https://www.schmalz.com/en-kr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup |
| $\mu=0.3$ | 단일 컵의 특정 실험, 컵 반경 12.5 mm, 진공 약 30 kPa, 부품 질량 0.2–0.6 kg, Denso VS-060 | Pham & Pham(2019), IEEE ICRA, 3045–3051. 저자 실험의 마찰값, 표준 불확도 not found | https://doi.org/10.1109/ICRA.2019.8794081 ; https://arxiv.org/pdf/1809.03151 |
| $\mu\simeq0.7$ | Lee 등의 흡착컵 접선 하중 실험 | 접선 하중 및 slip onset에 맞춘 값. 독립 측정의 모집단 범위 아님; Fig. 12–13 | https://arxiv.org/html/2408.03498 ; https://doi.org/10.1109/TASE.2025.3629037 |
| $S_f\ge1.5$ | 매끄럽고 기밀인 부품 | Schmalz 이론 유지력 설계 사례의 최소 지침 | https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup |
| $S_f\ge2$ | 다공성, 거칠거나 불균질 등 중요 조건 | 제조사 선정 지침. 별도 컵 설계 문서도 최소 2, 선회 시 2.5 이상 권고. 안전계수는 물리 마찰/파괴 계수가 아님 | https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; https://www.schmalz.com/en-kr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup |

위 표의 제조사 경험값을 최솟값/최댓값/확률분포로 사용하지 않는다. 특히 공통 엔진에 소재별 마찰계수 자동 배정을 할 때 배터리 파우치, 오일 도포 금속, 미경화 코팅, 취약한 조립품에 대한 별도 계측이 필요하다. 실제 $\mu_s,\mu_k$의 신뢰구간, 속도·온도·오염별 분포 및 범용 동마찰 계수: not found. 본 보고서에서는 경험값을 탐색 초기값으로만 허용할 것을 제안한다.

### 3.2 압력-힘, 누설 및 변형 시험의 실제 수치

| 원 연구 및 조건 | 보고된 수치/결과 | 적용 범위 |
|---|---|---|
| Gabriel, Fahning, Meiners, Dietrich, Dröder (2020), Production Engineering 14, 545–554 | 지름 60 mm, 1.5 벨로즈 컵의 NBR/HT1/HT2/VU 재질 비교. 밀링 Al $R_z=0.43\pm0.08$ µm(6회 거칠기 측정), 이젝터 공급 4 bar, 인장속도 10 mm/s, 조건당 30회, 6축 힘/토크 500 Hz | Fig. 5의 형상·재질별 유지력 보정은 동일하지 않음. NBR는 시험 조건에서 이론 대비 낮았고 일부 VU는 높았음. 큰 볼록형상에서 밀봉 실패 가능. 4 bar는 이젝터 공급압력이지 컵 압력이 아니다. DOI https://doi.org/10.1007/s11740-020-00990-9 ; https://link.springer.com/article/10.1007/s11740-020-00990-9 |
| 동일 연구의 변형 실험 | HT2, 공급 3 bar, 평면, 설정 인장속도 0.5–250 mm/s 중 실현 속도 최대 약 160 mm/s, 해당 설정에서 가역 변형 약 13 mm. Fig. 8; Fig. 9의 2.4 kg 이송 및 약 680 mm 이동 사례에서 모델-실측 변형 비교 | 변형·동특성은 컵별 조건. 13 mm를 일반 컵의 허용변형으로 사용 금지. 동적 파형 일치에는 한계가 있음. https://doi.org/10.1007/s11740-020-00990-9 |
| Gabriel, Baars, Römer, Dröder (2021), Machines 9(8), 149 | Fig. 7, $V=85$ cm³(3 m 튜브, 외경 8 mm), 초기 목표 $\Delta p=500$ mbar(50 kPa), 인장변위 2/4/6 mm, 유지 5 s, 컵 지름 30/40/50/60 mm. 4표면×3변위×4컵×10회=480회 시험 계획 | 컵별 압력차 평균 곡선 및 선형회귀. 이 범위에서는 컵 크기와 누설율이 단순 단조 관계가 아니었다. 개별 반복의 원시 계열과 정확한 계수 숫자의 독립 재추출: not found. https://doi.org/10.3390/machines9080149 ; https://www.academia.edu/101945286/Grasp_Point_Optimization_and_Leakage_Compliant_Dimensioning_of_Energy_Efficient_Vacuum_Based_Gripping_Systems |
| 동일 2021 연구 Table 1 | Al $R_z=0.4\pm0.1$ µm, PA6 $7\pm1.5$ µm, 강 $11\pm1$ µm, 연마 Al $16.5\pm0.1$ µm | 보고된 거칠기 조건이며 $R_z$와 $R_q$는 혼용 금지. ±의 통계 정의는 원문 확인 범위를 넘겨 확대 해석하지 않음. https://doi.org/10.3390/machines9080149 |
| Tiwari & Persson (2019), Soft Matter 15, 9482–9499 | PVC 컵 및 거친 표면의 일정 인장하중 누설-유지시간. Fig. 17의 본문/캡션은 PMMA rms 거칠기 1.89 µm, 세척 후 반복 시험. 약 1 µm보다 매끄러운 경우 가소제의 유로 막힘이 모델과의 편차를 설명하는 것으로 논의됨 | 컵의 재질·시간·표면 변화에 따라 누설이 달라짐. Fig. 17 그래프 내부 제목과 캡션의 기판 표기가 불일치하므로 기판 신원 재확인 필요. Fig. 18 압력은 계산값이지 실측 압력 아님. https://doi.org/10.1039/C9SM01679A ; https://arxiv.org/pdf/1906.01459 |

유효면적의 보편 비율 $A_{\rm eff}/A_{\rm nom}$, 누설 컨덕턴스의 독립 측정 수치 범위(컵과 표면이 명시되고 Pa·m³/s 또는 m³/s로 변환 가능한 것), 박리 한계 모멘트의 소재군별 범위, jerk 임계치의 보편 범위: **not found**. 공개 그래프의 곡선을 임의의 수치 범위로 변환하지 않았다. Fig. 7의 실측 압력 이력을 확보해 디지타이즈하거나 원저자 데이터로 $Vdp/dt$를 계산하는 것은 후속 검증 작업이다.

### 3.3 독립 계수 식별 절차

제안하는 순서는 다음과 같다.

1. 치구 자체 누설 및 체적 측정 → 컵/표면 접촉 누설과 분리.
2. 펌프 차단 상태에서 여러 초기 압력 및 동일 예압의 $p_c(t)$ 측정 → $C_l/V$ 추정. $V$를 독립적으로 아는 경우에만 $C_l$의 절대값 식별.
3. 알려진 기밀 치구 또는 누설이 독립 측정된 상태에서 펌프다운 시험 → $S_p,p_u$ 또는 실제 유량 맵 추정.
4. 안정된 압력 조건, 낮은 인장속도, 여러 압력/예압으로 법선력 시험 → 유효면적 또는 파단 보정 계수 식별.
5. 같은 컵-부품 조합에서 접선력 증가, 상대변위 관측 → 최초 slip의 $\mu_s=T_{\rm onset}/(H-h)$; 분모가 작거나 미지일 경우 계수 무효. 운동마찰은 별도 정상 미끄럼 구간에서 측정.
6. 미세한 변형, 기울기, 편심, 급가감속, 윤활·온도 변경을 별개 시험 팔로 두고 프로파일의 적용 영역을 작성한다.
7. 계수의 잔차, 공분산, 반복 간 분산과 센서 보정이력을 저장한다. 보류 시험의 결과를 본 뒤 계수를 수정하면 새로운 검증 버전이 필요하다.

근거: Leybold의 압력상승식 https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size ; Gabriel 등 https://doi.org/10.1007/s11740-020-00990-9 ; https://doi.org/10.3390/machines9080149 ; 접촉마찰 실험 https://doi.org/10.1016/j.mechmachtheory.2011.01.003 ; https://arxiv.org/html/2408.03498

### 3.4 모델 실패 영역

| 조건 | 왜 범위를 넘는가 | 제안 처리 및 근거 |
|---|---|---|
| 미세 유로 누설, 다공성, 거친 표면, 가소제·오염 | $C_l$가 압력·재질·시간·접촉 변형에 따라 달라질 수 있음 | 압력 의존 맵 또는 거칠기 기반 누설 모델; 외삽 금지. https://doi.org/10.1039/C9SM01679A |
| 곡면·구멍·컵 립이 걸리는 형상 | 유효면적과 접촉 둘레가 변하며 초기 밀봉도 실패할 수 있음 | CAD의 컵 발자국 내 형상 검사, 곡률별 실험. https://doi.org/10.1007/s11740-020-00990-9 |
| 큰 회전·편심·불균형 다중 컵 | 힘 합산만으로 모멘트와 국소 하중을 설명하지 못함 | wrench 타당성 및 개별 컵 압력/변형. https://doi.org/10.1109/ICRA.2019.8794081 |
| 급가속, jerk, 짧은 하중 펄스 | 컵의 변형 및 운동이력에 따른 파괴가 준정적 모델의 단일 순간 한계를 넘음 | 저차 변형 모델/실험 기반 동적 제한을 추가. https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf |
| 접선 slip 및 비선형 박리 | 미끄러짐과 seal failure는 서로 다르며 결합 가능 | 별도 상대변위·밀봉 감지. https://arxiv.org/html/2408.03498 ; https://goldberg.berkeley.edu/pubs/2021-IROS-Smart-Suction-Gripper-Submitted.pdf |
| 온도 변화, 호스 내 큰 압력구배, 밸브 천이 | 등온·단일 압력·상수계수 가정이 성립하지 않음 | 다중 체적 기체수지 또는 유량 맵 사용. https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/flow-rate-and-types-of-flow |

정량적인 허용 최대 가속도, jerk, 곡률, 컵 변형 및 온도 범위는 선택된 컵·부품의 시험영역으로 결정한다. 해당 모든 제품에 공통인 검증 경계: not found.

## 4. (d) 실제 실험 및 공개 자료의 증거 수준

### 4.1 우선순위 A — 가속·낙하 시험

**Yahav Avigal, Jeffrey Ichnowski, Max Yiye Cao, Ken Goldberg (2022), Workshop on the Algorithmic Foundations of Robotics (WAFR), GOMP-ST: Grasp Optimized Motion Planning for Suction Transport.** 저자 공개 원고: https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf ; 프로젝트: https://sites.google.com/view/gomp-st

- 원고 Fig. 1: 실제 고속 궤적에 의한 낙하 사진과 성공 이송 사진.
- §4.3–4.4: 움직임에 따른 압력 기반 실패 라벨, 분석식 기반 힘·가속 제약과 학습 제약을 비교하는 구조.
- §5/Fig. 5: UR5, 명목 지름 30 mm 평면 컵 4개, VacMotion MSV27, 컵 근처의 Adafruit MPRLS 압력센서. 압력 약 167 Hz, 로봇 관절 약 125 Hz.
- §5: 1.343, 1.492, 1.741, 2.196 kg 물체에 대한 학습용 운동 시험, 총 2,367 궤적. 평가 420회. 별도의 약 1.613 kg 물체 사용.
- Table 1의 1.6 kg(반올림 표기) 보류 질량 그룹, 각 15회: J-GOMP 0/15, GOMP-FIT unimodal 0/15, multimodal 15/15; GOMP-ST의 $h=6,d=0.50$ 설정 14/15(평균 이송시간 1.807 s), $h=6,d=0.05$ 설정 15/15(2.795 s); $h=1,d=0.50$ 설정 0/15. 여기서 $h,d$는 논문 모델 설정이며 본 보고서의 법선하중 $h$와 무관하다. 같은 표 안의 이 수치는 저자 방법의 결과이지 제안 축약식의 실측 검증 결과가 아니다.

압력 센서로 실패를 라벨링한 가속 시험이라는 점이 중요하다. 단, 공개 원고에 개별 시험 전체 압력·가속·낙하 시간 수치표는 확인하지 못했다. Fig. 4는 분석적 제약의 설명이며 실측 이력이 아니다. 저자가 안내한 프로젝트 페이지에서 조사 당시 개별 데이터 링크를 확인하지 못했으므로 raw time series: not found. 컵마다 독립 진공 센서 이력, 압력 라벨의 불확도, 전체 시간 동기화 불확도: not found. 원고 PDF 그림 직접 렌더링도 실패해 본문 및 캡션 확인까지의 근거로 제한한다.

센서의 참고 사양: MPRLS 계열 0–25 psi 절대압 버전, Honeywell MPR Series 데이터시트 Table 11의 대표 total error band ±1.5% FSS라면 25 psi×6.89476 kPa/psi×0.015 ≈ ±2.59 kPa(해당 버전 가정 계산). 이는 제품 사양에 근거한 조건부 환산일 뿐 실제 실험의 보정 결과가 아니다. 정확한 주문 코드와 실험실 교정증명서: not found.
출처: https://docs.circuitpython.org/projects/mprls/en/stable/api.html ; https://automation.honeywell.com/content/dam/honeywell-edam/sps/ast/en-us/campaigns/pressure-sensors/documents/sps-siot-mpr-series-datasheet-32332628-ciid-172626.pdf

### 4.2 우선순위 A — 측정 압력과 궤적 원시 데이터 후보

**Michele Rocca, Sheldon Andrews, Kenny Erleben, Hang Yin (2025), Suction-based Gripping and Sealing Data under Dynamic Robot Motions, Zenodo v0, 2025-11-10.** 공개 저장소: https://zenodo.org/records/17572045 ; DOI: https://doi.org/10.5281/zenodo.17572045

저장소가 명시하는 기록: UR5e TCP 궤적, 말단 힘/토크, 교정된 공기유량 조절기의 진공 명령, Piab piCOMPACT10x 측정 진공. 직선/원/별 형태의 궤적, low/medium/high/max 운동조건, 종이 카드·플라스틱 필름·사포·사인곡면을 포함한다.

- 원시 파일: fera_piab.zip (2.3 GB; md5 1add181221e426a74cb595b654b4d258).
- 각 시험: {surface}_{motion_type}_{weight}g_{vel}v_{acc}a_{dynamics}.npy 패턴; 대응 plot HTML.
- 라이선스: CC BY 4.0.
- 다운로드: https://zenodo.org/records/17572045 (Files 섹션).

실제 NPY 압축 내부 목록, 정확한 열명·단위·압력 부호·샘플레이트, 컵 유효면적, 각 시험의 낙하/미끄러짐 라벨, 보정성적서 및 실패 이벤트의 시간 위치: **not found**. ZIP 미리보기에 실패했고 대용량 원시 파일을 다운로드하지 않았다. 따라서 이 자료를 실제 drop 시험으로 확정하지 않는다. 다만 동일 동적 운동에서 압력과 힘/궤적을 결합한 공개 원시 계열의 가장 유력한 후보이다.

Piab 공식 piCOMPACT10x 매뉴얼에서 특정 센서 옵션(A2DP)의 0–101 kPa 진공 범위, ±3% FS, 응답시간 1 ms 미만에 해당하는 사양을 확인할 수 있다. 해당 full scale을 101 kPa로 보면 ±3.03 kPa이다. 데이터셋의 실제 센서 옵션이 이와 일치하는지와 계측 전체 불확도는 not found. 제품 사양을 데이터 오차로 단정하지 않는다.
출처: https://www.piab.com/globalassets/productimages/0201555_rev23_picompact10x_en-gb.pdf ; https://www.piab.com/en-us/vacuum-pumps-and-ejectors/compact-and-stackable-ejectors/picompact10x

### 4.3 우선순위 A — 실제 접촉 파괴와 국부 진공 이력

**T. M. Huh, K. Sanders, M. Danielczuk, Y. Chen, A. Li, K. Goldberg, H. S. Stuart 등, 2021, IEEE/RSJ IROS, 1786–1793**, A Multi-Chamber Smart Suction Cup for Closed-Loop Grasping and Placement. 저자 제출본 및 최종판 서지: https://goldberg.berkeley.edu/pubs/2021-IROS-Smart-Suction-Gripper-Submitted.pdf ; https://doi.org/10.1109/IROS51168.2021.9635852

저자 제출본의 시험은 여러 국부 챔버를 가진 컵, 고정된 투명 아크릴 및 FTIR(전반사 기반 접촉 관측)을 사용하여 밀봉 파괴를 관측한다. 740회 파괴 시험 중 592회/148회의 학습/시험 분할, 약 13 mm 아크릴 기판, 450 g 질량 상당의 초기 인장하중(자유운반 부품 질량으로 해석 금지), 비틀기 약 30±5°/s, 병진 속도 조건(측면 약 ±1 cm/s 및 법선 약 0.6–2 cm/s)이 기록되어 있다.

원시 위치: Fig. 12의 국부 네 챔버 압력 이력과 광학 접촉/누설 관측; Fig. 10의 곡면 관련 성공 및 실패 예. 계측: MPRLS 약 166.7 Hz, 분해능에 해당하는 0.01 Pa/count 및 RMS 잡음 5 Pa 보고, ATI Axia80 약 150 Hz, 로봇 자세 10 Hz, 접촉 영상 240 fps. 5 Pa는 보고된 잡음이지 절대 정확도가 아니다. 절대압 센서 교정 불확도, 힘/변위계의 통합 확장불확도, 원시 740회 계열의 개별 테이블/CSV: not found.

이 시험은 실제 밀봉 파괴 및 측정 진공의 관계를 관측하는 데 매우 유용하다. 그러나 자유 부품의 급가속 낙하 실험과 같지 않다. 해당 저자의 LSTM 분할에서 본 보고서 모델의 성능을 유추하지 않는다.

### 4.4 우선순위 B — 실제 미끄러짐과 하중 이력

**Lee, Sun, Bylard, Sentis, IEEE Transactions on Automation Science and Engineering, 온라인 2025, vol. 23, pp. 317–331 (2026).** DOI: https://doi.org/10.1109/TASE.2025.3629037 ; 저자 공개 원고 https://arxiv.org/html/2408.03498

- §II 및 §IV-D, Fig. 12–13: 법선 인장·접선 미끄럼 힘 시험, 접촉 마찰 모델 대조. Fig. 12A에서 약 145 N의 인장 분리 규모, Fig. 12B에서 미끄럼에 대한 $\mu\simeq0.7$ 추정.
- Fig. 13은 접선하중과 마찰 한계의 비교 및 미끄러짐 사건을 표시한다. 다중 컵의 큰 slip에서 일부 컵이 진공 유지에 실패한 관측도 서술된다.
- Fig. 11 사례 D에서 약 122 N과 앞선 약 153 N 피크 간 차이를 저자들이 신호 평활화 등의 가능성과 함께 논의한다. 단일 임계값 추정의 어려움을 보여준다.
- F/T 장비는 ATI Axia80-M50 및 Axia130-M125. 개별 시험의 실제 센서 교정 불확도 및 시간별 실측 진공 곡선: not found. Fig. 13을 진공 파형이라고 해석하지 않는다.

따라서 해당 자료는 마찰 모델과 미끄럼 경계의 보조 근거다. 같은 사건의 vacuum-history 기반 결합 검증에는 부족하다.

**G. Mantriota, A. Messina (2011), Theoretical and experimental study of the performance of flat suction cups in the presence of tangential loads, Mechanism and Machine Theory 46(5), 607–617.** https://doi.org/10.1016/j.mechmachtheory.2011.01.003 ; https://www.sciencedirect.com/science/article/pii/S0094114X11000139 ; https://iris.poliba.it/handle/11589/6241

평판 흡착컵의 접촉 모드, 접선하중 및 토크의 이론/실험 비교. Fig. 4 시험치구 정보 등 공개 부분을 확인하였다. 전체 수치표, 정확한 마찰계수 범위, 실측 진공 이력과 계측 불확도: not found. 따라서 별도 수치 추출 없이 접촉 모드의 중요성에 대한 문헌으로 사용한다.

### 4.5 우선순위 B — 실제 누설 이력과 유지시간

**Gabriel, Baars, Römer, Dröder (2021), Machines 9(8), 149.** Fig. 7(a)는 반복 평균 측정 압력차 이력, Fig. 7(b)는 컵별 평균 압력차에 대한 회귀. Table 1과 §2.3에서 조건 확인. DOI https://doi.org/10.3390/machines9080149 ; 공개 논문 사본 https://www.academia.edu/101945286/Grasp_Point_Optimization_and_Leakage_Compliant_Dimensioning_of_Energy_Efficient_Vacuum_Based_Gripping_Systems

정량 누설 회귀의 적합한 출발점이다. 그러나 가속 부품의 실제 낙하 사건을 동일 파형과 함께 기록한 자료는 아니다. 압력센서 교정 불확도, 480회 개별 파형, 정확한 raw table: not found.

**Tiwari & Persson (2019), Soft Matter 15, 9482–9499, Physics of suction cups.** https://doi.org/10.1039/C9SM01679A ; https://arxiv.org/pdf/1906.01459

Fig. 17의 유지시간-하중 산점/곡선은 일정 인장하중 아래 실제 분리까지의 시간과 이론의 비교다. Fig. 18은 계산된 컵 압력, Fig. 19는 계산된 누설 관련 곡선. Fig. 25는 컵 형식 간 비교. 저자 원고의 강성 시험 장비는 최대 500 N 범위, 힘 정확도 0.1 N 및 변위 분해능 0.01 mm를 제시하지만 이는 별도 강성시험 사양이며 분리시간 및 압력 불확도가 아니다. 분리시간 시험의 동기화 실측 압력 이력, 데이터 테이블, 해당 계측 불확도: not found. Fig. 17의 기판 표기 불일치를 재확인해야 한다.

### 4.6 관련하지만 결합 검증에 부적합한 자료

**Baek & Kim (2021), Processes 9(4), 634.** https://doi.org/10.3390/pr9040634 ; 공개 PDF https://psecommunity.org/wp-content/plugins/wpor/includes/file/2302/LAPSE-2023.6031-1v1.pdf

Fig. 6(a,b), 평탄/약한 오목 표면의 포장 상자 시험 조건별 20회, 약 10 Hz 압력 신호와 약 10 s 작업주기. 논문의 해당 조건 성공/실패 사례를 비교한다. 센서는 Venturi 출구 측 압력을 읽으므로 컵 공동 압력과 동일시할 수 없다. 의도적/비의도적 분리의 정확한 가속도 및 접촉 상대변위, raw pressure per trial, 통합 계측 불확도: not found.

**Lubbers 등 (2022), IROS, 1541–1547, 공개 실험 데이터.** https://doi.org/10.4121/20536569

UR10의 흡착 이송 후 의도적인 해제 및 컨베이어 위 물체 운동에 관련된 데이터로, 가속 중 비의도적 흡착 이탈과는 구분한다. 실측 공동 진공 이력의 존재 및 같은 사건의 독립 계측 불확도: not found.

### 4.7 공개 자료에 대한 최종 증거 대장

| 자료 | 실측 진공 | 실측 운동/힘 | slip/drop 결과 | 원시 접근 상태 | 동기화된 통합 불확도 |
|---|---|---|---|---|---|
| GOMP-ST | 센서 기반 라벨 확인 | 관절 궤적 기록 확인 | 실제 급가속 낙하, Table 1 | 개별 raw: not found | not found |
| Rocca 2025 | 있음(데이터 설명) | TCP+F/T(데이터 설명) | 라벨 not found | Zenodo ZIP 공개, 내부 미확인 | not found |
| Huh 2021 | Fig. 12 국부 압력 | 강제 변위, F/T, 광학 | 밀봉 파괴 | 개별 raw: not found | RMS 잡음 등 부분 정보만, 통합 not found |
| Lee 등 | 압력 파형 not found | Fig. 12–13 | 실제 slip 및 일부 밀봉 손실 | 개별 raw: not found | not found |
| Gabriel 2021 | Fig. 7 평균 압력 | 인장 변위 조건 | 누설, 급가속 drop 아님 | 개별 raw: not found | not found |
| Tiwari/Persson | Fig. 18은 계산 | 일정 인장력 | 실제 분리시간 | Fig. 17, raw not found | not found |
| Baek/Kim | Venturi 측 Fig. 6 | 동적 가속계열 not found | pick 성공/실패 | raw not found | not found |

각 행의 근거 URL은 바로 앞 §4.1–§4.6의 해당 원문이며, §8에 다시 열거한다. 공개 자료의 존재와 직접 검증 가능성을 구분한다. 본 조사에서 요구된 모든 관측과 교정 불확도를 동일 시험 단위로 충족하는 자료: not found.

## 5. (e) 보류 검증 케이스 및 사전 판정 계약

### 5.1 단계별 검증

본 보고서는 아직 실측 압력·운동·실패 라벨이 함께 있는 데이터로 독립 검증을 실행하지 못했으므로 합격이라고 보고하지 않는다. 다음은 사전등록 가능한 구체적인 계약이다. 물리 검증과 수치 구현 회귀시험을 분리한다.

- V1: 압력 모델. 명령, 밸브, 초기압, 체적 및 독립 계수를 입력하고 실측 압력 이력을 출력 검증에만 사용.
- V2: 유지 경계. 실측 압력과 운동을 외생 입력으로 재생하여 실제 slip onset/이탈 및 가능하다면 힘의 측정치와 대조. V1의 압력 모델 오차와 분리한다.
- V3: 결합 예측. 명령과 로봇 궤적만으로 압력과 유지 상태를 예측하고 측정 압력 및 사건을 모두 보류 결과로 비교.
- V4: 미지 표면/컵·회전 조건. 훈련 적용영역 밖인 경우 결과를 UNKNOWN으로 분류하는 정책의 적절성까지 검사.

근거: GOMP-ST의 학습/평가 분리와 보류 질량 실험 https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf ; 공개 동적 시계열 https://zenodo.org/records/17572045 ; JCGM https://doi.org/10.59161/JCGM100-2008E

### 5.2 공개 데이터 기반의 보류 케이스 H-M120-Z

원본: Rocca 등(2025) https://doi.org/10.5281/zenodo.17572045

사전 데이터 분할 규칙(본 보고서 제안):

1. 원시 파일의 해시와 메타데이터 목록을 읽는다. 결과 파형을 열기 전 파일명의 surface, motion_type, weight, vel, acc, dynamics 및 컵 식별 정보를 고정한다.
2. 표면·질량·컵 조건이 공통이며 저/중강도 직선 시험과 고강도 별형 운동 시험이 모두 존재하는 그룹을 파일명 사전순으로 선택한다. 고강도 별형 시험 전체를 보류하고 저/중강도 직선 시험을 계수 추정에 사용한다. 컵 조건이 확인되지 않거나 교집합이 없으면 해당 보류 케이스는 not found.
3. 같은 시험 내 인접 시간 샘플을 학습과 시험으로 분리하지 않는다. 시험 반복 ID가 있으면 그룹 단위 보류. 같은 실패 파형을 보고 계수를 수정하지 않는다.
4. $V,A_{\rm eff},\mu_s,C_l,S_p$를 독립 치구 시험이나 학습 그룹으로 고정한다. 압력 명령에서 실제 밸브 및 흡입유량 경계로 변환하는 보정 맵이 없다면 V3는 not found, V2만 수행 가능하다.
5. 보류 입력 이력: NPY의 명령 진공, TCP 위치/자세 및 그 시간축, 부품 질량/표면/컵 식별, 초기 압력, 계측된 대기압(없으면 실측 불가로 표시), 외력 경계. V2에서만 실측 진공을 입력으로 허용. 보류 정답: 실측 진공, F/T, 독립 slip/drop 라벨 및 시각.
6. F/T는 공구 자중 및 동적 관성 보정이 필요한 경우 이를 적용하여 부품 하중과 비교한다. 압력으로부터 만들어진 실패 라벨만으로 실제 낙하 정확도를 판정하지 않는다. 카메라/상대변위 또는 독립 사건 라벨이 없으면 낙하·미끄럼 검증은 not found.

확인된 것은 파일명 패턴과 데이터 항목의 공개 설명이다. 실제 보류 파일명, 시각별 입력 수치, 평가 관측값, 오차, 합격: **not found**. 이는 외부 데이터 기반 후보이지 실행된 독립 검증이 아니다.

참고 비교 케이스: GOMP-ST 논문의 보류 약 1.613 kg 물체, 수평 이동거리 0.8/0.9/1 m 각 5회(총 15회/설정), Table 1. 원본 https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf . 해당 논문의 질량 보류와 결과 분모는 재현 가능하나 개별 시간 입력 및 압력 데이터 not found로 본 축약식은 실행하지 않았다.

### 5.3 수치 회귀시험 H-M120-S — 입력이 완전히 정의된 합성 케이스

아래 수치는 문헌 측정값이 아니라 코드의 부호·단위·이산화·사건 검출을 확인할 목적으로 본 보고서가 정한 합성 수치다. 실제 장비 운전 추천값이 아니다. 근거가 되는 물리 형식: https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size

| 입력 | 고정값 |
|---|---|
| 질량 | $m=1.000$ kg |
| 유효면적 | $A_{\rm eff}=0.001000$ m² |
| 정지마찰 | $\mu_s=0.300$ |
| 체적 | $V=1.0\times10^{-4}$ m³ |
| 누설 컨덕턴스 | $C_l=1.0\times10^{-4}$ m³/s |
| 대기압 | $p_a=100$ kPa abs |
| 초기 공동 압력 | $p_c(0)=50$ kPa abs |
| 펌프 상태 | $u=0$, 차단 후 고립 누설 |
| 중력 | 합성 입력 $g=9.81$ m/s², 아래 방향 |
| 컵 자세 | 수평 흡착면, 컵 법선 위쪽 |
| 외력/회전/수직 가속 | 0 |
| 수평 가속 $a_x(t)$ | 0–0.1 s: 0; 0.1–0.2 s: 0→6 m/s² 선형 램프; 0.2–0.8 s: 6 m/s²; 0.8–0.9 s: 6→0 선형 램프; 0.9–1.0 s: 0 |
| 계산 간격 | $\Delta t=0.001$ s, 총 1 s, 사건 경계 보간 |
| 설계 안전계수 | 물리 임계 검증에서 $S_f=1$; 설계 여유는 별도 출력 |

해석적 정답:

$$
\tau=V/C_l=1\ {\rm s},\quad \Delta p(t)=50e^{-t}\ {\rm kPa},\quad
H(t)=50e^{-t}\ {\rm N}.
$$

고정 수평 가속 구간에서

$$
h=9.81\ {\rm N},\quad T=6.00\ {\rm N},\quad
D=9.81+6/0.3=29.81\ {\rm N}
$$

$$
t_{\rm slip,ideal}=\ln(50/29.81)\ {\rm s}\simeq0.5172\ {\rm s}
$$

해석 확인: 램프 끝 $t=0.2$ s에서 $H\simeq40.94$ N, $M_{\rm phys}\simeq11.13$ N. 고정 가속 끝 $t=0.8$ s에서 $H\simeq22.47$ N. 이 값들은 **부착이 계속된다고 가정한 요구하중과 압력의 반사실적 비교**이며, 실제 slip 이후 같은 운동 및 밀봉이 지속된다고 주장하지 않는다. 최초 접선 미끄럼 위험 경계가 약 0.517 s에 나타나며 그때 $C>0$이므로 낙하로 단정하지 않는다. 이 시험은 정지 유지력과 접선력의 중복 계상 오류, Pa/kPa 오류, 중력부호 오류, 펌프 차단 시 압력상승을 잡기 위한 것이다.

제안 수치 합격조건(시뮬레이터 코드 검증): 최대 절대 압력 오차 ≤ 0.01 kPa, 위험 경계 시간 오차 ≤ 0.002 s, 잘못된 DROPPED 이벤트 0회. 이 값은 측정기 사양이나 실제 제조 허용오차가 아니라 합성 해석해에 대한 엄격한 구현 계약이다. 실제 코드 실행 결과: not found.

### 5.4 신규 실물 보류 시험 H-M120-P

제안: 동일 컵과 소재에서 H-M120-S와 유사한 실제 가속 램프를 구현하되 값은 장비 안전 한계 및 독립 계수 측정으로 결정한다. 부품 낙하가 예상될 때 사람과 설비를 보호하는 시험치구, 낙하 포획 장치, 별도의 안전 절차가 선행되어야 한다. HSE 근거 https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm

- 실제 부품 질량, 질량중심, 표면 처리, 컵 ID, 초기 진공·대기압, 접촉 예압, 온도, 밸브 명령, 진공/운동 입력을 기록한다.
- 이전 저속 인장, 누설, 접선 시험으로 계수 및 불확도 범위를 동결한다.
- 보류 시험은 다른 가속 방향, 램프 속도 또는 압력 경로를 고정하고 무작위 시험 순서를 기록한다. 정상 이송과 임계 주변의 실패/미끄러짐 모두를 포함할 수 있도록 시험 팔을 사전에 설계한다.
- 고속 영상으로 독립적인 상대변위 및 컵 분리를 확인한다. 압력만 사용한 실패 라벨은 보조 지표다.
- 시험 전에 입력 파일과 설정, 예측 파일, 검증 스크립트의 해시를 저장한다. 관측 결과를 개봉한 후 조정하면 보류 성능이 아니라 재보정으로 분류한다.

실물 시험 장비 및 실측 입력, 실제 허용 공정 위치오차, 관측 결과: not found.

### 5.5 오차 정의 및 사전 허용오차 선정

| 지표 | 정의 및 단위 | 분모/주의 |
|---|---|---|
| 압력 RMSE | $\sqrt{N^{-1}\sum_{k=1}^N(\hat p_k-p_k)^2}$ [kPa] | 유효·동기화된 압력 샘플 수 $N$; 불균일 시각이면 시간가중치 규칙 고정 |
| 압력 평균편향 | $N^{-1}\sum_k(\hat p_k-p_k)$ [kPa] | 같은 압력 부호와 abs/gauge 기준 |
| 최대압력오차 | $\max_k|\hat p_k-p_k|$ [kPa] | 밸브 천이/안정 구간을 따로 보고 |
| 힘 RMSE | $\sqrt{N^{-1}\sum_k\|\hat{\mathbf F}_k-\mathbf F_k\|^2}$ [N] | 3축 벡터 오차, 유효 샘플 수; 동일 좌표·중력·공구 보정 |
| 상대변위 오차 | $\hat x-x$ [mm] 및 최대 절대오차 | 실제 slip 관측 가능한 구간 |
| slip/분리 시각 오차 | $\hat t_{\rm event}-t_{\rm event}$ [s 또는 ms] | 동일 사건이 양쪽 모두 발생한 시험 수; 누락/오경보는 별도 집계 |
| 유지 성공률 | 성공적으로 의도적 해제 지점까지 유지한 시험 수 / 모든 시도 | 실패 및 초기 밀봉 실패 포함 여부 명시(권고 기본 포함) |
| false-safe rate | 실제 실패인데 모델이 유지 가능으로 분류한 시험 수 / 실제 실패 시험 수 | 실제 실패가 0회면 비율 미정의; UNKNOWN 별도 보고 |
| false-alarm rate | 실제 유지 성공인데 모델이 실패로 분류한 시험 수 / 실제 유지 성공 시험 수 | 실제 성공이 0회면 미정의 |
| UNKNOWN 비율 | 적용영역 밖 또는 불확실 판정 수 / 전체 시도 | 제외해 정확도를 부풀리지 않음 |

표는 본 보고서의 검증 지표 정의다. 계측 불확도 처리의 근거: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; 실제 보류 시험 분모의 사례: https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf

허용오차 선택 순서(사전 계약):

1. 생산 목적에 따른 최소 유지 여유 및 위치허용오차, 위험 사건 대응시간을 설계자가 먼저 지정한다. 예를 들어 힘 오차 예산 $\epsilon_F$ [N] 중 압력에 할당한 $\epsilon_{F,p}$ [N]에 대해 $\epsilon_p=\epsilon_{F,p}/A_{\rm eff}$ [Pa]를 정한다. 면적 오차를 포함하려면 별도 예산을 둔다. 이는 식에서 유도한 허용오차이지 표준 고정값이 아니다.
2. 시간 허용오차는 허용 미끄러짐 거리와 관측/정지 지연을 기준으로 정한다. 속도 상한 $v_{\rm rel,max}$에 대해 단순 보수 예산 $\epsilon_t\le x_{\rm tol}/v_{\rm rel,max}$을 사용할 수 있다. 입력 궤적의 피크 시간 간격도 고려한다. $x_{\rm tol}$ [m], $v_{\rm rel,max}$ [m/s], $\epsilon_t$ [s]. 실제 공정 한계: not found.
3. 계측 불확도가 위 허용오차에 비해 너무 크면 시험을 판정 불가로 처리하고 더 좋은 측정 수단을 택한다. 측정 오차를 근거로 합격선을 뒤늦게 늘리지 않는다.
4. 판정 지표·임계값·실패 정의·표본 수·분할·제외 기준을 결과 열람 전에 동결한다. 반복 시험의 시험 단위 불확도를 평가한다. 0건 실패는 실패확률 0의 증명이 아니다. 독립 동일분포 Bernoulli 시험의 0 실패인 경우 단측 95% 상한은 $1-0.05^{1/n}$ ($n$=시험 수)라는 확률 계산을 참고할 수 있다. 실제 반복 간 의존성은 따로 판단한다.

가장 단순한 불확도 전파 예시(독립, 작은 오차, $h>0,T>0$):

$$
u^2(H)=A_{\rm eff}^2u^2(\Delta p)+\Delta p^2u^2(A_{\rm eff})
$$

$$
u^2(M)\simeq u^2(H)+u^2(h)+\frac{u^2(T)}{\mu_s^2}
+\frac{T^2}{\mu_s^4}u^2(\mu_s)
$$

$u(\cdot)$는 표준불확도이며 각각의 물리 단위를 따른다. 상관이 있으면 공분산 항을 추가한다. $\Delta p$를 두 압력계로 계산하면 공분산을 포함하여 $u^2(\Delta p)=u^2(p_a)+u^2(p_c)-2\mathrm{cov}(p_a,p_c)$. $u^2(M)$는 N². 경계 근처 및 비선형 조건에서는 선형 전파가 부적절할 수 있어 샘플링/구간 전파를 사용한다. 근거: JCGM 100:2008 및 관련 JCGM 자료 https://doi.org/10.59161/JCGM100-2008E ; https://www.bipm.org/en/committees/jc/jcgm/publications/

제안 판정: 사전 허용오차 $\epsilon$와 비교오차 $e$, 적절히 평가한 확장불확도 $U$에 대해 $|e|+U\le\epsilon$이면 보수적 합격, $|e|-U>\epsilon$이면 불합격, 나머지는 미결정. 실제 안전설계와 별도로 검증 오차에 대한 제안 규칙이며 특정 규격의 필수 합격식으로 주장하지 않는다. 센서 데이터시트만으로 $U$를 대체하지 않는다.

## 6. 이산시간 공통 물리 엔진의 구현 계약

### 6.1 데이터 구조 (제안)

| 분류 | 필수 필드 |
|---|---|
| Part | part_id, mass_kg, com_m, inertia_kgm2, surface_id, surface_condition, surface_roughness_metric/value, fragility_limit |
| Cup | cup_id, material, nominal_diameter_m, effective_area_m2, cup_pose, preload_N, pressure_sensor_id, mu_static, mu_kinetic(optional), validity_profile_id |
| Pneumatic network | chamber_volume_m3, pa_abs_Pa, pc_abs_Pa, leak_model_id, pump_map_id, valve_state, gas_temperature_K, pressure_sign_convention |
| Motion | time_s, TCP pose, actual linear/angular velocity and acceleration, COM acceleration, external load |
| State | sealed, relative_position_m, relative_velocity_mps(optional), retention_state, pressure_history, last_event_time, energy/air integrals |
| Output | H_N, normal_demand_N, tangential_demand_N, compression_N, margin_physical_N, margin_design_N, min_margin_N, event_type/time, part pose, envelope_flag |
| Provenance | calibration record, parameter covariance/interval, source URL, raw data hash, training/holdout split, tolerance contract, validation status |

CAD에서 컵 후보면과 접촉 방향, 질량중심, 압력 공간의 위치를 얻는 것은 가능하지만, 해당 CAD가 마찰·누설·유효면적·박리 한계를 자동 보증한다는 근거: not found. 이 값들은 실험과 공급사 사양에 근거한 별도 자산 속성으로 관리한다. 관련 근거: https://doi.org/10.1007/s11740-020-00990-9 ; https://doi.org/10.3390/machines9080149

### 6.2 한 물리 세부 시간 구간의 처리

1. 다음 운동 명령 및 밸브 변화를 읽고 시간축을 맞춘다.
2. 압력 및 컵 접촉 변형 모델을 업데이트한다. 실측압력 재생 모드에서는 외부 관측으로 압력 상태를 대체한다고 명시한다.
3. $H,h,T,C,M_{\rm phys},M_{\rm design}$를 계산한다. 다중 컵은 wrench 타당성 검사.
4. 압력·하중·변형 유효범위 및 불확도를 검사하고 상태를 변경한다. 위험 경계가 교차하면 구간 내부 시각을 보간/이벤트 탐색한다.
5. 검증된 slip 모델이 있을 때만 상대변위 적분을 활성화한다. 낙하와 의도적 해제를 구분한다.
6. 각 공정 단계의 최소 여유, 소비량, 종료 상태를 반환한다. 실패 후 자동 재흡착은 별도 검증 규칙이 없는 한 금지한다.

제안 시간 간격 초기 선택: $\Delta t\le\min(\tau/10,t_{\rm pulse}/10)$, 여기서 $t_{\rm pulse}$ [s]는 중요한 하중/밸브 천이의 지속시간이다. 이는 수치해상도 탐색 시작점일 뿐 문헌의 검증된 보편 제한이 아니다. 정확 지수 갱신이 가능해도 짧은 하중 피크의 검출은 별도 문제다. 시간 간격을 반으로 줄이는 수렴시험과 실제 관측 해상도에 근거해 설정한다. GOMP-ST에서 압력 및 관절이 별도 고주파로 계측된 사례 https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf ; Huh의 동기 관측 사례 https://goldberg.berkeley.edu/pubs/2021-IROS-Smart-Suction-Gripper-Submitted.pdf

### 6.3 구현 레벨

| 수준 | 허용 기능 | 통과 조건 |
|---|---|---|
| L0 | 정적 흡착 및 안전계수 선정 | 단위·부호·정적 제조사 load case 일치 |
| L1 | 실측 진공 재생 + 동적 힘/마찰 위험 | 독립 slip/이탈 경계 검증; 적용영역 명시 |
| L2 | 누설·펌핑 동적 예측 + 유지력 | 독립 압력·운동·실패 데이터 V1–V3 통과 |
| L3 | 다중 컵·모멘트·변형·박리 | 별도 동적 캘리브레이션 및 holdout 통과 |
| L4 | 공정별 최적 설정·소비량·품질/실패 위험 동시 평가 | 측정 기반 운영 제약 및 경제 판정 계약 |

현재 문헌만으로는 L0 수식과 L1–L2 후보 모델의 설계 근거를 확보했다. 특정 TAKT 구현의 수치 검증 및 L1–L4 실물 성능 통과: not found.

배터리·금속·코팅·조립 라인에 공통적으로 사용하는 것은 보존식과 상태기계이며, 별개 프로파일로 질량/관성·유효면적·표면·예압·누설·마찰·운동 조건 및 제품 손상 한계를 둔다. 파우치 변형/자국, 코팅 전사, 금속판의 오일, 취약 조립품의 파손 등은 본 유지 모델의 출력만으로 품질 합격을 판정하지 않는다는 설계 결정을 제안한다. 해당 제품별 정량 손상 한계 및 불량률: not found.

## 7. 조사 한계 및 미해결 항목

| 필요한 증거 | 판정 | 보완 방법 |
|---|---|---|
| 모든 산업의 컵-재료별 실측 정지/운동마찰 분포 | not found | 실물 접선 시험과 표면 상태 프로파일 구축 |
| 범용 유효면적 비율과 박리 한계 | not found | 독립 압력-힘·변형 및 편심 시험 |
| 실제 누설계수의 넓은 수치 범위 | not found | Gabriel Fig. 7의 곡선 원데이터 확보 및 체적 정규화, 자체 누설시험 |
| 급가속 낙하·slip 사건과 동기화한 개별 진공·가속·힘 원시 파일 | 부분 확보 후보, 완전 확인 not found | GOMP-ST 저자 데이터 요청 및 Rocca ZIP 내부 확인 |
| 모든 계측기의 교정성적서·통합 불확도 | not found | 센서 옵션 확인, 교정, 동기오차와 표본 간 변동 포함 |
| 공개 데이터로 실행된 본 모델 독립 오차 | not found | H-M120-Z의 사전등록 후 원시 파일과 라벨 확보 |
| 공장별 사전 허용오차 및 실제 운영 한계 | not found | 제품 요구사항/안전·품질 담당자 확인 |
| 표준 최신 전문 및 실제 로봇 셀 법적 적용 판정 | not found | 규격 원문 및 자격 있는 안전 평가 |

본 보고서가 명시적으로 선택한 가정: 등온·집중정수·준정적 마찰, 압축 증가를 신뢰하지 않는 보수적 설계 여유, 위험 상태와 실제 낙하 분리, 적용영역 밖에서는 UNKNOWN 반환, 합성 수치와 공개 실험의 분리. 이들은 아직 프로젝트 소유자가 승인한 설계 결정이 아니다. 검색한 근거에는 실제 접촉 변형 및 동적 실패가 단순식과 일치하지 않는 사례가 포함된다. 공개 자료에서 확인되지 않은 숫자는 추정해 채우지 않았다. 원문 PDF 그림 렌더링이 일부 실패했고 Zenodo 원시 ZIP 내부를 확인하지 않았으므로, 그림/표 위치가 확인된 것과 원시 수치를 직접 추출한 것을 구분했다.

## 8. 최종 권고–근거 URL 대응표

| ID | 추천 또는 판정 | 근거의 종류 및 저자/연도 | 직접 출처 URL |
|---|---|---|---|
| M120-R01 | 컵 압력차와 유효면적으로 흡착력 계산 | 제조사 설계식, Schmalz; 실험적 보정, Gabriel 등 2020 Production Engineering | https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; https://doi.org/10.1007/s11740-020-00990-9 |
| M120-R02 | 가속도와 중력을 벡터 합성하고 법선/접선 요구력 분리 | Schmalz load cases; Pham & Pham 2019 ICRA | https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; https://doi.org/10.1109/ICRA.2019.8794081 ; https://arxiv.org/pdf/1809.03151 |
| M120-R03 | 인장하중을 제외한 압축 반력으로 마찰 경계 검사, slip과 낙하 분리 | Lee 등 2025/2026 IEEE TASE; Mantriota & Messina 2011 Mechanism and Machine Theory | https://doi.org/10.1109/TASE.2025.3629037 ; https://arxiv.org/html/2408.03498 ; https://doi.org/10.1016/j.mechmachtheory.2011.01.003 |
| M120-R04 | 제조사 마찰·안전계수를 초기 선정값으로만 사용 | Schmalz 기술문서, Pham & Pham 2019, Lee 등 | https://www.schmalz.com/en-kr/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup ; https://arxiv.org/pdf/1809.03151 ; https://arxiv.org/html/2408.03498 |
| M120-R05 | 절대압·체적·누설·펌프 throughput의 질량수지, 국소 지수 이산화 | Leybold 진공 기초, Tiwari & Persson 2019 Soft Matter | https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size ; https://www.leybold.com/en/knowledge/vacuum-fundamentals/vacuum-generation/calculating-pump-down-time ; https://doi.org/10.1039/C9SM01679A |
| M120-R06 | 누설 계수 독립 측정 및 압력 하락의 이중 보정 금지 | Gabriel 등 2020 Production Engineering, 2021 Machines; Leybold | https://doi.org/10.1007/s11740-020-00990-9 ; https://doi.org/10.3390/machines9080149 ; https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size |
| M120-R07 | 거칠기·컵 변형·표면별 적용영역 등록, 외삽 금지 | Tiwari & Persson 2019 Soft Matter; Gabriel 등 2020/2021 | https://arxiv.org/pdf/1906.01459 ; https://doi.org/10.1007/s11740-020-00990-9 ; https://doi.org/10.3390/machines9080149 |
| M120-R08 | 다중 컵과 편심에서 힘·모멘트 타당성 검사 | Pham & Pham 2019 ICRA; Mantriota & Messina 2011 | https://doi.org/10.1109/ICRA.2019.8794081 ; https://doi.org/10.1016/j.mechmachtheory.2011.01.003 |
| M120-R09 | 동적 가속 시험의 직접 비교와 수치 세부시간 수렴시험 | Avigal, Ichnowski, Cao, Goldberg 2022 WAFR; Huh 등 2021 IROS | https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf ; https://doi.org/10.1109/IROS51168.2021.9635852 ; https://goldberg.berkeley.edu/pubs/2021-IROS-Smart-Suction-Gripper-Submitted.pdf |
| M120-R10 | 압력·운동·F/T 원시 데이터 보류 후보로 Rocca 데이터 채택(라벨 확인 조건부) | Rocca, Andrews, Erleben, Yin 2025, Zenodo v0 | https://zenodo.org/records/17572045 ; https://doi.org/10.5281/zenodo.17572045 |
| M120-R11 | 국부 밀봉 파괴와 미끄럼의 독립 관측 | Huh 등 2021 IROS; Lee 등 2025/2026 IEEE TASE | https://goldberg.berkeley.edu/pubs/2021-IROS-Smart-Suction-Gripper-Submitted.pdf ; https://arxiv.org/html/2408.03498 |
| M120-R12 | 누설 회귀용 Fig. 7, 파단시간 보조검증 Fig. 17 활용 | Gabriel 등 2021 Machines 9,149; Tiwari & Persson 2019 Soft Matter | https://doi.org/10.3390/machines9080149 ; https://www.academia.edu/101945286/Grasp_Point_Optimization_and_Leakage_Compliant_Dimensioning_of_Energy_Efficient_Vacuum_Based_Gripping_Systems ; https://arxiv.org/pdf/1906.01459 |
| M120-R13 | 압력센서 사양과 실제 교정 불확도 분리 | Honeywell MPR Series, Piab piCOMPACT10x, JCGM 100 | https://automation.honeywell.com/content/dam/honeywell-edam/sps/ast/en-us/campaigns/pressure-sensors/documents/sps-siot-mpr-series-datasheet-32332628-ciid-172626.pdf ; https://www.piab.com/globalassets/productimages/0201555_rev23_picompact10x_en-gb.pdf ; https://doi.org/10.59161/JCGM100-2008E |
| M120-R14 | 안전계수와 물리 실패를 분리하고 규격 적용 범위 확인 | HSE; EN 13155; ASME BTH-1/B30.20; ISO 4414 | https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm ; https://store.uni.com/en-13155-2020-a1-2025 ; https://http.uni.com/en/en-13155-2020-a1-2025-ac-2026 ; https://www.asme.org/codes-standards/find-codes-standards/design-of-below-the-hook-lifting-devices ; https://www.iso.org/standard/44790.html |
| M120-R15 | 사전등록 보류 검증, 압력 오차와 접촉 오차 분리, 미결정 판정 | 제안 검증계약; Avigal 등 WAFR 2022, Rocca 등 2025, JCGM 100 | https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf ; https://doi.org/10.5281/zenodo.17572045 ; https://www.bipm.org/en/committees/jc/jcgm/publications/ ; https://doi.org/10.59161/JCGM100-2008E |
| M120-R16 | 유틸리티 소비를 실제 공급유량 및 전력 적분으로 계산 | Gabriel 등 2021 Machines; Leybold flow definition | https://doi.org/10.3390/machines9080149 ; https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/flow-rate-and-types-of-flow |
| M120-R17 | Venturi 압력·의도적 해제 자료를 비의도 낙하 검증과 구별 | Baek & Kim 2021 Processes; Lubbers 등 2022 IROS 공개 데이터 | https://doi.org/10.3390/pr9040634 ; https://psecommunity.org/wp-content/plugins/wpor/includes/file/2302/LAPSE-2023.6031-1v1.pdf ; https://doi.org/10.4121/20536569 |
| M120-R18 | 합성 해석해 H-M120-S로 먼저 부호, 단위, 지수 갱신 및 사건 검출 검증 | 본 보고서 유도/예시; Schmalz 및 Leybold 기초식. 실제 독립 실험 성능 not found | https://www.schmalz.com/en/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size |
