---
id: X030-webgpt-adjacent
question_id: X030
domain: dispatch-loading
source: webgpt-adjacent
title: 도크 안전 인터록과 조기 출발 방지
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #6 — 도크 체류시간을 줄이는 정책이 안전 확인 절차를 생략하지 못하게 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X030 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X030 보완 연구보고서 — 비동기 도크 안전을 철도 연동·분산 제어·산업 통신·항공 지상조업·최적화에서 다시 설계하기

조사 기준일: 2026-11-28. 딥리서치 미사용. 기존 일반 조사 원문을 GitHub master에서 열람했다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X030/webgpt.md, 읽은 blob SHA e9b23a45bff2fe9ec051ef70b56723b89b9cd698). 기존 보고서는 OSHA와 국가별 법규, 구속/건넘판/점유/허가의 단일 방문 상태기계, Python 전수검사, 비용 및 적재 판정을 이미 다룬다. 여기서는 그 결과를 전제로 삼고, 기존 보고서에 없는 최근 인접 분야의 자료와 검증 범위의 확장만 다룬다. 기존 보고서의 45개 상태 결과를 새 모델의 결과와 직접 성능 비교하지 않는다.

## 0. 핵심 결론: 무엇이 달라지는가

도크를 단순히 작업 완료를 기다리는 장소가 아니라, **물리 상태에 대한 불완전한 관측을 갖고 서로 다른 권한의 행위자가 메시지를 교환하는 안전 임계 분산 시스템**으로 정의한다. 배차 최적화기가 언제 출발하면 좋은지를 정하고, 별도의 안전 감독기는 지금 출발할 수 있는지를 정한다. 감독기 자체의 명령과 실제 기계 동작 및 그 피드백도 분리한다.

| 인접 분야 | 새로운 도입 요소 | 적용 판정과 원문 |
|---|---|---|
| 철도 연동장치 | 독립 도크 검증과 공유 자원 경계의 구성적 검증 | 채택. Haxthausen & Fantechi, 2023, Formal Aspects of Computing; Haxthausen 외, 2026, European Transport Research Review. https://doi.org/10.1145/3549736 ; https://doi.org/10.1186/s12544-026-00798-1 |
| 이산사건 감독제어 | 지연된 관측으로 가능한 실제 상태의 집합을 추정하고 모든 가능 상태에서 안전한 동작만 허용 | 채택. Liu 외, 2022, IEEE Transactions on Automatic Control. https://xiangyin.sjtu.edu.cn/Paper/22TAConline.pdf |
| 산업 안전 통신 | 방문 식별·메시지 순번·피드백·타임아웃·불확실값 처리 | 채택. IEC 61784-3:2021 및 2024 개정; OPC UA Safety. https://webstore.iec.ch/en/publication/92494 ; https://reference.opcfoundation.org/specs/OPC-10000-15/5.3 |
| 항공 지상조업 | 일정/이동 승인과 현장 인원 철수·결합 해제 허가 구별, 수신 확인과 시야·통신 손실 대응 | 채택. NASA ASRS, 2022; 프랑스 BEA, 2021 발행. https://asrs.arc.nasa.gov/publications/callback/cb_515.html ; https://bea.aero/fileadmin/user_upload/BEA2019-0413.en.pdf |
| 안전 ML | 정책의 학습·점수와 독립된 안전 차단기(shield), 부분 관측 | 채택; 차단기 제거는 보류. Carr 외, AAAI 2023 및 IEEE OJCS 2025. https://doi.org/10.1609/aaai.v37i12.26723 ; https://doi.org/10.1109/OJCSYS.2025.3611725 |
| 항만 OR·수송경제 | 불확실한 체류시간과 트랙터-화물 분리, 계약 지연과 실제 자원 점유 비용 구분 | 채택; 단가는 보정 필요. https://doi.org/10.1177/03611981211029643 ; https://doi.org/10.1016/j.cie.2024.110307 ; https://trid.trb.org/View/2427471 |

**자체 실행 결과:** 두 번의 연속 방문, 두 작업자, 장치 명령/완료/피드백 분리, 이전 허가의 ACK 재생, 운전자의 캐시된 녹색 신호, 감지 고장과 복구를 포함한 유한 추상모델을 Python으로 실제 전수 검사했다. 정상 모델은 도달 상태 323개, 상태×이벤트 9,044개, 위험 출차 0개, 허가 절차 위반 0개, 점유 중 위험 장치 상태 전이 0개였다. 두 방문 완료 상태는 모든 323개 상태에서 도달 가능한 경로가 있었다(존재적 진행성). 다섯 가지 의도적인 결함 모델은 모두 독립적인 검증 오라클로 검출했다. 세부 조건·코드·한계는 §7. 이 수는 독립 연구의 성능 지표나 실제 사고율이 아니며 전체 TAKT 제품에 대한 검증이 아니다.

### 0.1 근거 등급과 연구 경계

- [확립] 수학적 정리, 형식 모델 검증 방법, 공식 법규의 확인 가능한 문언. 적용 가정을 반드시 명시한다.
- [연구] 동료심사 연구에서 제시한 결과 또는 실험. 다른 산업의 성능값을 도크로 직접 옮기지 않는다. 초록만 확인한 경우 별도 표시한다.
- [공식/관행] 감독기관의 지침·사고 기록, 공개 산업 규격, 실무 도구 문서. 법적 의무 또는 보편적 보급률과 구분한다.
- [논쟁/제한] 물리 파손·무검출 센서 고장·통신 불능·모형 오류 아래에서도 무조건 안전하다는 주장, ML만으로 안전을 보장한다는 주장, 지연과 사고의 인과효과 일반화는 채택하지 않는다.
- [제안/실행] 본 보고서의 상태기계·수식·코드·합격 계약 및 합성 입력. 외부 문헌이 동일한 도크 구현을 검증했다는 뜻이 아니다.
- [미확인] not found는 이번 검색과 접근 범위에서 근거를 확인하지 못했다는 의미로, 부재 자체의 입증이 아니다.

프로젝트 가정: 자동차 부품 수거/인도 시뮬레이션, 30초/tick 비용 장부, 안전 이벤트의 tick 내부 순서 보존, 동일 시드 짝비교. 도크 하나당 방문 하나를 기본 검증 단위로 하고, 정류장마다 새로운 방문 세션을 만든다. 지게차·작업자는 서로 다른 점유 주체로 표현한다. 물리 장치의 실제 상태와 관측 상태를 구분한다. 현장 PLC에 곧바로 배포하는 설계가 아닌 게임 엔진 안전 논리의 제안이다. 기존 코드의 실제 구현, 해당 공장별 장치 사양과 고장 분포는 not found.

## 1. 2021–2026년 인접 분야 연구 지도

| 연도 | 저자·발표처 | 원문에서 확인한 핵심 | 도크 적용 및 제한 | 출처 |
|---|---|---|---|---|
| 2021(2022 출판) | Ignacio D. Lopez-Miguel, Jean-Charles Tournier, Borja Fernandez, ICALEPCS 2021, JACoW, 248–252 | CERN PLCverif: 실제 PLC 코드와 요구사항을 형식 모델로 변환하여 검사하는 공개 도구의 발전 | 설계 모형만 검사하지 말고 구현 reducer도 추출·검증. PLC 전용 언어를 TS에 직접 적용할 수 없음 | https://doi.org/10.18429/JACoW-ICALEPCS2021-MOPV042 ; https://cds.cern.ch/record/2809571/files/document.pdf |
| 2021 | Corinna Krebs, Jan Fabian Ehmke, EURO Journal on Transportation and Logistics 10, 100043 | 축중과 경로/2D·3D 적재의 동시 타당성 검사; 물품 배치 단계별 축중 검사 필요 | 매 정류장뿐 아니라 적재·하역 개별 단계의 재검사 | https://doi.org/10.1016/j.ejtl.2021.100043 |
| 2021 | Mohammad Torkjazi, Nathan N. Huynh, Transportation Research Record 2675(12) | 실제 미국 항만 체류시간 자료를 이용한 확률적 트럭 예약 모델 및 표본평균근사(SAA); 확인 범위 초록 | 확률적 대기 최적화와 안전 허가의 분리. 자동차 공장 지연 분포는 별도 | https://doi.org/10.1177/03611981211029643 |
| 2022 | Zhaocong Liu, Xiang Yin, Shaolong Shu, Feng Lin, Shaoyuan Li, IEEE Transactions on Automatic Control 67(5), 2314부터 | 네트워크 제어 지연 아래에서 과거 제어 결정을 이용해 폐루프 상태 추정 | 구속 명령의 발송과 작동 완료를 분리하고 가능 상태 집합으로 판단 | https://xiangyin.sjtu.edu.cn/Paper/22TAConline.pdf |
| 2022 | Davide Basile, Maurice H. ter Beek, Alessio Ferrari, Axel Legay, International Journal on Software Tools for Technology Transfer | ETCS full moving block을 UPPAAL 및 통계적 모델 검사로 분석; 다수 열차 단일 노선 시나리오 | 시간 제약 모델과 반복 확률 실험을 서로 구분 | https://doi.org/10.1007/s10009-022-00653-3 |
| 2023 | Anne Elisabeth Haxthausen, Alessandro Fantechi, Formal Aspects of Computing 35(1), article 4 | 전역 예약 정보를 적절하게 추상화한 부분 연동장치의 검증으로 전체 안전을 추론 | 공유 야드·지게차·트레일러 경계 조건이 필요한 근거 | https://doi.org/10.1145/3549736 |
| 2023 | Yunfeng Hou, Qingdu Li, arXiv:2308.16545, 공개 프리프린트 | 통신 지연/유실을 포함하는 분산 시간 이산사건 감독 제어 및 비차단 조건 | 별도의 통신 오토마톤 설계. 최종 동료심사 발표처는 이번 조사 not found | https://arxiv.org/abs/2308.16545 |
| 2023 | Steven Carr, Nils Jansen, Sebastian Junges, Ufuk Topcu, AAAI 37(12), 14748–14756 | 부분 관측에서 모형 기반 shield와 RL 결합, 논문 실험에서 안전 및 학습 성능 개선 | 비용 기반 배차를 변경해도 안전 가드 유지 | https://doi.org/10.1609/aaai.v37i12.26723 |
| 2024 | Jiayuan Liang, Yanwei Zang, Wenbiao Zhang, Chaohui Gong, Lachlan L.H. Andrew, Hanran Zhang, Weilin Wang, European Journal of Control 80A, 101069 | 사건뿐 아니라 지연된 상태 관측에 대한 감독기 존재성 검사(초록 확인) | 관측되지 않은 사건 이력과 늦은 센서 상태의 구분 | https://doi.org/10.1016/j.ejcon.2024.101069 |
| 2024 | IEC TC65/SC65C, IEC 61784-3:2021+AMD1:2024 | 분산 산업 네트워크의 안전 관련 통신에 black-channel 원칙 적용 | 안전 메시지 검증 프로토콜 요구사항을 구체화. 표준 전문 인증 규정은 not found | https://webstore.iec.ch/en/publication/92494 |
| 2024 | Ying Huang, Zhihong Jin, Pinqi Liu, Wenting Wang, Douhang Zhang, Computers & Industrial Engineering, 110307 | 항만 컨테이너 운송의 예약과 분리 운송 통합 스케줄링(초록 확인) | 트랙터와 적재 트레일러의 별도 이용시간·예약을 최적화; 도크의 구속·결합 안전 논리로 대체 불가 | https://doi.org/10.1016/j.cie.2024.110307 |
| 2024 | Davies K. Bett, Islam Ali, Mohamed Gheith, Amr Eltawil, Logistics 8(3), 80 | 컨테이너 터미널의 dual transactions와 혼잡을 반영한 시뮬레이션 기반 예약 최적화(초록 확인) | 수거·인도를 동일 방문에 결합하는 성능 연구 | https://doi.org/10.3390/logistics8030080 |
| 2024 | Alex Leslie, Dan Murray, American Transportation Research Institute, Costs and Consequences of Truck Driver Detention | 실제 지연 조사 및 비용·속도 연관성; 공식 요약 및 TRID 확인 | 지연 비용과 부작용 계측. 도크별 안전 타이머로 쓰지 않음 | https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; https://trid.trb.org/View/2427471 |
| 2025 | Maurice H. ter Beek, Software and Systems Modeling 24, 1935–1954, Expert Voice | 철도 형식검증 도구의 산업 적용과 사용성·모델 변환 문제 | 모형 의미를 현장 용어로 검토하고 요구사항과 코드 대응을 문서화 | https://doi.org/10.1007/s10270-025-01276-3 |
| 2025 | Steven Carr, Georgios Bakirtzis, Ufuk Topcu, IEEE Open Journal of Control Systems 4, 373–384 | POMDP shield를 요구사항별로 구성해 확장성을 개선한 실험 | 도크/차량/공유 자원 안전 차단기 구성. 독립 지역 차단기의 단순 합이 전역 안전인 것은 아님 | https://doi.org/10.1109/OJCSYS.2025.3611725 ; https://arxiv.org/abs/2509.12085 |
| 2026 | Anne E. Haxthausen, Alessandro Fantechi, Gloria Gori, Sofie-Amalie Petersen, Óli Kárason Mikkelsen, European Transport Research Review 18, article 38, 2026-06-11 | 안전한 네트워크 분해의 반복·자동화와 실험, 분해 가능 조건 하의 검증 확장성 개선 | 여러 도크를 안전하게 나눠 검증하는 절차의 최근 참고. 증명의 조건을 우리 시스템에서 따로 확인해야 함 | https://doi.org/10.1186/s12544-026-00798-1 |

문헌 선택은 최신 연도가 아니라 전이 가능성과 1차 근거를 기준으로 했다. 예를 들어 2026 철도 분해 논문은 §6에서 두 분해기 구현의 일치를 실험했지만 알고리즘 자체의 형식적 정확성 증명을 수행하지 않았다고 밝힌다. 따라서 이를 참조하더라도 우리 도크 자동 분해기의 검증을 생략하지 않는다. 원문: https://link.springer.com/article/10.1186/s12544-026-00798-1 . 2026년 도크 전용 안전 상태기계와 공개 실차 검증 데이터의 결합 사례는 not found.

## 2. 제어 이론: 부분 관측과 감독 제어로 바꾸기

### 2.1 플랜트와 감독기

[확립 방법/연구] Liu 외(2022)는 지연이 있는 네트워크 제어에서 관측 사건만이 아니라 기존 제어 결정도 고려하는 상태 추정을 다룬다. Hou·Li(2023 프리프린트)는 통신 지연 및 손실을 자체 오토마톤에 포함한다. Liang 외(2024)의 초록은 사건 관측과 상태 관측이 모두 지연될 수 있는 경우를 다룬다. 근거: https://xiangyin.sjtu.edu.cn/Paper/22TAConline.pdf ; https://arxiv.org/abs/2308.16545 ; https://doi.org/10.1016/j.ejcon.2024.101069 .

[제안] 도크 플랜트를 다음과 같이 둔다.

$$
G=(X,\Sigma,\delta,x_0,X_m),\quad
\Sigma=\Sigma_c\mathbin{\dot\cup}\Sigma_u.
$$

X는 물리 상태와 통신 채널을 포함한 유한 상태 집합, Sigma는 사건의 집합, delta는 가능한 상태 전이, x0는 초기 상태, Xm은 방문 완료 상태 집합이다. Sigma_c는 제어할 수 있는 사건(출차 승인, 진입 허용, 판 전개 명령 등), Sigma_u는 제어할 수 없거나 명령으로 발생을 막을 수 없는 사건(센서 단선, 메시지 유실, 실제 장비 고장, 운전자 오조작 등)이다. 모두 집합 또는 무차원 상태이며 시간은 별도로 초 단위 시계를 갖는다.

안전 허용 언어 K를 실제 안전 조건을 지키는 사건 문자열의 집합으로 정의하고, 접두사 폐포를 \bar K, 플랜트의 생성 언어를 L(G)라 하면 다음 식을 감독제어의 설계 검사로 사용한다.

$$
\bar K\Sigma_u\cap L(G)\subseteq\bar K .
$$

뜻: 안전 문자열 뒤에 발생 가능한 비제어 사건을 추가하면 여전히 허용 언어 안이어야 한다. 이 조건을 만족하지 못하는 고장(예: 파손으로 구속이 풀리고 강제 이동 발생)이 모델에 들어오면 소프트웨어 감독기만으로 K를 보장할 수 없다. 물리적 방어, 안전 정지, 고장 격리를 별도로 모델링하고 사고를 은폐하지 않는다. 관련 네트워크 감독제어의 기존 이론 배경: Feng Lin, 2014, SIAM Journal on Control and Optimization 52(2), 1276–1298, https://doi.org/10.1137/130914942 . 이 식은 지연·부분 관측 환경에서 충분조건 전체가 아니며, 도크에 맞춘 단순 필요조건 검사다.

### 2.2 지연된 증거에서 가능한 물리 상태 집합 구성

$$
B_i(h_i)=\{x\in X:\exists s,\ \delta(x_0,s)=x,\ O_i(s)=h_i\}.
$$

i는 배차원, 로더, 도크 제어기 또는 운전자; h_i는 해당 주체가 본 사건/수신 메시지/자체 행동의 이력; O_i는 해당 주체에게 전달 가능한 정보만 남기는 관측 함수; B_i는 가능한 상태 집합(확률 아님)이다. 관측이 끊어져 안전 여부가 불명확하면 B_i에서 위험 상태를 임의로 제거하지 않는다.

$$
A_{\rm safe}(B_i)=\{a\in A:\forall x\in B_i,\ \forall x'\in Post(x,a),\ x'\in S\}.
$$

A는 후보 행동 집합, Post(x,a)는 실제 행동 및 허용된 고장/지연 결과로 갈 수 있는 상태 집합, S는 안전 상태 집합이다. 한 단계뿐 아니라 이후 위험을 차단해야 하는 경우 S 대신 안전하게 유지 가능한 불변 집합 W를 사용한다. 유한 모델에서 후방 고정점으로 W를 구할 수 있다. 이 식은 본 보고서의 set-based 안전 필터 제안으로, 확률을 임의로 채우지 않는다.

| 관측 주체 | 알고 있는 정보 | 모르거나 믿어서는 안 되는 정보 | 적용 방법 |
|---|---|---|---|
| 배차원 | 목적지, 시간 창, 방문 예약, 운송 정책, 공개 상태 | 점유·판·실제 구속 상태 | move request만 보냄 |
| 하역자/책임자 | 작업자 출입·화물 이동 기록·작업 완료 | 운전자 메시지 수신 여부 | 출입 폐쇄·작업 종료의 독립 확인 |
| 도크 감독기 | 센서와 장치 피드백의 값/시각/유효성, 방문 세션, ACK | 미관측 실제 사람, 파손, 센서 무검출 오류 | 가능 상태 전체가 안전한 경우만 허가; 불명확하면 보류 |
| 운전자 | 본인 차량, 수신 신호, 로컬 표시와 현재 방문 | 수신 후 현장 상태가 유지되었는지 | 수신 신호에 식별자를 붙여 응답, 실제 이동은 감독기에서 재검사 |
| 시뮬레이션 검증기 | 실제 물리 상태, 위치·점유, 권한·메시지 상태 | 해당 정보를 정책에 누출하지 않음 | 안전 오라클로만 사용 |

전이 지연이나 유실을 고려한 감독제어의 방법론이 위 권한 배분을 지지하나, 표의 구체 권한은 본 프로젝트 설계다. 출처: https://xiangyin.sjtu.edu.cn/Paper/22TAConline.pdf ; https://arxiv.org/abs/2308.16545 ; https://doi.org/10.1609/aaai.v37i12.26723 .

### 2.3 PLC 명령/실제/피드백: 3단계를 각각 계측한다

[제안] restraint와 plate는 각각 commanded → moving → actual_done → feedback_confirmed(또는 fault/unknown)로 나타낸다. release 명령이 전송되었다고 구속이 풀렸다고 간주하지 않는다. 반대로 정상적인 해제 피드백이 도착하기 전에 감독기가 시점 추정만으로 출차를 승인하지 않는다.

예를 들어 P=HOME_CONFIRMED, R=RELEASED_CONFIRMED라는 관측값은 실제 P=HOME, R=RELEASED와 독립적으로 기록한다. 실제 상태에 대한 후속 센서 검증이 유효해야 한다. H가 fault이면 기존 permit·ACK를 즉시 무효화하고 신규 진입과 이동을 금지한다. 이미 들어간 작업자의 안전한 철수 및 물리 안전 확보는 가능한 절차로 남긴다. 구속 자체가 파손되는 사건은 소프트웨어 허가와 다른 물리 사건이다.

실제 PLC 프로그램과 요구사항을 변환해 모델 검사하는 도구 사례: Lopez-Miguel 외, ICALEPCS 2021/2022, https://doi.org/10.18429/JACoW-ICALEPCS2021-MOPV042 ; 도구 사용자 문서 https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/ . 도구의 공개 존재와 검증 방법의 근거이지 특정 도크의 PLC 인증 자료는 아니다.

## 3. 산업 안전 통신과 분산시스템: 승인 자체를 오래된 정보로 취급

### 3.1 IEC/OPC UA의 오류 분류를 도크 메시지 시험에 옮긴다

[공식 규격/관행] IEC 61784-3:2021과 2024-04-19 발행 개정 통합판은 제조·공정 제어 등 분산 산업 통신의 안전 관련 메시지에 black-channel 접근법을 다룬다(유료 전문의 조문별 세부 시험값은 not found). OPC UA Part 15 Safety §5.3 공개 원문은 monitoring number, timeout 및 수신 확인, 공급자 식별, 데이터 무결성의 조합과 오류별 조치 및 fail-safe 대체값을 명시한다. 출처: https://webstore.iec.ch/en/publication/62095 ; https://webstore.iec.ch/en/publication/92494 ; https://reference.opcfoundation.org/specs/OPC-10000-15/5.3 .

| 오류군(공개 규격의 범주를 재구성) | 우리 사건 시험 | 허용 결과 |
|---|---|---|
| 손상·삽입 | 잘못된 trailerId, visitId, 조작된 payload | 검증 실패, 허가 금지 |
| 유실·지연 | ACK 미도착, 실제 피드백 미도착 | unknown/hold; timeout은 허가 취소·재확인이지 성공이 아님 |
| 중복·역순 | CLOSE/REOPEN, 두 번 받은 ACK, 이전 세대 ACK | 순번 및 세대 검증; 같은 메시지 재적용은 부작용 없음 |
| 잘못된 주소·송신자 | 다른 도크의 완료 또는 운전자 확인 | 수신 대상/발행 권한 불일치 거부 |
| 빈번한 통신 실패 | 연속 유실 및 fault | 통행 안전 조건을 만족하지 않는 대체값, 재시도/사람 개입 |

이는 OPC UA 규격이 이 도크의 비즈니스 ACK를 강제한다는 주장이 아니다. 표의 시험과 필드 구성은 응용 설계다. 원문 §5.3: https://reference.opcfoundation.org/specs/OPC-10000-15/5.3 .

### 3.2 토큰 구조와 권한의 수명

[제안] token을 (dock, visit, trailer, tractor, driver, epoch, seq, expiry, issuer)로 둔다. epoch는 재예약·복구·재진입 시 갱신되는 세대, seq는 세대 안에서 메시지/승인 순서, expiry는 로컬 단조 시계의 만료 시점 [s]이다. 관측 데이터는 value, quality, sampleTime[s], epoch, source를 함께 갖는다.

$$
Valid(a,t)=[a.key=k_{\rm current}]\land[a.seq=seq_{\rm permit}]
\land[t\le t_{\rm expiry}]\land Auth(a)\land Integrity(a).
$$

a는 수신 ACK, k_current는 현재 도크·방문·트레일러·트랙터·운전자·세대 묶음, t는 로컬 시뮬레이션 시간[s]. Auth·Integrity는 발행자 권한과 메시지 무결성 검사(무차원 불리언). ACK와 이동 요청의 검증은 수신 시뿐 아니라 실제 commit 직전에도 수행한다. 토큰 만료가 장치 실제 안전을 보증하지 않는다. 보안 위협 모델까지 필요할 경우 별도 인증 설계가 필요하며 CRC만으로 악의적 발신자 인증을 대신하지 않는다.

$$
T_{\rm response,max}=T_{\rm sense}+T_{\rm comm}+T_{\rm compute}
+T_{\rm actuator}+T_{\rm feedback}+T_{\rm margin}\quad [s].
$$

각 항은 요구한 안전 반응에 필요한 센싱·통신·계산·작동·피드백 지연 및 여유의 최악 상한[s]으로 설계하는 예시다. 직렬 경로를 가정한 보수적 합이며 병렬화되면 경로 최대값 등 별도 분석이 필요하다. 이 합계가 위험 발생 허용 시간보다 작아야 한다. 실제 도크별 상한, 감지·반응 시간, 통신 watchdog 추천값, 실제 허가 TTL: not found. 30초 시뮬레이션 틱을 현장 안전 응답시간으로 사용하면 안 된다. 관련 원칙 근거: https://webstore.iec.ch/en/publication/92494 ; https://reference.opcfoundation.org/specs/OPC-10000-15/5.3 .

### 3.3 분산 트랜잭션과 구현 검증

[관행] 공개 P 프레임워크는 통신하는 상태기계의 모델링·이벤트 경합 검사·반례 추적과 실행 로그 감시 기능을 소개하고, Two Phase Commit과 Failure Detector 튜토리얼을 제공한다. 도구 사이트가 설명하는 AWS 활용은 도구 개발 측의 산업 사례이며, 독립적인 도크 효과 검증은 아니다. https://p-org.github.io/P/ ; https://p-org.github.io/P/tutorial/twophasecommit/ ; https://p-org.github.io/P/tutorial/failuredetector/ .

[제안] 출차는 논리상 prepare(작업장 폐쇄·철수 검증·판 수납·구속 해제 피드백), authorize(현재 방문의 허가와 확인), commit(현재 상태 및 토큰을 재검사한 물리 이동)로 구분한다. 준비 중 장애가 생기면 permit을 취소한다. 복구된 데이터베이스의 커밋과 달리 이미 일어난 차량 이동은 롤백으로 되돌릴 수 없으므로 실제 actuator가 실패했을 때 재시도/복구 사건을 분리한다. 2PC를 그대로 구현하거나 통신 장애 시 무조건 비차단을 약속하지 않는다.

권장 인터페이스: DispatchRequested → DockPrepare → PhysicalFeedback → IssuePermit → DriverReceived → DriverAckReceived → MoveAttempt → MoveCommit/Reject. 과거 허가를 가진 다른 프로세스가 나중에 도착하는 상황은 세대가 바뀌면 거부한다. 단일 reducer 안의 원자적 commit 또는 version 비교 후 적용을 제안한다. P 튜토리얼의 구체 코드를 복제하지 않고, §7 Python 모델로 이를 확인했다.

## 4. 철도·항공의 위험 통제에서 무엇을 가져올 것인가

### 4.1 철도: 자원 단위 검증과 경계 조건

[연구] Haxthausen·Fantechi(2023)는 규모가 큰 연동장치의 전역 예약 상태를 적절히 추상화하여 부분별 안전 검증에서 전체 안전을 도출하는 방법을 제안한다. 2026년 후속 연구는 조건을 충족하는 부분 분해를 재귀적으로 적용하는 절차와 도구 실험을 보여준다. Basile 외(2022)는 ERTMS/ETCS 새 moving-block 사양을 시간 오토마톤과 통계적 분석으로 검토했다. 출처: https://doi.org/10.1145/3549736 ; https://doi.org/10.1186/s12544-026-00798-1 ; https://doi.org/10.1007/s10009-022-00653-3 .

[제안] 각 도크의 local safety 외에 공유 자원의 global invariants를 둔다.

$$
\forall d,t:\ \sum_{v\in Visits}\mathbf1[occupies(v,d,t)]\le1,
$$

$$
\forall k,t:\ \sum_{r\in Trailers}\mathbf1[coupled(k,r,t)]\le1,\quad
\forall r,t:\ \sum_{k\in Tractors}\mathbf1[coupled(k,r,t)]\le1.
$$

d는 도크, t는 시간, v는 방문, k는 트랙터, r은 트레일러, 지시 함수의 합은 개수(무차원). 트레일러와 화물 보유권은 아래 §5에서 별도 보존한다. 모델 조합은 도크별 계약 A_d(환경 가정)와 G_d(안전 보장)로 표현한다. 공유 자원 검증을 먼저 해야 A_d가 다른 부분에서도 성립함을 보일 수 있다. 각 도크의 검사만 통과한다고 전체 안전이 자동으로 따라오지 않는다. 공유 지게차, 구역 통행, 야드 트랙터, 도크 간 이동 경로에 대한 경계 가정을 검토한다.

철도의 이동 권한·선로 예약을 도크의 점유·차량 이동으로 추상화하는 것은 유용하지만 철도 SIL 요구수준, 궤도 검지기, 열차 제동 거리, 특정 신호 운영규정을 그대로 트럭에 적용하지 않는다. 이들 공장의 실제 도크에 대한 안전수준 및 철도 기준 준용 의무: not found.

### 4.2 항공: 허가·현장 철수·이동의 분리

[공식 사례] NASA ASRS CALLBACK 515(2022년 12월)는 푸시백 시 지상조업팀과 승무원 간의 통신 실패 및 절차 준수 문제를 자발적 보고 사례로 보여준다. https://asrs.arc.nasa.gov/publications/callback/cb_515.html . 이 사례 모음은 전체 푸시백 분모나 사고 확률을 제공하지 않는다.

[공식 사고 조사] BEA2019-0413, 2019-07-24 발생, 2021년 보고서 발행: 항공기 푸시백 결합 해제 작업 중 항공기가 이동하면서 지상 작업자가 다친 사례. 이 보고서는 지상조업 관계자들의 작업 단계와 제동 상태를 구분하여 설명한다. https://bea.aero/fileadmin/user_upload/BEA2019-0413.en.pdf .

| 항공과의 구조적 대응 | 도크의 구체 변경(제안) | 옮기지 않을 부분 |
|---|---|---|
| 이동 승인과 지상 작업 절차가 다름 | 배차원 요청이 하역 책임자의 철수 증거를 대체하지 못함 | 항공 교신 문구, 활주로 규칙 |
| 교신 단절 | ACK를 기다리는 동안 신호가 낡을 수 있음; 확인 실패 시 hold | 항공 장비 통신 시간·주파수 |
| 견인 장치 결합/분리 | 트랙터 단독 이동, 트레일러 이동, 결합 상태를 구별하고 각각 위험 구역을 확인 | 항공 견인 장치의 정격·기구 설계 |

근거는 위 두 공식 사례의 정성적 교훈이며 도크 사고 원인과 동일하다는 주장이 아니다.

### 4.3 새로운 OSHA 사례 및 두 시드 검증

기존 보고서와 중복하지 않기 위해 시드 문서는 범위 확인에 한정하고, 추가 사고/집행 자료를 회귀 벡터로 쓴다.

| 자료 | 원문 확인한 내용 | 검사로 변환 | URL |
|---|---|---|---|
| OSHA eTool Load Handling, 공식 운영 지침 | 화물의 안정·용량 및 트레일러/철도 차량 하역 시 안전 준비에 관한 지침. 법규 인용과 권고가 혼재 | 화물 검사와 출차 허가는 서로 다른 상태 | https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling |
| OSHA STD 01-11-007, 1981-08-05, 공식 집행 지침 | 기계식 구속이 바퀴 고임과 동등한 보호를 제공하고 조건을 만족할 경우의 집행 처리; 손상 장치를 사용에서 제외 | 구속 유효성, 손상/고장 시 허가 금지 | https://www.osha.gov/enforcement/directives/std-01-11-007 |
| 미국 OSHA 사고 139661.015, 2021-09-22 | 트레일러에서 지게차를 운전하던 작업자가 차량 이동으로 떨어진 사례 | f>0인 상태에서 출차 요청, 지게차 1명 이상 남았을 때 거부 | https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=139661.015 |
| OSHA citation 1643961.015/01001, 2023-01-11 발생 위험, 2023-07-11 발행 | 집행 문구가 지게차 하역 중 도크의 트랙터/트레일러 이동 방지 수단 미실행 및 작업자 추락 위험을 기록 | 실제 restraint 불충족, 이동이 허용되면 실패 | https://www.osha.gov/ords/imis/establishment.violation_detail?citation_id=01001&id=1643961.015 |
| OSHA citation 1735166.015/01001, 2024-03-15 위험, 2024-04-25 발행 | 하역 중 차량이 빠져나가면서 지게차 및 작업자가 추락했다고 기술; 브레이크와 고임 관련 지적 | 하역 중 이동, brake/구속 증거 없는 작업 시작 차단 | https://www.osha.gov/ords/imis/establishment.violation_detail?citation_id=01001&id=1735166.015 |

2024 기록은 OSHA 원문 검색 본문을 확인했으나 직접 열기 요청은 캐시 미스였다. 2021 사고와 2023 집행 기록은 직접 열었다. 사건 당시 PLC 로그, 구속장치 종류, 운전자-하역자 교신 로그, 센서 지연 및 사고의 정확한 인과 기여율은 not found. 사건별 기술을 규정 위반 범위 밖으로 일반화하지 않는다.

미국 연방 법규의 적용은 29 CFR 1910.178 및 1910.26을 기준으로 하고 CMV 및 FMCSA 선점 해석 등은 기존 조사와 동일하게 유의한다(https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://www.osha.gov/laws-regs/standardinterpretations/2011-03-07). OSHA의 적용을 유럽·한국·일본 현장의 법적 요구와 동일시하지 않는다. ACK, 토큰, 현재 방문의 디지털 피드백, 두 작업자 모델 및 재검사 규칙은 이 연구의 설계 가정이다. 기존 국가별 법규 표를 반복하지 않는다.

## 5. 운영연구: 매 정류장과 개별 하역 후 다시 계산하는 타당성

### 5.1 운송-적재-안전 허가의 합성

[연구] Krebs & Ehmke(2021)는 차량 경로와 화물 배치에 축중을 함께 반영하고 개별 물품 배치 후 축중을 검사해야 함을 설명한다. 화물 제거도 축 하중을 악화시킬 수 있음을 다룬다. 논문은 세미트레일러 관련 새 시험 인스턴스 80개와 상세 배치 결과, 검증기를 언급한다. 원문: https://www.sciencedirect.com/science/article/pii/S2192437621000157/pdf ; DOI https://doi.org/10.1016/j.ejtl.2021.100043 . 논문이 제시하는 공개 결과·검증기 주소: https://github.com/CorinnaKrebs/Results ; https://github.com/CorinnaKrebs/SolutionValidator . 이번에는 논문 내 링크를 확인했으며 저장소 파일 다운로드, 라이선스 검토 및 실행은 하지 않았다.

[제안] 출차 가능 집합을 아래처럼 교집합으로 정의한다.

$$
\mathcal F_s=\mathcal F_{\rm load}(s)\cap\mathcal F_{\rm route}(s)
\cap\mathcal F_{\rm coupling}(s)\cap\mathcal F_{\rm dock}(s).
$$

s는 현재 방문 또는 그 중간 화물 전이 단계, 각 F는 해당 조건을 충족하는 후보 행동의 집합. 출차 비용이 낮아도 어느 한 집합의 조건을 벗어나면 불가능하다. 다음 정류장의 manifest를 예약하는 것은 F_dock의 구성 요소가 아니다. 반대로 도크 허가만으로 과적·화물 고정·납품 순서 위반을 허용하지 않는다.

화물 재고 벡터를 q_{r,j,s} [개]로 두면,

$$
q_{r,j,s+1}=q_{r,j,s}+p_{r,j,s}-d_{r,j,s},\qquad q_{r,j,s+1}\ge0,
$$

p,d는 각 단계의 수거량·인도량[개]. 화물 개체가 있어야 하는 경우 개별 loadId의 위치를 정확히 하나의 트레일러 또는 시설 재고/이동 중에 배정한다.

$$
\sum_{l\in Locations}y_{i,l,t}=1,\quad y_{i,l,t}\in\{0,1\}.
$$

i는 개별 화물, l은 보유 위치, t는 시간. 현 프로젝트 브리프상 공장 재고는 수량 집계이므로 실제 로트 추적이 이미 구현되었다는 뜻이 아니다. 도크 세션에서 loadId 단위 기록을 추가하고 공장 집계 상태로 넘길 경우 추적 가능 범위를 명시한다.

### 5.2 간단한 정적 역학 회귀 예제

두 지지점이 있는 트레일러를 예로 든다. 킹핀 A가 x=0, 트레일러 축 B가 x=L[m], 트레일러 자체 질량 m0[kg], 중심 x0[m], 화물 i의 질량 mi[kg], 중심 xi[m], g0 중력가속도[m/s²]일 때 정적 평형은

$$
R_A+R_B=g_0(m_0+\sum_i m_i),\quad
R_B=\frac{g_0}{L}(m_0x_0+\sum_i m_ix_i),\quad
R_A=g_0(m_0+\sum_i m_i)-R_B .
$$

R_A,R_B는 수직 반력[N]. 실제 한계는 지지점·차축·타이어·차체 및 관할별 제약을 함께 고려한다. 트랙터 축에 전달되는 킹핀 반력은 별도의 트랙터 자체 질량·중심·연결 위치로 배분한다. 트랙터가 떨어져 있으면 지지점은 실제 랜딩기어/보조 잭 등으로 바뀌므로 동일 지점 공식을 그대로 쓰지 않는다. 식은 단순 정역학에서 직접 유도한 회귀용 모델이며 논문의 복잡한 다축 모델을 그대로 복제한 것이 아니다. 원리와 적재별 검사 근거: https://doi.org/10.1016/j.ejtl.2021.100043 .

합성 입력(실측/법정 수치 아님): L=8m, m0=4000kg, x0=4m, 화물 2000kg 하나가 x=10m, 다른 화물 2000kg 하나가 x=2m에 있고 각 지점의 등가 질량 제한을 3500kg으로 가정한다. 계산은 R_A/g0=3000kg, R_B/g0=5000kg이므로 초기 불가능 상태다. 이를 정상 출발의 예로 쓰지 않는다. 초기 한계를 두 지점 모두 5500kg으로 바꾸면 3000/5000kg으로 초기 허용된다. x=2m 화물을 제거하면 A=1500kg, B=4500kg. x=10m 화물을 제거하면 A=3500kg, B=2500kg으로, 총중량은 감소했지만 A의 반력은 증가한다. A 제한을 3200kg, B 제한을 5500kg으로 설정하면 초기 정상, 뒤쪽 화물부터 인도하면 A가 3500kg으로 초과한다. 따라서 초기 전체 적재가 합법이더라도 특정 하역 순서는 다음 구간의 축중 조건을 위반할 수 있다. 실제 제조 공장 정격, 차체 치수, 허용 후방 배치와 다축 제약: not found. 합성 회귀 데이터일 뿐이다.

### 5.3 항만: 드롭 후 트랙터 회수와 확률적 예약

[연구] Torkjazi·Huynh(2021)는 미국 항만 자료의 turn time 분포를 사용한 예약 확률모형과 SAA를 연구했다. Huang 외(2024)의 초록은 예약과 separation mode를 결합한 운송을 연구하며, Bett 외(2024)는 컨테이너 터미널의 양방향 업무와 혼잡을 고려한다. https://doi.org/10.1177/03611981211029643 ; https://doi.org/10.1016/j.cie.2024.110307 ; https://doi.org/10.3390/logistics8030080 .

[제안] 정류장 순서에는 다음 시간 제약을 둔다.

$$
A_{s+1}\ge D_s+\tau_{s,s+1},\quad
D_s\ge A_s+W_s+S_s,\quad
A_{\rm delivery}\ge C_{\rm pickup} .
$$

A,D는 도착·실제 출차 시각[s], tau는 이동시간[s], W는 대기시간[s], S는 하역·안전 처리의 실제 소요[s], C_pickup은 해당 화물 수거 완료 시각[s]. 계획시간과 실제 완료를 구분한다. 도크 처리 단계가 겹치는 경우 W+S는 중복 시간 없는 구간 정의여야 한다. 인도 정류장에 차량이 도착했다 해도 필요한 화물의 수거와 실제 연결이 없으면 해당 인도를 수행할 수 없다.

드롭 시 tractorId의 busy를 해제하더라도 trailerId의 dock occupancy와 freight 보유는 계속된다. 트랙터가 단독으로 떠날 때에는 트레일러 이동 허가와 별도로 결합 해제 구역의 작업자 안전, 지지 안정성, 야드 이동 안전을 판정한다. 재결합 시 현재 트랙터·트레일러·화물 상태를 재검증하고 새 허가 키를 발행한다. 항만 컨테이너 separation mode의 시간·비용 구조는 참고 가능하나 후면 트레일러 물리 구속과 지게차 진입 절차를 대신하지 않는다.

## 6. 안전 ML, 경제학과 통계: 대기를 벌점으로 바꿔도 안전을 살 수는 없다

### 6.1 차단기와 목적함수

[연구] Carr 외(AAAI 2023)는 부분 관측 하에서 RL과 shield를 결합했고 일부 실험에서 보수적 shield를 학습 후 해제할 수 있음을 연구했다. Carr·Bakirtzis·Topcu(IEEE OJCS 2025)는 요구사항별 부분 shield의 합성으로 규모 확장성을 개선하는 실험을 제시했다. 출처: https://doi.org/10.1609/aaai.v37i12.26723 ; https://doi.org/10.1109/OJCSYS.2025.3611725 ; https://arxiv.org/abs/2509.12085 .

[제안] 다음의 순서를 적용한다. 배차 정책은 안전의 외부가 아니라 안전 제약이 정의하는 행동 집합 내부에서 최적화한다.

$$
a_t^*=\arg\min_{a\in A_{\rm safe}(B_t)\cap\mathcal F_t}
\widehat{\mathbb E}[J\mid h_t,a].
$$

J는 예상 비용 [비용단위], h_t는 정보 이력, B_t는 가능한 상태 집합, F_t는 경로·적재·결합 등 제약 행동 집합이다. 행동이 없으면 이동을 보류하고 안전한 복구/재확인 행동을 수행한다. 학습 점수가 높다는 이유로 shield를 제거하거나 허가를 완화하지 않는다. 현재 게임은 RL을 쓴다는 전제가 없고, 규칙 기반 배차나 휴리스틱에도 같은 인터페이스를 적용할 수 있다.

### 6.2 확률적 예약과 자원별 지연 비용

[제안] 30초 틱에서 안전 이벤트는 microstep으로 순서를 보존하고 장부의 비용은 실제 시간 구간으로 적분한다. 도크·트랙터·트레일러·화물의 자원 점유가 서로 다른 사실을 가격에 반영한다.

$$
J_{\rm time}=\int_0^H\left[
\sum_k c_k I_k^{\rm wait}(t)+
\sum_r c_r I_r^{\rm dwell}(t)+
\sum_d c_d I_d^{\rm blocked}(t)+
\sum_i c_i I_i^{\rm held}(t)\right]dt .
$$

H는 시뮬레이션 종료 시간[s], c는 각 자원의 해당 상태 비용률[비용단위/s]로 실제 추정 필요, I는 해당 시간 상태의 0/1 지시함수. 화물 비용률은 화물 단위 보유비이며 필요하면 수량×단가로 정의한다. 트랙터 인건비·감가상각이 기존 장부에 포함되면 같은 구간을 다시 청구하지 않는다. 계약 detention 청구는 이동 주체 사이 이전지급인지 실물 자원 손실인지 구분하여 별도 계정을 둔다.

$$
W_v^{\rm interlock}=\int_{a_v}^{\min(d_v,H)}
\mathbf1[Request_v(t)\land \neg PermitReady_v(t)]dt,\qquad
\widehat J_N(\pi)=\frac1N\sum_{n=1}^{N}J(\pi;\omega_n).
$$

a_v는 도착 시각[s], d_v는 출차 시각[s]이며 미출차 시 무한으로 두고 H까지 누적, Request_v는 현재 유효한 출차 요청, PermitReady_v는 안전 허가 준비 여부. W는 요청이 유지된 중 안전 허가가 아직 준비되지 않은 시간[s]으로 정의한다. 정상 하역 중 성급한 요청도 포함하므로 장애로 인한 순증 비용과 같지 않다. 대기 원인을 정상 작업·ACK/통신·장치/센서·복구·예약으로 나누고 중복 구간은 한 번만 계산한다. N은 독립 시드 시나리오 수, omega_n은 제시된 동일 난수 조건, pi는 정책. 이 SAA식은 항만 확률 예약 방법의 응용이며(https://doi.org/10.1177/03611981211029643), 비용률과 정의는 자체 설계다.

프로젝트 30초/tick 비용률 c_tick을 사용하면 c_sec=c_tick/30, 비용 변화량은 ΔJ=c_sec×Δt이다. 예시로 실제 90초의 지연은 3틱에 해당한다(단위 환산). 시간 단위 혼동으로 ACK 지연을 수십 배 증폭하지 않는다. 서로 다른 정책에서 동일 시드 짝차 ΔJ_n=J_new,n−J_base,n을 비교하되, 안전 위반 수가 0인 정책만 경제 비교 대상으로 삼는다. 이미 끝난 방문만 분모에 넣지 말고 열려 있는 방문의 관측 구간을 별도 보고한다.

### 6.3 최근 실측 지연 데이터에서 확인한 것과 모르는 것

[공식 조사/연구] Leslie & Murray, ATRI(2024년 9월), 미국 상업 수송 2023 데이터 요약. 공식 발표 https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; TRID https://trid.trb.org/View/2427471 .

| 통계 | 분모·정의 | 전이 판단 |
|---|---|---|
| 39.3% | 보고된 전체 정류장 중 고객 시설에서 2시간 초과로 detention된 비율 | 미국 일반 화물 분야의 지연 규모 참고; 자동차 공장 interlock 지연 비율 아님 |
| 연간 117–209시간 | 업종별 운전자 연간 detention 시간(공식 요약 범위) | 운전자 시간 계정 참고; 도크당 소요 시간 아님 |
| 36억 달러 직접 비용 및 115억 달러 생산성 손실 | 2023년 미국 산업 추계, 미 달러 | 경제적 손실을 구분하는 근거; 프로젝트 단가로 환산 금지 |
| 94.5%, 50% 미만 | detention 요금을 부과하는 운송업체의 비율 및 지급된 관련 청구서 비율 | 계약 수입과 실제 자원 손실을 혼동하지 않음 |
| 14.6% 높은 평균 주행속도 | 공식 발표의 detention 경험 트럭과 그렇지 않은 트럭 비교 | 관찰 연관성; 도크 안전 대기를 줄일 때 같은 인과효과가 발생한다는 증거 아님 |

ATRI 보고서 다운로드는 입력 폼이 있고 전문 원시 자료는 열람하지 않았다. 표본 세부 정의/회귀 통제/표준오차 및 도크 안전 인터록만의 지연 분포: not found. FMCSA는 기존 연구가 정상 하역 시간과 하역 개시 지연을 구별하기 어렵다는 공백을 명시한다. https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations . 따라서 현실 계측은 arrival, scheduled, docked, service start/end, seal, device command/done/feedback, permit issue/deliver/ack, depart를 나눠 기록한다. 특정 인터록 때문에 발생한 지연이 고속운전이나 조기 출차를 유발하는 인과계수는 not found.

### 6.4 안전의 두 분모를 혼동하지 않는다

[확립/제안] 형식검사에서 위험 전이 수가 0이라는 사실은 모델의 도달 가능한 그래프에 대한 논리 결과다. 이는 무작위 운행당 사고율 표본이 아니다. 실제 표본 또는 확률적 시뮬레이션에서 위험 시도 k건/N방문이 관측되면 다음처럼 분모를 나눈다.

$$
\hat p_{\rm attempt}=\frac{N_{\rm blocked\ unsafe\ attempts}}{N_{\rm visits}},
\quad
\hat p_{\rm violation}=\frac{N_{\rm unsafe\ departure\ events}}{N_{\rm departures}} .
$$

첫 번째는 방문당 차단 시도 건수(한 방문에 복수 시도가 가능하므로 엄밀히 확률이 아니라 사건률), 두 번째도 동일 정의에서 사건률이다. 안전 사고 여부의 방문당 이항 비율을 계산하려면 각 방문을 한 번만 세고 사고 여부를 0/1로 정의한다. 동일 트럭·공장·시드 내부의 상관성은 독립 표본으로 간주하지 않는다.

독립적이고 동일한 사고 확률 p의 이항 시험에서 N회 모두 무사고일 때, 한쪽 1−α 신뢰상한은 (1−p_U)^N=α를 풀어

$$
p_U=1-\alpha^{1/N}.
$$

p_U는 무차원 확률, α는 유의수준, N은 독립 시행 수. NIST 이항 정확 신뢰구간의 특수 경우를 직접 유도하였다. https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm . 예를 들어 독립 시행 N=1000, α=0.05라는 합성 조건에서 상한은 약 0.003(0.30%)이며 무사고가 확률 0을 증명하지 않는다. §7의 9044는 이 식의 N이 될 수 없다.

## 7. 실제 실행한 확장 모델 검사 — 두 작업자·두 방문·장치 비동기

### 7.1 상태와 전이의 정식 계약

이 모델은 기존 일반 보고서의 단일 방문·단일 점유 플래그 검사보다 다음 사항을 추가로 분리한다. 안전 장치의 동작/확인 시간은 불확정 사건 순서로 표현하며 실시간 상한 수치는 검사하지 않는다.

| 기호(코드) | 값/단위 |
|---|---|
| v | 현재 방문 1, 2, 또는 두 방문 완료 3 |
| r,p | 구속/판 상태: 1=구속/전개 확인, 2=해제/수납 동작 진행 중, 3=실제 완료·피드백 미수신, 0=해제/수납 확인 |
| f | 작업자 두 명의 점유 비트마스크 0,1,2,3. 실제 위험 구역 점유 |
| b | 1=입구 폐쇄 및 신규 진입 차단 |
| z | 관측 점유: −1=불명확, 0=비점유, 1=점유 |
| h | 필수 관측·제어 건강 1/0(감지된 fault) |
| g | 화물 승인 1/0, 별도 적재/경로 오라클이 정확하다고 가정 |
| q | 현재 출차 요청 1/0 |
| m | 허가: 0=없음, 1=전달 대기, 2=운전자 수신 |
| a | ACK: 0=없음, 1=전송 대기, 2=현재 허가 ACK 수신, 3=구세대 ACK를 허용하는 결함 모델 전용 |
| old | 이전 ACK가 늦게 도착할 수 있는 추상 상태 |
| green | 운전자 로컬 캐시가 녹색을 기억함(실시간 안전 보증 아님) |

상태는 모두 무차원. 시작은 트레일러가 안전하게 구속되고 판이 전개된 방문(도착 및 준비 단계는 기존 보고서의 검사에 맡김). 두 방문 사이에는 다른 물류 단계가 있을 수 있지만 여기서는 새 방문의 준비 완료 상태로 초기화한다. 이전 ACK 가능성을 보존한다. 작업자 점유 변경 시 센서 증거는 무효화하고 입구 폐쇄 뒤의 새로운 표본만 유효하다고 가정한다. 고장 발생 시 z unknown 및 permit 폐기, 운전자의 캐시된 신호는 남을 수 있다. repair는 관측을 자동으로 정상 판정하지 않는다.

| 동작 | 가드 | 상태 변경 |
|---|---|---|
| ENTER_i | not b ∧ h ∧ r=p=1 | 실제 f 비트 증가; 기존 z와 g 무효화 |
| EXIT_i | 실제 f의 i번째 비트 1 | 해당 비트 제거, z 불명확 |
| SEAL | 입구 미폐쇄 | b=1, z 불명확 |
| SAMPLE | b∧h | z=실제 점유 여부; 정상 모형에서 표본 정확 |
| CARGO | b∧z=0∧h | g=1 |
| STOW_CMD | r=p=1 ∧ b∧z=0∧h∧g | p=2 |
| STOW_DONE, STOW_FB | p=2; p=3∧h | p=3; p=0 |
| RELEASE_CMD | r=1∧p=0∧b∧z=0∧h∧g | r=2 |
| RELEASE_DONE, RELEASE_FB | r=2; r=3∧h | r=3; r=0 |
| ISSUE | q∧b∧z=0∧h∧g∧p=r=0∧m=0 | m=1 |
| DELIVER, SEND_ACK, RECV_ACK | 현재 메시지 상태 순서 만족 | m=2, a=1, a=2 |
| DROP/TIMEOUT/FAULT/REPAIR | 해당 상태 조건 | 메시지 또는 허가 무효화, 재확인 |
| RESECURE/REDEPLOY/REOPEN | 각 준비 상태 및 건강 조건 | 재작업; 허가 무효화, g=0 |
| DEPART | q∧b∧z=0∧h∧g∧p=r=0∧m=2∧a=2 | 실제 방문 이동 및 다음 방문 생성 |

장치 완료 및 피드백의 각각 다른 이벤트, 점유 비트, 이전 ACK와 캐시 신호가 이웃 분야에서 가져온 핵심이다. 이 표 및 코드는 자체 제안이며 감독제어·통신 근거는 https://xiangyin.sjtu.edu.cn/Paper/22TAConline.pdf ; https://reference.opcfoundation.org/specs/OPC-10000-15/5.3 ; https://p-org.github.io/P/tutorial/twophasecommit/ 이다.

### 7.2 안전·진행성의 시간 논리

실제 안전 조건을 Safe_phys=b∧f=0∧p∈{0,3}∧r∈{0,3}∧g 로 정의한다(0과 3 모두 실제 동작은 끝났으나 3은 미확인). 프로토콜 조건은 P_OK=q∧h∧z=0∧p=r=0∧m=2∧a=2로 둔다. 실제 출차는 전이 라벨 Depart에 해당하며 새로운 방문 상태로 초기화되므로 이전 상태에서 검증한다.

$$
\mathbf G(Depart\Rightarrow Safe_{\rm phys}\land P_{\rm OK}),
$$

$$
\mathbf G(f\ne0\Rightarrow r=1\land p=1).
$$

G는 모든 미래 경로에서 항상, F는 언젠가(여기서는 LTL의 선형 시간 연산자), AG/EF는 CTL의 모든 경로 항상/어떤 경로에서 언젠가. f의 비트가 하나라도 남아 있으면 장치 수납/해제를 시작하지 않는 것이 제안의 불변식이다. 이미 실제 파손이 생긴 경우 후자 자체가 위반될 수 있으므로 물리 고장에 대한 사고 오라클과 소프트웨어 허가 오라클을 구분해야 한다. 방법론: https://doi.org/10.1145/3549736 ; https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/ .

진행성은 모델에 있는 모든 상태에서 복구 가능한 완료 경로가 있는지의 존재적 조건 AG EF(v=3)로 별도 확인한다. 이것은 모든 공정 실행이 언젠가 출차하는 AF(v=3)와 다르다. 영구 통신 유실, 영원한 미복구, 배차 요청 미발행을 포함한 모든 실행의 완료는 보장하지 않는다. 안전을 위해 막히는 상태가 존재하는 것이 오히려 필요하다.

### 7.3 재현 코드(Python 3 표준 라이브러리)

다음 전체 코드를 이번 조사에서 실제 실행했다. 28개 이벤트를 각 도달 가능한 상태에서 적용하고, 상태 중복을 제거하면서 더 이상 새 상태가 없을 때까지 탐색한다. 가드를 만족하지 않는 사건을 no-op으로 정의한다. 모든 유한 이벤트 문자열은 이 그래프의 경로로 표현되므로 제한 깊이만 검색한 것이 아니라 추상 그래프 전체를 검사한다. self-loop도 검사 횟수에는 포함한다. 각 위반 카운트는 도달 상태×사건 중 위반을 일으키는 상태 변경 간선의 개수이지 서로 다른 실제 사고 개수나 확률이 아니다.

~~~python
from collections import deque, namedtuple, Counter

S = namedtuple('S','v r p f b z h g q m a old green')
# r,p: 1=engaged/deployed, 2=motion, 3=actual done/feedback pending, 0=confirmed released/home
# f=bitmask, b=entry sealed, z=-1 unknown/0 empty/1 occupied, h=healthy, g=cargo verified
# q=request, m=permit 0/1/2, a=ACK 0/1/2(current)/3(old), old=possible stale ACK, green=driver cache
E='enter1 enter2 exit1 exit2 seal sample cargo stow_cmd stow_done stow_fb release_cmd release_done release_fb request issue deliver send_ack recv_ack drop_msg drop_ack old_ack timeout fault repair resecure redeploy reopen depart'.split()

def init(v=1,old=0): return S(v,1,1,0,0,-1,1,0,0,0,0,old,0)
def clear(s,**kw): return s._replace(m=0,a=0,old=int(s.old or s.a!=0),**kw)
def physical(s): return s.b and s.f==0 and s.p in (0,3) and s.r in (0,3) and s.g

def ready(s,mode):
    return s.b and s.z==0 and s.h and s.g and s.p==0 and (s.r==0 or mode=='command' and s.r==2)

def step(s,e,mode):
    if s.v==3: return s
    if e.startswith('enter'):
        k=int(e[-1])-1
        if not s.b and s.h and s.r==s.p==1: return s._replace(f=s.f|(1<<k),z=-1,g=0)
    if e.startswith('exit'):
        k=int(e[-1])-1
        if s.f&(1<<k): return s._replace(f=s.f&~(1<<k),z=-1)
    if e=='seal' and not s.b: return s._replace(b=1,z=-1)
    if e=='sample' and s.b and s.h: return s._replace(z=0 if mode=='blind' else int(s.f!=0))
    if e=='cargo' and s.b and s.z==0 and s.h: return s._replace(g=1)
    if e=='stow_cmd' and s.p==1 and s.r==1 and s.b and s.z==0 and s.h and s.g: return s._replace(p=2)
    if e=='stow_done' and s.p==2: return s._replace(p=3)
    if e=='stow_fb' and s.p==3 and s.h: return s._replace(p=0)
    if e=='release_cmd' and s.r==1 and s.p==0 and s.b and s.z==0 and s.h and s.g: return s._replace(r=2)
    if e=='release_done' and s.r==2: return s._replace(r=3)
    if e=='release_fb' and s.r==3 and s.h: return s._replace(r=0)
    if e=='request': return s._replace(q=1)
    if e=='issue' and s.q and ready(s,mode) and s.m==0: return s._replace(m=1)
    if e=='deliver' and s.m==1: return s._replace(m=2,green=1)
    if e=='send_ack' and s.m==2 and s.a==0: return s._replace(a=1)
    if e=='recv_ack' and s.m==2 and s.a==1: return s._replace(a=2)
    if e=='drop_msg' and s.m==1: return clear(s)
    if e=='drop_ack' and s.a==1: return s._replace(a=0) # lost, not delayed
    if e=='old_ack' and s.old and s.m==2 and mode=='stale': return s._replace(a=3)
    if e=='timeout' and s.m: return clear(s)
    if e=='fault' and s.h: return clear(s,h=0,z=-1)
    if e=='repair' and not s.h: return clear(s,h=1,z=-1)
    if e=='resecure' and s.r==s.p==0 and s.b and s.h and s.z==0: return clear(s,r=1,g=0)
    if e=='redeploy' and s.r==1 and s.p==0 and s.h and s.b and s.z==0: return clear(s,p=1,g=0)
    if e=='reopen' and s.b and s.r==s.p==1 and s.h: return clear(s,b=0,z=-1,g=0)
    if e=='depart':
        normal=s.q and ready(s,mode) and s.m==2 and (s.a==2 or mode=='stale' and s.a==3 or mode=='noack')
        if normal or mode=='cached' and s.q and s.green: return init(s.v+1,1)
    return s

def check(mode):
    start=init(); dist={start:0}; parent={}; queue=deque([start]); counts=Counter(); witness={}; maximum=0
    def path(s):
        seq=[]
        while s!=start: s,e=parent[s]; seq.append(e)
        return seq[::-1]
    def record(label,s,e):
        counts[label]+=1
        if label not in witness: witness[label]=path(s)+[e]
    while queue:
        s=queue.popleft(); maximum=max(maximum,dist[s]); counts['states']+=1
        if s.v==3: counts['terminal']+=1
        for e in E:
            t=step(s,e,mode); counts['checks']+=1
            if t==s: continue
            counts['changed']+=1
            if e=='depart':
                counts['depart']+=1
                if not physical(s): record('unsafe',s,e)
                if not (s.q and s.h and s.z==0 and s.p==s.r==0 and s.m==2 and s.a==2): record('protocol',s,e)
                if s.v==2: record('visit2_depart',s,e)
            if t.v!=3 and t.f and (t.r!=1 or t.p!=1): record('occupied_motion',s,e)
            if t not in dist: dist[t]=dist[s]+1; parent[t]=(s,e); queue.append(t)
    return counts,maximum,witness

if __name__=='__main__':
    for m in ['normal','cached','command','noack','stale','blind']:
        c,d,w=check(m); print(m,dict(c),d); print(w)

    # Existential nonblocking: reverse-reachability from terminal states.
    seen={init()}; queue=deque(seen); rev={}
    while queue:
        s=queue.popleft()
        for e in E:
            t=step(s,e,'normal'); rev.setdefault(t,set()).add(s)
            if t not in seen: seen.add(t); queue.append(t)
    can={s for s in seen if s.v==3}; queue=deque(can)
    while queue:
        t=queue.popleft()
        for s in rev[t]-can: can.add(s); queue.append(s)
    print('coreachable',len(can),len(seen))

    base='seal sample cargo stow_cmd stow_done stow_fb release_cmd release_done release_fb request issue deliver'.split()
    for name,seq in [
        ('two loaders one exits','enter1 enter2 exit1 seal sample cargo stow_cmd depart'.split()),
        ('noack',base+['depart']),
        ('drop',base+'send_ack drop_ack recv_ack depart'.split()),
        ('fault',base+'send_ack recv_ack fault depart'.split()),
        ('timeout',base+'send_ack recv_ack timeout depart'.split()),
        ('old visit',base+'send_ack recv_ack depart'.split()+base+'old_ack depart'.split()),
        ('both leave','enter1 enter2 exit1 exit2'.split()+base+'send_ack recv_ack depart'.split())
    ]:
        s=init()
        for e in seq: s=step(s,e,'normal')
        print(name,s)
~~~

참고: 원 실행에서는 check의 전체 탐색과 역방향 도달/대표 시퀀스 검사를 두 번의 Python 호출로 나누어 실행했다. 위는 같은 코드를 하나의 재현 스크립트로 합친 것이다.

### 7.4 실제 검사 결과

| 모형 | 도달 상태 | 검사 상태×이벤트 | 상태 변경 간선 | 출차 간선 | 위험 출차 | 허가 절차 위반 | 점유 중 위험 상태로의 변경 간선 | 최대 최단 도달 깊이 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 323 | 9,044 | 962 | 3 | 0 | 0 | 0 | 34 |
| cached | 323 | 9,044 | 1,103 | 144 | 114 | 141 | 0 | 32 |
| command | 351 | 9,828 | 1,092 | 6 | 3 | 3 | 0 | 32 |
| noack | 323 | 9,044 | 968 | 9 | 0 | 6 | 0 | 32 |
| stale | 325 | 9,100 | 976 | 5 | 0 | 2 | 0 | 34 |
| blind | 911 | 25,508 | 3,323 | 12 | 9 | 0 | 1,650 | 36 |

정상 그래프의 모든 상태 323/323에서 완료 상태(v=3)로 가는 경로 존재. 최대 최단 깊이 34는 해당 상태까지의 가장 짧은 경로 길이 중 최대이지 모든 경로의 길이가 34라는 뜻이 아니다. 상태의 수는 고유 상태 수, 출차 간선은 상태가 달라진 depart 사건 수이다. 위반 유형은 서로 겹칠 수 있으며 합산하여 사고 수로 취급하지 않는다. blind 모형에서 점유 중 위험 상태로의 변경 간선은 이미 불안전한 상태에서 다른 불안전 상태로 바뀐 경우도 포함한다.

mutant 의미:

- cached: 현재 상태를 재검증하지 않고 운전자의 오래된 녹색 캐시를 출차에 사용. 가장 짧은 위험 경로는 정상적인 준비 및 deliver까지 한 뒤 resecure, depart. 장치가 다시 구속되었어도 이동 허가가 남는 결함을 검출한다.
- command: release_cmd 후 실제 완료/피드백 전에 허가 및 ACK 후 depart. 실제 구속 해제가 아직 끝나지 않은 경우를 위험 출차로 검출한다.
- noack: ACK 조건 제거. 물리 안전 자체가 우연히 충족되는 이 추상모형에서도 절차 위반 6개를 검출한다.
- stale: 만료된 허가의 ACK 또는 이전 방문에서 넘어온 ACK를 수락. 물리적으로 안전해도 권한 증거가 불일치하는 절차 위반 2개를 검출한다.
- blind: 정상 건강값인데 실제 점유를 empty로 반환하는 무검출 센서 고장. 점유 중 stow_cmd 및 후속 위험 출차를 검출한다. 한 개 센서의 실측 무검출 확률이 아니고 전체 점유 확인이 실패한 고장 가정이다.

### 7.5 대표 회귀 벡터와 결과

B = seal, sample, cargo, stow_cmd, stow_done, stow_fb, release_cmd, release_done, release_fb, request, issue, deliver (하역 후 기본 준비 경로). K = send_ack, recv_ack.

| 입력 사건열 | 정상 모델 실제 결과 | 기대 판정 |
|---|---|---|
| enter1, enter2, exit1, seal, sample, cargo, stow_cmd, depart | v=1, f=2, z=1, p=r=1, g=0 | 한 명 잔류; 판 수납/출차 불가 |
| B, depart | v=1, a=0, m=2 | ACK 없으면 거부 |
| B, send_ack, drop_ack, recv_ack, depart | v=1, a=0, m=2 | 유실된 ACK로 출차 불가 |
| B, K, fault, depart | v=1, h=0, z=−1, m=a=0, green=1 | 실제 운전자는 녹색 캐시를 갖고 있지만 고장 시 금지 |
| B, K, timeout, depart | v=1, m=a=0, green=1 | 만료가 성공으로 해석되지 않음 |
| B, K, depart, B, old_ack, depart | v=2, a=0, old=1, m=2 | 지난 방문 ACK를 현재 확인으로 쓰지 못함 |
| enter1, enter2, exit1, exit2, B, K, depart | v=2, 새 방문 초기화 | 실제 두 작업자 철수 후 정상 출차 |
| B, K, depart, B, K, depart | v=3 | 두 방문 정상 완료 |

마지막 행은 BFS의 정상 완료 반례 없는 증인 경로로 확인했다. 위 사례 외에 모든 가능한 중간 fault, repair, timeout 및 이벤트 순서는 고정점 탐색에 포함된다. 다음은 변형에서 실제 확인된 추가 반례: stale 모형의 B,K,depart,B,old_ack,depart는 이전 방문 ACK로 두 번째 출차를 허용한다. blind 모형은 enter1, seal, sample, cargo, stow_cmd의 접두사에서 이미 중간 불변식이 깨진다. cached 모형은 B,resecure,depart에서 물리 가드 위반. command 모형의 경로는 seal,sample,cargo,stow_cmd,stow_done,stow_fb,release_cmd,request,issue,deliver,send_ack,recv_ack,depart로 실제 해제 이전에 출차한다. 이들은 모두 의도적인 결함 시험이며 구현에서 허용하면 안 된다.

### 7.6 무엇을 증명하지 않았는가

- 단일 도크의 연속 두 방문만 포함하며, 동시에 여러 도크를 차지하는 차량·공유 이동로·야드·트랙터 교체와 화물 위치를 갖는 전체 시스템 검증은 아직 수행하지 않았다.
- 장치의 물리 준비 시작(구속 체결/판 전개)과 재구속/재전개 동작은 축약하였다. 새 방문 초기 상태는 실제 안전 준비 완료를 가정한다. 해제/수납은 명령·완료·피드백을 분리했다.
- 점유 표본이 현재의 실제 상태를 정확히 반영한다고 정상 모델에서 가정하고, 출입 이벤트가 즉시 증거를 무효화한다. 임의의 숨은 진입이나 무검출 고장, 구속 파손·creep, 전원 중단의 기계적 결과, 운전자의 실제 강제 이동까지 소프트웨어가 방지한다고 주장하지 않는다. blind는 극단적 결함 변형이다.
- old 플래그는 과거 ACK의 존재 가능성을 나타내는 유한 추상화이며 실제 visitId·epoch·seq의 모든 값, 메시지 큐, 이전 permit 재생, 다중 센서 공통 원인 고장을 모두 명시적으로 검사하지 않았다. 동일 ACK의 중복 수신은 no-op으로 처리되지만 별도 다중 메시지 큐 및 패킷 손상 사건은 미모델링.
- timeout은 비결정적 사건이며 초 단위 시간상한·센서 freshness 최대값·동일 틱 스케줄러의 실제 코드 검증은 미실시. g는 적재 오라클의 정확성을 가정하므로 적재 오류를 모두 검증한 것이 아니다.
- 모든 상태에서 정상 완료로 도달 가능하다는 것은 복구와 ACK 도착 등 유리한 사건열의 존재일 뿐, 모든 실행의 완료나 유계 시간 완료를 보장하지 않는다.
- 위험 출차 거부는 정상 추상모형에 대해서만 증명했다. 실제 TAKT 코드의 trace refinement(구현 전이가 추상 모델의 안전 전이를 위배하지 않음), 통합 시험, 실장치 인증, 사고 감소량 측정은 미실시.

## 8. 실제 도입 설계 및 검증 도구 선택

### 8.1 도입할 계층

~~~text
dispatch policy / optimizer (request, priority, appointment)
       -> local safety supervisor (current token + evidence)
       -> physical plant (actuator command, actual motion, feedback)
       -> independent event oracle (actual state + visit/authority)
       -> immutable ledger (accepted/rejected, causal resource intervals)
~~~

모든 실제 MoveCommit과 하역의 물품 이동을 검증기에 연결한다. 차량, 트레일러, 화물, 정류장 및 도크 소유권은 각 객체의 reducer나 하나의 원자적 거래를 통해 변경한다. 동일 tick의 이벤트 순서를 무조건 정해 놓는 방식은 경합을 가릴 수 있으므로 CI에서는 가능한 원자 순서의 교환과 메시지 지연·fault 삽입을 검증한다. 현행 물류 게임에 대한 적용 여부는 구현을 검토한 것이 아니므로 제안이다.

### 8.2 공개 사례에서 얻을 재사용 구성

| 도구/예제 | 사용 목적 | 가져오지 않는 것 | URL |
|---|---|---|---|
| CERN PLCverif 문서 및 ICALEPCS 2021 논문 | 장치별 코드/요구사항 추출, 형식 모델 검증 및 반례 연결 | PLC 도구를 TS에 곧바로 붙이거나 도크 안전 인증으로 사용 | https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/ ; https://doi.org/10.18429/JACoW-ICALEPCS2021-MOPV042 |
| P Two Phase Commit | 메시지 순서, 참가자별 상태, 승인 단계 모델링 | DB 트랜잭션 성공을 물리 안전 성공으로 치환 | https://p-org.github.io/P/tutorial/twophasecommit/ |
| P Failure Detector | 늦은 응답과 통신 손실, 오탐 가능성 시험의 개념 | timeout만으로 점유 없음 판단 | https://p-org.github.io/P/tutorial/failuredetector/ |
| P 공개 프레임워크 | 독립 monitor·반례·실행 로그 대조; 필요할 경우 코드 재사용 검토 | 도구 제공자의 산업 성공 주장만으로 도크 성능 인정 | https://p-org.github.io/P/ |
| Krebs & Ehmke 결과/validator | 공개 적재 위치/축중 벤치마크와 검증기 후보 | 실제 자동차 도크와 동일한 하역 물리 사양 전제 | https://github.com/CorinnaKrebs/Results ; https://github.com/CorinnaKrebs/SolutionValidator ; https://doi.org/10.1016/j.ejtl.2021.100043 |
| 철도 구성 검증 2026 | 공유 자원 경계와 부분 모델 분할 설계 | 철도 분할기 자체를 도크에 무검증 적용 | https://doi.org/10.1186/s12544-026-00798-1 |

기본은 외부 라이브러리 의존성 없는 본 Python 그래프 검사를 CI 회귀로 두고, 모델 규모가 커지면 P/시간 오토마톤/SMT/구성적 검증 중 적합한 도구를 선택한다. 모델체커의 실제 설치·성능 비교는 미실시.

### 8.3 우선순위와 합격 계약

| 우선 | 검증 요구 | 판정 기준 | 현재 |
|---|---|---|---|
| P0 | 실제 출차 커밋의 독립 오라클 | unsafe=0, 현재 ACK 없는 commit=0 | 두 방문 추상 검증 통과 |
| P0 | 마지막 작업자 퇴장, 안전 폐쇄, 장치 명령/실제/피드백 분리 | 점유 중 수납·해제 전이 0, 미확인 출차 0 | 두 점유자 추상 검사 통과 |
| P0 | fault/timeout/구세대 ACK/로컬 녹색 캐시 | 만료·세션 불일치·감지 고장 상태에서 신규 이동 금지 | 대표 경로 및 추상 그래프 통과; 실제 메시지 ID 미검증 |
| P0 | 센서 무검출 및 장치 파손·강제 이동 | 제어기와 실제 물리 상태를 분리하고 불안전 사고를 검출 | blind 결함 검출; 기타 고장 상세 미실시 |
| P1 | 다중 도크·공유 자원·트랙터 교체 | 독점 점유·연결, 물품 단일 보유, 세대 갱신 | 설계만 |
| P1 | 매 정류장·적재 제거 단계의 축중/경로 | 모든 이동의 물리·시간 타당성, 합성 회귀 통과 | 정역학 예제 제안, 코드 통합 미실시 |
| P1 | 존재적 진행성 및 조건부 시한 완료 | 복구 가능 경로 존재; 유계 시간/공정성은 별도 사양 | 323/323 완료 도달, 실시간 liveness 미검증 |
| P2 | 동일 시드 경제 비교 | 안전 합격 정책끼리 비용·OTIF·대기·자원 시간을 공개 | 실험 설계만 |
| P2 | 실제 코드 및 로그 정합성 | 모든 실제 이동/장치 완료가 추상 전이/오라클과 대응 | 구현 추출·로그 재생 미실시 |

추가 계측 필드는 timestamp[s]와 tick/microstep, actorId, dockId, trailerId, tractorId, visitId, messageId, epoch, sequence, previous/next physical, evidence quality, reject reason, cargoId/quantity, delay cause이다. 현재 관측과 실제 값을 같은 열에 덮어쓰지 않는다. 이 계측 제안은 산업 통신·PLC 검증 및 P의 로그 모니터링 접근을 참고한다. https://reference.opcfoundation.org/specs/OPC-10000-15/5.3 ; https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/ ; https://p-org.github.io/P/ .

## 9. 확립·관행·논쟁 및 미확인 근거의 최종 분리

| 항목 | 판단 |
|---|---|
| 감독제어, 유한 도달가능성, 구성적 검증의 수학적 접근 | 확립된 방법의 응용. 부분 관측 및 분해의 구체 가정 검증 필요. https://doi.org/10.1137/130914942 ; https://doi.org/10.1145/3549736 |
| IEC 안전통신과 OPC UA Safety의 오류 검출 설계 | 공개 규격으로 확인되는 산업 방법. 도크 법정 ACK 의무는 not found. https://webstore.iec.ch/en/publication/92494 ; https://reference.opcfoundation.org/specs/OPC-10000-15/5.3 |
| 항공과 OSHA의 사건 기록 | 개별 위험의 존재를 뒷받침. 사고의 원인·빈도를 일반화할 수 없음. https://asrs.arc.nasa.gov/publications/callback/cb_515.html ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=139661.015 |
| RL shield가 실전 안전을 보장/제거 가능하다는 주장 | 연구 환경과 모델 가정의 결과. 도크의 무검출 고장 및 사람 개입에서 shield 제거 근거 not found. https://doi.org/10.1609/aaai.v37i12.26723 |
| 비용과 속도·사고의 인과효과 | ATRI의 연관성 관측 및 FMCSA가 지적한 데이터 공백. 도크 인터록별 인과계수 not found. https://trid.trb.org/View/2427471 ; https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations |
| 실제 대상 공장 도크별 PLr/SIL, 구속 호환성, 센서 채널 고장률·공통 원인·무검출률, TTL, 반응시간, 실제 재확인 지연 분포 | not found |
| 공개 조기 출발 위험률(도크 방문/출차 분모), 제어 도입 전후 비교, 사고 원본 PLC 로그 | not found |
| 컨테이너 항만과 자동차 부품 공장의 지연 분포 동질성, 프로젝트용 비용률 | not found |
| 실제 도크 제어 코드에 대한 형식 인증, 물리 제어기의 안전 무결성 검증 | not found; 이번 작업 범위 밖 |
| 자체 모델검사 | 실제 수행, §7의 가정 아래 정상 모델 통과. 전체 제품 검증 아님 |

검색은 기존 보고서에 없던 2021–2026 학술 논문, 공식 규격, 도구 문서, OSHA·항공 기록, 항만/수송경제를 중심으로 했다. 접근 제한: ScienceDirect의 일부 기사 HTML은 403, 일부 DOI는 cache miss, MDPI는 429로 초록 검색 결과만 확인했다. Krebs & Ehmke 논문, Liu 외, Basile 외, BEA의 PDF는 텍스트를 열어 읽었지만 첫 페이지 스크린샷 요청은 캐시 미스였다. CERN 논문은 PDF 텍스트와 첫 페이지 스크린샷 모두 열람했다. IEC 전문은 유료로 확인하지 않았고 공개 IEC 소개와 OPC UA 규격을 사용했다. ATRI는 공식 검색 요약·TRID를 사용했으며 전문 다운로드 및 원시 자료는 확인하지 못했다. 모든 이웃 분야의 연구를 망라했다거나 접근 불가한 원문을 완독했다고 주장하지 않는다. 모델에는 설계자가 결정해야 하는 추상화(두 방문, 두 작업자, 원자적 준비 초기화, 정확한 정상 점유 표본, 비결정적 시간 및 단순 이전 ACK 표시)가 있으며 이를 검증 결과와 함께 명시했다.

## 10. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것과 직접 근거

| ID | 이웃 분야 시각으로 바꿀 내용 | 원문 근거(전체 URL) | 판정 |
|---|---|---|---|
| X030-A01 | 단일 상태 플래그를 지연 관측 집합·독립 감독기로 교체 | https://xiangyin.sjtu.edu.cn/Paper/22TAConline.pdf ; https://arxiv.org/abs/2308.16545 ; https://doi.org/10.1016/j.ejcon.2024.101069 | 채택 |
| X030-A02 | 장치 command, actual_done, feedback_confirmed 분리; unknown이면 허가 금지 | https://doi.org/10.18429/JACoW-ICALEPCS2021-MOPV042 ; https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/ ; https://www.osha.gov/enforcement/directives/std-01-11-007 | 채택 |
| X030-A03 | 세션·순번·ACK·무결성·타임아웃 검증과 실제 commit 직전 확인 | https://webstore.iec.ch/en/publication/92494 ; https://reference.opcfoundation.org/specs/OPC-10000-15/5.3 ; https://p-org.github.io/P/tutorial/twophasecommit/ | 채택, 실제 지연 한계 별도 |
| X030-A04 | 운전자 캐시와 실제 clearance 분리, 마지막 작업자 철수 확인 | https://asrs.arc.nasa.gov/publications/callback/cb_515.html ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=139661.015 ; https://www.osha.gov/ords/imis/establishment.violation_detail?citation_id=01001&id=1643961.015 | 채택 |
| X030-A05 | 도크별 검사와 공유 자원 경계의 구성 검증 | https://doi.org/10.1145/3549736 ; https://doi.org/10.1186/s12544-026-00798-1 | 채택, 경계 증명 대기 |
| X030-A06 | 매 화물 제거·적재 및 다음 정류장 출차 전 축중·화물 검사 | https://doi.org/10.1016/j.ejtl.2021.100043 ; https://github.com/CorinnaKrebs/SolutionValidator | 채택, 실제 정격 필요 |
| X030-A07 | 트랙터/트레일러/화물의 체류시간·예약·비용을 별도 최적화 | https://doi.org/10.1016/j.cie.2024.110307 ; https://doi.org/10.1177/03611981211029643 ; https://doi.org/10.3390/logistics8030080 | 채택 |
| X030-A08 | 최적화/ML 외부의 안전 shield 상시 적용 | https://doi.org/10.1609/aaai.v37i12.26723 ; https://doi.org/10.1109/OJCSYS.2025.3611725 | 채택, shield 제거 보류 |
| X030-A09 | 실제 자원 대기·정상 하역·통신/장치 지연·계약 detention 분리, 인과계수 일반화 금지 | https://trid.trb.org/View/2427471 ; https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations | 채택 |
| X030-A10 | BFS 고정점·결함 주입·진행성·실제 코드와의 로그 대조를 CI로 | https://p-org.github.io/P/ ; https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/ ; https://doi.org/10.1007/s10009-022-00653-3 | 자체 추상 통과, 통합 미실시 |
| X030-A11 | 논리적 위반 0과 확률적 사고율의 분모 구별 | https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm ; https://www.osha.gov/ords/imis/accidentsearch.accident_detail?id=139661.015 | 채택 |
