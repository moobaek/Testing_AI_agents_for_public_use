---
id: D102-astra
question_id: D102
domain: development-management
source: astra
title: 시험 통과와 채택 결정이 분리된 기록의 감사
origin: platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md — 화면 확인·독립 검토·채택 근거가 다른 과거 판정
---
# D102 · 시험 통과와 채택 결정이 분리된 기록의 감사

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:15:45 KST
- 질문 문서: queue/D102-adoption-evidence.md

## 요약

- 확립 · Python 제안 절차는 제안을 받아들인 결정과 구현 완료를 구별한다. 공개 결정문의 날짜·주체·범위를 대조하면 특정 시점의 채택 여부를 검증할 수 있다. [1][2][3]
- 확립 · 상태 검사(status check), 코드 검토 승인(review approval), 병합 조건은 서로 다른 기록이다. 어느 기록을 채택의 증거로 인정할지는 프로젝트의 당시 결정 규칙에 달려 있다. [1][4]
- 관행 · 증거가 없는 경우를 미확인으로 남기고, 채택 오판율과 미확인 비율을 함께 보고한다. [1][4][5]

## (a) 복원하려는 결정

관행 · 단위는 ‘제안 또는 변경 ID × 적용 범위 × 기준 시각 t’이다. 채택(adoption)은 해당 범위에 권한이 있는 주체가 t까지 제안을 받아들였다는 명시적인 결정으로 정의한다. 사용자 보급률, 코드 병합, 특정 버전의 출시 여부는 별도 사실로 기록한다. [1][2][4]

관행 · 입력은 t까지 열람 가능했던 제안 버전, 시험 실행, 리뷰, 결정 공지, 출시 기록이다. 각각 사건 시각과 공개 시각을 구분한다. 이후 최종 상태가 표시되는 페이지를 정답 확인에 쓰더라도 과거 시점 입력으로는 그때 존재한 판본만 허용한다. [1][2][3][5]

## (b) 기록에서 판정을 복원하는 규칙

| 기록 | 확인 가능한 사실 | 판정에 필요한 추가 확인 |
|---|---|---|
| 시험 통과 | 특정 구성·버전에서 지정된 검사가 통과했다. | 채택 권한과 명시적 결정이 있는지 별도 검토한다. [1][4] |
| 리뷰 승인 | 특정 변경에 특정 검토자가 승인 의견을 냈다. | 당시 결정 권한, 검토 대상 버전, 작성자와의 관계를 확인한다. 새 변경 뒤 승인을 무효화할 수 있는 저장소 설정도 있다. [1][4] |
| 병합·출시 | 구현 또는 배포 단계의 사건을 증명할 수 있다. | 따로 결정한 제안인지, 같은 범위인지, 기본 활성화 여부까지 승인했는지 확인한다. [1][2][3] |
| 권한자의 명시적 결정 | 해당 제안과 범위를 수락·거절한 근거가 된다. | 단서·후속 요청·시행 버전·철회 여부를 채택 사건과 분리한다. [1][2][3] |
| 작성자가 다른 결정자의 판단을 전달 | 공개 전달 사실과 게시일이 확인된다. | 원결정 시각·결정자·전달자의 역할을 구분하고 비공개 원문은 열람 불가로 표시한다. [5][6] |

관행 · 추출 스키마에는 제안 ID, 대상 버전, 작성 역할, 결정 권한, 판단 문구 위치, 공개 시각, 시험·출시·검토 상태, 이해관계·독립성 근거를 둔다. 같은 계정의 두 문서를 검토자 두 명으로 세지 않는다. 작성자와 최종 변경 제출자가 다를 수 있으므로 정책에서 어떤 역할의 독립성을 요구하는지 명시한다. [1][4][5]

관행 · 판정값은 채택·명시적 거절·미결·근거 부족을 보존한다. 결정을 되돌린 경우에는 새 사건을 추가하고 각 시점에 유효한 결정을 조회한다. 공개 증거가 사라졌거나 상충하면 자동 채택을 보류한다. 다른 버전의 결정문이 동일 제목을 쓴다는 이유만으로 승인을 옮기지 않는다. [1][2][5][6]

## (c) 알려진 수치와 한계

확립 · Sharma 등(2024)은 Python 개발 기록 약 155만 통의 이메일을 대상으로 결정 이유를 추출해 11가지 근거 유형을 보고했다. 메시지 수와 이유 유형 수는 서로 다른 단위다. 이 연구의 대상은 결정 이유 복원이며 ‘시험이 녹색이면 채택’ 규칙의 오판율은 아니다. [7]

관행 · 아래 예시는 공식 제안과 결정 게시물을 맞대응시킨 2건(채택 1, 거절 공지 1)이다. 한 건은 위원회 직접 공지이고 한 건은 제안자가 대리인의 결정을 전달한다. 이 의도 표집에서 프로젝트 전체의 오판율·검토자 일치도 또는 신뢰구간을 추정할 근거는 찾지 못함. [2][3][5][6]

## (d) 날짜와 원문이 있는 공개 판정 사례

| 대상 | 기준 시점에서 복원할 판정 | 확인한 자료·접근 한계 |
|---|---|---|
| PEP 654 예외 그룹 | 공개 공지일 2021-09-24, 운영위원회 채택. 공지는 추가 적용 사례와 문서 보완도 요청한다. | 결정 공지와 제안서의 Resolution 연결을 대조할 수 있다. 현재 제안서에 보이는 Final 및 Python 3.11은 당시 출시 완료의 증거로 소급하지 않는다. [2][3] |
| PEP 665 의존성 잠금 형식 | 공개 공지일 2022-01-12, 거절. 제안자는 대리인으로부터 사적으로 결정을 전달받았다고 적었다. | 공식 제안서의 Rejected, Resolution 연결, 공개 공지의 방향이 일치한다. 비공개 원결정의 정확한 시각은 찾지 못함. 후속 제안이 생겨도 이 제안의 결과는 그대로다. [5][6] |

확립 · 두 제안서 본문은 공개 열람할 수 있고 각각 퍼블릭 도메인 또는 CC0-1.0 중 더 허용적인 조건을 명시한다. 관행 · 토론 게시물은 해당 URL을 인용한다. 제안서의 이용 조건을 토론 전체에 자동 적용하지 않는다. 이 예시는 권한자가 실제 처분한 사례이며 독립 주석자들이 역사 기록만으로 재판정한 표본은 아니다. [2][3][5][6]

## (e) 비교, 분모, 기각 기준

1. 관행 · 시간순 독립 시험 자료를 구성한다. 사례마다 결정 공지 직전과 직후를 각각 잘라 당시 보였던 증거만 제시한다. 예를 들어 PEP 654를 지침 개발에 쓰고 PEP 665의 거절과 후속 제안 계열은 보류한다. 같은 제안의 시점 쌍을 학습과 시험에 나누지 않는다. [1][2][3][5][6]
2. 관행 · 기준 A는 시험 통과 또는 출시 단서가 보이면 채택, 후보 B는 당시 권한·범위·날짜가 일치하는 결정만 채택으로 복원한다. 두 감사자가 상대와 시스템 결과를 가리고 독립 판정한 다음 제3자가 이견을 조정한다. 판정자 간 일치도는 조정 전 라벨로 계산한다. [1][4][8]
3. 관행 · 검증 가능한 이진 정답에서 TP는 채택을 맞힌 건, FP는 채택으로 잘못 표시한 건, TN은 비채택을 맞힌 건이다. ‘채택 표시 중 오판’은 FP/(TP+FP), ‘비채택 중 오승인’은 FP/(FP+TN)으로 모두 적는다. 단위는 각각 채택 표시당 비율과 실제 비채택당 비율이다. 분모 0은 산출 불가다. 평가자가 확인한 미결은 기준시점 비채택으로 분류하되, 근거 부족은 별도 건수와 비율을 공개한다. [1][4][8]
4. 관행 · 보류를 많이 해서 오판을 낮추는 경우를 드러내기 위해 판정 가능 범위(coverage)=후보가 확정 판정한 건/전체 건, 채택 재현율=맞힌 채택/실제 채택을 함께 낸다. 확인 불가한 채택 표시 U건이 있다면 전체 채택 표시 A>0에 대해 오판 비율의 가능 범위 [FP/A, (FP+U)/A]도 보고한다. [1][4][8]
5. 확립 · 두 판정자의 Cohen κ=(pₒ−pₑ)/(1−pₑ)이며 pₒ는 같은 라벨을 붙인 비율, pₑ는 범주별 두 주변비율 곱의 합이다. 관행 · 범주별 혼동표와 원시 일치율도 공개한다. 결정 이전에 채택으로 소급하거나 명시적 거절을 자동 채택하면 후보의 증거 규칙을 기각한다. 같은 범위에서 오판이 줄지 않으면 기준선보다 낫다는 결론을 보류한다. [1][5][6][8]

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 시험, 리뷰, 병합·출시, 권한자의 결정을 서로 다른 사건으로 기록한다. | [1](https://peps.python.org/pep-0001/), [3](https://discuss.python.org/t/accepting-pep-654-exception-groups-and-except/10813/1), [4](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) |
| 공개 결정일·역할·대상 버전을 보존하고 직접 공지와 간접 전달을 구별한다. | [2](https://peps.python.org/pep-0654/), [3](https://discuss.python.org/t/accepting-pep-654-exception-groups-and-except/10813/1), [5](https://peps.python.org/pep-0665/), [6](https://discuss.python.org/t/pep-665-take-2-a-file-format-to-list-python-dependencies-for-reproducibility-of-an-application/11736/140) |
| 오승인의 두 분모와 근거 부족·판정 범위·조정 전 검토자 일치도를 함께 공개한다. | [1](https://peps.python.org/pep-0001/), [4](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), [8](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html) |

## 출처

[1] Python PEP 편집진 · PEP 1 – PEP Purpose and Guidelines · 2000 최초 작성 · <https://peps.python.org/pep-0001/>
[2] Python PEP 저자진 · PEP 654 – Exception Groups and except* · 2021 · <https://peps.python.org/pep-0654/>
[3] Python 운영위원회 · Accepting PEP 654 · 2021 · <https://discuss.python.org/t/accepting-pep-654-exception-groups-and-except/10813/1>
[4] GitHub · About protected branches · 발행연도 확인 못 함 · <https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches>
[5] Python PEP 저자진 · PEP 665 – A file format to list Python dependencies for reproducibility of an application · 2021 · <https://peps.python.org/pep-0665/>
[6] PEP 665 제안자 · PEP 665, take 2, 공개 결정 공지 140번 · 2022 · <https://discuss.python.org/t/pep-665-take-2-a-file-format-to-list-python-dependencies-for-reproducibility-of-an-application/11736/140>
[7] Sharma·Savarimuthu·Stanger · How are decisions made in open source software communities? · 2024 · <https://onlinelibrary.wiley.com/doi/abs/10.1002/smr.2526>
[8] scikit-learn 개발진 · cohen_kappa_score · 문서 발행연도 확인 못 함 · <https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html>
