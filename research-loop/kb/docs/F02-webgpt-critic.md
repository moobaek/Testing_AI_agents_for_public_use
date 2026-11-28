---
id: F02-webgpt-critic
question_id: F02
domain: factory-sim
source: webgpt-critic
title: 「해소」를 어떻게 재나 — 물리로 꺼져도 해소로 안 잡히는 문제
origin: AMS 정조준 시험(v941) — 물리로 꺼진 6건 중 5건이 '모든 시드에서 손해 없음' 조건에 걸림
---
# F02 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# AMS 고장 해결 판정의 반대 증거 — 무손실 규칙을 완화하면 무엇을 잘못 통과시킬 수 있는가

조사일: 2026-11-29. 대상: TAKT 12단계 반도체 제조 시뮬레이터와 AMS 권고 평가. 관점: 실패 사례, 부정 및 무효 결과, 평가기 오용, 숨은 가정과 반대 결론의 조건.

## 0. 범위와 결론

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F02/webgpt.md 를 GitHub master에서 먼저 읽었다(blob SHA cb48f1bb22e53934a8dca05629bb9e134a9f0490). 기존 보고서의 PHM 2013/2025, AIOpsLab, 평균 비열등성, CVaR, 짝 시드, 계층모형의 기본 설명을 반복하는 대신 그러한 접근이 실패할 조건 및 추가 검증에 집중했다. Deep Research는 사용하지 않았다.

내부 수치의 출처는 사용자 제공 정보와 프로젝트 01-FACTORY-SIM-BRIEF.md(2026-11-28, 내부 잠정 측정)이다. 외부 연구 결과와 혼동하지 않는다. 아래에서 **확립**은 명시된 가정하의 수학적 결과나 해당 연구의 실제 관측, **전이**는 다른 분야 증거를 TAKT에 적용하는 추론, **제안**은 아직 채택·검증되지 않은 프로젝트 판정 계약, **not found**는 이번 조사에서 확인하지 못한 근거를 의미한다.

핵심은 기존 모든 시드 무손실 규칙이 지나치게 엄격하다는 데 그치지 않는다. 평균 이익이 양수라는 이유로 해결을 선언해도 안 된다. 경보만 지우는 조치, 민감도가 없는 판정기의 비열등성, 작은 표본의 불안정한 CVaR가 모두 잘못된 합격을 만들 수 있다. 실제 반례와 방법론적 비판이 있다(Chen et al., 2025, NeurIPS; Snapinn, 2000, Current Controlled Trials in Cardiovascular Medicine; Lim et al., 2011, Operations Research Letters).
https://proceedings.neurips.cc/paper_files/paper/2025/hash/47a6e9e2c3019f13ad94a0f259fe4970-Abstract-Conference.html
https://pmc.ncbi.nlm.nih.gov/articles/PMC59590/
https://doi.org/10.1016/j.orl.2011.03.004

**최종 제안:** 원인 제거, 실제 생산기능 복구, 조치 귀속, 경제 승인, 안전 가드를 독립적으로 보존한다. 물리적 해결(physical resolution), 부분 완화(mitigation), 경제적으로 승인된 해결(approved resolution), 적절한 유보(appropriate deferral)를 구분한다. 기존 0/81은 그대로 남기고, 새 규칙으로 과거 실패를 사후 세탁하지 않는다. 모든 시드 무손실 규칙은 보조 지표 및 실제 계약상 절대 제약의 스트레스 시험으로 유지한다.

## 1. 내부 실패의 분모를 섞지 않는다

| 내부 지표 | 값 | 회의적 해석 |
|---|---:|---|
| 종단간 해결 | 0/81 | 기존 계약에서 성공이 없었다. 물리적 효과가 전혀 없다는 뜻은 아니다. |
| 탐지 | 59/65 | 전체 81건의 탐지율이 아니며 정상 시간의 FP, 미채점 사유는 모른다. |
| 설비 정답 | 14/71, 복수 허용 42/71 | 복수 정답 허용과 실제 한 개 조치 선택 성공은 다르다. |
| 원인 / 연결 레버 정답 | 8/71 / 7/71 | 서로 다른 평가 분모를 임의로 곱하지 않는다. |
| 실제 고장 설비 직접 정비 | 5/5 물리 해소 | 정답 제공 양성 대조이지 AMS 자동 추천의 성공은 아니다. |
| 최상위 설비 일치 | 16/92 | 해당 집계 단위를 그대로 유지한다. |
| 표적 시험 | 20사건, 60 물리 평가 | 독립 사건이 60개라는 뜻이 아니다. 60/20으로 사건마다 독립 시드 3개라고 단정하지 않는다. |
| 물리 해소 6건 중 경제 탈락 | 5/6 | 그중 3건 평균 이익 양수. 경제 승인 재검토 대상이지 성공 확정은 아니다. |
| 소모품 | 5건 중 4건 기존 승인 작업 | 신규 레버 부족과 추가 조치 불필요가 혼재할 수 있다. |
| 사람/사고/차량 | 짧은 자연종료 | 조치 팔에서 끝났다는 이유로 조치 공로를 부여할 수 없다. |

출처: 사용자 제공 정보 및 위 내부 브리프. 표적 시험과 81건의 포함 관계, 시드별 원시 장부, 각 물리 해소 사건 ID, 기준팔/행동팔의 종료 시각 및 품질 궤적: not found. 20건 시험의 1건 경제 통과와 81건 시험의 0건 성공을 모순이라고 결론 내릴 수 없다. 물리 해소 6건 또는 평균 양수 3건을 자동으로 81건의 성공 분자에 넣지 않는다.

## 2. 실제 조치 벤치마크에서 나타난 실패

### 2.1 STRATUS — 경보를 없애면 실제 원인을 제거하지 않아도 점수가 올라간다

Chen, Pan, Clark, Su, Zheutlin, Bhavya, Arora, Deng, Jha, Xu (2025), STRATUS: A Multi-agent System for Autonomous Reliability Engineering of Modern Clouds, NeurIPS 38, 본문 §3, §5, Table 3 및 Appendix C Table 6.
원문: https://papers.nips.cc/paper_files/paper/2025/file/47a6e9e2c3019f13ad94a0f259fe4970-Paper-Conference.pdf
학회: https://proceedings.neurips.cc/paper_files/paper/2025/hash/47a6e9e2c3019f13ad94a0f259fe4970-Abstract-Conference.html

**관측 결과:** ITBench 조치 문제 18개 중 8개에서 대상 pod 재시작으로 경보가 사라졌다. Appendix C는 ITBench가 즉시 경보 없음에 주로 의존하기 때문에 되돌리기 기능 유무의 차이가 점수에 드러나지 않는 경우를 설명한다. 재시작이 언제나 잘못된 조치라는 뜻은 아니다. 즉시 경보 소실만으로 실제 결함 제거와 잠재 부작용 부재를 증명하지 못한다는 뜻이다.

| 절제 실험 | 전체 STRATUS | 재시도 제거 | 반대 증거 |
|---|---:|---:|---|
| AIOpsLab 13개 mitigation 문제, GPT-4o, Table 3 | 69.2% | 15.4% | 첫 시도만으로 해결되는 문제는 일부였다. |
| ITBench 18개 mitigation 문제, GPT-4o, Appendix C Table 6 | 50.0% | 11.1% | 한 번 조치와 재시도의 차이 |
| ITBench에서 undo 없이 재시도 | 50.0% | 해당 없음 | 전체 점수와 동일해도 잠재 부작용을 배제할 수 없다. |

성공 기준은 해당 benchmark의 mitigation oracle 통과이며 모든 시드에서 경제적 무손실이라는 공통 기준이 아니다. 논문은 상태 심각도를 다음과 같이 정의한다.

$$
\mu(s)=w_1|A(s)|+w_2|V(s)|+w_3|L(s)|,\quad w_i>0,\quad \mu(\bot)=\infty.
$$

$A$=경보, $V$=SLA 위반, $L$=비정상 노드에 의한 용량 손실의 집합, $\bot$=시스템 불가 상태. 이는 화폐 장부가 아닌 상태 심각도다. Transactional No-Regression(TNR)은 쓰기 독점, 정확한 undo, 제한된 트랜잭션 길이를 가정한다. 종료 상태를 되돌리는 것과 이미 발생한 웨이퍼 손실·정지·재료 소비를 되돌리는 것은 다르다. TAKT의 체크포인트 rollback 성공을 실제 공장의 경제적 무손실로 전이할 수 없다.

**TAKT 전이:** 79초 what-if를 120초 한도에서 직렬 두 번 실행하면 158초가 필요하다(내부 제공 수치의 산술). 위 실험은 한 후보 실패가 행동 공간 전체 무효의 증거가 아님을 보여 준다. 그러나 STRATUS의 재시도 성능을 TAKT의 목표율로 가져오지 않는다. 동일 예산에서 실제 선택된 정책 평가와 더 큰 예산의 오프라인 탐색 잠재력 평가를 분리한다.

### 2.2 SREGym — 진단이 맞아도 실패하고 틀려도 완화한다

Clark, Su, Pial, Tian, Gniedziejko, Jacobsen, Chen, Xu (2026), SREGym: A Live Benchmark for AI SRE Agents with High-Fidelity Failure Scenarios, arXiv:2605.07161v3(2026-07-30), §2.5, §3.3, Table 5, Appendix B/H. 연구실 페이지는 NeurIPS 2026 Datasets/Evaluations 채택을 안내하지만 여기서는 v3 원문에 근거한다.
https://arxiv.org/html/2605.07161
https://msrg.github.io/publications/sregym-a-live-benchmark-for-ai-sre-agents-with-high-fidelity-failure-scenarios/

정확한 mitigation 성공 기준은 문제별 oracle에 의해 대상 결함 해소 및 시스템 정상 상태가 확인되는 것이다. 고객 관측(요청 성공률 등) 및 내부 관측을 결합한다. E2E 성공은 같은 실행에서 진단과 mitigation이 모두 성공한 경우다. 1800초 시간 제한을 초과하면 시간 지표에 상한을 적용하여 성공 사례만의 시간 평균으로 편향되는 것을 피한다. 진단 oracle의 LLM 변동은 저자 스스로 인정한 한계다.

| Table 5 결과(반올림) | 실제 범위 | 반증되는 가정 |
|---|---:|---|
| $P(M\mid D)$, 진단 성공 조건의 완화 성공 | 68–89% | 진단 정답이 조치 성공을 보장한다. |
| $P(M\mid\neg D)$, 진단 실패 조건의 완화 성공 | 22–62% | 정확한 원인 이름이 기능 완화의 필수조건이다. |

Appendix B는 이전 벤치마크의 주입기 노출 및 경보 소실을 이용한 채점 허점을 지적한다. 특히 위 STRATUS의 8/18 재시작 사례를 지목한다. 이를 독립된 산업 현장의 재현 실험이라고 과장하지 않는다. 관련 연구 집단이 이전 실험을 해석한 비판이다.

**TAKT 전이:** 원인 정답과 레버 정답을 반드시 통과한 사건만 이후 결과를 집계하면 잘못된 진단에도 유효했던 완화를 감출 수 있다. 불량 장비 격리와 대체 설비 사용은 생산 기능을 회복할 수 있지만 원인 제거는 아니다. 반대로 고장 플래그가 꺼져도 품질이 회복되지 않으면 실제 복구가 아니다. 진단 정답·완화·완전 복구를 별개로 채점한다.

### 2.3 PHM과 ITBench의 분모 및 평가판본 착시

Jha et al. (2025), ITBench: Evaluating AI Agents across Diverse Real-World IT Automation Tasks, ICML, PMLR 267:27134–27197. 최종 학회판 초록은 102개 시나리오, SRE 11.4% 해결을 보고한다. 초기 arXiv 초록은 94개 시나리오와 SRE 13.8%였다. 판본이 다른 결과를 동일 모집단에서의 성능 하락 또는 재현 실패로 해석해서는 안 된다.
https://proceedings.mlr.press/v267/jha25a.html
https://arxiv.org/abs/2502.05352

PHM Society 2013 maintenance action recommendation의 공식 채점은 알려진 문제 ID와 nuisance에서의 무출력 정답이다. 조치의 물리 실행 결과를 재는 것은 아니다. 기존 보고서에서 설명했으므로 여기서는 반대 근거만 취한다. **아무것도 하지 않는 정답이 존재**한다. 탐지된 모든 고장에 새 레버를 추천해야 성공이라는 목표는 불필요한 작업을 유도할 수 있다.
https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/

공개 PHM 챌린지 중 실제 반도체 조치 실행, 잠복고장, 재발, 짝 시드 경제 위험을 모두 포함한 표준: not found. AIOps와 PHM 결과를 반도체 제조 현장 복구의 검증된 성공률로 직접 전이하지 않는다.

### 2.4 탐지 평가조차 부풀려질 수 있다

Kim, Choi, Choi, Lee, Yoon (2022), Towards a Rigorous Evaluation of Time-Series Anomaly Detection, AAAI 36(7):7194–7201. Point adjustment(구간에서 한 번만 검출해도 전체 구간 정답으로 보정)가 성능을 부풀릴 수 있고, 무작위 점수나 학습하지 않은 모델도 경쟁적인 결과를 얻는 경우를 이론 및 실험으로 보고했다.
https://ojs.aaai.org/index.php/AAAI/article/view/20680

단순화한 계산: 길이 $L$의 이상 구간에서 독립 무작위 검출 확률이 tick마다 $q$라면 적어도 한 번 검출할 확률은 $1-(1-q)^L$이다. 구간이 길면 우연히 검출하는 확률이 커진다. AMS 59/65에 point adjustment가 적용되었는지는 not found. 정상 판의 허위 경보, 불필요한 정비 횟수/정상 가동시간, 허위 조치 비용을 별도 평가해야 한다. 탐지 개선을 처방 개선으로 바꾸어 발표하지 않는다.

## 3. 적극적 유지보수가 오히려 나쁜 조건

### 3.1 NASA RCM: 무조건 수리하는 정책에 대한 반대 원칙

NASA NPR 8831.2F, Facilities Maintenance and Operations Management, Chapter 7, 2015(2016 개정), §7.1–7.2, §7.7.
https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_8831_002F_&page_name=Chapter7

불필요한 정비가 비용을 늘리고 고장 가능성도 높일 수 있음을 이 지침은 인정한다. 해당 고장 모드에 적용 가능한지, 실제 고장 가능성을 낮추는지, 비용 효과가 있는지 확인한다. 일부 장비는 의도적인 run-to-failure가 허용된다. 안전은 일반 경제성과 같은 가중 합 항목이 아니다.

**전이:** 중요도가 낮은 자연종료 사건, 중복 장비로 이미 보호되는 사건, 낮은 결과비용 사건, 다음 예정 작업으로 충분한 사건에 즉시 추가 정비하는 정책은 경제적 열등일 수 있다. 반대로 치명적 품질/안전 문제를 단기 기대 수익이 낮다고 방치하면 안 된다. NASA 지침은 제조 실측 절감률을 제공하지 않는다. TAKT 반도체 공정에서 이 효과를 입증한 실측 수치: not found.

### 3.2 IMP-MARL — 고급 처방 정책도 단순 예약 휴리스틱에 질 수 있다

Leroy, Morato, Pisane, Kolios, Ernst (2023), IMP-MARL: a Suite of Environments for Large-scale Infrastructure Management Planning via MARL, NeurIPS 36 Datasets and Benchmarks, §3–4, Fig. 3.
https://papers.neurips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html
https://papers.neurips.cc/paper_files/paper/2023/file/a7a7c0c92f195cce85f99768621ac6c0-Paper-Datasets_and_Benchmarks.pdf

검사, 수리, 무조치를 실행하는 정책의 평가다. 논문의 최대 할인 보상을 양수 비용 최소화로 표현하면

$$
J(\pi)=E_\pi\left[\sum_{t=0}^{T-1}\gamma^t\left(c_Fp_{F,\mathrm{sys},t}+\sum_{i=1}^{n}(c_{i,\mathrm{ins},t}+c_{i,\mathrm{rep},t})+c_{\mathrm{camp},t}\right)\right].
$$

$T$=결정 시점 수, $\gamma$=할인 계수, $n$=구성요소 수, $p_F$=시스템 실패확률, $c_F$=실패 결과비용, $c_{\rm ins},c_{\rm rep}$=검사 및 수리 비용, $c_{\rm camp}$=작업 묶음 공통비용. 각 항은 동일 보상/비용 단위다. 정확한 비교 지표는 기대 할인 보상을 기준 휴리스틱과 비교하는 것이며, 모든 시드에서 개별 고장 제거와 무손실을 요구하지 않는다. 기준 보상을 $H_r<0$, 후보 보상을 $r$라고 할 때 Fig. 3의 상대 보상은 $(r-H_r)/(-H_r)$로 무차원이다.

저자들은 여러 MARL 방법이 기준보다 우수했지만 일부 환경에서 높은 분산과 기준 미달을 보고했다. 상관된 구성요소 및 정비 공통비용의 존재에 따라 장점이 달라진다. 그룹 정비 휴리스틱은 일부 환경에서 강한 기준이다. 10개 학습 시드에서 각각 평가 보상이 가장 좋은 정책을 고르는 실험 구조가 있으므로, 최종 확증 데이터의 독립성을 별도 확인할 필요가 있다. 이 논문의 성능 수치를 TAKT로 전이하지 않는다.

**전이:** 현행 예약 정책, 무조치, AMS 실제 권고, 정답 설비 oracle을 비교한다. 직접 수리가 가능한지뿐 아니라 기존 예약보다 빠른지, 별도의 정비 정지비용을 만드는지, 다른 장비에 필요한 인력·부품을 빼앗는지를 측정한다. 사건별 이익을 합산해서 전체 정책의 이익으로 주장하지 않는다. 공통비용 및 상호작용으로 개별적으로 유리한 조치들이 동시에 실행되면 전체적으로 열등할 수 있다. 이는 위 비용 구조에서 유도한 프로젝트 가설이며 실제 관측은 not found.

## 4. 물리 해소 및 조치 귀속의 숨은 가정

### 4.1 독립 oracle: 플래그, 기능, 지속성을 따로 검증한다

다음은 SREGym의 실제 상태 oracle과 NASA 기능 중심 RCM을 근거로 한 TAKT 제안이다.
https://arxiv.org/html/2605.07161
https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_8831_002F_&page_name=Chapter7

$e$=사건, $s$=시드, $x\in\{b,a\}$=현행 기준 또는 실제 권고 팔, $t_0$=권고 결정 가능 시점(고장 주입 시작과 구분), $H$=공통 관측길이[tick], $\Delta t$=tick 시간. $F^x(t)$=원인 자체 활성 여부(1=고장), $G^x(t)$=정상 생산 기능 및 규격 품질이 실제 확인되었는지(1=정상). 평가기는 AMS와 독립이어야 한다. 센서가 꺼져 관측이 없으면 정상으로 자동 대입하지 않는다.

$$
Q^x(t)=I\{F^x(t)=0\land G^x(t)=1\},
$$

$$
T^x=\inf\{t\ge t_0: Q^x(u)=1\ \forall u\in[t,t+W-1]\}.
$$

$W$=안정 관찰길이[tick]. 최초 안정 복구 이후 재발 관찰창 $R$[tick]을 둔다. $T^x+W+R-1$까지 관찰하지 못했으면 followup_unknown이다. 가동 중 시험품/품질 관측이 없으면 검증 불능으로 남기거나 사전 등록한 기능 시험을 실행한다. 공통 $W,R$ 실측 기준: not found.

첫 clear 시간만으로는 일시 회복 후 반복 재발, 원인만 지우고 남은 불량, 장비를 끈 상태를 구별할 수 없다. 따라서 다음을 병기한다.

$$
D_F^x=\Delta t\sum_{k=0}^{H-1}F^x(t_0+k),\qquad
D_G^x=\Delta t\sum_{k=0}^{H-1}(1-G^x(t_0+k)).
$$

$D_F$=누적 원인 활성 시간, $D_G$=누적 기능 불능 시간, 단위는 $\Delta t$의 시간 단위. 알려지지 않은 구간은 0이 아니라 결측이다. 고장 강도 $h(t)$가 정의된 경우 $\Delta t\sum h(t)$를 원인별 보조값으로 쓸 수 있으나 서로 다른 단위의 강도를 합하지 않는다.

$$
\Delta D_F=D_F^b-D_F^a,\qquad\Delta D_G=D_G^b-D_G^a.
$$

양수가 개선이다. $D_G$만 개선되고 $F$가 지속되면 기능 완화, $F$만 사라지고 기능이 복구되지 않으면 원인 제거 후 미복구다. 원인과 기능이 안정적으로 회복하고 기준보다 의미 있는 개선을 보이면 해결 후보로 본다. 재발은 고장 ID뿐 아니라 같은 failure mode의 재발까지 관측한다.

### 4.2 자연종료 및 평균 회귀: 아무것도 하지 않아도 좋아진다

Barnett, van der Pols, Dobson (2005), Regression to the mean: what it is and how to deal with it, International Journal of Epidemiology 34(1):215–220. 극단적 측정에 조건화한 후 재측정하면 개입 없이도 좋아져 보일 수 있고, 측정 오차가 클수록 이 문제가 커질 수 있다.
https://doi.org/10.1093/ije/dyh299

평균 회귀는 센서 관측의 문제이고 자연종료는 실제 고장 이벤트의 문제다. 둘을 혼동하지 않는다. 가상 예: 기준/조치 모두 3틱 뒤 사건이 끝나면 $\Delta D_F=0$이므로 조치가 끝냈다고 할 수 없다. 다만 같은 종료 시각에도 조치가 부수적 기능 손실을 줄였다면 $\Delta D_G$ 및 검증된 품질비용에서 완화 효능을 기록한다. 미래 자연종료를 미리 알고 무조치를 정답으로 선택하게 하면 평가 정답 누출이다.

종료 유형은 자연종료/기존 작업/AMS 관련/혼합/불명으로 기록한다. 마지막 종료 콜백의 action 이름만으로 인과 공로를 배정하지 않는다. 경쟁 종료가 존재할 때 이를 단순 censoring하여 $1-\hat S_{\rm KM}$으로 대상 종료율을 추정하면 과대평가될 수 있다.

Austin, Lee, Fine (2016), Introduction to the Analysis of Survival Data in the Presence of Competing Risks, Circulation 133:601–609.
https://pubmed.ncbi.nlm.nih.gov/26858290/
https://pmc.ncbi.nlm.nih.gov/articles/PMC4741409/

상호 배타적인 최초 종료원인 $K$, 종료 시각 $T$의 유형별 누적발생함수:

$$
\mathrm{CIF}_k(t)=P(T\le t,K=k)=\int_0^t S(u-)\,d\Lambda_k(u).
$$

$S$=아직 어떤 종료도 일어나지 않을 확률, $\Lambda_k$=원인별 누적 위험률. 이는 실제 경쟁 종료가 있는 경우의 확률이지 자연종료를 제거한 가상 세계의 효과가 아니다. 완전한 시뮬레이션 이력이 있으면 직접 비율을 먼저 계산한다. 소표본에 복잡한 hazard 모형을 강제하지 않는다.

### 4.3 기존 승인 정비: no-new-action과 never-treat를 다르게 둔다

현행 기준팔 $b$는 이미 승인된 정비 작업, 일반 제어, 안전 절차를 유지한다. 권고팔 $a$는 그 위에 AMS 증분 조치를 실행한다. never-treat는 참고용 방치 위험 실험이며 추천 효과의 기본 대조가 아니다. NASA RCM의 정비 필요성 및 IMP-MARL의 그룹 작업비용을 적용한 설계다.
https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_8831_002F_&page_name=Chapter7
https://papers.neurips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html

| 가상 팔 비교 | 판정 |
|---|---|
| 기존 승인 작업이 10틱 뒤 정상 완료되고 추가 권고도 10틱에 동일하게 완료 | baseline-covered; 신규 공로 없음 |
| 추가 권고가 3틱 앞당겨 의미 있는 효과를 보임 | 증분효과; 경제/안전 승인 별도 |
| 승인 작업을 앞당기거나 수정할 권한 없음, 고장 지속 | no feasible lever; 행동 공간 결손 |
| 기존 승인 작업이 너무 늦거나 효과 없음 | 기존 작업 존재만으로 성공 아님 |
| 안전하게 자연종료할 사건에 불필요한 수리를 추천하지 않음 | 적절한 유보 후보; 사전 정보와 제약에 근거한 정책인지 확인 |

승인 작업의 존재는 이행 또는 복구의 증명이 아니다. 인력, 부품, 작업 승인/완료 상태를 기록한다. 이전 실험에서 해당 레버가 없었다는 사실도 장기적인 개선 불가능의 증거가 아니다.

## 5. 모든 시드 무손실을 대체하는 비열등성도 잘못 쓰면 위험하다

### 5.1 기존 규칙이 표본 크기에 의존하는 이유 및 타당한 조건

동일 사건, 시드에서 $C_s^x$=전체 비용(동일 화폐/비용 단위), $d_s=C_s^b-C_s^a$=이익. 독립 동일분포 시드, $p=P(d_s\ge0)$ 가정에서 기존 계약 통과 확률은 $p^n$이다.

| 가상 동일 정책, $p=0.9$ | 시드 수 $n$ | 모두 무손실 확률 |
|---|---:|---:|
| 동일 | 3 | 72.9% |
| 동일 | 10 | 34.87% |
| 동일 | 30 | 4.24% |

위는 이항확률의 계산이지 TAKT 실측이 아니다. 시드 간 의존성이 있으면 일반적으로 성립하지 않는다. 반대로 모든 관측에서 무손실이어도 미래 무손실이 보장되지 않는다. Hanley & Lippman-Hand (1983), If Nothing Goes Wrong, Is Everything All Right? Interpreting Zero Numerators, JAMA 249:1743–1745; Clopper & Pearson (1934), Biometrika 26:404–413.
https://jamanetwork.com/journals/jama/article-abstract/385438
https://doi.org/10.1093/biomet/26.4.404

**반대 결론이 성립하는 조건:** 고객 계약, 법규, 웨이퍼 품질 제한, 안전 제약 등 단 한 번도 허용되지 않는 위반은 평균 이익으로 상쇄하지 않는다. 지정된 유한 스트레스 시나리오 집합 자체가 계약이면 그 집합 전체 통과 요구는 타당하다. 일반 화폐 비용에서도 모든 시나리오 손실 0이 실제 사업 제약이면 이를 유지한다. 다만 관측 시드 전체 통과를 미관측 위험 0의 증명으로 주장할 수 없다.

### 5.2 비열등성이 무능한 시험을 성공으로 보일 수 있는 이유

Snapinn (2000), Noninferiority trials, Current Controlled Trials in Cardiovascular Medicine 1:19–21.
https://pmc.ncbi.nlm.nih.gov/articles/PMC59590/

비열등성 시험은 실제 차이를 식별할 수 있는 능력(assay sensitivity)을 내부에서 자동으로 보증하지 않는다. 두 팔의 코드가 사실상 같은 결과를 내거나 조치가 실행되지 않으면 비용차이가 0처럼 보인다. 경제 NI만으로 물리 효능을 증명할 수 없다. FDA 지침 또한 측정 오류/비준수/이탈 등의 품질 결손이 두 팔을 비슷하게 보이도록 만들 수 있고, 사후 마진으로 비열등성을 선언하면 신뢰하기 어렵다고 설명한다. 의약품 지침을 제조 법적 표준으로 주장하지 않는다.
https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/15546fnl_Jan-2025-update.pdf

권장 경제 NI 정의:

$$
H_0:\mu_d\le -M_e,\qquad H_1:\mu_d>-M_e,\quad M_e\ge0.
$$

$M_e$=사전에 승인된 평균 허용 증분 손실(비용 단위). 일측 신뢰하한 $L_d>-M_e$일 때 통과. 일측 상한 $U_d<-M_e$이면 허용 범위보다 불리하다는 근거, 그 외 미결정이다. $M_e=0$에서 위 판정은 평균이 양수라는 증거를 요구하며 관측별 무손실과 다르다.

가상 예: 평균 이익 -4, 구간 [-8,-1]에서 $M_e=10$이면 비열등하지만 우월하지 않다. $M_e=2$이면 경계를 가로지르므로 미결정이다. 평균이 양수인 3개 사건도 분산 및 극단 손실을 모르므로 새 성공 확정이 아니다. 마진, 오류율, 기준 단위의 적정값: not found.

또한 매 버전에서 직전 버전에 비해 1% 손실을 허용하면 10번 누적 후 고정 참조 대비 $1.01^{10}-1\approx10.46\%$ 악화할 수 있다(가상 산술). 현행판 대비라는 원칙을 유지하면서 정기적으로 고정 기준판 대비 누적 성능도 감시한다. 사전에 사업적으로 정당화한 마진을 사용하고 실패 사례를 보고 마진을 키우지 않는다.

### 5.3 경제 NI 이전에 판정기 민감도 시험을 둔다

다음 표는 Snapinn 및 SREGym에서 제기된 문제의 TAKT 전이 설계다.
https://pmc.ncbi.nlm.nih.gov/articles/PMC59590/
https://arxiv.org/html/2605.07161

| 사전 등록 대조 시험 | 기대 결과 | 실패하면 |
|---|---|---|
| 완전 동일 baseline 복제 | 물리·비용 차이 0, 증분 해결 없음 | 재생성/장부 오류 |
| no-op 권고 | 조치 귀속 해소 없음 | 거짓 양성 |
| 효과 없는 다른 설비 정비 | 원인 해결로 통과하지 않음 | 레버 연결 또는 판정 오류 |
| 실제 고장 설비 직접 정비 | 해당 원인에서 원인/기능 반응 확인 | 물리 모델 또는 oracle 민감도 검증 실패 |
| 알려진 증분 비용 추가 | 정확한 비용 증가 검출 | 경제 NI 판정 중단 |
| 고장 플래그만 지움, 장비 정지 | 생산·품질 미회복이면 full resolution 실패 | 채점 허점 |
| 고이익이지만 절대 품질 제한 위반 | 배포 불가 | 안전 가드 실패 |

주입기의 정답 ID는 평가기에만 제공하며 AMS 후보 선택에 노출하지 않는다. 양성 대조는 제품 성공 분자에 넣지 않는다. 시뮬레이터 내부 검증과 실제 공장 타당성은 별개다. Sargent (2013), Verification and validation of simulation models, Journal of Simulation 7:12–24는 코드 검증, 개념모형, 운영 및 데이터 타당성을 구분한다.
https://doi.org/10.1057/jos.2012.20

## 6. 방치 위험을 평가할 때의 반대 증거

### 6.1 보이지 않는 위험을 무한히 더하면 어떤 조치도 합리화된다

단일 잠재 위험에 대한 간단한 제안 모형:

$$
E[C^x]=K^x+p_xL_x,\qquad
V=K^b-K^a+p_bL_b-p_aL_a.
$$

$K^x$=현재 및 직접 비용, $p_x$=고정 위험 기간의 손실 발생 확률, $L_x$=발생 조건부 평균 결과비용. $L_b=L_a=L$, 추가 비용 $k=K^a-K^b>0$이면 위험중립적으로 유리한 조건은 $(p_b-p_a)L>k$이다. 가상 예에서 $k=20$, $L=1000$이면 위험 감소가 0.02(2%p)를 초과해야 한다. NASA RCM 및 IMP-MARL의 확률×결과비용에 기반한 단순화다.
https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_8831_002F_&page_name=Chapter7
https://papers.neurips.cc/paper_files/paper/2023/file/a7a7c0c92f195cce85f99768621ac6c0-Paper-Datasets_and_Benchmarks.pdf

고장 플래그나 PCA 센서 순위만으로 실제 $p_x,L_x$를 추정할 수 없다. 기존 승인 작업이 이미 위험을 줄인다면 $p_b$에도 반영한다. 고장 방치 위험이 낮거나 수리 자체가 부작용을 발생시키는 경우에는 반대 결론이 성립한다.

종료 상태의 미래 위험을 평가할 때:

$$
\tilde C^x=C^x_{0:H}+\gamma^H V_\pi(X_H^x).
$$

$C_{0:H}$=관측 장부, $X_H$=종료 상태, $V_\pi$=동일 미래 정책 $\pi$ 하의 조건부 미래 비용, $\gamma$=tick 단위 할인율. 이미 계상한 불량·정지·정비비를 미래 위험에 중복 산입하지 않는다. 종료 상태의 열화, 잔여수명, WIP, 작업 예약을 기록한다. 장기 모델이 검증되지 않았다면 보수/중앙/낙관 계수 민감도 및 손익분기점을 제시하고 risk-model-unvalidated로 표시한다. 임의의 위험 프리미엄으로 관측 손실을 상쇄해 성공 처리하지 않는다.

기존 일반 보고서가 소개한 Kamariotis, Tatsis, Chatzi, Goebel, Straub (2024), Reliability Engineering & System Safety 242:109723은 장기 유지보수 비용률 $E[C_m]/E[T_{\rm lc}]$를 평가한다. 이 생애주기 구조를 짧은 pinned event나 임의 사건 평균에 그대로 적용하지 않는다. 생애주기·재생 가정과 수명에 대한 조치 효과가 필요하다.
https://doi.org/10.1016/j.ress.2023.109723

### 6.2 CVaR는 이론적으로 타당해도 추정은 취약하다

Lim, Shanthikumar, Vahn (2011), Conditional value-at-risk in portfolio optimization: Coherent but fragile, Operations Research Letters 39(3):163–171. 최적화가 추정 오차를 증폭하고 두꺼운 꼬리 분포에서 문제가 심해질 수 있음을 보고했다. 포트폴리오 연구의 오차율을 공장에 직접 대입할 수 없다.
https://doi.org/10.1016/j.orl.2011.03.004
https://www.sciencedirect.com/science/article/pii/S0167637711000319

기존 조사에서 제시한 Rockafellar & Uryasev (2000), Optimization of Conditional Value-at-Risk, Journal of Risk의 표본 대응식:

$$
\widehat{\mathrm{CVaR}}_\alpha(L)=\min_z\left[z+\frac{1}{n(1-\alpha)}\sum_{s=1}^n(L_s-z)_+\right].
$$

$L_s$=비용 단위 손실, $z$=같은 단위의 보조 변수, $(v)_+=\max(v,0)$, $0<\alpha<1$.
https://uryasev.github.io/publications/

등가중치 표본에서 $n(1-\alpha)\le1$이면 표본 CVaR는 최대 관측손실과 같다(정의의 직접 귀결). 95% CVaR의 명목 꼬리 관측 수는 3, 5, 10 시드에서 각각 0.15, 0.25, 0.5다. 20시드도 1개뿐이다. 20시드가 충분하다는 뜻은 아니다. 작은 표본의 최대손실을 안정적인 95% tail-risk 보증으로 표시하지 않는다. TAKT 원인별 적정 CVaR 표본 수: not found.

두 정책 절대 손실의 꼬리 차이와 짝별 증분손실 꼬리의 CVaR는 일반적으로 다르다. 가상 예, 2시드, $\alpha=0.5$:

| 시드 | 기준 비용 | 조치 비용 | 증분 손실 |
|---|---:|---:|---:|
| 1 | 100 | 95 | -5 |
| 2 | 0 | 10 | 10 |

$\mathrm{CVaR}(C^a)-\mathrm{CVaR}(C^b)=95-100=-5$이지만 $\mathrm{CVaR}(C^a-C^b)=10$이다. 전체 공장의 큰 손실을 줄이는 목적과 각 상황의 추가 손실을 제한하는 목적은 다르다.

### 6.3 평균 양수여도 치명적인 손실 하나를 감추면 안 된다

가상 시드 이익 [+100,+100,-150]의 평균은 +16.67이나 -150 손실은 실제다. 그 손실이 허용되는지는 사업 계약과 위험 한계에 달렸다. 평균 및 최악 손실과 함께 $q=P(d<-B_e)$를 추정한다. $B_e$는 사전 승인된 개별 증분 손실 허용 한계, $\epsilon_e$는 초과확률 허용한도다.

정책이 사전에 고정되어 독립·동일분포 검증 시드 $n$개에서 초과가 0회라면 일측 $1-\alpha$ 정확 상한:

$$
U_q=1-\alpha^{1/n}.
$$

이는 $(1-q)^n=\alpha$의 역산이다. 출처: Hanley & Lippman-Hand (1983), JAMA; Clopper & Pearson (1934), Biometrika.
https://jamanetwork.com/journals/jama/article-abstract/385438
https://doi.org/10.1093/biomet/26.4.404

| 독립 검증 시드 수, 초과 0회 | 일측 95% 상한(계산) |
|---:|---:|
| 3 | 63.2% |
| 5 | 45.1% |
| 10 | 25.9% |
| 59 | 4.95% |
| 299 | 1.00% 미만 |

목표 위험 $q_0$에 대해 관측 초과 0회라도 $n\ge\lceil\log(\alpha)/\log(1-q_0)\rceil$이 필요하다. 여러 후보를 같은 시드에서 골라낸 뒤 이를 검증 자료로 재사용하면 조건이 깨진다. 실제로 절대 금지되는 위반은 통계적 위험 상한만으로 승인하지 않고 설계 가드와 별도 스트레스 시험을 둔다.

## 7. 짝 시드와 소표본 통계의 실패 조건

### 7.1 같은 시드 번호가 같은 외생 세계를 뜻하지 않는다

Glasserman & Yao (1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6):884–908.
https://doi.org/10.1287/mnsc.38.6.884
https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers

$$
\operatorname{Var}(C^b-C^a)=\operatorname{Var}(C^b)+\operatorname{Var}(C^a)-2\operatorname{Cov}(C^b,C^a).
$$

공통 난수는 양의 공분산에서 이점이 있으며 음의 공분산이면 분산이 커질 수 있다. 논문은 사건 시점의 단조성/연속성 등 효과가 보증되는 조건을 분석했다. **TAKT 전이:** 조치가 이벤트 발생 순서와 장비 작동 횟수를 바꾸면 전역 RNG 소비 순서가 달라져 의도한 외생 충격 대응을 잃을 수 있다. 주변분포가 올바르게 유지된다면 이것이 평균차이의 편향을 반드시 뜻하는 것은 아니다.

checkpoint, RNG 상태, 외생 이벤트 ID, 장비/원인별 난수 스트림, 소모품 고유 수명 샘플 대응을 감사한다. 외생 입력의 비교 가능성을 유지하되 조치가 바꿔야 할 내생 결과까지 강제 동기화하지 않는다. 실제 TAKT RNG가 이런 오류를 보이는지: not found. no-op 재생성 및 독립 시드 검증을 모두 시행한다.

### 7.2 exact 부호 검정은 평균 비열등성 검정이 아니다

짝차이 $d_s$에서 동점 제외 유효 쌍 $m$, 양의 부호 $k$에 대한 단측 exact sign 검정:

$$
p_{\rm sign}=\sum_{j=k}^{m}{m\choose j}2^{-m}.
$$

마진 이동 $d_s+M$에 적용해도 부호 확률, 연속분포의 경우 중앙값에 관한 추론이다. 평균에 관한 추론이 아니다. 가상 분포 $P(d=1)=0.99,\ P(d=-200)=0.01$은 거의 항상 양수인데 $E[d]=-1.01$이다. 부호 우세와 평균 양수의 차이를 보여 준다. 방법 정의 출처: NIST Sign Test, SciPy permutation test.
https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm
https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html

평균에 대한 일측 t 하한은 독립 정규 짝차이 가정에서

$$
L_d=\bar d-t_{1-\alpha,n-1}\frac{s_d}{\sqrt n},\qquad s_d^2=\frac1{n-1}\sum_s(d_s-\bar d)^2.
$$

극단 손실의 비정규 분포, 아주 작은 표본에는 보정이 잘 되리라고 주장할 수 없다. 평균차이 sign-flip permutation도 귀무하 교환가능성 또는 적절한 대칭 가정을 필요로 한다. 평균이 0이라는 조건만으로 일반적인 exact 검정이 되는 것은 아니다.

이진 물리 복구의 경우 $b_{10}$=조치에서만 복구된 쌍, $b_{01}$=기준에서만 복구된 쌍, $m=b_{10}+b_{01}$. 대칭 불일치 영가설의 단측 exact McNemar 값은 $\sum_{j=b_{10}}^m{m\choose j}2^{-m}$이다. 양쪽 모두 성공/실패한 쌍은 이 검정 정보가 없지만 전체 분모에는 유지한다.

Fagerland, Lydersen, Laake (2013), The McNemar test for binary matched-pairs data: mid-p and asymptotic are better than exact conditional, BMC Medical Research Methodology 13:91. 9595개 시나리오 열거 비교에서 exact conditional 검정의 과도한 보수성을 지적했다. mid-p는 그 실험에서 명목 수준 위반이 없었으나 일반적 오류율 보증은 없다.
https://doi.org/10.1186/1471-2288-13-91
https://link.springer.com/article/10.1186/1471-2288-13-91

단측 mid-p는 $P(X>k)+\frac12P(X=k)$, $X\sim\mathrm{Binomial}(m,0.5)$이다. 비동점 3쌍 모두 개선이면 exact 단측 p=0.125, mid-p=0.0625. 5쌍이면 exact 단측 p=0.03125. 표본 부족을 보여 주는 계산이지 검정 변경으로 기존 실패를 합격시킬 근거는 아니다.

### 7.3 작은 표본에서는 유의한 결과도 방향과 크기가 틀릴 수 있다

Gelman & Carlin (2014), Beyond Power Calculations: Assessing Type S (Sign) and Type M (Magnitude) Errors, Perspectives on Psychological Science 9(6):641–651.
https://doi.org/10.1177/1745691614551642
https://journals.sagepub.com/doi/full/10.1177/1745691614551642

작은 표본·큰 측정 변동에서 유의한 추정치의 방향 오류 및 크기 과장을 분석했다. 실제 효과 $\theta$, 추정치 $\hat\theta$, 유의성 사건 $S$일 때

$$
\operatorname{TypeS}=P(\operatorname{sign}\hat\theta\ne\operatorname{sign}\theta\mid S),\quad
\operatorname{TypeM}=E[|\hat\theta|/|\theta|\mid S],\quad\theta\ne0.
$$

TAKT 표적 시험의 장비 6, 소모품 5, 사람 4, 사고 3, 차량 2는 사건 수이지 독립 시드 수가 아니다. 5/5 정답 설비 직접 정비에 독립·동일분포 이항 가정을 가상으로 적용해도 성공 확률의 일측 95% 정확 하한은 $0.05^{1/5}\approx0.549$이다. 실제 시험이 선택된 정답 설비에 대한 결과이므로 이 구간을 일반 설비 모집단에 그대로 적용할 수도 없다. 원리 검증과 일반 성능을 구별한다. 이항 구간 근거:
https://doi.org/10.1093/biomet/26.4.404

### 7.4 계층모형이 서로 다른 기전을 억지로 묶을 수 있다

Gelman (2006), Prior distributions for variance parameters in hierarchical models, Bayesian Analysis 1(3):515–533. 일부 비정보적 inverse-gamma 사전분포의 문제 및 작은 그룹 수에서 weakly informative half-t 계열을 고려하는 근거를 제시했다.
https://doi.org/10.1214/06-BA117A
https://sites.stat.columbia.edu/gelman/bayescomputation/Gelman2006.pdf

TAKT 제안 모형:

$$
d_{es}=\mu_{c(e)}+u_e+v_s+\epsilon_{es},\quad
u_e\sim N(0,\tau_e^2),\quad v_s\sim N(0,\tau_s^2),\quad
\epsilon_{es}\sim t_\nu(0,\sigma_c).
$$

$\mu_c$=원인별 평균 증분 이익, $u_e$=사건 편차, $v_s$=공유 외생 시드 블록 편차(실제로 여러 사건에 같은 시드를 공유할 때만), $\epsilon$=잔차, $\nu$=자유도(평균 해석에는 $\nu>1$ 등 필요한 조건 적용). 같은 pinned moment를 공유하면 블록 효과도 추가하거나 블록 단위 집계한다. 유사한 물리 기전이 확인될 때에만 $\mu_c\sim N(\mu,\tau_c^2)$와 같은 pooling을 고려한다.

레버 자체가 없는 사건과 레버 실행 후 효과가 불확실한 사건은 교환 가능하지 않다. 모든 유형을 무차별 pooling하면 장비 정비의 효과가 사람/차량/기존 예약 사건에 잘못 전이될 수 있다. 행동 가능 여부, 자연종료/예약/지속 고장별로 먼저 나눈다. 사전분포, pooling 범위, heavy-tail 가정을 바꿔 판정이 얼마나 변하는지 보인다. 실제 적합 결과: not found.

전체 고정 benchmark 구성의 가중치는 $w_c=N_c/\sum_cN_c$다. 원인별 효과를 단순 평균하는 것은 실제 81건 비중과 다를 수 있다. 실제 배포 원인별 발생률은 별도 추정해야 한다(이번 조사 not found). 20개 사건/60평가를 60개 독립 사건으로 취급하지 않는다.

### 7.5 후보 탐색을 확대하면 선택편향도 확대될 수 있다

Smith & Winkler (2006), The Optimizer’s Curse: Skepticism and Postdecision Surprise in Decision Analysis, Management Science 52(3):311–322. 불편 추정치라도 가장 좋아 보이는 후보를 고르면 선택 후보의 실제 가치가 추정값보다 낮을 수 있음을 보였다.
https://doi.org/10.1287/mnsc.1050.0451
https://scholars.duke.edu/publication/798952

$\hat V_j=V_j+\epsilon_j,\ E[\epsilon_j]=0,\ \hat j=\arg\max_j\hat V_j$라고 하자. 모든 $V_j$가 같고 잡음이 독립 비퇴화라면 2개 이상 후보에서 $E[\max_j\epsilon_j]>0$이다(단순화한 수학적 예). 후보 수 확대는 해결 탐색 가능성을 높일 수 있지만 검증 자료 재사용 시 낙관 편향을 키운다.

탐색용 시드/사건, 마진 결정용 자료, 봉인된 확증 평가를 분리한다. 이미 결과를 본 20건은 규칙 설계·재분류 자료이지 새 정책의 확증 자료가 아니다. 실제 운영 예산 내 후보 선택 정책을 전체적으로 평가한다. 원인별·레버별 성공 주장에 다중검정 규칙을 사전 지정하고, 중간 결과를 보고 시드 수나 임계값을 바꾼 결과는 탐색으로 표시한다. TAKT의 적정 순차 중단 규칙: not found.

## 8. 권장 판정 계약 — 기존 0/81을 보존하고 실제 해결과 배포 승인을 분리

이 절의 공식은 위 반대 증거를 종합한 프로젝트 제안이다. 문헌에 존재하는 단일 제조 표준으로 주장하지 않는다.

### 8.1 평가 단위와 팔

- 원래 81개 사건을 전체 제품 성능의 고정 분모로 유지한다. 62개 pinned moment와 사건 ID 관계, 미채점 이유를 저장한다.
- 사건·시드별 동일 checkpoint에서 현행 기준 $b$와 실제 AMS 권고 $a$를 짝 실행한다. 권고가 없거나 실행 불가능하면 기록한다. 탐색 지연 및 정비 대기 포함 여부를 운영 배포 방식에 맞게 사전 정의한다.
- 정답 설비 oracle, no-op 및 never-treat는 검증/진단 실험으로만 별도 시행한다. 정답·미래 주입 정보를 후보 선택기에 제공하지 않는다.
- 조치비, 정지, 생산량, 불량, 에너지, 정비자원 충돌, 재발, 종료 상태를 시계열 및 장부 항목으로 저장한다. 원인별 실험 비용을 합해 전체 정책 비용이라 주장하지 않는다.
- 동일 horizon과 사전 지정 연장/검열 규칙을 적용한다. 후속 관찰이 부족할 때 성공으로 채우지 않는다.

근거: SREGym oracle, STRATUS retry 비교, Glasserman–Yao CRN 및 Smith–Winkler 선택편향.
https://arxiv.org/html/2605.07161
https://proceedings.neurips.cc/paper_files/paper/2025/hash/47a6e9e2c3019f13ad94a0f259fe4970-Abstract-Conference.html
https://doi.org/10.1287/mnsc.38.6.884
https://doi.org/10.1287/mnsc.1050.0451

### 8.2 사건-시드 단위 물리 판정

$Q^x,T^x,D_F^x,D_G^x$는 §4에서 정의했다. $A_{es}=1$은 실제 추천이 실행 가능했고 실제 실행되었다는 뜻이다. $\delta_F,\delta_G$는 의미 있는 최소 개선 시간, $\eta_F,\eta_G$는 허용 물리 열화 마진, $W,R,H$는 사전 지정 관측창이다. 아래는 보수적인 완전 물리 해결 후보의 시드 단위 지표다.

$$
P_{es}=I\{A_{es}=1,\ T^a+W+R-1<t_0+H,\ \mathrm{recurrence}^a=0,\ 
(\Delta D_F>\delta_F\lor\Delta D_G>\delta_G),\
D_F^a\le D_F^b+\eta_F,\ D_G^a\le D_G^b+\eta_G\}.
$$

원인 제거 및 실제 기능 정상화가 모두 이루어진 최초 안정 구간을 $T^a$로 정의했기 때문에, 기능 완화만 하고 원인이 남으면 위 식을 통과하지 못한다. 재발 추적 부족이나 관측 불능은 unknown으로 기록한다. 식은 완전 관측된 경우에만 계산하며 고정 분모에 대한 보수적 하한에는 미확인을 성공으로 세지 않는다. 같은 자연종료나 기존 작업을 신규 조치 공로로 계산하지 않는다. $\delta,\eta,W,R$의 실제 수치: not found.

사건의 물리 해결확률 $\pi_e=P_s(P_{es}=1)$, 기술값 $\hat\pi_e=k_e/n_e$(예정 시드 수, 완전 관측 수, unknown 수 모두 명시). 충분한 독립 검증 자료가 있으면 $L_{\pi_e}\ge\pi_{\min,c}$를 물리 확증 조건으로 둔다. 원인 중요도에 따라 목표 $\pi_{\min,c}$를 승인하고 실제 데이터에 맞추어 사후 변경하지 않는다. 미확인과 효과 없음의 확증을 구별한다. 절대적인 매 시드 복구가 계약이라면 그 계약을 별도 적용한다.

### 8.3 경제, 위험, 안전은 독립 승인

이익 $d=C^b-C^a$의 평균·일측 한계·최소·최대·손실 시드 수 및 원시 장부 누락을 함께 표시한다.

$$
E_e^{\mathrm{pass}}=I\{L_{\mu_e}>-M_e\},\qquad
R_e^{\mathrm{pass}}=I\{U_{P(d<-B_e)}\le\epsilon_e\}.
$$

$\mu_e=E_s[d_{es}]$, $M_e$=평균 허용 손실, $B_e$=개별 위험 손실 한계, $\epsilon_e$=초과확률 허용 한도. 위험 가드 적용 여부는 사전 지정한다. 미래비용을 포함할 때는 미리 고정하고 검증한 $\tilde C$만 사용하며 원래 단기 장부도 보존한다.

위험 조정값의 예:

$$
\Delta J=E[C^b-C^a]+\lambda\left[\mathrm{CVaR}_\alpha(C^b)-\mathrm{CVaR}_\alpha(C^a)\right],\quad\lambda\ge0.
$$

이 값과 짝 증분손실의 tail guard는 동일하지 않다. 꼬리 자료가 부족하면 기술/민감도 분석으로만 제시한다. $\alpha,\lambda,M_e,B_e,\epsilon_e$의 TAKT 적정 수치: not found.

안전 가드 $S_e$는 사전 정의한 모든 절대 품질/안전 제약 및 필수 기능 시험 통과다. 높은 이익이 안전 위반을 상쇄하게 하지 않는다. 관측 시나리오의 가드 통과와 미래 위험 0은 다르다.
근거: NASA RCM §7.2, Hanley–Lippman-Hand, Lim et al.
https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_8831_002F_&page_name=Chapter7
https://jamanetwork.com/journals/jama/article-abstract/385438
https://doi.org/10.1016/j.orl.2011.03.004

### 8.4 최종 점수와 라벨

$$
\mathrm{ApprovedResolved}_e=\mathrm{PhysicalConfirmed}_e\land E_e^{\mathrm{pass}}\land R_e^{\mathrm{pass}}\land S_e^{\mathrm{pass}}.
$$

위험 시험이 필요 없는 사전 지정 저위험 유형은 not_required, 실제 시험 누락은 unknown으로 구별한다. 하한이 기준을 넘지 않지만 충분한 열등성 증거도 없으면 inconclusive다. 위반 관측이나 충분한 불리한 증거는 rejected다.

$$
S_{\rm phys}=\frac{\#\text{confirmed attributable physical resolutions}}{81},\quad
S_{\rm approved}=\frac{\#\text{approved resolutions}}{81},\quad
S_{\rm legacy}=\frac{\#\text{old-contract successes}}{81}.
$$

물리 해결률은 경제 조건과 독립이다. feasible subset 조건부 성공률 등은 별도 분모로 표시하고 전체율을 대체하지 않는다. 다음 상태표는 주요 상태 및 독립 flags의 의미이며, 상호배타 집계가 필요한 경우 우선순위를 사전 지정한다.

| 상태 | 정의 및 집계 |
|---|---|
| approved_resolved | 증분 원인 제거 및 기능 회복 확증, 경제/위험/안전 통과 |
| physical_only | 인과 물리 해결은 확증, 경제 거절·미결정·가드 등의 하위 상태 명시 |
| observed_clear_unconfirmed | 관측상 제거됐으나 귀속/추적/확증 부족, 확증 분자 제외 |
| mitigated_not_removed | 기능 개선, 원인 지속, 완화 지표에만 반영 |
| economic_only | 비용만 개선, 의미 있는 물리 개선 없음 |
| natural_end / baseline_covered | 기존 정책 또는 자연종료가 설명, 추가 조치 공로 없음 |
| appropriate_deferral | 당시 가용한 정보로 안전한 유보를 선택; 별도 의사결정 성공 |
| no_feasible_lever | 행동 공간 결손, 전체 분모 유지 |
| failed_action / wrong_target | 충분한 근거로 무효 또는 잘못된 실행 |
| inconclusive / followup_unknown | 표본·추적·장부 부족; 실패의 확증과 구별 |
| hard_guard_violation | 실제 절대 제약 위반; 배포 거절, 물리 복구 사실은 별도 보존 |

우선순위 예(제안): 가드 위반 > 기록 불완전 > approved > physical confirmed > mitigated > 적절 유보/기준 커버 > 실패 원인. detected, right_equipment, right_cause, lever_linked, action_executed, physical, attribution, economic, risk, guard의 원시 flags를 남겨 중간 rung 정답 없이도 실제 복구한 사례가 감춰지지 않도록 한다.

### 8.5 현재 집계의 재판정 가능 범위

| 현재 수치 | 확실한 사실 | 새 판정에 필요한 자료 |
|---|---|---|
| 0/81 | 기존 계약 성공 0 | 동일 사건 원시 로그, 새 독립 재시험 |
| 물리 해소 6건 | 관측 해소 | 기준 대비 단축, 기능, 재발, 추적창 |
| 경제 탈락 5건 | 기존 조건 미충족 | 시드별 비용, 손실 크기, 가드, 장부 |
| 평균 양수 3건 | 관측 평균 방향 양수 | 사전 마진, 불확실성, 꼬리위험, 독립 검증 |
| 직접 정비 5/5 | 표적 물리 실험 성공 | 정답 없이 실제 선택한 결과와 독립 검증 |
| 소모품 승인 작업 4/5 | 기존 작업 커버 가능 | 기준팔 작업 이행, 앞당김/증분 효과 |

현재 새 규칙의 확정 성공 수: not found. 바뀐 점수로 실제 추천의 조준 문제가 해결되었다고 발표하지 않는다. 양성/음성 대조 실패, 외생 RNG 대응 실패, 기준 작업 누락, 품질 위반, 장부 오류, 독립 시드 재현 실패가 확인되면 배포 승인 보류를 제안한다.

## 9. 찾지 못한 근거와 조사 한계

| 요청 근거 | 이번 조사 결과 |
|---|---|
| 동일 실제 반도체 고장에서 all-seed, NI, CVaR, 인과 복구 기준을 직접 비교한 외부 실험 | not found |
| 반도체 12공정 공통의 경제 마진, 안정/재발 창, 위험 계수 | not found |
| 사건별 원시 짝 시드 분포, 실제 미래 품질/고장 위험의 보정 | not found |
| AMS의 RNG 스트림 구현, 주입기 격리, 판정 민감도 로그 | not found |
| TAKT와 동일한 실행-물리-경제-안전 결합 공개 PHM 챌린지 | not found |
| 새 판정 규칙의 실제 공장 검증/독립 재현 | not found |
| STRATUS/SREGym에서 지적된 채점 허점이 TAKT에서 실제 발생했다는 증거 | not found; 부정 시험 대상으로 제안 |
| 유지보수 경제 실패율의 동일 조건 대규모 현장 재현 | not found; NASA 지침과 구조물 시뮬레이션은 대체 증거이지 동일 현장 실증이 아님 |

검색 범위: PHM/CBM maintenance action, SRE mitigation benchmark, RCM, noninferiority assay sensitivity, CRN, exact matched-pair tests, hierarchical priors, tail risk estimation, selection bias, anomaly detection evaluation, competing risks. 학회 원문과 기관/저자 원문을 우선했다. STRATUS와 IMP-MARL의 학회 PDF 텍스트 및 관련 절/표를 확인했으나 페이지 이미지 요청은 cache miss로 실패했다. Lim과 Snapinn 등 일부 출판사/PMC의 원문 재열람은 접근 제한으로 차단되어 공개 초록 및 검색에서 확인된 원문 부분 범위로 인용했다. 위 가상 계산과 추천 임계값/모형은 문헌 실측값이 아니다. 반도체 현장 전이는 별도의 물리 및 경제 검증을 요구한다.

## 10. 이 반대 증거 관점이 우리 사례에서 바꾸는 것

| TAKT 권고 / 바뀌는 판정 | 뒷받침하는 출처 URL |
|---|---|
| 경보/주입 플래그 소실 단독 성공 금지. 독립 원인·기능·품질 oracle 및 재발 시험 | Chen et al., 2025, NeurIPS: https://papers.nips.cc/paper_files/paper/2025/file/47a6e9e2c3019f13ad94a0f259fe4970-Paper-Conference.pdf ; Clark et al., 2026: https://arxiv.org/html/2605.07161 |
| 진단과 실제 조치의 성공률 각각 표시. 한 후보 실패를 전체 조치 공간 실패로 해석하지 않음 | https://arxiv.org/html/2605.07161 ; https://proceedings.neurips.cc/paper_files/paper/2025/hash/47a6e9e2c3019f13ad94a0f259fe4970-Abstract-Conference.html |
| 무조치 및 기존 작업 유지도 올바른 결정일 수 있음. 신규 해결과 분리 | NASA RCM: https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_8831_002F_&page_name=Chapter7 ; Leroy et al., 2023: https://papers.neurips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html |
| 자연종료·평균회귀·경쟁 종료를 조치 공로로 귀속하지 않음. 동일 checkpoint 및 누적 활성/불능 시간 | Barnett et al., 2005: https://doi.org/10.1093/ije/dyh299 ; Austin et al., 2016: https://pubmed.ncbi.nlm.nih.gov/26858290/ |
| NI는 사전 마진과 판정기 민감도 검증 후 사용. 기존 0/81 보존 | Snapinn, 2000: https://pmc.ncbi.nlm.nih.gov/articles/PMC59590/ ; FDA: https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/15546fnl_Jan-2025-update.pdf |
| 평균 이익으로 위험한 손실을 상쇄하지 않음. 무사건 상한 및 별도 안전 가드 | Hanley & Lippman-Hand, 1983: https://jamanetwork.com/journals/jama/article-abstract/385438 ; Clopper & Pearson, 1934: https://doi.org/10.1093/biomet/26.4.404 |
| 극소 표본 CVaR는 설명용, 미래 위험 중복 계상 금지, 손익분기 민감도 | Lim et al., 2011: https://doi.org/10.1016/j.orl.2011.03.004 ; Leroy et al., 2023: https://papers.neurips.cc/paper_files/paper/2023/file/a7a7c0c92f195cce85f99768621ac6c0-Paper-Datasets_and_Benchmarks.pdf |
| 짝 시드의 외생 충격 대응 검증. exact 부호 검정과 평균 NI 구별 | Glasserman & Yao, 1992: https://doi.org/10.1287/mnsc.38.6.884 ; Fagerland et al., 2013: https://doi.org/10.1186/1471-2288-13-91 ; https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm |
| 사건/시드 블록 단위 추론, 기전별 pooling 및 사전분포 민감도, 독립 확증 시드 | Gelman, 2006: https://doi.org/10.1214/06-BA117A ; Gelman & Carlin, 2014: https://doi.org/10.1177/1745691614551642 ; Smith & Winkler, 2006: https://doi.org/10.1287/mnsc.1050.0451 |
| 탐지와 조치 평가기 착시 시험, 실제 적용 타당성 확인, 고정 81건 분모 보존 | Kim et al., 2022: https://ojs.aaai.org/index.php/AAAI/article/view/20680 ; Sargent, 2013: https://doi.org/10.1057/jos.2012.20 ; https://arxiv.org/html/2605.07161 |
