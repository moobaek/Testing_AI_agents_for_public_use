---
id: X036-webgpt-adjacent
question_id: X036
domain: factory-sim
source: webgpt-adjacent
title: 알람 폭주와 작업자의 처리 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #13 — AMS 탐지 건수보다 작업자가 제때 처리할 수 있는 중요 알람이 무엇인지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X036 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X036 — 정확한 이상 탐지기가 안전한 조치를 방해하는 시점: 의료·항공·원전·보안관제·IT 운영·운영과학에서 가져올 교훈

- 조사 기준일: 2026-11-28.
- 조사 범위: 2021~2026년의 인접 산업과 방법론을 중심으로, 현재도 유효한 오래된 법규·공개 벤치마크는 비교 기준으로만 사용했다. Deep Research는 사용하지 않았다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X036/webgpt.md (master, 읽은 blob SHA 8991de7b2bd719cc42295fe41afc5c5ef7638fee). ISA/HSE의 상세 수치, Little/M/M/1/M/G/1, OPC UA 상태, 공정산업의 실험, TEP/FCC/포장기 데이터, 기본 합성 시험 및 기준판 계약은 이미 다루었으므로 재서술하지 않고, 신규 비교 근거와 그에 따른 설계 변경에 집중한다.
- 내부 수치 출처: 과제문 및 01-FACTORY-SIM-BRIEF.md (2026-11-28, 잠정 내부 계측, 공개 URL 없음). 내부 집계는 출판된 연구 결과가 아니다.
- 근거 표기: [확립] 수학·공개 규정에서 성립하는 내용, [실증] 해당 연구의 관측·실험 결과, [관행] 실제 구현/기관 지침, [제안] 본 보고서의 TAKT 적용 명세·수학적 구성·시험 입력, [not found] 검색으로 확보하지 못한 항목. 외부 지침의 원문 URL을 문단 또는 표에 명시한다. 새 수식은 문헌의 식을 그대로 옮긴 것인지 본 보고서에서 구성한 것인지 구별한다.

## 0. 결론: 탐지율과 조치 가능 용량을 함께 설계하되, 안전 경보를 학습 모델에 맡겨 숨기지 말 것

이웃 분야가 보여주는 가장 중요한 사실은 **정확한 탐지, 유용한 알람, 적시의 유효 조치는 서로 다른 사건**이라는 것이다. 보안관제에서는 실제 탐지 규칙에 일치했지만 별도 조치가 불필요한 사건이 존재하고, 의료에서는 특정 경보의 소리를 구별해 응답을 개선하면서 다른 경보의 발화를 지연시켜 오히려 응답이 늦어진 사례가 관찰되었다. 2026년의 운영과학 연구는 분류 오류 대신 실제 대기 비용을 최적화하는 접근을 제시한다. 출처: Yang et al., USENIX Security 2024, https://www.usenix.org/conference/usenixsecurity24/presentation/yang-limin ; Hansen et al., Human Factors 2023(온라인 2021), https://pubmed.ncbi.nlm.nih.gov/34320859/ ; Singh, Gurvich & Van Mieghem, Operations Research 2026, https://doi.org/10.1287/opre.2024.0754 .

[제안] AMS에 추가할 결정은 다음 다섯 가지다.

1. 탐지기와 운영자 사이에 **대응 의무·담당자·마감·조치 비용을 포함하는 온라인 분류/배정 계층**을 설치한다. 원인 순위와 긴급도는 다른 축이다.
2. 일반 경보는 같은 대응 의무라는 증거가 있을 때만 즉시 만들어진 사건 카드에 덧붙인다. 데이터가 충분히 모일 때까지 기다리는 묶음 방식은 안전 경보에는 사용하지 않는다.
3. 위험 경보의 발화·노출·유효 대응 마감은 모델과 독립된 하드 제약으로 둔다. 나머지 작업에서만 용량·비용·대기시간을 최적화한다.
4. 사람이 하나의 가상 평균 서버라는 가정을 버리고 역할·기술·부재·다른 업무·선점 가능성·계산 슬롯을 구분한다. 사람마다 의사결정 정확도와 용량도 다르게 모델링하되, 실제 데이터를 확보하기 전까지 합성 파라미터임을 명시한다.
5. 우선순위가 동일한 비묶음 대조군과 비교한다. 경보 수가 줄었더라도 중요한 개별 의무가 사라지거나 조치가 늦으면 기각한다. 본 조사에서는 작은 동일 입력 합성 연쇄 4개를 실제로 계산해 이러한 음성 대조군이 실패하도록 확인했다. TAKT 실물 로그의 재생은 하지 못했다.

근거: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://prometheus.io/docs/alerting/latest/configuration/ ; https://arxiv.org/abs/2403.06906 ; https://doi.org/10.1287/opre.2024.0754 .

## 1. 경보를 바라보는 다른 산업의 의미 체계: 정확성보다 행동 가능성

### 1.1 항공·의료·IT의 용어 차이와 전이

| 항목 | 이웃 분야의 근거 | TAKT에서 추가할 해석 [제안] |
|---|---|---|
| Event (사건) | 보안관제의 정상 규칙 일치 사례도 분석 로그에 남는다. https://www.usenix.org/conference/usenixsecurity24/presentation/yang-limin | 센서 상태 전이는 원시 증거로 남기고, 작업 요청으로 자동 승격하지 않는다. |
| Alarm (알람) | HSE는 적시 평가/대응을 요구하는 상황의 전달을 중시한다. https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm | 실제 조치 또는 평가 의무와 연결된 알림. 조작 레버가 없어도 사람이 안전 여부를 평가해야 한다면 의무는 남는다. |
| Acknowledgment (확인) | 14 CFR §25.1322(c)(3)은 특정 주의환기 신호의 확인과 억제를 다룬다. https://www.govinfo.gov/content/pkg/CFR-2025-title14-vol1/xhtml/CFR-2025-title14-vol1-part25-subpartF-subjectgroup-id958.html | 확인 버튼, 소리 끄기, 화면 상태, 조치 완료, 위험 해소를 각각 기록한다. 버튼을 눌렀다고 조치가 완료된 것이 아니다. |
| Standing alarm (상존 경보) | HSE는 건수와 지속시간을 모니터링하도록 한다. https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm ; 의료 연구는 장비별 활성 지속시간과 발화 건수를 구분한다. https://www.jmir.org/2021/5/e26494/ | 활성 경보에 최초 시각·누적시간·현재 담당·작업 상태를 표시한다. 오래된 중요 의무를 단순히 최신 경보에 밀려 사라지게 하지 않는다. |
| Priority (우선순위) | 미국 항공 규정은 인지와 대응 시급성의 조합으로 warning/caution/advisory를 구분한다. 위 14 CFR §25.1322(b). | 중요도는 위해 결과와 허용시간에서 결정. 원인 사후확률, PCA 이상 점수, 설비 후보 순위와 분리한다. |
| Notification group (알림 묶음) | Prometheus Alertmanager는 그룹·중복 제거·수신 경로·억제를 서로 다른 처리로 제공한다. https://prometheus.io/docs/alerting/latest/alertmanager/ | 화면 요약, 알림음 중복 제거, 조치 작업 중복 제거, 경보 억제를 각각 독립 기능으로 시험한다. |

[확립/규정] 미국 수송류 항공기 14 CFR §25.1322의 2025 공개 편람은 warning을 즉시 인지·즉시 대응, caution을 즉시 인지·이후 대응, advisory를 인지 및 필요에 따른 이후 대응으로 구분한다. 여러 경보가 동시에 제공되는 조건에서도 알아볼 수 있어야 하며, 경고·주의의 주의환기에는 복수 감각 수단을 요구한다. 일부 억제에는 이를 알아볼 수 있는 표시가 필요하다. FAA AC 25.1322-1(2010년 발행, 공식 페이지에서 Active로 표시)은 해당 규정에 대한 설계 승인 지침이다. 이들은 항공 규정/지침이지 한국 반도체 공장의 법규 또는 TAKT의 인증 기준이 아니다. 2025 편람에서 확인한 조항을 사용했으며 2026년 모든 개정 이력 전문 대조는 not found. 출처: https://www.govinfo.gov/content/pkg/CFR-2025-title14-vol1/xhtml/CFR-2025-title14-vol1-part25-subpartF-subjectgroup-id958.html ; https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentid/724843 .

[제안] TAKT는 우선순위를 하나의 알람 점수로 압축하기 전에 두 마감을 갖는다. i번째 의무의 인지 마감 n_i와 물리 유효 대응 마감 d_i(초, 동일한 시뮬레이션 시간축)를 분리한다. 원인 가설과 별개로 미인지 지연과 실제 조치 지연을 판정한다. 경보가 필요 없는 일상 정보는 별도 기록으로 둔다. 실제 적정 마감 및 감각 채널 요구는 각 장비 위험평가가 정해야 한다(not found).

### 1.2 상태·인지·정보의 계약: 화면에서 무엇을 알아야 하는가

2026년 1월 발행된 미국 NRC NUREG-0700 Revision 4는 J. M. O'Hara, S. Fleger, N. Hughes Green, S. Morrow의 인간-시스템 인터페이스 심사 지침이다. 공식 설명에서 §4 alarm systems와 별도 §15 integration of HSI resources(팀의 신뢰 가능한 수행과 공용 화면에 관한 지침)를 확인했다. §15가 새로 도입된 점은 알람 화면뿐 아니라 절차·상태·통신 등 여러 자원을 함께 평가해야 한다는 비교 근거가 된다. §4 전체가 이번 판에서 새로 변경되었다는 주장은 하지 않는다. NRC 페이지의 재열람이 일부 실패하여 개별 세부 조항 및 수치의 검증은 not found. 원전의 면허 심사 기준을 반도체에 그대로 적용할 수 없다. 출처: https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/human-system-interface-design-review-guidelines-nureg-0700/r4 .

[제안] 운전원 o가 시각 t에서 보게 될 상태를 다음 세 층으로 명세한다.

$$I_o(t)=\{x:t_{\mathrm{available}}(x)\le t,\ \mathrm{authorized}(o,x)=1,\ \mathrm{routed}(o,x)=1\},$$

$$V_o(t)\subseteq I_o(t),\qquad J_o(t)=\{i:\mathrm{owner}(i)=o,\ i\text{ has outstanding response}\}.$$

I는 시각 t에 이용 가능한 정보 집합, V는 추가 탐색 없이 즉시 식별 가능한 정보 집합, J는 미완료 조치 의무 집합이다. 사용자 화면과 시뮬레이터의 주입 정답을 분리한다. 현재 모델에 아직 제공되지 않은 미래 알람 또는 정답 cause_id는 I에 넣지 않는다. J의 의무는 원시 조건의 해제만으로 자동 폐기하지 않고, 사전에 정의한 정상 복귀/검증/인계 조건을 충족해야 종료한다.

| 운영 상태의 예 | 해당 시각에 독립적으로 보여야 할 정보 [제안] |
|---|---|
| 새 중요 경보 | 고유 ID, 설비/위치, 위해 결과, 인지·대응 마감, 사전 승인된 대응 절차 참조, 담당자, 미확인 상태 |
| 기존 중요 경보 활성 중 | 경과시간, 마지막 확인자·시각, 현재 담당·대응 상태, 대체 담당자/에스컬레이션, 최근 측정의 신뢰도 |
| 원인 가설이 갱신됨 | 원래 경보의 심각도와 마감은 유지. 가설 버전·근거·불확실성을 갱신. 가설 변경으로 과거 표시 로그를 재작성하지 않음. |
| 기존 정비 승인, 아직 미완료 | 작업 ID, 실행/예상 상태, 남은 위험, 추가 조치 필요 여부. 없는 레버를 실행 가능하게 꾸미지 않음. |
| 정상 복귀/확인/인계 | 복귀·ACK·조치·효과 검증의 독립 상태. 재발하면 새 발생 ID를 부여. |
| 과부하·계산 타임아웃·통신 장애 | 현재 경보 큐의 미해결 중요 의무, 책임자, 지원 필요, 정보 신선도·전달 실패 표시. 자동으로 중요 경보를 낮은 순위로 내려보내지 않음. |

위 항목은 NRC의 새 통합 인터페이스 관점과 HSE의 정의된 대응 원칙을 참고한 신규 계약이지 규정 문구의 복제가 아니다. 출처: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; 위 NRC 공식 페이지 ; https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm .

## 2. 의료: 경보 수 감소와 안전한 응답의 개선이 분리되는 실제 증거

기존 공정산업 기준에서 빠졌던 것은, 사용자에게 먼저 전달해야 하는 경보와 자동 모니터링이 만들어 내는 경보를 다르게 설계한 후 양쪽 성능을 측정한 비교다.

| 저자·연도·학술지 | 설계와 관측 결과 [실증] | 무엇을 옮기고 무엇을 옮기지 않는가 |
|---|---|---|
| Poncette et al. (2021), Journal of Medical Internet Research 23(5), e26494 | 독일 ICU 관찰. 하루 침상당 평균 152.5건(SD 42.2); 침상별 10분 구간 10건 이상을 폭주로 정의하고 하루 평균 69.55개의 폭주 구간(SD 31.12)을 보고. 원시 로그에 임상 조치 정답이 없어서 PPV를 계산하지 못한다고 명시. https://www.jmir.org/2021/5/e26494/ | 침상 대신 설비/담당자/교대를 분리하고 로그 집계와 원인 검토를 연결. 침상당 알람률을 운전원당 처리 한계로 전환 금지. |
| Hansen, Rayo, Patterson et al. (2023, 온라인 2021), Human Factors 65(4), 636–650 | 4개 병원, 개편 전 15개월·후 25개월 후향 비교. 긴급 경보의 소리를 음성으로 구별하고 긴급 경보 발생/에스컬레이션 경로는 유지. 일부 자동 경보의 초기 발화·에스컬레이션은 20초 지연. 자동 경보 수 25% 감소했지만 연구 대상 자동 심장경보 3종의 응답은 느려졌다. 긴급 경보 응답은 개선(예: main 병원 26.91→22.32초, cardiac 병원 127.10→52.43초, 각각 p<.001). https://pubmed.ncbi.nlm.nih.gov/34320859/ ; https://doi.org/10.1177/00187208211032870 | 가장 직접적인 반례. 중요 신호 구별은 시험할 만하나 발화 지연은 별도 개입으로 분리. 관찰 전후 비교이며 개별 변경의 인과효과나 생존율 개선을 분리 추정한 것이 아니다. |
| Lehet, Lopez, Frank & Cvach (2023), Biomedical Instrumentation & Technology 57(2), 67–74 | 과다 발화 환자의 담당 RN에게 임계값 검토 알림을 보내는 품질개선. 4개 병동 평균 활성 지속시간은 8.07초 감소했지만 알람 빈도는 유의하게 증가했다(p<.001). https://pubmed.ncbi.nlm.nih.gov/37343111/ | 최빈 설비를 식별해 센서·설정·상태 원인 조사. 건수, 지속시간, 조치시간, 새 경보를 동시 평가. 전후 비교의 교란을 고려. |
| Johansson, Johannesson, Hörlin & Wretborn (2025), JACEP Open 6(2), 100077 | 스웨덴 응급실 3곳의 혼합연구, 396,011건. 높은 심각도의 확인시간 중앙값 11초(IQR 5–33), 낮은 심각도 132초(IQR 15–878). 시간당 알람수가 증가할수록 확인시간 증가와 연관. 인터뷰 20건은 책임, 배치, 업무량 등을 원인 후보로 제시. https://pubmed.ncbi.nlm.nih.gov/40110529/ ; https://doi.org/10.1016/j.acepjo.2025.100077 | 평균 한 개 대신 우선순위별 분포·다른 업무·담당자 라우팅을 측정. 응급실 전체 도착률을 개인 서비스율로 간주할 수 없고, 확인은 유효한 처치가 아니다. |
| Nasirmoghadas, Salimi Akinabadi, Rahimi, Sanaie & Sedighi (2025), BMC Nursing 24, 815 | 2개 ICU 75명 간호사, 군집 무작위 배정. 교육·원인/대응 가이드 적용 후 개입군 피로 설문 점수 24.86±6.65→20.24±4.39; 세 종류의 대표 알람 빈도 감소. https://doi.org/10.1186/s12912-025-03500-3 | UI만 고치는 것보다 경보 의미 및 정해진 대응 교육을 별도 팔에서 평가. 두 ICU 군집의 소규모 연구이고 설문 점수 감소가 중요 미응답 0을 보장하지 않는다. |
| Aykut & Yavuz van Giersbergen (2026, 온라인 2025), Journal of Clinical Nursing 35(2), 747–755 | 1개 ICU 간호사 21명, 118시간 관찰에 460건 기록. 53.3%에 응답이 기록되지 않았으며, 상태 변화와 기술 알람 등 원인·업무량에 따라 대응이 달랐다. https://pubmed.ncbi.nlm.nih.gov/40626641/ ; https://doi.org/10.1111/jocn.70036 | 사람 행동을 단일 평균으로 놓지 않고 관측 가능한 업무/장소/설비 종류와 대응의 필요성을 구별. 53.3%는 TAKT의 중요 알람 누락 확률도, 의료 안전 실패 확률도 아니다. |

[해석] 의료 연구를 통해 HSE/ISA의 관리 목표가 불필요하다는 결론을 얻는 것은 아니다. 의료 경보 수는 침상·병동 단위, 공정산업 경보는 콘솔·책임 범위 단위, TAKT 경보는 역할·공정 영역 단위이다. 시간 단위만 변환해서 등치시키면 오류다. 의료 연구의 확인시간/피로 설문/활성 지속시간/실제 처치도 서로 다른 결과변수다. 이 차이가 곧 설계 변경의 근거다. 출처: https://www.jmir.org/2021/5/e26494/ ; https://pubmed.ncbi.nlm.nih.gov/40110529/ ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm .

### 2.1 평균을 넘어서 부하의 이력과 회복을 모델링

[제안] o의 직전 시간 구간별 알람 노출, 실제 가용시간 및 작업 전환을 설명변수로 만든다. 예를 들어 감쇠 이력 H_o(t)를 계산한다.

$$H_o(t)=\sum_{j:a_j\le t}\omega_j\exp[-(t-a_j)/\tau_o],$$

a_j는 실제 알림 발화시각(초), omega_j는 사전에 정의한 무차원 주의 부담 가중치, tau_o는 회복 시간상수(초), H는 무차원 합이다. 같은 시각의 활성 상존 경보와 전환 회수를 별도로 공변량에 넣는다. 예시로 logit P(미인지 또는 잘못 평가 | x)=beta_0+beta_H H+beta_U U+beta_X X라 두고 U는 잔여 작업 인력초를 기준값으로 무차원화한 변수, X는 상태/담당자/교대 변수다. 또는 시간-응답 생존모형을 사용하되 실제 미응답은 검열/실패를 분리한다. 이 식은 새로운 후보이며 문헌이 계수를 추정해 준 식이 아니다. 계수의 부호·크기·적합성 및 반도체에서의 회복 상수는 **not found**. 부하-응답 연관성의 실증 동기: https://pubmed.ncbi.nlm.nih.gov/40110529/ ; https://pubmed.ncbi.nlm.nih.gov/40626641/ .

동시에 응답시간이 길어지는 원인을 모두 피로로 돌리지 않는다. 작업중단이 위험하여 대기하는 것, 작업 위치까지 이동하는 것, 책임자가 아니어서 인계하는 것, 센서 확인 중인 것, 아예 인지하지 못한 것을 별도 사유로 둔다. 실제 사람 실험에서 기록할 행동과 합성 에이전트 내부 상태를 구분한다.

## 3. 보안관제와 IT 운영: 규칙에 맞는 탐지가 왜 알람으로는 과잉이 되는가

### 3.1 보안관제의 세 가지 참/거짓

[실증] Limin Yang, Zhi Chen, Chenkai Wang et al., 33rd USENIX Security Symposium (2024), pp. 1525–1542, True Attacks, Attack Attempts, or Benign Triggers? 실 SOC의 2018~2022년 약 1억 1,500만 네트워크 알림과 별도 공격 정답을 분석했다. 하루 24,000~134,000건이 유입되었으며 0.01%만 실제 성공한 공격과 관련되었다. 약 27%는 성공하지 않은 공격 시도, 약 49%는 규칙은 정확히 일치했지만 정당한 업무 맥락이 있었던 benign trigger로 분류되었다. 데이터 및 분류 분모가 SOC 전체의 알림이고 분석자 1명의 처리 용량이 아니다. 위 수치를 공장 위험 확률로 쓸 수 없다. 저자들이 민감한 관제 자료를 협력으로 확보했다고 설명하며 같은 원시 로그의 공개 배포는 not found. 원문 초록과 서지: https://www.usenix.org/conference/usenixsecurity24/presentation/yang-limin .

[제안] TAKT의 탐지 평가에 다음 네 라벨을 독립적으로 둔다.

- signal_true: 센서/검출기가 이상을 정확히 관찰했는가.
- hazard_true: 해당 상태가 실제 위험 또는 손실을 일으키는가.
- response_required: 이 시각·담당자에게 독립된 평가 또는 조치가 필요한가.
- action_feasible_now: 현재 권한·레버·시간·안전 제약 안에서 가능한 대응이 있는가.

정확한 감지인데 독립 조치가 없는 소모품의 승인된 정비, 정상적인 운영 상태 전환, 같은 정비 작업을 가리키는 반복 증거는 별도 클래스다. 레버가 없는 위험 상황을 무해하다고 판정해서는 안 된다. 조치 불가능한 중요 경보의 적절한 다음 단계는 위험평가·책임자 인계 또는 설계된 안전 절차이며, AMS에 레버가 없다는 이유로 숨길 수 없다. 자연 종료한 사건 역시 사전 위험 계약에 따라 평가하며 뒤에서 정상으로 돌아온 것을 알고 있었던 것처럼 처리하지 않는다.

검출 PPV와 대응 PPV의 별도 정의(본 보고서):

$$PPV_{\rm signal}=\frac{\sum_j\mathbf1\{D_j=1,T_j=1\}}{\sum_j\mathbf1\{D_j=1\}},$$

$$PPV_{\rm response}=\frac{\sum_j\mathbf1\{A_j=1,R_j=1\}}{\sum_j\mathbf1\{A_j=1\}}.$$

D=검출, T=신호의 정답, A=사용자 알림, R=해당 알림 단위의 독립 대응 필요성(모두 0/1). 중복 알림이 동일한 R을 반복 표시하는 경우 조치 의무 ID의 고유 건수와 발화 건수를 병기한다. 필요한 대응 전체 집합을 분모로 한 recall도 별도 유지한다. 두 PPV는 분모 자체가 다르므로 직접 비교해 개선율이라 부르지 않는다. 실제 R 라벨이 없는 상태에서는 PPV_response를 추정하지 않는다. 동기: https://www.usenix.org/conference/usenixsecurity24/presentation/yang-limin ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm .

### 3.2 오픈소스 구현 사례: Prometheus Alertmanager의 그룹 타이머가 만드는 사각

[관행] Prometheus Alertmanager 문서는 그룹화, 수신자 라우팅, 중복 제거, inhibition, silence를 구분한다. 설정 문서의 group_wait 기본값은 30초, group_interval 기본값은 5분이다. 새 그룹의 첫 통지는 group_wait만큼 기다리며 그 전에 해제된 알림은 발송되지 않을 수 있다. 기존 그룹에 늦게 들어오는 알림도 다음 그룹 통지까지 대기할 수 있다. 이는 IT 알림의 노이즈 감소 기법이지 기계 안전 대응용 기본 시간값이 아니다. 공식 구현 문서: https://prometheus.io/docs/alerting/latest/alertmanager/ ; https://prometheus.io/docs/alerting/latest/configuration/ .

[제안] 그룹 준비 시간 w, 첫 멤버 도착 g, 개별 경보 도착 a_i, 초기 그룹 통지 b=g+w라 할 때 초기 그룹에 포함된 아직 활성인 경보의 추가 지연은 D_i^group=b-a_i>=0이다. 기존 그룹의 추가 통지 격자 간격이 h라면 단순화된 구현에서 통지 시각 b+h*ceil((a_i-b)/h) (a_i>b, 그 전에 소거되지 않았을 때)로 표현할 수 있다. 이는 주어진 타이머 정책의 계산식으로서 Alertmanager의 모든 네트워크·라우팅·재전송 의미를 재현한 모델은 아니다.

초기 그룹 수집 전에 소거된 독립 중요 경보가 존재할 수 있으므로, 조치 필요성이 참인데 clear_i<=b이고 통지가 없으면 미표시 실패다. 시간이 짧은 사건이 많은 TAKT에서는 특히 이 실패를 따로 시험한다.

따라서 기본 구현은 **첫 알림 즉시, 뒤의 종속 증상은 비차단 방식으로 카드에 덧붙이기**다. 중요 의무는 첫 그룹 통지뿐 아니라 갱신 타이머와 무관하게 독립 표시·라우팅을 시작한다. 집계가 안정될 때까지 UI가 기다리는 동작은 안전 경보에 금지한다. 그룹 ACK, 침묵(silence), 억제(inhibition) 기능은 서로 다른 버튼과 로그를 갖고, 별도 안전 검토 없이는 중요 경보를 억제하는 경로를 허용하지 않는다.

### 3.3 최신 AIOps: 진단 벤치마크와 운영 시험의 차이

[실증] Pham, Zhang, Ha, Salim & Zhang, WWW Companion 2025, RCAEval, https://doi.org/10.1145/3701716.3715290 ; https://arxiv.org/abs/2412.17015 . 세 마이크로서비스 시스템의 735개 실패 사례, 11가지 고장 유형, 다중 텔레메트리, 재현 가능한 기준 알고리즘을 제공한다. 실패 사례별 근본 서비스·지표 주석이 있는 데이터와 실행 프레임워크는 https://zenodo.org/records/14590730 ; https://github.com/phamquiluan/RCAEval 에서 확인할 수 있다.

[실증] Junjielong Xu, Qinan Zhang, Zhiqing Zhong et al., ICLR 2025, OpenRCA. 세 엔터프라이즈 소프트웨어의 실패 335개 및 68GB 이상 텔레메트리로 원인 추론을 평가했다. 당시 전용 RCA-agent를 사용해도 최고 모델의 성공률은 11.34%라고 원 논문 초록이 보고한다. 이는 2025년 해당 평가의 수치일 뿐 현재 LLM 또는 AMS의 성능 추정치가 아니다. https://proceedings.iclr.cc/paper_files/paper/2025/hash/d29b8d53678015079e1d245c023e49d2-Abstract-Conference.html ; https://github.com/microsoft/OpenRCA .

[관행/최근 동향] OpenRCA 공식 프로젝트에는 2026년 2.0 평가 업데이트와 장애 전파 증상·사용자 영향 중심의 RCA 설정이 공개되어 있다. 원 논문의 11.34%와 다른 과제/스캐폴드의 점수를 동일 척도로 비교하지 않는다. https://microsoft.github.io/OpenRCA/ .

[제안] 외부 RCA 벤치마크의 교훈은 원인 후보의 top-1 순위만이 아니라, 원인-영향 경로와 관측 가능성을 분리해 평가해야 한다는 점이다. AMS 최상위 설비 적중 16/92(내부 수치)를 보면 순위 1위만으로 하위 중요 경보를 억제하는 근거가 부족하다. RCAEval의 fault injection 시각·지표/로그/트레이스를 취해 의사결정 시점까지의 접두 로그만 모델에 주고, 전체 사후 기록은 채점에만 쓴다. 이 두 자료에는 실제 사람의 ACK·안전 마감·경보 UI 비교에 필요한 원장이 확인되지 않았으므로 원인 분류/상관 분석의 시험에 한정한다.

## 4. 운영과학: 안전한 처리 가능 용량은 알람 수가 아니라 마감 있는 작업의 배정 문제

### 4.1 수학적 과부하 검사와 계측: 도착률·서비스·최악 구간

[제안] 이전 보고서의 M/M/1 평균 안정성 대신 실시간 시스템의 demand-bound 사고방식을 채택한다. 공개 고전 연구: S. K. Baruah, A. K. Mok, L. E. Rosier (1990), 11th Real-Time Systems Symposium, pp. 182–190, 단일 프로세서의 선점 가능한 sporadic hard-real-time 작업의 스케줄 가능성 연구. https://doi.org/10.1109/REAL.1990.128746 . 사람은 선점 가능 CPU가 아니므로 그 논문의 충분조건을 실제 안전 보증으로 가져오지 않는다.

A_o(u,v)는 구간 [u,v)에서 담당 o에게 실제 새로 발화한 경보 건수, J_o(u,v)는 그 안에 도착해 그 안에 유효 대응을 완료해야 하는 독립 작업 집합이다. w_i는 작업에 필요한 인력·초, C_o(u,v)=integral_u^v c_o(t)dt는 가용 인력·초이며, c_o(t)는 정해진 역할에 투입 가능한 인원(부분 이용 시 유효 인력수)이다. 계산 자원은 별도다.

$$\rho_o(u,v)=\frac{\sum_{i:r_i\in[u,v)}w_i}{C_o(u,v)},\quad
\Gamma_o(u,v)=\frac{\sum_{i\in J_o(u,v)}w_i}{C_o(u,v)}.$$

r_i는 작업 release 시각. C=0이고 수요가 양수면 불능, 둘 다 0이면 해당 없음. rho는 단기 수요/용량 지표이지 정상상태 이용률의 일관 추정량이라고 주장하지 않는다. Gamma>1이면 해당 자원으로 모든 기한을 충족할 수 없다는 필요조건 위반이다. 구간 이전의 미완료 의무는 별도 초기 잔여 작업으로 포함하고, 위치·기술·비선점 제약을 무시하면 Gamma<=1이어도 안전을 보장할 수 없다.

개별 마감 여유:

$$\ell_i(t)=d_i-t-\widehat{s}_i(t)-\widehat{q}_i(t)-\widehat{p}_i(t),$$

s_hat은 남은 인간 평가/조치 시간, q_hat은 추정 인력/자원 대기, p_hat은 실행 이후 물리 유효화까지 걸리는 추가시간(모두 초, 중복 계상 금지). ell<0이면 현재 추정 일정은 마감을 못 맞춘다. 마감은 추정 점수에 의해 늦춰지지 않는다. 안전 경보는 계산·가설 확정 대기를 우회하고, 예상 불능 상태 자체를 감독자에게 표시한다. 실제 서비스 상한·마감·역할별 가용 시간은 **not found**.

폭주 수치와 서비스 지표를 함께 저장한다:

$$R_o(t)=A_o(t-600,t),\qquad F_o={1\over T_o}\int_0^{T_o}\mathbf1\{R_o(t)>10\}\,dt.$$

T_o는 관측 유효 초, 600은 10분 초 단위. 이 F는 TAKT 이동창의 관측 비율이며 다른 기관의 고정 구간 폭주율과 같지 않다. Poncette의 의료 연구는 침상별 10분 bin에 10 이상(>=10)을 사용했다. 이 경계값과 >10의 차이, 분모의 차이를 기록한다. 구간별 피크, 누적 폭주시간, 최장 연속 구간, 최대 잔여 작업 인력초, 상존 중요 의무 수, 늦은 조치 건수를 각각 보고한다. 비교 출처: https://www.jmir.org/2021/5/e26494/ ; https://www.hse.gov.uk/pubns/chis6.pdf .

### 4.2 2026년 진전: Feature-Driven Priority Queuing

[실증/이론] Simrita Singh, Itai Gurvich, Jan A. Van Mieghem, Feature-Driven Priority Queuing, Operations Research, 2026-05-27 온라인 발행. 관측되지 않는 작업 유형을 특성으로 추정해 우선순위를 부여하는 문제에서 (a) 유형 예측을 먼저 최적화하고 우선순위에 대응시키는 type-first, (b) 특징에서 직접 대기비용을 줄이도록 분류하는 direct를 비교한다. 저자들은 이론 및 10만 흉부 X-ray 기반 모사로 direct 접근의 이점을 보였다. 출판사 전문 재열람은 cache miss였으며, 출판사 초록과 저자 소속 기관 서지를 확인했다. 구체적인 비용 절감률은 **not found**; 논문의 원래 비용함수를 아래 제안 식과 동일시하지 않는다. https://pubsonline.informs.org/doi/full/10.1287/opre.2024.0754 ; https://doi.org/10.1287/opre.2024.0754 ; https://www.kellogg.northwestern.edu/academics-research/research/detail/2026/feature-based-design-of-priority-queues-digital-triage-in/ .

[제안] AMS에서는 정확한 설비 진단 점수와 실제 시급성 점수 사이에 별도 정책을 둘 수 있다. 예컨대 비안전 작업 집합 N의 대기 손실을 줄이는 정책 pi를 다음과 같이 정의한다.

$$\min_{\pi}\ \mathbb E\left[\sum_{i\in N} h_i W_i(\pi)+e_i(\pi)+k_i(\pi)\right]$$

subject to:

$$a_i^\pi\le a_i^{base},\quad v_i^\pi(t)\ge v_i^{base}(t),\quad
t_{e,i}^\pi\le t_{e,i}^{base},\quad t_{e,i}^\pi\le d_i\quad(i\in C).$$

W_i는 작업 대기 초, h_i는 비안전 손실 증가율(비용/초), e_i는 잘못된 판단에 따른 기대비용, k_i는 전환·운용·계산 비용, C는 중요 의무 집합, a_i는 발화 시각, v_i(t)는 중요 의무의 이진 즉시 노출 상태, t_e는 물리적으로 유효한 대응 시각. 제약은 필수 노출 구간과 안전하게 성공한 기준판을 전제로 썼다. 기준판 자체가 마감 실패면 실패를 그대로 통과시키지 않고 별도 설계 개선/보류한다. 위험 수준이나 마감이 불확실하면 비용으로 환산하여 폐기하지 않는다. 실제 안전 평가에는 필수 노출 구간 자체의 제약 v_i=1 및 누락 게이트를 추가한다.

이는 안전을 경제 손실의 큰 가중치 하나로 치환하는 대신 별도 제약으로 두는 설계다. 직접 대기 비용 학습은 비안전 작업에서만 평가한다. 학습용 대기 비용은 TAKT 실측 또는 사전 위험/경제 계약에서 얻어야 한다. 2026년 논문 결과를 실제 반도체 안전 경보의 비용·계수로 옮길 수 없다. 근거: 위 Singh et al. 연구 및 https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm .

### 4.3 경제·금융 분야의 최근 진전: 처리 능력이 다른 사람에게 일을 맡기는 방법

[실증] Jean V. Alves, Diogo Leitão, Sérgio Jesus, Marco O. P. Sampaio, Javier Liébana, Pedro Saleiro, Mário A. T. Figueiredo, Pedro Bizarro, Cost-Sensitive Learning to Defer to Multiple Experts with Workload Constraints, Transactions on Machine Learning Research (2024년 7월). DeCCaF는 작업별 오류 비용과 여러 전문가 용량을 고려한 위임을 다룬다. 9명의 합성 사기심사 전문가로 구성한 여러 조건에서 기준선 대비 오분류 비용 평균 8.4% 절감을 보고한다. 이는 합성 전문가 실험의 결과이지 실제 사기손실 절감이나 제조 안전성 보증이 아니다. 공개 저자 원문: https://arxiv.org/abs/2403.06906 ; https://openreview.net/forum?id=TAuGZm2Rqb ; 코드 https://github.com/feedzai/deccaf .

[실증] 같은 저자진, Scientific Data 12, 506 (2025), A benchmarking framework and dataset for learning to defer in human-AI decision-making. OpenL2D 생성기와 FiFAR 데이터는 30,000개 경보 선별 사례에 대한 50명의 합성 심사자 판단을 제공한다. 사용 가능한 전문가와 처리 한계에 따라 알고리즘 성능 순위가 달라졌다고 보고한다. 원 논문의 생성/평가 설계 및 데이터·코드 가용성 항목은 https://www.nature.com/articles/s41597-025-04664-y 에서 확인할 수 있다.

[제안] 이를 시간 제약을 포함하는 작은 배정 문제로 전이한다. x_io=1이면 미완료 비안전 작업 i를 담당자 o에게 배정한다. x_io=0이면 배정하지 않는다. A_io=1은 자격·담당 권한·접근성이 있다는 뜻이다. p_io는 해당 담당자가 해당 정보로 올바르게 대응할 확률에 대한 추정값, L_i는 잘못된 대응의 경제손실, w_io는 필요 인력초, H_o는 계획 구간 동안 가용 인력초이다.

$$\min_x \sum_{i,o}x_{io}\big[(1-p_{io})L_i + h_i\widehat W_{io}\big],$$

$$\sum_o x_{io}=1,\quad x_{io}\le A_{io},\quad
\sum_i w_{io}x_{io}\le H_o,\quad x_{io}\in\{0,1\}.$$

대기시간 W_hat은 배정에 따라 변하므로 실제 온라인 구현은 순서·가용시간을 함께 모사하거나 반복 계산해야 한다. 용량 부족으로 feasible한 해가 없으면 완료 불능을 보고하고 승인된 인계/추가 인력/추가 시간을 요청한다. 중요 의무는 별도 예약 자원과 보호된 경로에 배정하며 용량 불능 시 명시적인 위험 상태로 드러낸다. 오류 비용을 작게 잡아 자동 폐기하는 선택지는 안전 영역에서 허용하지 않는다. 모델이 못하는 일을 사람이 언제나 처리할 수 있다는 가정도 금지한다. 위 식은 DeCCaF에 동기를 받은 TAKT 고유의 단순 계획식이다.

추가로 Wei, Cao & Feng (ICML 2024, PMLR 235, 52484–52499), Exploiting Human-AI Dependence for Learning to Defer는 모델과 전문가의 판단이 의존할 수 있음을 다룬다. https://proceedings.mlr.press/v235/wei24a.html . [제안] AMS의 잘못된 설비 추천을 본 운전원이 똑같이 잘못 판단할 가능성을 독립 확률 곱으로 계산하지 않는다. 같은 사건의 추천 전/후 판단, 증거 노출 방식, 개인별 정확도를 계측한다. 결합 오류율은 not found.

## 5. 통계·ML·제어의 최근 접근: 후보를 제안하는 모델과 안전 계약의 구분

### 5.1 사건 시각의 인과 추정: 상관 그룹은 행동 그룹이 아니다

[실증/방법] Dongxia Wu, Tsuyoshi Ide, Georgios Kollias, Jiri Navratil, Aurelie Lozano, Naoki Abe, Yian Ma, Rose Yu (2024), AISTATS, PMLR 238:415–423, Learning Granger Causality from Instance-wise Self-attentive Hawkes Processes. 불규칙 시각의 다종 이벤트열에서 개별 사건 수준의 Granger 관계를 학습한다. 저자들은 합성 및 관련 예측 과제에서 방법의 장점을 보고했다. https://proceedings.mlr.press/v238/wu24a.html .

[제안] 비교용 선형 Hawkes 모형으로 다종 알람 폭주의 합성기를 확장할 수 있다(논문의 신경망 구조를 복제하는 식은 아님).

$$\lambda_k(t\mid\mathcal H_t)=\mu_k(m_t)+\sum_{j:t_j<t}\alpha_{k,k_j}\exp[-\beta_{k,k_j}(t-t_j)].$$

lambda_k는 알람 유형 k의 조건부 강도(건/초), mu_k는 운영 상태 m_t에서의 외생 기저 강도(건/초), k_j는 이전 이벤트 j의 유형, alpha는 여기 강도(건/초), beta>0은 감쇠율(1/초). 비음수 선형 Hawkes의 일정 기저·정상 조건에서 적분 행렬 G_{kl}=alpha_{kl}/beta_{kl}이고, spectral radius(G)<1은 유한 평균을 갖는 안정적인 군집 생성기의 일반적 조건이다. 실제 물리 고장이 아니라 통계적 알림 군집을 만드는 시험 모델로만 사용한다. 동기: 위 Wu et al. 연구의 시간 이벤트 의존 구조. 표준 선형 모형 조건의 교재 원문은 이번 조사에서 별도로 확인하지 않아 TAKT 적용 시 추가 검산할 항목으로 둔다.

고장 주입기가 이미 실제 공정 그래프의 전파를 모사할 수 있다면 Hawkes가 원인을 새로 결정하게 하지 않는다. 모의 발생 원장의 정답 cause_id와 실제 조치 의무 ID는 엔진이 제공해야 한다. Granger 관계(과거가 미래 예측을 개선하는 것)는 공통 교란·관측 누락·정상 상태 전이·동시 고장 하에서 물리적 원인과 일치한다고 보장할 수 없다. 같은 설비를 지목하는 두 알람도 별도의 대응이 필요할 수 있다. 전이할 수 있는 것은 온라인 군집 후보와 스트레스 생성이지 안전 억제의 정당화가 아니다.

### 5.2 Conformal risk control: 확신하지 못하면 넓게 유지, 단 안전의 하드 게이트는 별도

[확립/방법] Angelopoulos, Bates, Fisch, Lei & Schuster (ICLR 2024), Conformal Risk Control은 단조 손실의 기대값을 보정하는 방식으로 conformal prediction을 확장했다. 실험은 컴퓨터 비전·자연어 등에서 거짓 음성률 등의 제어를 다룬다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

[제안] theta가 커질수록 더 많은 후보 설비/독립 경보를 보존하는 정책을 구성한다. 연쇄 s에 포함된 일반 독립 의무 집합 N_s와 그중 가려진 의무 집합 M_s(theta)에 대해 손실

$$L_s(\theta)=\frac{|M_s(\theta)|}{|N_s|}$$

(분모 0일 때 해당 층의 보정 표본에서 처리 규칙 사전 명시). theta 증가 시 N_s가 고정이고 M_s가 단조로 감소하는 경우에만 단조 위험 보정 후보로 사용한다. 목표는 새로운 교환가능한 연쇄에 대해 E[L_new(theta)]<=alpha라는 형태이며 alpha는 신규 검증의 허용 일반 누락 위험(무차원), 안전 경보 허용 누락률이 아니다. 실제 큐에서는 후보 증가로 대기가 늘어 지연 손실이 단조가 아닐 수 있으므로 그 지연에 같은 보증을 붙이지 않는다. 개별 중요 사건을 항상 보호하는 보증도 아니며 교환가능성, 보정 표본의 대표성, 데이터 누출 방지를 검증해야 한다.

따라서 TAKT는 설비 top-k 후보 수를 고정하지 않는 프로젝트 원칙에 맞춰, 비안전 원인 후보를 보정된 신뢰집합으로 제시하는 실험을 할 수 있다. 중요 의무는 확률점수에 관계없이 독립 표시하고, 하나의 중요 숨김도 기각한다. 적정 alpha, 독립 검증 연쇄 수, 상태 이동에서의 교환가능성은 **not found**. 근거: 위 ICLR 2024 논문 및 HSE https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm .

### 5.3 시간압박과 계산 예산

[실증] Shiye Cao, Catalina Gomez, Chien-Ming Huang (2023), Proceedings of the ACM on Human-Computer Interaction 7(CSCW2), Article 277, How Time Pressure in Different Phases of Decision-Making Influences Human-AI Collaboration. 초기 관찰 시간과 AI 제안을 검토한 후 최종 결정을 내릴 시간을 구분해 공간 추론·개수 추정 과제에서 실험했다. 최종 결정 시간이 더 긴 조건에서 AI 제안을 따르는 경향이 높았으나 초기 관찰 시간 효과는 과제에 따라 달랐다. https://doi.org/10.1145/3610068 . 이 실험에서 제조 조치시간의 상수를 얻을 수는 없다.

[제안] 현재 한 what-if 약 79초, 120초 결정/계산 예산(사용자 제공 내부 수치)을 고려한다. 두 what-if를 단일 슬롯에서 직렬 실행하면 약 158초이므로 120초를 넘는다. 120-79=41초를 단순 차감해 사람의 실제 판단 시간이라 부르지 않는다. 병렬 처리·렌더링·승인·계산 예산의 의미, 벽시계와 모의시간 배속에 따라 남은 시간의 해석이 달라진다.

선택적으로 현재 의무 i에 대한 추가 what-if의 정보가치(VOI)를 비안전 영역에 한정해 추정할 수 있다.

$$VOI_i=\min_a\mathbb E[L_i(a,\Theta)\mid I]-
\mathbb E_{Y\mid I}[\min_a\mathbb E[L_i(a,\Theta)\mid I,Y]],$$

Theta는 잠재 상태, a는 실행 가능한 정책/레버, I는 현재 정보, Y는 새 계산으로 얻을 증거, L은 손실(비용 단위). 이 식은 본 보고서의 의사결정 가치 정의다. 계산을 수행하는 경우 기대 개선과 그 계산 비용, 대기 손실을 비교하되 최종 마감을 위반할 가능성이 있는 후보는 제외한다. 정확한 Y 모델 및 실제 보정 데이터는 not found. 사람에게 즉시 필요한 안전 판단을 79초 계산에 종속시키지 않는다. 근거: HSE의 충분한 응답시간 원칙 https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm 및 위 시간압박 연구.

## 6. ISA/HSE 수치의 전이 한계: 다른 분야는 왜 같은 숫자를 쓰지 않는가

공식 seed URL을 열었다. ISA-18 시리즈 페이지는 ANSI/ISA-18.2-2016, ISA-18.1-2024, TR18.2.3-2024와 TR18.2.5-2022, 배치·이산공정 관련 TR18.2.6-2012 등을 확인하는 공식 서지 출처다. HSE는 경보의 유용성과 명확한 대응, 대응 가능 시간과 인간 능력을 주요 원칙으로 제시한다. https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm . ISA 유료 표준 전문을 취득하거나 변환하지 않았다. 표준 세부 의무항목 및 최신 개정 전문은 not found.

기존 X036 일반 보고서가 확인한 HSE 정상 장기 평균 1건/10분 이하 및 이상 직후 첫 10분 10건 이하, CSB가 인용한 ISA 권고 평균 약 1~2건/10분과 10건 초과 구간 및 폭주 시간의 약 1% 미만은 공정산업 관리 목표다. 여기서는 해당 일반 보고서와 공개 기관 자료를 참조하고 별도의 신규 수치 검증을 주장하지 않는다. https://www.hse.gov.uk/pubns/chis6.pdf ; https://www.csb.gov/file.aspx?DocumentId=6275 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X036/webgpt.md .

| 전이 가능한 공통 원칙 | 그대로 옮기면 안 되는 것 |
|---|---|
| 명확한 대응, 시간적 여유, 감사 가능성 (HSE/ISA) | 공정 콘솔 목표를 반도체 설비 또는 센서당 임계값으로 지정 |
| 중요 신호 구별 및 정보통합 (FAA/NRC) | 항공기/원전의 법적 분류·인증 기준이 TAKT의 법적 준수 기준이라는 주장 |
| 상태·책임별 경보 부하 측정 (의료) | 침상/병동의 수치와 확인시간을 공장 운전원 개인의 안전 처리 한계로 보정 |
| 경보-사건-조치의 분리 (SOC) | 0.01%의 실제 공격 관련률을 중요 제조 고장의 베이스레이트로 사용 |
| 묶음·라우팅을 코드로 분리 (IT) | 30초 그룹 수집 또는 5분 재발송을 안전 경보 기본값으로 적용 |
| 우선순위 학습·용량 최적화 (OR/금융) | 기대비용 감소를 중요 경보 미응답 0의 보증으로 사용 |

출처: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.govinfo.gov/content/pkg/CFR-2025-title14-vol1/xhtml/CFR-2025-title14-vol1-part25-subpartF-subjectgroup-id958.html ; https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/human-system-interface-design-review-guidelines-nureg-0700/r4 ; https://www.jmir.org/2021/5/e26494/ ; https://www.usenix.org/conference/usenixsecurity24/presentation/yang-limin ; https://prometheus.io/docs/alerting/latest/configuration/ ; https://doi.org/10.1287/opre.2024.0754 .

## 7. 일반 보고서에 없던 공개 자원 및 합성 생성기 후보

| 자료·연도·URL | 검증 가능한 범위 | 검증 불가능한 범위 / 처리 |
|---|---|---|
| Poncette et al. (2021), JMIR, 의료 경보 분석용 공개 자원 및 R/R Markdown https://zenodo.org/records/4560041 ; 논문 https://www.jmir.org/2021/5/e26494/ | 장비/침상/교대 시간별 경보 건수, 지속시간, 폭주 집계 및 보고서 작성 방식 | 실환자 로그 전체와 대응 정답의 무제한 공개 여부는 not found. 코드/파일 실제 다운로드 및 실행하지 않음. |
| Clifford et al. (2015), Computing in Cardiology, PhysioNet challenge https://www.physionet.org/content/challenge-2015/1.0.0/ | 1,250개 중요 부정맥 알람 구간 중 공개 학습 기록 750개와 숨겨진 평가 기록 500개, 다채널 생체신호 기반 참/거짓 알람 판별의 비교 기준 | 같은 환자에 반복된 연속 폭주가 과제에 포함되지 않도록 기록을 제한함. 연속 운영자 큐/행동 평가에 부적합. 오래된 자료지만 비대칭 오류 비용 시험에 유용. |
| Prometheus Alertmanager, 공개 구현·설정 문서 https://prometheus.io/docs/alerting/latest/alertmanager/ ; https://prometheus.io/docs/alerting/latest/configuration/ | 그룹 수집 타이머, 반복 통지, 라우팅, 억제 규칙의 회귀 및 실패 테스트 | 실제 공정 안전성 입증은 불가. 동일 기능의 시험용 모사 가능. |
| RCAEval, Pham et al. (2025), WWW Companion https://doi.org/10.1145/3701716.3715290 ; 데이터 https://zenodo.org/records/14590730 ; 코드 https://github.com/phamquiluan/RCAEval | 주입 시각·근본 원인·다중 지표/로그/트레이스, 전파 연쇄의 온라인 접두 분석 | 사람의 인지·안전 마감 정답은 not found. 수집된 증상으로 알람 정의를 새로 생성할 때 그 변환 규칙을 공개해야 한다. |
| OpenRCA, Xu et al. (2025), ICLR https://github.com/microsoft/OpenRCA ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/d29b8d53678015079e1d245c023e49d2-Abstract-Conference.html | 복잡한 다중 텔레메트리 원인 추론, 부분 정보와 미래 정보 누출 방지 시험 | 운영자 서비스 시간·안전한 경보량 데이터가 아님. 다운로드/실행하지 않음. |
| OpenL2D 및 FiFAR, Alves et al. (2025), Scientific Data https://www.nature.com/articles/s41597-025-04664-y | 합성 전문가의 정확도·일관성·가용 용량 차이, 위임 정책의 실험 디자인 | 사람의 물리 조치/이동/경보 지연 분포는 새로 모델링해야 한다. FiFAR의 금융 오류 비용을 그대로 전이 불가. |
| ISAHP, Wu et al. (2024), AISTATS https://proceedings.mlr.press/v238/wu24a.html | 사건 수준 관계 추론과 통계적 연쇄 생성 방법 비교 | 물리적 안전 인과가 검증된 자료는 아님. 코드 실행 및 현장 수치 보정 not found. |

이 자료들을 하나의 공장 사람 행동 벤치마크로 취급하지 않는다. 공개 자료의 설명·논문·설정 문서에서 자료 성격을 확인했으며 데이터셋 파일 해시·다운로드·라이선스 전수 확인은 하지 못했다. 신규 외부 자료에서 실제 반도체 운전원의 순간별 화면/ACK/유효 조치/독립 중요 마감 및 동일 연쇄의 묶음/비묶음 결과가 함께 공개된 자료는 **not found**.

## 8. 짝지은 합성 연쇄 재생: 실제 계산한 작은 시험과 기각 결과

### 8.1 시험 정의

일반 보고서의 시간순 vs 우선순위 vs 묶음 산술 예제와 달리, 이 절은 IT 그룹 타이머, 의료의 차등 지연, 독립 중요 경보의 오병합, 비선점 그룹 평가시간 증가를 분리해서 확인한다. 네 개의 작은 고정 입력을 작성하고 실제 JavaScript 이산 작업 스케줄러로 다섯 정책에 재생했다. 아래 초 단위·서비스시간·마감은 테스트의 인공 입력이지 관측된 반도체 수치가 아니다. 실제 사용자의 62개 시점 및 81개 이벤트의 시각별 데이터는 주어지지 않아 그 판의 실제 재생은 **not found**.

가정: 단일 운전원, 작업은 비선점, 중요도 우선(동일 중요도는 release time, 동률이면 ID), 기타 업무·전환비용 0, 작업 완료 즉시 시험상의 유효 대응이 완료된 것으로 가정. 일반 증상 L1/L2/L3는 하나의 공통 대응 의무 L의 중복 평가 요청이다. C1/C2는 각각 독립 중요 의무. 안전 상태·조치 종류는 구체적인 실제 장비 조작을 의미하지 않는다. 원장 항목은 (id, obligation, raw arrival, service time, absolute deadline, raw clear time), 모두 시간은 초이다.

| 연쇄 | 입력: id/의무/도착/서비스/마감/복귀 | 검증 목적 |
|---|---|---|
| S1 | L1/L/0/12/100/120; L2/L/2/12/100/120; L3/L/4/12/100/120; C1/C1/5/8/25/60 | 일반 연쇄 도중 도착한 중요 작업, 그룹 타이머 지연 |
| S2 | L1/L/0/8/100/120; C1/C1/3/6/15/9 | 짧은 중요 조건이 사라져도 확인/후속 대응 의무는 남는 경우. clear 9초는 조치 종료가 아니다. |
| S3 | C1/C1/0/8/20/60; C2/C2/1/8/20/60 | 하나의 추정 사건 카드에 들어갈 수 있지만 실제 독립 조치 두 개 |
| S4 | L1/L/0/12/100/120; L2/L/2/12/100/120; C1/C1/5/8/35/60 | 마감은 만족하지만 긴 그룹 평가 때문에 기준판보다 대응이 늦는 경우 |

| 실험 팔 | 정책 |
|---|---|
| A: base | 중요 우선 비묶음, 모든 증상 개별 작업, 도착 즉시 발화 |
| B: safe candidate | 일반 의무별 첫 알람 즉시 발화 및 동일 대응 후속 중복 작업 제거, 중요 의무는 개별 독립 발화 |
| W: batch | 모든 첫 알림을 각각 30초 지연하고, 일반 중복은 제거. 발화 전에 raw clear면 미발화. IT 그룹 대기를 본뜬 단순 음성 대조군이지 Alertmanager 실제 코드와 완전히 같은 구현은 아니다. |
| M: merge | B와 같되 모든 중요 알람을 같은 추정 그룹에 넣어 첫 건만 발화/작업 처리. 의도적인 오병합 음성 대조군. |
| G: long | B와 같되 일반 첫 작업의 평가시간을 두 배로 늘림. UI 묶음 내부 탐색이 길어지는 상황의 음성 대조군. |

실제 계산 규칙을 재현할 수 있도록 명시한다.

    for each case and arm:
        seen = empty set; jobs = []
        for record in listed chronological order:
            critical = id starts with C
            key = "C-all" if arm == M and critical else obligation
            grouped = arm != A and (not critical or arm == M)
            if grouped and key in seen: continue
            if grouped: add key to seen
            release = arrival + (30 if arm == W else 0)
            if arm == W and raw_clear <= release: continue
            duration = service * (2 if arm == G and not critical else 1)
            append job(id, critical, release, duration, deadline)
        count = len(jobs); t = 0
        while jobs not empty:
            ready = jobs with release <= t
            if none: t = min(release of jobs); continue
            choose ready by critical first, then release, then id
            start = t; t = t + duration
            record visible=release, start, end=t, late=(t>deadline)
            remove selected job
        score original critical IDs; missing IDs are hidden, missed and incomplete

이 스케줄러의 visible은 논리적 독립 발화 가능성만 뜻한다. 시각별 렌더링·스크롤·사용자의 실제 인지 로그를 검증한 것이 아니다. 실제 UI에서 요구한 전체 노출구간 유지 시험은 추가로 필요하다. 그룹 일반 중복은 원래 정말 같은 평가 의무라는 합성 정답을 부여했다. 실제 데이터에서 이를 증명하는 문제는 해결하지 않았다.

### 8.2 실측이 아닌 계산 재생 결과

| 연쇄 | A 알림 수 / 중요 완료(초) | B 알림 수 / 중요 완료(초) | W 알림 수 / 중요 완료(초) | M 알림 수 / 중요 완료(초) | G 알림 수 / 중요 완료(초) |
|---|---|---|---|---|---|
| S1 | 4 / 20 | 2 / 20 | 2 / 50 (마감 위반) | 2 / 20 | 2 / 32 (마감 위반) |
| S2 | 2 / 14 | 2 / 14 | 1 / 미발화 | 2 / 14 | 2 / 22 (마감 위반) |
| S3 | 2 / 8,16 | 2 / 8,16 | 2 / 38,46 (둘 다 마감 위반) | 1 / 8,숨김 | 2 / 8,16 |
| S4 | 3 / 20 | 2 / 20 | 2 / 50 (마감 위반) | 2 / 20 | 2 / 32 (마감 35 이내지만 +12초 지연) |

| 정책 | 전체 새 알림/작업 수(4연쇄 합) | 중요 의무 중 숨김(전혀 발화 안 됨) | 중요 의무의 최초 노출 지연 증가 | 중요 대응 마감 실패 (5개 중, 미완료 포함) | 기준판 대비 늦은 중요 완료(미완료 포함) | 기각 판단 |
|---|---:|---:|---:|---:|---:|---|
| A | 11 | 0 | 0 | 0 | 0 | 비교 기준 |
| B | 8 | 0 | 0 | 0 | 0 | 이 작은 합성 시험만 통과 |
| W | 7 | 1 | 5 | 5 | 5 | 기각 |
| M | 7 | 1 | 1 | 1 | 1 | 기각 |
| G | 8 | 0 | 0 | 2 | 3 | 기각 |

W의 경우 처음부터 숨긴 S2 C1을 무한/미정 노출 지연으로 세고, 나머지 네 개는 각각 30초 지연시켰다. M은 S3 C2를 영구 미발화시켰다. G는 S1·S2의 마감을 위반하고 S4에서도 기준판보다 12초 느려졌다. 알림 수만 보면 W와 M이 가장 좋고 B와 G도 동률이다. 안전 게이트와 함께 보면 W/M/G는 모두 실패한다. B는 11→8건으로 3건(3/11, 약 27.3%) 감소했으나 이 수치는 설계한 합성 입력에서만 성립한다.

근거가 되는 실패 메커니즘: https://prometheus.io/docs/alerting/latest/configuration/ (그룹 타이머); https://pubmed.ncbi.nlm.nih.gov/34320859/ (특정 자동 경보 지연과 긴급 경보 구분의 서로 다른 결과); https://www.govinfo.gov/content/pkg/CFR-2025-title14-vol1/xhtml/CFR-2025-title14-vol1-part25-subpartF-subjectgroup-id958.html (복수 경보에서도 인지 가능해야 함); https://doi.org/10.1287/opre.2024.0754 (대기 비용 관점). 위 표의 계산 결과는 저자들의 실험 결과가 아니다.

### 8.3 실제 AMS의 짝지은 재생 계약에 새로 더할 항목

기존 일반 보고서의 G0~G6 계약 및 A0/A2/B를 그대로 존중하고 다음 시험을 추가한다. 현재 실제 켜져 있는 정책 A0와 동일한 detector/seed/상태를 봉인하며, 우선순위 비묶음 A2도 비교한다. 실제 UI에서 안전 노출과 인간 조치 성능은 별도로 검증한다.

| 추가 실험/계측 | 구체적으로 차단할 실패 |
|---|---|
| 1. 타이머 쌍 시험 | group_wait=0과 양수, group_interval 전후 발생 및 즉시 사라지는 중요 경보. 어떤 카드 수집/갱신 타이머도 중요 경로를 지연시키면 기각. |
| 2. 독립 의무 쌍 시험 | 시간·공정·센서가 유사한 두 독립 중요 고장을 동시에 주입. top-1 원인·공통 태그로 병합되는지 평가. |
| 3. 작업시간 효과 분리 | 동일 입력 및 동일 우선순위로 B의 화면 탐색·전환·판단시간만 변화. 카드 수는 줄어도 작업시간이 증가하는 경우를 평가. |
| 4. 역할·부재·업무 큐 | 설비 운영/정비/품질/안전 역할, 인계 및 없는 권한, 피로와 부하 이력, 교대, 임시 부재에 걸쳐 대조. 합성 분포와 실제 관측 분포는 구분. |
| 5. 정보 접근의 결함 | 렌더 지연·네트워크 끊김·오래된 상태·일반 필터·접기·알림음 차단·재연결과 ACK 경합 시험. |
| 6. 자원과 인간 의존성 | what-if 처리 중 새 중요 사건, 계산 완료까지의 불확실성, AI의 틀린 추천 및 사람의 독립 판단. |
| 7. 상태 전이 및 지연 조치 | idle/off/ramp/full, 승인된 소모품 정비, 사람/사고/차량 자연 종료. 짧다고 미발화해도 되는지는 사전 대응 의무에 따라 시험. |

기본 분모 C_s는 고정한 외생 중요 대응 의무의 집합이다. 시각 s가 아니라 연쇄 ID s를 뜻한다. 폐쇄 루프에서 정책 때문에 새로 발생한 위험은 별도 집합으로 추가 보고한다. i의 필수 독립 노출 구간 E_i, 이진 노출 v_i^P(t), 올바른 유효 대응 여부 correct_i 및 유효시각 t_e,i^P에 대해:

$$H_i^P=\mathbf1\{\exists t\in E_i: v_i^P(t)=0\},\quad
M_i^P=\mathbf1\{\neg correct_i^P\ \lor\ t_{e,i}^P>d_i\},$$

$$\Delta_i=t_{e,i}^{B}-t_{e,i}^{A2},\quad
\mathrm{MissRate}^P={\sum_{s}\sum_{i\in C_s}M_i^P\over\sum_s |C_s|}.$$

미완료는 유효시각 +infinity로 정의하고, 양 팔 미완료의 지연 차이는 정의되지 않으므로 지연 통계에서는 분리, 마감 실패로 기록한다. 비교 구간 끝이 마감 전이면 연장 관찰 또는 미판정으로 두며 성공 처리하지 않는다. C가 비면 비율은 해당 없음. 인지 마감 n_i에 대해서도 t_notice>n_i 혹은 미인지 여부를 계산한다. 신규 숨김/신규 중요 누락/새 마감 위반/개별 중요 지연 증가가 한 건이라도 확인되면 기각하며 일반 독립 작업의 새 지연 악화도 기준 계약에 따라 기각한다. 이미 실패한 기준판을 비열등성만으로 안전하다고 승인할 수 없다. 필수적으로 모든 중요 노출 및 마감 계약을 자체 만족해야 한다.

실제 사람의 변동에는 연쇄/참가자/시드 단위의 짝지은 통계를 사용한다. UI 조건 순서는 무작위 또는 교차 배정하되 같은 답을 외운 효과를 줄이기 위해 난이도가 균형 잡힌 대체 연쇄를 이용한다. 한 참가자의 수백 알람을 독립 표본으로 간주하지 않는다. 개별 지연 차이를 사전 선택한 단위로 계산하고 p50/p95/최댓값, 실패율, 새 숨김 건을 함께 보고한다. 평균 지연 개선이 일부 중요 의무 악화를 상쇄하도록 허용하지 않는다. 유한 표본에서 지연 악화 없음이 입증되지 않으면 보류. 양의 지연 허용 마진은 사용자 요청과 달라 임의로 설정하지 않았다.

[제안] 한층 엄격한 시험으로 UI 단위의 비숨김·비지연 속성을 다음처럼 자동 검증한다. 동일 raw 이벤트 순서를 공급할 때, critical flag가 참이고 경보가 아직 독립적으로 노출되어야 하는 모든 논리 시각에 해당 의무의 ID, 마감, 대응 요구를 담당자 뷰에서 찾을 수 있어야 한다. group ID와 모델 출력, 일반 랭킹에 대한 변화는 이 속성에 영향을 주지 않아야 한다. 실제 사람의 인지 자체는 자동 UI 검증으로 대체할 수 없다.

근거: https://pubmed.ncbi.nlm.nih.gov/34320859/ ; https://doi.org/10.1287/opre.2024.0754 ; https://doi.org/10.1177/00187208211032870 ; https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm ; https://www.nature.com/articles/s41597-025-04664-y .

## 9. 최근 진전 요약과 구현 우선순위

| 시기 | 신규 비교 근거 | AMS의 설계 변경 |
|---|---|---|
| 2021 | 의료 DIY 경보 분석, 경보의 실제 반복 및 지속시간 계측; 긴급 음성 구별 연구 온라인 공개 | 담당/운영 상태별 폭주·지속시간·알람 응답 수집, 위험 경보 구별과 지연의 효과 분리. https://www.jmir.org/2021/5/e26494/ ; https://pubmed.ncbi.nlm.nih.gov/34320859/ |
| 2022 | ISA 공식 목록의 TR18.2.5-2022(기존 보고서의 기준) | 장기 평가 및 감사 관점 유지. 새로운 인접 분야의 2022 실증 중 이 보고서에서 독립적으로 확인한 핵심 수치는 not found. https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards |
| 2023 | 의료 경보 지속시간/빈도의 상반된 결과; 인간-AI의 단계별 시간 압박 연구 | 단일 지표 폐기, UI/판단/계산의 예산 분리. https://pubmed.ncbi.nlm.nih.gov/37343111/ ; https://doi.org/10.1145/3610068 |
| 2024 | 실제 SOC 관측, DeCCaF, ISAHP, conformal risk control | 탐지와 대응 라벨 분리, 용량 배정, 온라인 연쇄 후보, 비안전 위험 보정. https://www.usenix.org/conference/usenixsecurity24/presentation/yang-limin ; https://arxiv.org/abs/2403.06906 ; https://proceedings.mlr.press/v238/wu24a.html ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| 2025 | 다기관 의료 관측, OpenL2D, RCAEval/OpenRCA | 운영자 이질성·부하 조건의 벤치마크, 주입 정답과 접두 로그 평가. https://pubmed.ncbi.nlm.nih.gov/40110529/ ; https://www.nature.com/articles/s41597-025-04664-y ; https://doi.org/10.1145/3701716.3715290 ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/d29b8d53678015079e1d245c023e49d2-Abstract-Conference.html |
| 2026 | NRC HSI Rev.4, feature-driven priority queuing, ICU 관측의 정식 출판, OpenRCA 2.0 | 알람-절차-상태 통합, 비안전 대기비용의 직접 최적화, 실제 응답/부하의 별도 보정, 전파 경로 평가. https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/human-system-interface-design-review-guidelines-nureg-0700/r4 ; https://doi.org/10.1287/opre.2024.0754 ; https://pubmed.ncbi.nlm.nih.gov/40626641/ ; https://microsoft.github.io/OpenRCA/ |

[제안] 작업 순서는 (1) 원장/의무/중요도/마감 정의와 독립 경로 검사, (2) 현재 기준판과 우선순위 비묶음 기준선 봉인, (3) 즉시 발화 후 증분 묶음 B와 음성 대조군 시험, (4) 운전원 역할·업무·노출/인지·실제 유효화 시간 계측, (5) 동일 시드의 실제 폐쇄루프 비교 및 사람 시험, (6) 비안전 영역의 대기비용 학습과 위험 보정이다. 진단 후보 top-1 개선이나 what-if 속도 개선은 병행할 수 있지만, 중요 경보 독립 보존을 그 성공에 종속시키지 않는다.

내부 59/65 탐지, 14/71 설비, 8/71 원인, 7/71 레버, 0/81 최종 해결의 분모가 서로 다르다는 점을 유지한다. 단순히 알람 처리량 증가가 모든 병목을 해결한다고 주장하지 않는다. 5/5 직접 정비의 물리적 효과는 조치 후보 양성 대조군, 16/92의 낮은 최상위 적중은 원인 추천 오류의 스트레스 사례로 사용한다. 기존 정비 승인 또는 자연 종료는 안전상 필요한 대응 유무의 판단과 분리한다. 0/81이 알람 폭주로 발생한 것인지에 대한 직접 근거는 **not found**.

## 10. 확인되지 않은 항목과 조사/구현 결정 공개

| not found | 이유와 후속 처리 |
|---|---|
| AMS 81개 이벤트의 초 단위 원시 알람·발화·ACK·뷰포트·실제 인지·유효 조치·마감·작업 큐 | 제공된 것은 내부 퍼널 집계. 실제 재생 결과를 추정하지 않았다. |
| 반도체 공장 12공정의 담당자별 안전 알람률, 인지·평가·대응 시간 분포 및 피로 회복 상수 | 외부 의료/IT 수치를 대입하지 않는다. |
| 반도체 실제 운전원의 동일 연쇄 그룹/비그룹 무작위 비교 데이터 | 이번 조사에서 확인 못했다. 합성 및 사용자 시험이 필요하다. |
| 작업별 위험 결과와 안전 마감, 적정 인력 예약량, 부하 임계, 허용 양의 중요 지연 마진 | 위험평가 및 현장 절차가 필요. 이번 계약에서 신규 지연 허용을 임의 설정하지 않았다. |
| ISA 유료 전문 전체 및 2026 FAA의 모든 개정 이력, NRC Rev.4의 세부 조항 전문 | 공식 공개 목록/공개 규정/기관 서지와 원칙에 한정한다. |
| 일부 논문의 전문 및 데이터 파일 | 출판사 캐시 오류, PMC/PubMed의 일부 브라우저 제한, OpenReview 페이지 접근 실패가 있었다. 다른 공식 초록/저자 arXiv/공개 HTML을 활용했다. 원문 전문을 읽지 못한 경우 그 이상의 수치·계수는 주장하지 않았다. |
| 실제 원전·항공 경보의 사람별 서비스 분포와 본 사례로 직접 전이할 계수 | 기관 지침은 설계 원칙만 옮겼다. |
| Conformal 적용에 필요한 교환가능성, Hawkes 실측 계수, 최적 정책의 손실값 및 효용 | 알고리즘 후보/합성 모델일 뿐 보정하지 않았다. |

조사에서 독자적으로 결정한 범위: 의료·IT/SOC·항공·원전·OR·금융·ML의 2021~2026 연구를 우선하고, 기존 X036의 공정산업 자료와 기본 대기행렬 공식은 반복하지 않았다. 자료 공개 설명과 일부 HTML 전문, 나머지는 공식 초록·서지로 확인했다. 공개 외부 코드를 실행하거나 실제 데이터셋을 내려받아 검증하지 않았다. 단독 실행한 것은 §8의 직접 구성한 합성 스케줄러뿐이다. 이 테스트의 시간값, 서비스 가능성, 4개 연쇄는 사용자 승인된 안전 한계가 아니라 음성 대조군 검출을 위한 임의의 실험 입력이다. 보고서의 수학적 지표/배정/보정/게이트는 TAKT 적용 제안이지 표준 적합성 인증이나 실공장 안전 검증이 아니다. 현장 배치에는 위험 분석과 안전 담당자의 독립 검토가 필요하다.

## 11. 이 시각에서 바뀌는 것 → 근거 URL

| TAKT / AMS에서 바꿀 것 | 지원하는 주요 신규 출처 URL |
|---|---|
| 검출 정확성과 대응 필요성·실행 가능성을 별개 라벨로 기록 | https://www.usenix.org/conference/usenixsecurity24/presentation/yang-limin ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm |
| 중요 신호를 독립 구별하고 인지 마감과 실제 유효 대응 마감 분리 | https://pubmed.ncbi.nlm.nih.gov/34320859/ ; https://www.govinfo.gov/content/pkg/CFR-2025-title14-vol1/xhtml/CFR-2025-title14-vol1-part25-subpartF-subjectgroup-id958.html ; https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/human-system-interface-design-review-guidelines-nureg-0700/r4 |
| 중요 경보 group_wait/업데이트 대기 금지, 일반 증상 즉시 카드 후 덧붙이기 | https://prometheus.io/docs/alerting/latest/configuration/ ; https://pubmed.ncbi.nlm.nih.gov/34320859/ |
| 역할·업무·경보 노출 이력별 실제 서비스시간·인지/ACK/행동을 분리 측정 | https://pubmed.ncbi.nlm.nih.gov/40110529/ ; https://pubmed.ncbi.nlm.nih.gov/40626641/ ; https://www.jmir.org/2021/5/e26494/ |
| 비안전 작업의 대기비용과 인력용량을 직접 최적화, 불능 상태는 표시 | https://doi.org/10.1287/opre.2024.0754 ; https://arxiv.org/abs/2403.06906 ; https://www.nature.com/articles/s41597-025-04664-y |
| 시간 이벤트 관계는 후보 생성에만 쓰고 원인 정답/조치 의무 보존, 보정은 비안전 영역에 한정 | https://proceedings.mlr.press/v238/wu24a.html ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://doi.org/10.1145/3701716.3715290 |
| 공개 데이터는 목적에 맞춰 분리 사용, 다른 업종의 부하를 공장 상수로 전이하지 않음 | https://zenodo.org/records/4560041 ; https://www.physionet.org/content/challenge-2015/1.0.0/ ; https://www.nature.com/articles/s41597-025-04664-y |
| 동일 고장 연쇄에서 타이머·오병합·비선점 시간 증가를 독립 음성 대조군으로 추가, 중요 숨김·미응답·대응 지연 증가 시 기각 | https://prometheus.io/docs/alerting/latest/configuration/ ; https://doi.org/10.1177/00187208211032870 ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://doi.org/10.1287/opre.2024.0754 |
