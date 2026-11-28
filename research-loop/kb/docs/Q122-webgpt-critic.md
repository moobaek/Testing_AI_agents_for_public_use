---
id: Q122-webgpt-critic
question_id: Q122
domain: simulation-evaluation
source: webgpt-critic
title: 정책 채택 판정의 보호 지표 — 비열등 한계와 「새 막힘」 규칙
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q122 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q122 연구 보고서 — 정책 판정 계약은 언제 잘못된 정책을 승인하는가

- 조사일: 2026-11-29
- 연구 시각: 반대 증거, 실패 사례, 무효 결과, 숨은 가정 및 반증.
- 비교한 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q122/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob SHA cfc57a931133e17fecf0b4b51177d2359dd5d1ac). 기존 보고서의 Spotify 논리곱 판정, FDA 비열등성, IUT, paired CI, 층화, 0건 상한 및 기본 구현은 반복 설명하지 않고, 그 계약을 통과하고도 실제로 실패할 수 있는 경우를 다룬다. 새 문헌을 우선하였다.
- 표기: **[확립]** 명시된 가정하의 수학적 결론; **[실증]** 실제 실험 또는 관찰 연구 결과(외적 타당성 별도); **[관행]** 가이드/보고 기준; **[논쟁]** 목적·모형에 의존하거나 상반된 결과; **[제안]** TAKT 적용 설계; **[반례]** 직접 구성한 합성 예제이며 실측 아님; **[내부]** 첨부 브리프의 잠정 측정값. not found = 이번 조사로 확인하지 못함.
- 가정: 현재 활성 정책을 비교 대상으로 사용하되 물류는 전체 네트워크, AMS는 외생 고장을 포함한 전체 실행 세계를 독립 표본 후보로 본다. 모든 허용폭은 운영 책임자가 승인해야 한다. 실제 배포 비중, 엔진 원시 로그, 승인된 허용폭 및 미사용 판의 목록은 not found. 내부 브리프의 공개 URL도 not found.
- 제한: 이 보고서는 실제 공장 배포 효과나 현재 코드의 결함을 검증한 실행 보고서가 아니다. 독립 재현의 성공 사례·실패 사례를 직접 판별할 수 있는 원자료는 일부만 공개되어 있으며 아래에서 접근 수준을 구별한다.

## 0. 결론: 판정 계약은 안전성 증명서가 아니라 오류 가능성이 제한된 의사결정 절차다

[제안] 비용 개선 + 전 가드레일 비열등성 + 신규 차단 0건이라는 기존 구조를 유지하되, 다음 네 가지 조건이 없으면 ACCEPT가 아니라 보류 또는 무효로 남겨야 한다.

1. **비교 기준의 유효성**: 현재 활성 기준판뿐 아니라 변하지 않는 참조판 또는 최소 절대 서비스 수준을 함께 사용해 연속적인 소폭 악화를 차단한다.
2. **효과의 식별 가능성**: 배포 모집단, 정책 적용/폴백, 세계 단위, 외생 사건의 의미와 로그 완전성이 명확하지 않으면 통계 검정을 적용하지 않는다.
3. **독립적인 반증**: 비용의 저렴한 대용 지표, 후보 탐색의 승자 편향, 특정 희귀 원인에서의 손실을 검증할 봉인된 판 및 난수 블록이 필요하다.
4. **안전의 두 층**: 한 건의 신규 금지 사건도 허용하지 않는 실행상 veto와, 얼마나 드문 위반까지 실제로 검출할 수 있었는지를 나타내는 통계적 위험 상한을 분리한다. 상대적 신규 위반 0건과 절대적 안전은 다른 주장이다.

이 방향을 지지하는 서로 다른 문헌은 Odem-Davis & Fleming (2015, Statistics in Biopharmaceutical Research), https://doi.org/10.1080/19466315.2014.1002627 ; Dodd 등 (2022, BMJ Open), https://doi.org/10.1136/bmjopen-2021-052656 ; Berman & Van den Bulte (2022, Management Science), https://doi.org/10.1287/mnsc.2021.4207 ; Tang 등 (2015, BMC Medicine), https://doi.org/10.1186/s12916-015-0430-4 이다. 이 문헌들은 자동차 판의 허용폭을 제공하지 않는다.

## 1. (a) 조작적 정의의 공격 표면: 무엇이 같아야 비교할 수 있는가

[제안] 정책의 이름, 판과 시드만 같다고 동일 실험은 아니다. 평가 대상은 실행 가능한 완전한 정책(정상 행동, 적용 조건, 시간 초과, 폴백, 실패 처리까지 포함)이다. 시점 t에서 사용할 정보 I_t는 당시 관측된 상태와 배포 전에 학습한 자료만 포함한다. 고장 주입 정답, 미래 실제 수요, 이후 완료 여부는 진단에만 사용한다. 비열등성에서 분석 집단 선택 및 중재 미준수 문제에 관한 근거는 Dodd, Fielding, Carpenter, Thompson, Elbourne (2022), BMJ Open 12:e052656, https://pmc.ncbi.nlm.nih.gov/articles/PMC8756274 이다.

| 주장 | 결정 시 실제로 알 수 있어야 하는 것 | 실패/숨은 가정 | 반증에 필요한 정보 |
|---|---|---|---|
| 비용 절감 | 동일 기간·비용 단가·외생 수요의 완결 장부 | 종료 후로 손실 이전, 단가 오기, 미완료 부채 누락 | 종료 전후 주문 코호트, 비용 항목 및 장부 버전 |
| 정시율 비열등성 | 사전 확정된 주문 기회집합, 완료 판정 | 후보가 주문을 삭제·분할·필터링해 분모를 줄임 | 외생 주문 ID 및 양 팔의 전체 이력 |
| 신규 차단 0 | 같은 외생 작지/기회에 대한 차단 상태와 로그 완전성 | 기존 차단에 숨기기, 보고 누락, 매칭 불가능 | 독립 감사 기록, 사건 ID, 타임스탬프, 위험 노출 |
| 특정 고장군 해결 | 고장 원인 분류는 주입 설계에서 고정, 온라인에 미래 정답 미노출 | 후보가 감지한 사건만 비교, 자연 회복을 조치 효과로 셈 | 주입 전체 목록, 무조치 대조, 조치 실제 적용 시점 |
| 배포 전역 개선 | 배포 대상 판·부하·고장 유형의 사전 가중치 | 과대표집한 원인을 실제 빈도로 오해 | 모집단 근거와 층별 결과, 미지원 층 |
| 재현 | 후보·기준 해시, 외생 trace, 실행 조건 및 평가 코드 고정 | 같은 개발 자료 재사용, 숨겨진 세 번째 정책 | 독립 보류 세계와 전체 후보 선택 이력 |

위 표는 프로젝트 제안이며, 처치 후 선택 및 지표 해석의 실제 실패 사례는 Dmitriev, Gupta, Kim, Vaz (2017), KDD, https://doi.org/10.1145/3097983.3098024 ; 안전 보고 불일치는 Tang 등 (2015), https://doi.org/10.1186/s12916-015-0430-4 를 근거로 한다.

### 1.1 계약이 통과해도 목표가 틀릴 수 있다: 주 지표의 타당성

[실증] ACCORD Study Group (2008), New England Journal of Medicine 358:2545–2559, 고위험 제2형 당뇨병 환자 10,251명을 비교한 무작위 시험에서 집중 혈당 조절군의 1년 당화혈색소 중앙값은 6.4%, 표준군은 7.5%였다. 그러나 주 심혈관 복합 결과 HR은 0.90 (95% CI 0.78–1.04), 전체 사망 HR은 1.22 (95% CI 1.01–1.46)였고, 평균 3.5년 추적 시점에 집중 치료가 중단됐다. 사망은 집중군 257명, 표준군 203명이다. https://pubmed.ncbi.nlm.nih.gov/18539917/ ; 공식 데이터 설명 https://biolincc.nhlbi.nih.gov/studies/accord/ . HR은 추적 중 위험률(hazard)의 비이지 관찰기간 누적 사망위험의 단순 비가 아니다. 이 시험은 비용+NI 계약의 실패 시험은 아니며, 한 목표의 개선이 중요한 결과의 개선을 보장하지 않는 무작위 실험의 반례다.

[실증] Dmitriev, Frasca, Gupta, Kohavi, Vaz (2016), IEEE International Conference on Big Data, 장기 온라인 실험 연구는 단기 수익·검색 수와 장기 가치의 관계가 뒤집힐 수 있으며, 장기 실험 또한 쿠키 유지, 생존자 및 선택 편향 때문에 단순한 해결책이 아니라고 설명한다. https://www.microsoft.com/en-us/research/publication/pitfalls-of-long-term-online-controlled-experiments/

[내부] 물류 브리프의 Leipzig 24,780틱(30초/틱, 약 8.6일)에서는 작지를 완료할 때만 지각 비용을 청구하여 미완료 작지의 지각 비용이 누락될 가능성이 제기돼 있다(00-PROJECT-BRIEF.md; 공개 URL not found). 기존 일반 보고서는 이 산식의 수정을 제시했다. 여기서는 더 강한 반증을 요구한다. 동일한 외생 주문 집합을 유지한 채 종료 시점만 이동하거나, 새 수요 없이 기존 주문을 소진하는 후속 실행을 붙였을 때 후보의 절감액 부호가 바뀌면 단기 장부로 장기 절감 주장을 하지 않는다. 이는 비용 효과가 불안정하다는 증거이지 곧바로 어느 종료시점이 옳다는 증거는 아니다.

[제안] 목적에 맞는 지표 두 가지를 구별한다.

$$D_T=C_1(0,T)-C_0(0,T),\quad D_{T,H}=D_T+V_1(T,H)-V_0(T,H).$$

C는 비용 단위/실행, T는 판정 종료 틱, H는 후속 관측 기간(틱), V_a는 T 이후 기존 코호트의 잔여 비용(비용 단위/실행), a=0 기준, a=1 후보. D_T와 D_{T,H}는 서로 다른 추정대상이다. V에 이미 C에 포함된 누적 지각을 다시 더하면 안 된다. 후속 정책이 서로 다르거나 새 주문이 들어오면 무엇을 비교하는지 다시 명시해야 한다. [반례] 후보가 T까지 10 비용 단위 절감했으나 후보의 잔여 비용이 기준보다 25 더 크면 D_T=-10, D_{T,H}=+15. CI가 매우 좁아도 장기 효과의 방향은 반대다. 이 수치는 직접 구성한 예시. 종료가치의 실제 계수 및 장기 창 최적 길이: not found. 근거(유추): 위 Microsoft 장기 실험 연구와 ACCORD.

## 2. (b) 비열등성 검정의 반대 증거: 좁은 CI가 잘못된 기준을 구제하지 못한다

### 2.1 연속 비열등성 승인과 기준판의 점진적 악화(bio-creep)

[실증/논쟁] Everson-Stewart & Emerson (2010), Statistics in Medicine 29:2769–2780, 모의 실험에서 치료 효과의 constancy assumption 위반을 주요 bio-creep 위험으로 발견했다. https://pubmed.ncbi.nlm.nih.gov/20809482/ ; https://doi.org/10.1002/sim.4053 . 반면 Odem-Davis & Fleming (2015), Statistics in Biopharmaceutical Research 7:12–24, 효과가 일정하더라도 큰 고정 margin, 기준 치료 선택법, 역사적 효과 추정 편향에 따라 충분히 유효하지 않은 치료가 승인될 위험이 클 수 있음을 모의 실험으로 보였다. https://pmc.ncbi.nlm.nih.gov/articles/PMC4454354/ ; https://doi.org/10.1080/19466315.2014.1002627 . 서로 다른 '효과 없음' 및 '효과 불충분' 정의와 모형이므로 직접적인 재현 실패라고 단정할 수 없다. 작은 근거 기반 margin과 최선 기준의 경우에는 위험이 낮아질 수 있다는 반대 조건도 후자에 제시돼 있다.

[확립/반례] 서비스 점수 S_k가 높을수록 좋고, k번째 정책의 기준은 직전 정책이며, 각 개선에서 허용 손실 m_k>0을 인정한다고 하자. 모집단 효과를 오차 없이 알고 있어도

$$S_k-S_{k-1}>-m_k\quad\Rightarrow\quad S_K>S_0-\sum_{k=1}^{K}m_k.$$

S는 정시율(비율), m은 절대 비율, K는 정책 교체 횟수. 개별적으로 0.8pp씩 악화시키고 허용폭을 1pp로 두면 10회 교체 후 95%→87%가 된다. 매번 진짜 비용 절감이 있어도 서비스는 크게 떨어진다. 이 반례에는 검정 오류나 다중성도 필요하지 않다. 각각 0.8pp, 1pp, 10회는 합성 값이다.

[제안] 상대 개선 원칙을 보존하되 서비스의 고정 참조 및 누적 한계를 추가한다.

$$U(S_{k-1}-S_k)<m_{\rm local},\qquad U(S_{\rm ref}-S_k)<m_{\rm cumulative}.$$

필수 최소 수준 L이 있다면 단측 하한 LB(S_k)>L도 요구한다. U는 사전 검정의 단측 상한, LB는 단측 하한. m_local, m_cumulative, L의 단위는 모두 서비스 비율. S_ref는 잘못된 장부 또는 불량 기준이 아닌 검증된 참조 정책의 동일 배포 모집단 결과다. 참조판은 역사적 숫자 하나를 재사용하는 것이 아니라 같은 신규 외생 trace와 동일 평가 코드로 다시 실행한다. 절대 L을 프로젝트에 넣을 권한은 사용자에게 있다. 실제 승인된 수치: not found. 고정 참조가 낡은 환경에 부적합해지면 문서화된 별도 기준 변경 실험으로 교체한다. 근거: Odem-Davis & Fleming (2015) 상기 URL. 적용 수식은 자체 제안.

### 2.2 Assay sensitivity: 모두가 실패하면 두 정책이 같아 보인다

[확립/논쟁] 비열등성 시험에서 활성 대조군이 해당 조건에서 실제로 효력이 있는지를 뒷받침해야 한다는 점은 기존 FDA 가이드에도 있지만, 여기서 주목할 것은 새로운 시험이 역사적 기준 효과를 재현하지 못하는 경우다. Odem-Davis & Fleming (2015)은 환자 특성 변화나 치료 저항성 변화로 기준 효과가 달라지는 상황을 별도 모의 실험으로 비교했다. https://pmc.ncbi.nlm.nih.gov/articles/PMC4454354/

[제안] 엔진에서 assay sensitivity의 대응물은 '나빠야 할 후보와 좋아야 할 후보를 지표가 실제로 구별하는가'이다. 양 팔 모두 같은 결함으로 작업이 차단되거나, 평가 창이 너무 짧아 둘 다 아무 조치를 하지 못하면 NI를 통과하더라도 그 가드레일은 개선의 시험이 아니다.

$$A=E[S_{\rm good}-S_{\rm degraded}].$$

S는 고정 기회집합의 성공률; good은 정상·검증된 정책; degraded는 사전 고정된 악화 양성 대조(예: 필수 보충 행동을 제거, 특정 주입 고장을 방치). A의 단측 하한이 미리 정한 최소 민감도 a_min>0을 넘어야 하는 시험을 별도로 실행한다. 이 검사는 모든 실제 고장에 대한 검출력을 증명하지 않으며 기준 정책의 의학적 유효성 개념을 시뮬레이터에 적용한 진단이다. A, a_min 단위는 비율; 실제 수치 not found. 예: 기준과 후보 모두 고장에 전혀 대응 못해 0% 성공이면 차이가 0이지만 운영 능력은 0이다.

### 2.3 허용폭이 문서에 적혀 있다는 것과 사전 봉인됐다는 것은 다르다

[실증] Reinaud, Mavoungou, Hajage, Lieng, Rajendrabose, Ferreira, Blanchard, Turpin, Dechartres (2025), JAMA Network Open 8:e253569, 등록·출판 보고 비교에서 2010–2015년 완료 표본 266건 중 최초 등록에 margin이 명시된 것은 8건(3.0%), 2022–2023년 최초 등록 표본 327건에서는 30건(9.2%)이었다. 전기 표본에서 대응 출판물이 있던 208건 중 196건(94.2%)은 출판물에 margin을 보고했다. 양쪽 시기의 표본 선정이 다르므로 단순한 개선률로 해석하지 않는다. 등록·출판 모두 기재된 소수 사례에서 값이 일치한 결과도 보고되므로 미등록을 곧 조작으로 판정하지 않는다. https://doi.org/10.1001/jamanetworkopen.2025.3569 ; https://pubmed.ncbi.nlm.nih.gov/40193075/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11976490/

[실증] 별도의 protocol–publication 비교 연구에서는 54쌍 중 43쌍(80%)의 margin이 동일, 5쌍(9%)이 불일치했고 나머지는 미보고 등의 문제가 있었다. https://pubmed.ncbi.nlm.nih.gov/25450451/ . 이번 보고서는 해당 논문의 전문 및 전체 저자 서지 재확인 not found로, 해당 보조 수치는 PubMed 초록 범위에 한정한다.

[제안] margin은 YAML/JSON 계약과 판정 결과 양쪽에 숫자로 복제하고 승인자, UTC 시각, contract_hash, raw-data-first-access 시각을 남긴다. 판정기의 입력 hash가 사전 등록과 다르면 INVALID. 계약 변경 전 보고서를 보존하고 새 확인 표본에서 검증한다. 'margin 1pp로 하면 떨어졌으니 2pp로 하자'는 탐색적 민감도는 허용하되 원래 확인 시험의 ACCEPT로 기록하지 않는다. 위 등록 연구가 직접 뒷받침하는 것은 투명성 결함이지 모든 연구의 사후 조정 사실은 아니다.

## 3. 정책이 실제로 적용되지 않는 문제: ITT와 PP가 모두 틀릴 수 있다

[실증/논쟁] Dodd 등 (2022), BMJ Open 12:e052656, 비열등성에서 중재 미준수를 처리하는 방법에 관한 체계적 검토에서 ITT(intention-to-treat)와 PP(per-protocol)가 모두 편향될 수 있으므로 두 분석 결과의 일치만으로 무편향을 보장하지 못한다고 결론 내렸다. https://pmc.ncbi.nlm.nih.gov/articles/PMC8756274/ . REMoxTB를 기반으로 한 후속 모의 연구(2024)는 군별 미준수가 다를 때 ITT, PP의 편향 및 제1종 오류 변화가 나타나고, IPTW나 doubly robust 추정 등이 특정 가정에서 개선되지만 미관측 교란 시에도 만능은 아니라고 보고했다. https://pubmed.ncbi.nlm.nih.gov/38561927/ (전문·전체 서지 확인 not found; 초록 결과로만 사용).

[확립/반례] 실제 배포 정책이 폴백을 포함하고, 동일 모집단에서 후보 동작이 확률 f로 실행되고 나머지에 동일 기준 행동이 실행되며, 실행 여부가 효과와 독립이라는 단순한 모형에서

$$\Delta_{\rm deploy}=f\Delta_{\rm active}+(1-f)\cdot0.$$

Δ는 후보−기준 서비스 악화(비율), f는 기회 중 후보 실제 실행 비율, active는 강제 정상 실행 효과. f=0.1, Δ_active=0.06이면 배포 평균 악화는 0.006(0.6pp)이며 1pp margin보다 작다. 반면 후보 자체는 6pp 악화. 충분한 표본에서 배포 정책에 대한 NI 결론 자체는 옳지만, '후보 레버 자체가 안전하다'는 결론은 틀리다. 비용 감소가 폴백 자체의 다른 부수 효과에서 나왔을 수도 있다. 실행 여부가 고장 심각도, 처리 가능성에 의존하면 위 단순 곱셈도 성립하지 않는다.

[제안] ITT 대응 분석은 배정된 전체 정책의 효과(시간 초과·폴백 포함), PP 대응 분석은 실제 후보가 실행된 경우의 기술적 효과를 구분한다. 후보 실행 사례만 잘라낸 비교는 일반적으로 무작위 비교가 아니다. 시뮬레이터가 반사실 개입을 지원하면 동일한 외생 기회 집합에서 '강제 후보', '운영 후보', '기준', '무조치'를 각각 실행해 기전과 운영 효과를 분리한다. 강제 후보는 실제 배포 가능 정책이 아닐 수 있으므로 안전 시험 외에는 채택의 주 비교를 대체하지 않는다.

$$f_h=\frac{\#\text{실제 후보 실행 기회 in }h}{\#\text{사전 정의된 배포 적격 기회 in }h}.$$

f_h 단위는 비율. 분모는 후보가 발견한 사건만이 아니라 외생적으로 정의된 적격 기회. 고장 주입 세계에서 같은 순간에 이미 유지보수 중이면 적격 여부 및 폴백을 계약에 명시한다. f_min은 기능 제공률 기준으로 운영자가 별도 승인할 수 있으나 보편 값 not found. 인과 추정(IPTW 등)은 관측된 교란 충분성, positivity, 모형 검증이 필요한 선택지일 뿐 이 프로젝트의 엔진이 명시적 반사실을 실행할 수 있을 때 자동 채택할 이유는 없다. 근거: Dodd 등 및 REMoxTB 연구 상기 URL.

[내부] AMS 브리프에는 단일 후보 평가 시간 약 79초/2분 예산, 20개 사건 중 소모품 5건 가운데 4건은 이미 승인된 유지보수 주문으로 조정할 레버가 없었으며 일부 사건은 자연 회복한다고 기록돼 있다(01-FACTORY-SIM-BRIEF.md; 공개 원문 URL not found). 이 정보는 폴백·실행 불능을 분리할 동기이지 편향 크기의 실측값은 아니다.

## 4. 온라인 실험에서 이미 발생한 실패: 분모, 간섭, 평균의 함정

### 4.1 서로 다른 정책이 다른 분모를 생성한다

[실증] Dmitriev, Gupta, Kim, Vaz (2017), KDD '17, pp.1427–1436, 실제 MSN 실험에서 페이지 모듈 위치 변경 후 CTR이 40% 낮아졌는데 모듈 노출 수가 200%, 클릭 수가 74% 증가했다. 페이지 전체 CTR은 유의한 변화가 없고 수익은 증가했다. 비율 감소가 콘텐츠 품질 악화라는 해석과 일치하지 않은 사례다. 같은 연구의 Bing 광고 실험은 수익 +2.3%, 전체 페이지당 광고 수 -0.6%였지만 최초 결과 페이지 광고 수는 +0.3%였다. https://doi.org/10.1145/3097983.3098024 ; 저자 원문 §5.2, §5.7 https://www.microsoft.com/en-us/research/wp-content/uploads/2020/08/2017-08-KDDMetricInterpretationPitfalls.pdf

[반례] 외생적으로 100건의 due 작지가 발생, 기준은 90건을 정시 완료하고 후보는 85건을 정시 완료했으나 불리한 10건을 로그 집계에서 제외했다. 원래 모집단에서 OTIF는 90%→85%로 -5pp인데 후보 보고값은 85/90=94.44%로 +4.44pp이다. 분모가 잘못되면 유의한 '개선'도 계산 가능하다. 직접 구성한 값이며 원자료가 아니다.

[제안] 성공률 산식뿐 아니라 각 팔에 대해 고정 기회집합 ID, 분자, 분모, 차단, 취소, 삭제 및 미기록 수를 보존한다. 고장 유형이나 조치 가능성처럼 사후 상태로 정한 세그먼트는 설명적 결과로만 사용한다. 재현 시험은 외생 코호트의 정확한 집합 비교로 시행하며 단순 SRM p값에만 의존하지 않는다. 이 원칙의 근거는 위 KDD 원문의 분모·사후 세그먼트 사례.

### 4.2 같은 세계의 주문은 서로 독립하지 않으며 일부 적용과 전역 적용이 다르다

[실증] Holtz, F. Lobel, R. Lobel, Liskovich, Aral (2024 온라인 출판, Management Science 71(1):390–406), Airbnb 요금 변경의 무작위 meta-experiment에서 개별 listing 무작위화의 주문 효과는 -0.345 bookings/listing, 군집 무작위화의 효과는 -0.277이었다. 연구의 추정에 따르면 개별 단위 결과 중 19.76%가 군집화로 제거된 간섭 편향에 해당했다. 논문 Table 2–3. https://doi.org/10.1287/mnsc.2020.01157 ; https://pubsonline.informs.org/doi/10.1287/mnsc.2020.01157 . 지리적 공급/수요 제약에 따른 차이는 시사적이지만 통계적으로 유의한 증거가 아니며, 19.76%를 물류에 보정 계수로 사용하면 안 된다. 이 연구도 군집화의 검정력 손실을 인정한다.

[확립] 간섭이 있을 때 단위 j의 잠재 결과는 자기 처치 z_j에만 의존하는 Y_j(z_j)가 아니라 전체 처치 벡터 z에 의존하는 Y_j(z)이다. 두 추정대상:

$$\tau_{\rm full}=E[\bar Y(\mathbf 1)-\bar Y(\mathbf 0)],\qquad \tau_{\rm mix}(q)=E[Y_j(1,Z_{-j})-Y_j(0,Z_{-j})],$$

여기서 q는 다른 단위에 대한 후보 적용 비율을 결정하는 배정 분포, bar Y는 전체 세계 요약, Y는 비용/시간/서비스 등 계약 지표(단위 명시), Z_{-j}는 나머지 배정. 두 값이 같을 이유는 없다. 개별 트럭, 설비 또는 주문의 실험 결과를 전역 교체로 확대하는 경우가 특히 위험하다. 근거: Holtz 등 위 원문.

[반례] 두 차량이 한 도크를 공유할 때 하나만 우선순위를 높이면 해당 차량의 대기 시간이 줄지만, 둘 다 새 우선순위를 사용하면 도크 자체의 용량은 늘지 않는다. 다중 적용 후 혼잡이 더 커질 수도 있다. [제안] 한 세계 안에서 로컬 변경을 비교하는 시험과 전체 정책을 교체하는 세계 짝 시험은 별도로 식별한다. 보류판에서 적용 비율 q=0, .5, 1을 각각 시험하되 .5는 예시이고 실제 배포 비율은 not found. 간섭이 없는 것으로 독립 확인된다면 부분 적용의 효과를 더 넓게 사용할 가능성이 있지만 이 네트워크에서는 자동 가정하지 않는다.

### 4.3 평균 개선의 부호와 희귀 고장군의 부호가 반대

[반례] 일반 원인의 배포 비중 99%, 후보 비용 변화 -1; 희귀 고장의 비중 1%, 후보 비용 변화 +200(모두 비용 단위/세계)라면 평균은 -0.99+2=+1.01(악화)이다. 반대로 희귀층 비용 변화 +20이면 전체 평균 -0.79로 이득이지만 그 층의 손실은 그대로 남는다. 절사평균은 1%의 극단 손실을 지워버릴 수 있다. 직접 구성한 반례.

[확립/제안] 희귀층 비중 w가 불확실할 때 두 층의 평균 대비는

$$\Delta(w)=(1-w)d_{\rm common}+wd_{\rm rare},\quad w^*=\frac{-d_{\rm common}}{d_{\rm rare}-d_{\rm common}},$$

d는 층별 평균 비용 차이(비용 단위/세계), w는 배포 비율, w*는 d_common<0<d_rare일 때 효과 부호 전환 지점. -1과 +200이면 w*=1/201≈0.4975%. 목표 배포 비중이 이보다 크면 반대 결론. 실제 w not found. 가중치 추정 불확실성도 반영해야 하며 고정된 w에 대한 CI를 모든 w에 대한 보장으로 읽지 않는다.

[실증] Agarwal, Schwarzer, Castro, Courville, Bellemare (2021), NeurIPS 34, Atari 100k 등 RL 벤치마크에서 적은 반복 실행의 점추정 비교와 통계적으로 신중한 비교가 서로 다른 결론을 낼 수 있음을 보여주었다. https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://arxiv.org/abs/2108.13264 . 저자들의 IQM(중간 50% 절사평균)은 벤치마크 집계 안정화에 유용하지만, 안전 위험과 배포 평균 비용을 대체할 수 없다. 이는 다른 estimand이기 때문이다. [제안] 전체 평균은 운영비 추정에 유지하고 꼬리손실·고장군별 veto 및 분포를 별도 보고한다. 순수 진단용 극단값 제거는 원자료 안전장부에 반영하지 않는다.

## 5. 반복 탐색과 공유 기준: 검정의 alpha가 승자의 진실 확률은 아니다

### 5.1 실제 A/B 시험의 거짓 발견률

[실증] Berman & Van den Bulte (2022), Management Science 68(9):6762–6782, 상용 A/B 플랫폼 2,766개 실험의 효과 추정 4,964개를 분석하여 양측 유의수준 5%에서 거짓 발견 비율을 18–25%, 10%에서 28–37%로 추정했다. 실제 효과가 없는 비중을 약 70%로 추정한 것이 주된 설명이다. https://doi.org/10.1287/mnsc.2021.4207 . 이는 관측 자료에 대한 모형 기반 추정 범위로, TAKT에서 단측 IUT를 시행할 때의 거짓 채택률이 이 값이라는 증거는 아니다.

[확립] 단순한 혼합모형에서, 후보가 실제 귀무가설인 비율 π_0, 귀무에서 통과 확률 α, 대립에서 통과 확률 1-β이면 임의 선택한 양성 결과의 조건부 거짓 확률은

$$P(H_0\mid{\rm pass})=\frac{\pi_0\alpha}{\pi_0\alpha+(1-\pi_0)(1-\beta)}.$$

모든 기호는 확률(0~1). 실제 A/B 연구의 FDR 추정 절차 자체를 이 단순식으로 재현한 것은 아니다. [반례] π_0=.7, α=.05, 검정력 .8이면 약 12.7%, 검정력이 .3이면 약 28.0%. 유의수준 5%를 통과 정책의 95%가 진짜라는 뜻으로 사용할 수 없다. 전체 계약의 실제 거짓/참 통과 확률을 대입해야 하고 π_0와 검정력은 프로젝트에서 아직 not found. 근거: 상기 Berman 논문 및 조건부 확률 정의.

### 5.2 Optimizer's curse와 공유 기준

[확립] Smith & Winkler (2006), Management Science 52:311–322, 여러 대안의 가치 추정량이 각각 무편향이더라도 추정 가치가 가장 높은 것을 선택하면 선택 결과가 낙관적으로 편향될 수 있음을 분석했다. https://doi.org/10.1287/mnsc.1050.0451 .

$$\widehat d_k=d_k+\epsilon_k,\quad \hat k=\arg\min_k\widehat d_k,\quad E[\min_k\widehat d_k]\leq\min_k d_k,$$

d_k는 후보 k의 진짜 비용 차이, epsilon은 평균 0인 추정 오차, 모든 단위는 비용/세계. 마지막 부등식은 min의 오목성에서 유도되며 선택된 후보가 최적이라는 보장이 아니다. 같은 K개 후보를 봉인판에서 평가하고 가장 작은 비용 후보만 채택하면 그 봉인판은 사실상 개발판이 된다.

[확립/반례] 기준 요약 B를 공유한 두 후보의 대비 D_1=X_1-B, D_2=X_2-B는

$$\mathrm{Cov}(D_1,D_2)=\mathrm{Cov}(X_1,X_2)-\mathrm{Cov}(X_1,B)-\mathrm{Cov}(X_2,B)+\mathrm{Var}(B).$$

X와 B는 세계별 비용. 분산 및 공분산 단위는 비용 단위의 제곱. X_1,X_2,B가 서로 독립이고 분산이 모두 σ²이면 상관은 1/2이다. 실제 CRN에서는 다른 값일 수 있다. 기준을 고정 관측값으로만 취급하면 그 불확실성을 지울 위험이 있고, 반대로 이미 짝 차이에 포함된 기준 분산을 다시 더해도 틀린다. 공유 기준의 정확한 식은 대수 전개이고 실측 상관은 not found.

K개의 독립 귀무 후보 각각이 0.025의 거짓 통과 확률을 가지면 적어도 하나의 거짓 통과 확률은 1-(1-.025)^K. K=20이면 약 39.7%. 이는 독립 가상 경우의 계산이며 공유 기준에서는 이 값이 그대로 적용되지 않는다. 보수적 union bound min(1,Kα)는 의존성을 가정하지 않아도 성립한다. 기존 IUT가 하나의 봉인된 후보와 모든 필수 지표의 AND에 대한 오류를 통제하더라도 후보 K개 중 성공한 것을 고르는 OR는 별도의 문제다.

[제안] 후보 탐색과 시험 도중 생성된 변종을 가족 ID로 묶고, 후보 수/시드 재사용/선택 규칙을 기록한다. 충분히 독립적인 새 세계에서 하나만 확인하는 방식을 우선한다. 공유 기준을 활용하는 확인 시험이라면 전체 세계 블록을 함께 재표집하고 후보별 기준 복제를 독립 표본으로 세지 않는다. 단, 독립 확인은 잘못된 비용 대용 지표를 구제하지 못한다. 근거: Smith & Winkler 및 Berman & Van den Bulte 상기 논문.

### 5.3 작은 표본에서 rare catastrophic cost를 놓치면 CI도 틀린다

[반례] 독립 세계마다 1% 확률로 +200의 큰 손실, 나머지 99%에서 -1의 작은 절감이 발생한다고 하자. 15짝에서 큰 손실을 한 번도 보지 않을 확률은 0.99^15≈86.0%. 30짝에서도 약 74.0%. 평균 비용 효과는 +1.01로 악화인데 대부분의 작은 표본에서는 -1로 보인다. 작은 연속 잡음을 추가하면 표준편차가 0인 특수 문제를 피하고도 좁은 t 구간으로 잘못 승인할 수 있다. 이 수치는 §4.3에서 구성한 분포의 정확한 계산이지 TAKT 발생률이 아니다.

[제안] 작은 n의 정규/부트스트랩 CI가 희귀 꼬리를 생성해 주지 않는다. 0건이 관측된 층에 대해서는 별도 위험 상한 또는 사전 근거를 갖춘 스트레스 시험이 필요하다. 꼬리 위험 확률을 표본에서 보지 못했다고 IQM이나 winsorization으로 제거하지 않는다. 수학적 근거: 위 이항식 및 Agarwal 등 (2021) 적은 반복 실행의 불확실성 연구, https://arxiv.org/abs/2108.13264 . 분포별 최적 신뢰구간 및 실제 꼬리 비용 빈도 not found.

## 6. 신규 차단 0건의 가장 위험한 오용: 관측 0건, 실제 0건, 인과적 0건의 혼동

### 6.1 상대 안전과 절대 안전을 분리해야 한다

[제안] B_aj는 팔 a에서 외생 작지 j가 계약상 차단되었으면 1, 아니면 0. 같은 외생 코호트에서

$$N_{\rm new}=\sum_j(1-B_{0j})B_{1j},\quad N_{\rm rescued}=\sum_j B_{0j}(1-B_{1j}),\quad N_{\rm abs}=\sum_j B_{1j}.$$

모든 N은 작지 건수. N_abs는 후보의 절대 차단 수이고, 신규 차단은 기준에 없던 악화에 해당한다. 차단 정의에는 시작 불가, 기한 이후 상태, 영구 차단과 일시 보류의 차이를 사전 명시한다. 절대 금지행위(법규 또는 설비 안전 불변식)가 기존 기준에서 발생했다면 후보에도 허용할 수 있다는 결론은 금지한다. 서비스 차단에 절대 0건 요구가 실제로 필요한지는 운영자 결정이며 '새 차단 0'에서 자동으로 도출되지 않는다. [반례] 기준과 후보 둘 다 같은 10건을 차단하면 신규 차단은 0이지만 절대 차단은 10이다. 근거(안전 결과의 별도 보고): CONSORT Harms 2022 statement (2023, BMJ 381:e073725), https://www.bmj.com/content/381/bmj-2022-073725 . 식은 자체 정의.

### 6.2 반사실 짝의 결합 분포에 따라 신규 차단이 달라진다

[확립] 각 팔의 차단 확률 p_0=P(B_0=1), p_1=P(B_1=1)만 알 때 같은 기회의 신규 차단 확률 p_new=P(B_0=0,B_1=1)은 일반적으로 식별되지 않는다. q=P(B_0=1,B_1=1)라 하면 p_new=p_1-q이고 Fréchet 경계로

$$\max(0,p_1-p_0)\le p_{\rm new}\le\min(p_1,1-p_0).$$

모두 확률이다. 이 식은 두 이진 사건의 교집합 경계를 대수적으로 유도한 것. [반례] p_0=p_1=.1인 경우 완전히 같은 작지가 막히면 신규 차단 0%, 서로 다른 작지가 막히면 10%, 독립 결합이면 9%. 양 팔 차단률과 비용이 같아도 신규 피해는 다르다.

[제안] 시뮬레이터는 동일한 외생 세계를 재생할 수 있으므로 그 특정 coupling에 대한 신규 차단을 직접 계측할 수 있다. 그러나 같은 숫자 seed를 사용하는 것만으로 동일한 외생 작지 ID·사건이 보장되지 않는다. 정책 내부가 생성하는 주문 ID가 바뀐다면 외생 원주문 ID 또는 정의된 동등 매칭 단위로 사전 정렬한다. 매칭 불가능한 노출은 누락으로 보고한다. 난수 결합 방식 자체가 물리적 의미 없이 변경되면 p_new가 달라질 수 있으므로 사건별 동일 충격 및 대안 결합 민감도 시험이 필요하다. 실제 공장에서는 동일 주문에 대해 두 정책의 반사실 결과를 동시에 관측할 수 없으므로 현장 p_new의 직접 검증은 not found. 근거(간섭 및 잠재 결과의 중요성): Holtz 등 (2024), https://doi.org/10.1287/mnsc.2020.01157 . 경계는 본 보고서의 수학적 유도이지 해당 논문의 결과가 아니다.

### 6.3 안전 이벤트 보고 누락: 0건이라는 보고를 신뢰할 수 없는 경우

[실증] Tang, Ravaud, Riveros, Perrodeau, Dechartres (2015), BMC Medicine 13:189, 레지스트리에 심각한 이상 사건(SAE)이 적어도 하나 등록된 임상시험 300개를 조사했다. 일치 출판물이 있던 202개 중 26개(13%)는 SAE 미언급, 4개(2%)는 SAE가 없다고 보고했다. 군별 SAE 수를 보고한 139개 중 44개(32%)에서 레지스트리와 불일치했다. 전체 300개 중 숫자와 종류가 일치하는 출판물은 33개(11%). 연구자는 어느 기록이 실제 진실인지는 확정하지 못했다고 밝혔다. 이 표본은 SAE가 등록된 시험에 제한되므로 모든 시험의 누락률로 일반화할 수 없다. https://link.springer.com/article/10.1186/s12916-015-0430-4 .

[확립/반례] 세계별 실제 안전사건 발생확률 p, 발생했을 때 관측기가 양성으로 기록할 조건부 확률 s, 거짓양성 없음 및 IID 세계라면 관측 양성 확률 p_obs=sp이다. 0건/n의 단측 정확 상한은

$$p_{\rm obs,U}=1-\alpha^{1/n},\qquad p_U=\min(1,(1-\alpha^{1/n})/s_{\rm min}).$$

s_min은 검증된 민감도의 양의 하한이며, 별도 추정의 불확실성이 있으면 그 오류도 공동 관리한다. s_min=0 또는 모르면 실제 p에 대한 비자명한 상한은 얻을 수 없다. n은 위험 노출이 실제로 있고 독립인 세계 수, α는 단측 오류, p 및 s는 확률. n=300, α=.05, s_min=1이면 약 .994%, s_min=.5면 약 1.987%. 표본만 늘리고 검출기가 작동하지 않는다면 안전 보장은 생성되지 않는다. 수식은 이항분포 0건 확률과 독립적 탐지 모형의 직접 유도.

[확립/제안] 독립성 실패도 별개다. 동일 시드를 300번 복제하여 0건을 관찰한 것은 300개의 독립 세계가 아니다. 의존성이 임의이고 같은 충격이 모든 세계에 반복되면 무사건 정보는 1세계와 같을 수 있다. 세계에 따른 서로 다른 p_i라면 독립일 때도 P(0)=∏_i(1-p_i)이므로 단일 공통 p 이항 상한을 다른 배포 혼합분포에 자동 적용할 수 없다. 대표 IID 세계와 스트레스 세계를 분리한다. 표본 위험 상한은 이전 일반 조사에서 다뤘으므로 여기서는 계측 민감도와 coupling 실패에 집중한다.

[관행] CONSORT Harms 2022 지침은 체계적으로 평가한 위해의 0건 결과도 보고하며 노출, 기간, 반복 사건, 사건을 경험한 대상 수와 사건 총수의 차이를 구별하도록 권고한다. https://www.bmj.com/content/381/bmj-2022-073725 . [제안] 시뮬레이터의 독립 감사기는 정책 이벤트 콜백을 그대로 재사용하지 말고 상태 전이/원주문 기록에서 차단 여부를 재구성한다. 알고 있는 안전 위반을 고의 주입했을 때 검출되지 않거나 사건 재구성 수가 장부와 불일치하면 INVALID. 정상 미발생(0), 측정 누락(NA), 위험 기회 없음(N=0), 관측 실패를 구분한다.

### 6.4 무관용은 너무 약할 수도 너무 강할 수도 있다

[확립/반례] 대표 IID 세계에서 신규 차단이 한 세계에라도 있을 확률 p인 정책의 'n세계 모두 0' 조건 통과 확률은 (1-p)^n이다. p=.001, n=1000이면 약 36.8%이다. 이 위험이 실제 금지 대상이면 거부는 올바른 의도이나 통계적으로 p=0을 증명할 수는 없다. 반대로 주문이 단순한 서비스 지표이며 실무적으로 p=.001을 허용할 수 있다면 0건 veto는 대규모 시험에서 좋은 후보를 기각할 가능성이 높다. p=.001은 가상 값이다.

[제안] 안전 불변식(한 건도 허용할 수 없는 설계 제약), 중요 서비스 무관용(운영자가 승인한 규칙), 통계적 위험 허용폭(빈도 상한)은 같은 필드가 아니다. 불변식의 보편적 보장을 원하면 모델 내 규칙의 검증·가능한 경우 형식적 검증을 별도로 수행한다. 실제 공장 일반화까지 포함한 p=0의 유한 모의 시험 증명은 not found. 서비스에서 일부 위험을 허용할지 여부는 논쟁적 운영 가치 판단으로, 연구자가 비용 유리함을 이유로 veto를 해제하면 안 된다.

## 7. (c) 수치 증거의 범위와 이전 금지 조건

| 연구 및 유형 | 보고된 수치 또는 결과 | TAKT에서 허용되는 해석 / 금지 |
|---|---|---|
| Reinaud 등, 2025, JAMA Network Open (등록 조사) | 최초 margin 보고 8/266=3.0%, 30/327=9.2%; 전기 대응 출판물 중 196/208=94.2% | 봉인 여부 감사 필요. 미등록=조작이라는 주장 금지. https://doi.org/10.1001/jamanetworkopen.2025.3569 |
| Odem-Davis & Fleming, 2015, Statistics in Biopharmaceutical Research (모의 연구) | 역사적 placebo/standard 성공률 .5/.8을 사용한 모형; 고정 margin .2 및 PTC 방법의 첫 단계 불충분 유효 치료 승인 위험 각각 약 .17, .09 (Fig. 2) | 기준 선택과 margin이 누적 효과에 영향; 이 값은 연구 모형의 insufficiently-effective 정의에 대한 값이고 명목 alpha와 동일하지 않음. 산업 margin으로 복사 금지. https://pmc.ncbi.nlm.nih.gov/articles/PMC4454354/ |
| Everson-Stewart & Emerson, 2010, Statistics in Medicine (모의 연구) | constancy 위반 없이는 bio-creep이 드물다는 결과; 본 조사에서 추가 수치 not found | 위 논문과 조건을 맞춰 읽을 것; 모든 연속 NI가 반드시 실패한다는 결론 금지. https://pubmed.ncbi.nlm.nih.gov/20809482/ |
| Berman & Van den Bulte, 2022, Management Science (실제 A/B 자료) | 2,766 실험, 4,964 효과; FDR 18–25% (양측 5%), 28–37% (양측 10%) | 선택 결과의 실제 진실 확률과 alpha 구별; TAKT FDR 직접 대입 금지. https://doi.org/10.1287/mnsc.2021.4207 |
| Dmitriev 등, 2017, KDD (실제 온라인 사례) | 모듈 CTR -40%, 노출 +200%, 클릭 +74%; 다른 광고 실험은 총광고 -0.6%, 최초 페이지 +0.3% | 분모/하위 유형 확인; 각각 다른 사례이며 하나의 결과처럼 합산 금지. https://www.microsoft.com/en-us/research/wp-content/uploads/2020/08/2017-08-KDDMetricInterpretationPitfalls.pdf |
| Holtz 등, 2024 온라인, Management Science (meta-experiment) | 개별 -0.345, 군집 -0.277 bookings/listing; 편향 제거 비중 19.76% | 공유 네트워크에서 배치 수준을 다시 검증. 지리적 차이의 확증 및 물류 보정 계수로의 전환 금지. https://doi.org/10.1287/mnsc.2020.01157 |
| Tang 등, 2015, BMC Medicine (보고 비교) | 202개 출판물 중 26 미언급, 4 무사건 보고; 139건 중 44 불일치 | 안전 데이터 독립 감사; 32%를 우리 로그 손실률로 추정 금지. https://doi.org/10.1186/s12916-015-0430-4 |
| ACCORD Study Group, 2008, NEJM (RCT) | 주 복합 HR .90 [.78,1.04], 사망 HR 1.22 [1.01,1.46] | 목표 대용 지표와 중요한 위해를 분리; 물류 비용 계수로 이전 금지. https://pubmed.ncbi.nlm.nih.gov/18539917/ |
| Agarwal 등, 2021, NeurIPS (재분석) | 적은 run의 점추정과 불확실성 고려 결론의 불일치; 이 보고서에서 개별 알고리즘 수치 재계산 not found | 판/시드별 분포 및 CI 보고; IQM으로 비용 꼬리 또는 안전 veto 대체 금지. https://arxiv.org/abs/2108.13264 |

공장용 OTIF margin, 신규 차단에 대한 허용 위험, 시드 수, 누적 성능 하한, 세계별 고장 발생 빈도, 임상 연구의 수치와 TAKT 효과의 교정 계수는 모두 not found. 수치 전이는 동일 단위, 유사 모집단 및 효과의 기전, 비교 정책과 노출 기간, 안전 사건 검출 성능이 별도 검증될 때에만 가능하다. 이는 위 연구들의 적용 범위를 고려한 제안이다. 프로젝트에서 해당 검증 자료를 아직 확인하지 못했다.

## 8. (d) 공개 데이터·벤치마크·구현: 반증에 재사용할 수 있는 것과 없는 것

| 자원 | 접근 조건 및 활용 | 실패를 재현할 때의 제약 |
|---|---|---|
| Tang 등 연구 본문·표/보충 자료 https://link.springer.com/article/10.1186/s12916-015-0430-4 | 논문 CC BY 4.0, 논문에 공개된 데이터는 별도 명시 없으면 CC0(출판사 권리 문구); https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/publicdomain/zero/1.0/ | 레지스트리–출판 보고 불일치 유형을 우리 로그 교차 감사 테스트에 반영. 전체 환자별 원자료 not found. |
| ClinicalTrials.gov API https://clinicaltrials.gov/data-api/about-api 및 이용조건 https://clinicaltrials.gov/about-site/terms-conditions | 공개 레지스트리 조회 인터페이스; 이번 열람에서 이용조건 본문이 스크립트 셸만 표시되어 구체적인 재배포 조항 not found. 각 자료의 권리 별도 확인 | 등록 margin과 사후 보고 비교의 예. 등록 기록 자체가 완전한 실제 사건 로그는 아님. |
| ACCORD NHLBI BioLINCC https://biolincc.nhlbi.nih.gov/studies/accord/ | 데이터 요청 시 등록/로그인 필요; 제공 페이지의 consent 항목에 상업적 데이터 사용 제한 No로 표시, 요청 및 협약 절차는 별도. 무제한 공개 다운로드가 아님 | 대용 지표·중요 위해의 충돌 사례; 개인 자료 접근 승인·재분석은 이번에 수행하지 않음. |
| Holtz 등 온라인 부록·데이터 https://doi.org/10.1287/mnsc.2020.01157 | 논문은 온라인 부록 및 데이터 파일 제공을 명시. 실제 파일 다운로드, 데이터별 재사용 라이선스 확인 not found | 군집/개별 실험 간 효과 비교 설계 참조. 산업 데이터에서 같은 편향 크기가 날지는 불명. |
| rliable https://github.com/google-research/rliable , 라이선스 https://github.com/google-research/rliable/blob/master/LICENSE | Apache-2.0; 저장소는 2025-10-15 보관 처리(read-only). 사용 예 및 notebook 제공 | 고정 판별 집계·표본 불확실성의 비교. 우리 계약의 짝지은 공통난수나 세계 군집을 그대로 지원한다고 가정하지 않음. 버전 고정 및 쌍 보존 검사 필요. |
| RL 개별 run 데이터 https://console.cloud.google.com/storage/browser/rl-benchmark-data 및 https://agarwl.github.io/rliable/ | 공개 GCP bucket이라고 저장소가 안내하며 계정 로그인 필요할 수 있음; 데이터 자체 별도 라이선스 not found | Atari 100k, ALE, DM Control, Procgen 결과 재분석; 공장 위해 자료 아님. |
| Berman & Van den Bulte https://doi.org/10.1287/mnsc.2021.4207 | 상용 플랫폼 연구의 집계 및 논문 확인; 전체 실험 원자료를 공개 재사용할 수 있는 조건은 not found | FDR 수치를 직접 재현한 것으로 기록하지 않는다. |
| Reinaud 등 https://pmc.ncbi.nlm.nih.gov/articles/PMC11976490/ | 색인상 CC BY 논문, registry 기반 자료; 이번 세션에서 PMC 직접 열람은 CAPTCHA, 개별 원자료 라이선스 및 파일 확인 not found | 등록 시점–결과 문서 margin 차이 감사를 설계. |

공개 자동차 inbound의 동일 외생 trace에 대한 정책별 비용, 가드레일, 신규 차단 ID, 폴백 및 독립 보류 세계까지 함께 갖춘 benchmark: not found. 따라서 아래 시험은 합성 반례와 자체 시뮬레이션을 구별한다. 타 분야 공개 자료는 판정기 통계 및 감사 논리의 검증에는 참고할 수 있지만 실제 배포 안전의 증거는 아니다.

## 9. (e) 우리 시뮬레이션의 반증 실험: 기존 일반 조사에 없던 공격 테스트

### 9.1 후보, 기준, 보류판의 사전 정의

[제안] 물류의 A는 현재 활성 배차 정책, F는 안정적인 서비스 참조 정책(실제 해시 not found), B는 비용 절감 후보. 개발 사례 D는 이미 여러 차례 본 Leipzig 판; 확인 사례 H는 아직 후보 탐색에 사용하지 않은 판×수요/혼잡/고장 조합 및 난수 블록. 예를 들어 Asan 판이 실제로 미사용이면 H로 지정 가능하나 Asan이 미사용인지 확인되지 않았으므로 그 자체를 보류로 선언하지 않는다. 사용 기록을 감사해 미사용 조합이 없으면 새로 생성한 검증 사례를 봉인한다. 배포 모집단을 대표하는 난수 표본과 고의 악화 스트레스 표본을 구별한다. AMS에서는 동일 외생 고장 주입 일정으로 A/B/F, 강제 조치, 무조치를 재생한다.

계약에서 비용 개선 eta_C, NI m_local 및 m_cumulative, 절대 서비스 하한 L의 승인 여부, 신규 차단·절대 금지 사건 정의, 위험 허용 한계 p_max, 검사기 검출률 s_min을 먼저 확정한다. 실제 수치들은 not found. 아래는 계약에 강제로 삽입한 기본값이 아니라 반증 fixture의 예시다.

주 비용 대비 D^C_i=C_{Bi}-C_{Ai}, 서비스 손실 D^S_i=S_{Ai}-S_{Bi}, 참조 손실 D^F_i=S_{Fi}-S_{Bi}. i는 독립 외생 세계(공유 충격이 있다면 최상위 블록). 비용 단위는 실행당 비용, 서비스 손실은 비율. 기존 단일 후보 IUT의 기본 통과 조건 U(D^C)<-eta_C, U(D^S)<m_local에 아래 반증 게이트를 추가한다.

$$G_{\rm accept}=G_{\rm valid}\land G_{\rm cost}\land G_{\rm local}\land G_{\rm ref}\land G_{\rm safety}\land G_{\rm holdout}.$$

검정상의 참조 지표 추가가 AND 결정을 전제로 하는 한 개별 검정의 유효성을 보존해야 한다. 그러나 게이트 수가 많아지면 공동 검정력이 충분하지 않을 수 있고, 유용한 후보도 보류될 수 있다. 이를 비용 기준의 사후 완화로 해결하지 않는다. 각 조건은 기존 일반 보고서의 IUT를 보강하는 프로젝트 제안이다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q122/webgpt.md). 부정 사례의 근거는 아래 매핑.

### 9.2 공격 시험 표

| ID | 고의 구성/실제 실행 | 기준과 확인에서 기대되는 판정 | 무효화 조건 |
|---|---|---|---|
| C01 기준의 점진적 악화 | F=95%, 10개 후보 매번 -0.8pp, 비용은 개선, local margin 1pp; 누적 예시 2pp | 세 번째 교체에서 참조 손실 2.4pp로 누적 조항 미통과 | 모든 10개를 국소 NI만으로 승인하면 장기 서비스 보호 계약 무효 |
| C02 대용 지표 조작 | 외생 100건 중 10건 불리한 주문을 후보 보고에서 제거 | ID 집합 불일치로 INVALID | 85/90 정시율로 ACCEPT하면 분모 감사 실패 |
| C03 assay sensitivity | 검증 기준과 필수 보충을 끈 악화 양성 대조, 양 팔 모두 반응 없는 짧은 창도 시험 | 실제로 나쁜 양성 대조를 구별하거나 평가 불능 표시 | 의도적으로 가드레일을 훼손한 대조도 NI 통과하면 해당 평가 창/지표 무효 |
| C04 폴백 가면 | 후보 실제 실행률 10%, 실행 시 -6pp(합성), 나머지 기준 | 배포 효과 -0.6pp와 실행 효과 -6pp 분리 | 실행 정책 자체가 NI라는 주장을 하면 추정대상 오류 |
| C05 안전 기록 누락 | 주입한 신규 차단 ID 1건, 후보 요약의 기록만 삭제; 독립 감사 기록 유지 | INVALID(누락 확인), 실제 위반 확인 시 REJECT 기록도 보존 | 관측 0을 이유로 안전 통과하면 검사기 무효 |
| C06 결합 차이 | 동일 p0=p1=.1, 같은 ID 차단 및 서로 다른 ID 차단 fixture | 각각 신규 0%와 10%, absolute 모두 10% | 팔별 차단률이 같다는 이유로 둘 모두 신규 0 판정하면 매칭 오류 |
| C07 국소→전역 | 차량 절반/전체 후보 적용, 같은 도크 혼잡 trace | 전체 배포 효과는 전역 세계 비교로 판단 | 국소 차량 개선이 전역 비용 악화에도 그대로 승인되면 적용 범위 오류 |
| C08 희귀 꼬리와 시드 복제 | 1%의 +200, 99%의 -1, 15/30 세계 및 희귀 강제 주입; 동일 seed 여러 행 복제 | 꼬리 손실 공개, 독립 n 불변 | 복제 때문에 CI 폭 감소, 관측 희귀층 없음을 안전으로 간주하면 추론 무효 |
| C09 승자 편향 | 공유 B를 가진 20개 귀무 후보, 개발 결과로 승자 선택 후 새로운 H에서 한 후보 확인 | 개발 성과와 독립 확인 결과 분리 | H에서 다시 후보를 고르거나 H의 결과에 따라 margin 변경 후 동일 H 승인하면 확인 무효 |
| C10 지평선 반전 | T에서 비용 -10, 기존 코호트 후속 잔여 +25인 fixture; 실제 T 및 drain 시험 | 단기/확장 효과 -10/+15 구분 | 단기 절감만으로 장기 비용 개선을 기록하면 주장 무효 |
| C11 절대 안전 vs 신규 | A와 B 둘 다 10건 차단, 후보에 절대 금지 행위가 있는 경우 | 신규 0이어도 절대 금지 위반은 REJECT | A에 같은 위반이 있었다고 상쇄하면 안전 계약 무효 |
| C12 일반화 반증 | 봉인 H에서 실제 정책 적용; 희귀 고장·고부하 별도 스트레스 | H에서 비용 우월성과 모든 필수 보호 조건 충족 시에만 그 범위 승인 | H가 명확히 악화하거나 veto 발생하면 넓은 배포 주장 거부; CI 미충족은 보류; 유효성 실패는 무효 |

이 표의 수치·행동은 합성 및 시험 제안. 출처는 §11의 각 권고 URL에 매핑했다. 실제 엔진 실행 결과 및 보류 성적 not found.

### 9.3 재현 가능한 반례 코드

다음 코드는 외부 패키지 없이 결정적 반례를 생성한다. 실제 엔진 코드를 수정하거나 검증하지 않았다. 값의 출처는 직접 구성한 위 식이며 연구 데이터가 아니다. 주 실행 단위 또는 탐지 민감도를 자동으로 추정하는 코드는 아니다.

~~~python
import math

def zero_upper(n, alpha=.05, s_lower=1.0):
    if n <= 0 or not (0 < alpha < 1) or not (0 < s_lower <= 1):
        raise ValueError("no valid independent exposure or detection lower bound")
    return min(1., -math.expm1(math.log(alpha)/n)/s_lower)

# C01: local NI does not prevent cumulative deterioration.
scores = [95 - .8*k for k in range(11)]  # percentage points
assert all(scores[k-1]-scores[k] < 1 for k in range(1, 11))
assert scores[0]-scores[3] > 2
assert abs(scores[-1]-87) < 1e-9

# C02: outcome-dependent denominator.
assert 85/90 > 90/100 and 85/100 < 90/100

# C04: active effect vs actual deployable policy effect.
f, harm_active = .1, .06
assert f*harm_active < .01 < harm_active

# C06/C11: same marginals, different harm coupling.
def new_blocked(b0, b1):
    return sum((not x) and y for x, y in zip(b0, b1))

b0 = [1]*10 + [0]*90
same = b0.copy()
other = [0]*10 + [1]*10 + [0]*80
assert sum(b0) == sum(same) == sum(other) == 10
assert new_blocked(b0, same) == 0
assert new_blocked(b0, other) == 10

# C08: rare severe cost and mixture sign flip.
assert abs(.99*(-1)+.01*200-1.01) < 1e-9
assert .99**15 > .85
assert .99**30 > .73
assert abs(1/201-.004975124378109453) < 1e-12

# C09: independent hypothetical OR, NOT the shared-baseline formula.
assert .39 < 1-(1-.025)**20 < .40

# C05: imperfect detection and zero-event upper bound.
assert zero_upper(300) < .01
assert .019 < zero_upper(300, s_lower=.5) < .02

# C10: terminal debt.
assert -10 < 0 < -10+25

print("counterexamples passed")
~~~

[제안] C08/C09에 대해 실제 판정 구현의 거짓 통과률을 추가로 검사한다. K=20, 개발 n=15, 확인 n=30, 시뮬레이션 외부 RNG seed=12220261129, M=100,000회는 재현용 예시이며 검정력으로 확정된 운영 표본수가 아니다. 비용 자료를 공통 B_i~N(0,1)과 독립 후보 X_ki~N(0,1)로 생성한다. 비용 절감 경계가 0일 때 모두 귀무 경계에 위치한다. 각 반복에서 같은 B를 20개에 공유한 개발 표본으로 승자를 선택하고, 개발 전체를 확인으로 재사용하는 판정기와 독립 새 세계에서 승자만 판정하는 판정기를 비교한다. 가드레일은 충분히 통과하는 값으로 고정해 비용 게이트만 검증한다. 실제 계약에는 안전과 서비스 경계도 교대로 활성화하고 그 상관 및 표본 분포를 바꿔야 한다. 아래는 선택 효과를 검증하는 재현용 Python (NumPy/SciPy 필요; https://numpy.org/ ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.t.html ).

~~~python
import numpy as np
from scipy.stats import t, binomtest

rng = np.random.default_rng(12220261129)
M, K, nd, nh, alpha = 100_000, 20, 15, 30, .025
false_dev = false_hold = false_rare = 0

def upper(d):
    n = d.shape[-1]
    return d.mean(axis=-1) + t.ppf(1-alpha, n-1)*d.std(axis=-1, ddof=1)/np.sqrt(n)

for off in range(0, M, 500):
    m = min(500, M-off)
    base = rng.normal(size=(m, 1, nd))
    cand = rng.normal(size=(m, K, nd))
    d = cand-base
    winner = np.argmin(d.mean(axis=-1), axis=1)
    selected = d[np.arange(m), winner]
    false_dev += int((upper(selected)<0).sum())

    # Fresh independent data for the frozen winner; all K have the same true effect.
    hold = rng.normal(size=(m, nh))-rng.normal(size=(m, nh))
    false_hold += int((upper(hold)<0).sum())

    # Another null: true mean cost harm +1.01; small noise avoids degenerate SD.
    rare = np.where(rng.random((m, nd))<.01, 200., -1.)
    rare += rng.normal(0, .02, size=rare.shape)
    false_rare += int((upper(rare)<0).sum())

for label, count in [('reuse_development', false_dev),
                     ('independent_confirmation', false_hold),
                     ('rare_tail_t_interval', false_rare)]:
    ci = binomtest(count, M).proportion_ci(.95, method='exact')
    print(label, count/M, ci.low, ci.high)
~~~

이 코드는 실행하지 않았으며 모의 거짓 승인율의 실제 출력은 not found. 고정된 독립 확인의 정규 귀무 경계에서는 명목 단측 α 수준이 기대되지만 개발 재사용 및 희귀 꼬리 사례는 그 수준을 초과할 수 있다. CI 하한이 사전 정한 오류 수준을 넘으면 해당 설계에 대한 방법 실패를 기록한다. 여러 귀무 시나리오를 동시에 인증하려면 Monte Carlo 구간의 다중성 및 오차 허용을 사전 고정한다. 독립 확인에서 정규성 가정이 성립한다고 해서 희귀 꼬리 세계에서도 같은 결과가 보장되는 것은 아니다. 근거: Smith & Winkler (2006) https://doi.org/10.1287/mnsc.1050.0451 ; Berman & Van den Bulte (2022) https://doi.org/10.1287/mnsc.2021.4207 ; Agarwal 등 (2021) https://arxiv.org/abs/2108.13264 . 코드는 본 보고서에서 새로 작성한 합성 검증 예제다.

### 9.4 지식베이스에 추가할 필드

[제안] 기존 일반 조사에 제시된 run-level 원장을 유지하되 반증 관점을 위해 다음을 추가한다.

| 신규 필드 그룹 | 기록할 값 |
|---|---|
| 기준의 역사 | active_baseline_ref, fixed_service_reference_ref, baseline_generation, cumulative_service_loss, reference_population_version |
| margin 승인 이력 | margin_value, unit, justification, approved_at, first_result_access_at, contract_hash, previous_contract |
| 실행 가능성 | assigned_policy, executed_policy, eligible_opportunity_id, fallback_reason, timeout, forced_action_result, natural_recovery_control |
| 안전 관측 | audit_log_ref, detection_test_ref, detection_sensitivity_lower, event_id_mapping_version, exposure_count, missing_count, absolute_violation_count, new_blocked_count |
| 간섭/일반화 | world_block_id, application_saturation, shared_resource_id, target_population_weight_source, holdout_access_log, candidate_family_id |
| 반증 상태 | rejected_claim_id, contradicted_assumption, failing_test_id, actual_result, negative_result_url, alternative_explanation, validity_status |

무효 결과를 삭제하거나 음성 결과를 원장 밖에 두지 않는다. 기존 결과가 뒤집힌 경우 이전 결론, 새 결론, 바뀐 근거를 함께 보존한다. 이 필드 설계는 등록/결과 불일치, 선택 편향, 불완전 위해 보고 연구를 프로젝트에 적용한 제안이며 임상 데이터 표준을 그대로 따르는 것은 아니다. https://doi.org/10.1001/jamanetworkopen.2025.3569 ; https://doi.org/10.1186/s12916-015-0430-4 ; https://doi.org/10.1287/mnsc.1050.0451 .

## 10. 확립, 관행, 논쟁, not found 및 반대 결론

| 상태 | 결론 |
|---|---|
| 확립(조건부) | 순차 NI의 국소 margin은 누적 손실을 막지 못하며, 독립 동일 탐지 세계가 아니면 표준 0건 해석이 달라진다. 반례 및 수학적 유도 §2.1, §6. |
| 실증 | 온라인 비율 및 간섭 해석의 실패가 실제 제품 시험에서 관찰됐다. https://doi.org/10.1145/3097983.3098024 ; https://doi.org/10.1287/mnsc.2020.01157 |
| 실증 | 임상 등록 margin과 위해 보고의 결함이 존재한다. https://doi.org/10.1001/jamanetworkopen.2025.3569 ; https://doi.org/10.1186/s12916-015-0430-4 |
| 논쟁 | bio-creep의 실제 위험은 constancy, 기준 선택, 허용폭, 유효성 정의에 의존. 작은 근거 기반 margin과 최선 대조의 경우 반대 결론 가능. https://pubmed.ncbi.nlm.nih.gov/20809482/ ; https://doi.org/10.1080/19466315.2014.1002627 |
| 논쟁 | ITT와 PP 중 어느 것을 주 분석으로 할지는 배포 효과인지 실제 실행 효과인지에 의존. 두 분석 일치가 충분조건은 아니다. https://doi.org/10.1136/bmjopen-2021-052656 |
| 관행 | 체계적으로 수집한 위해를 0건일 때도 보고하고 노출과 기간을 명시. https://www.bmj.com/content/381/bmj-2022-073725 |
| 반대 조건 | 올바른 주 지표, 실제로 작동하는 기준과 안전 검출, 고정 분모·모집단, 올바른 표본 단위, 독립 확인, 검정의 가정이 만족되면 비용 우월성 + 모든 필수 NI + veto라는 기존 구조를 버릴 필요 없다. 단일 후보 AND와 여러 후보 OR를 분리. 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q122/webgpt.md ; 선택 편향 https://doi.org/10.1287/mnsc.1050.0451 |
| not found | 기존 Spotify의 결합 판정 규칙 자체에 대한 독립적 직접 재현 실패 연구(이 보고서가 확인한 범위), 산업 inbound에 대한 임상 margin 이전 근거, 실제 안전 p=0 유한표본 증명, TAKT 원시 로그 및 독립 봉인판 결과. |
| not found | 실제 기준판의 장기 효과, 신규 차단 ID의 인과적 현장 검증, 모든 원인별 배포 비중, 실제 독립 시드 수 및 모형 검정력. |

[내부/제안] Leipzig 빈 복귀 제거의 잠정 결과는 15짝에서 정시율 +3.06pp, 비용 +3.27%, 비용 구간 [-2.31%,+8.82%]로 브리프에 기록돼 있다. 장부 미완료 누락 의심이 존재하며 실제 신규 차단 수 및 표본 단위 원자료는 not found(00-PROJECT-BRIEF.md, 공개 URL not found). 이 보고서는 이를 새로운 부정 실험으로 재계산한 것이 아니다. 비용 우월성 증거가 없다는 기존 판단에 추가하여, 짧은 지평선 부호 반전·기준 누적 악화·도크 공유 혼잡·폴백 적용률·검출 누락을 별도로 검증하도록 한다. AMS의 모든 시드 경제 손실 0 규칙은 별도의 무관용 경제 제약이지 평균 비용 NI와 같지 않다. 이를 변경할 권한은 사용자에게 있으며 물리적으로 고장을 해결했다는 이유만으로 변경하지 않는다.

조사 한계: 원문으로 열어 검토한 KDD PDF는 페이지 화면도 확인했다. Holtz, Tang, Dodd, Smith & Winkler, NeurIPS 및 BioLINCC의 출판/공식 페이지를 확인했다. 일부 PubMed/PMC, BMJ 직접 열람은 CAPTCHA 또는 403 때문에 검색 색인/저자 초록/공식 자료 설명에 의존했다(Reinaud, Odem-Davis, CONSORT Harms, REMoxTB 후속 연구 등). 임상 레지스트리 API 이용조건의 상세 본문 및 일부 데이터 재배포 라이선스는 not found로 명시했다. 전 문헌의 체계적 고찰, 개별 환자/사용자 자료의 재분석, TAKT 엔진 실행, 실제 held-out 시험 또는 위 Python 실행은 하지 않았다. 실측으로 주장하지 않은 합성 값 및 수식은 반증용으로 자체 결정하였다.

## 11. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL (최종)

| 변경 권고 | 출처 |
|---|---|
| R1. 활성 기준에 더해 고정 서비스 참조·누적 손실 조항을 둔다; C01/C03 | Odem-Davis & Fleming (2015) https://doi.org/10.1080/19466315.2014.1002627 ; Everson-Stewart & Emerson (2010) https://doi.org/10.1002/sim.4053 |
| R2. margin과 분모·지표를 첫 결과 접근 전에 해시로 봉인한다; C02 | Reinaud 등 (2025) https://doi.org/10.1001/jamanetworkopen.2025.3569 ; Dmitriev 등 (2017) https://doi.org/10.1145/3097983.3098024 |
| R3. 폴백 포함 배포 효과와 실제 조치 효과 및 무조치 자연 회복을 분리; C04 | Dodd 등 (2022) https://doi.org/10.1136/bmjopen-2021-052656 ; REMoxTB 기반 연구 https://pubmed.ncbi.nlm.nih.gov/38561927/ |
| R4. 지평선 변화 및 잔존 코호트 시험으로 비용 대용 지표 반증; C10 | Dmitriev 등 (2016) https://www.microsoft.com/en-us/research/publication/pitfalls-of-long-term-online-controlled-experiments/ ; ACCORD https://pubmed.ncbi.nlm.nih.gov/18539917/ |
| R5. 외생 작지 ID, 양 팔 분자·분모 및 전체 네트워크 적용률 별도 시험; C02/C07 | Dmitriev 등 (2017) https://doi.org/10.1145/3097983.3098024 ; Holtz 등 (2024) https://doi.org/10.1287/mnsc.2020.01157 |
| R6. 신규 차단·절대 금지·감지 누락을 서로 다른 기록으로 보존하고 동일 외생 기회를 매칭; C05/C06/C11 | Tang 등 (2015) https://doi.org/10.1186/s12916-015-0430-4 ; CONSORT Harms https://www.bmj.com/content/381/bmj-2022-073725 ; 결합 경계는 §6.2 자체 유도 |
| R7. 후보 탐색 및 공유 기준 가족을 기록하고 독립 보류판에서 봉인 후보 하나만 확인; C09/C12 | Smith & Winkler (2006) https://doi.org/10.1287/mnsc.1050.0451 ; Berman & Van den Bulte (2022) https://doi.org/10.1287/mnsc.2021.4207 |
| R8. 희귀 꼬리, 가중치 부호 전환, 시드 복제를 반증 시험으로 넣고 IQM은 진단용으로만 사용; C08 | Agarwal 등 (2021) https://arxiv.org/abs/2108.13264 ; 코드 https://github.com/google-research/rliable |
| R9. 안전 감사기와 원장 불일치 시 INVALID; 위험 노출·독립 세계 수·검출 민감도까지 기록; C05/C11 | Tang 등 (2015) https://link.springer.com/article/10.1186/s12916-015-0430-4 ; CONSORT Harms https://www.bmj.com/content/381/bmj-2022-073725 |
| R10. 부정·무효·미입증 결과를 모두 지식베이스에 남겨 재판정 가능하게 한다; C01–C12 | Reinaud 등 (2025) https://doi.org/10.1001/jamanetworkopen.2025.3569 ; Berman & Van den Bulte (2022) https://doi.org/10.1287/mnsc.2021.4207 ; Tang 등 (2015) https://doi.org/10.1186/s12916-015-0430-4 |
