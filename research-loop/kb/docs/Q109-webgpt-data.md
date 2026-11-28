---
id: Q109-webgpt-data
question_id: Q109
domain: logistics
source: webgpt-data
title: 상류 보충에 값을 매기는 재고 보호(커버리지) 점수
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q109 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 결품 검열을 고려한 상류 보충 배차의 외부 검증 자료와 재현 시험

조사일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류 시뮬레이터. 관점: 공개 데이터·벤치마크·오픈소스·재현 패키지·대회에 한정. Deep Research 미사용.

## 0. 결론과 기존 조사와의 차이

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q109/webgpt.md (master에서 GitHub 플러그인으로 열람, 당시 blob SHA a3fce71d0a11ef5ad3281b8fd858ca0c531f07e7) 는 이미 MRP/BOM 요구 복원, 검열 우도, Kaplan–Meier, 다단계 재고 이론, DOC 및 base-stock, Willems 38개 네트워크, Stockpyl, 고전 IRP, FreshRetailNet-50K와 내부 실험을 다루었다. 여기서는 이를 재서술하지 않고 다른 실행 가능한 비교 대상, 데이터 계약과 반증 실험을 보강한다.

**결론:** 지금 확인한 공개 자료 중 TAKT의 모든 조건(상류 다품목 배치 공동 결품, 실제 잠재 작지 요구, 하류 생산 및 정시율, 한정된 트럭과 운행 제약, 30초 사건, 동일 시드 반사실, 정지·지각 장부)을 동시에 만족하는 외부 정답은 not found. 따라서 검증을 다음 네 층으로 분해한다.

| 검증 층 | 우선 재사용 자료 | 비교해야 할 정답 |
|---|---|---|
| V1 검열 복원 | VN2, FreshRetailNet-LT, lifelines | 동일 관측에 대한 인공 검열 전 정답, 순차 공개 상태의 경제비용 |
| V2 상류 목표/재고 장부 | OR-Gym, Neural_inventory_control | 수요/소비/미처리/수령 보존, 단계별 정책 비교, oracle과 현실 정책 분리 |
| V3 제조 요구·BOM | TABLETS_MANUFACTURING, frePPLe Community | 종속 요구, 순요구, 생산 가능 시각, 공급경로의 일관성 |
| V4 차량·시간·입고 | Renault ROADEF 2022, Air Liquide ROADEF 2016 | 독립 checker 통과, 납기창, 적재/운행 제약 및 비용 재계산 |
| V5 전역 TAKT | 자체 봉인판 및 별도 보류판 | 동일 외생 경로의 장부 차이와 OTIF, 공동 결품·종료편향 반증 |

근거: https://supchains.com/vn2-inventory-competition/ ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT ; https://github.com/hubbs5/or-gym ; https://github.com/MatiasAlvo/Neural_inventory_control ; https://data.mendeley.com/datasets/mm7yr6t7pp/1 ; https://github.com/frePPLe/frepple ; https://roadef.org/challenge/2022/en/instances.php ; https://roadef.org/challenge/2016/en/instances.php .

자료의 성격을 다음과 같이 표시한다. **확립**: 산식/명시된 모형 및 공식 자료의 내용. **실무·공개 사례**: 공급자 또는 대회 운영자가 발표한 데이터 및 수치(독립 검증 아님). **제안**: TAKT용 변환·실험·채택 절차. **한계**: 적용 불가 또는 검증되지 않은 사항. 공개 열람, 실행 가능, 상업적 배포 가능은 서로 다른 조건이다. 라이선스가 명확하지 않은 자료는 링크와 독립 작성 변환기만 관리하고 원자료/바이너리는 제품이나 저장소에 재배포하지 않는 것을 권고한다. 본 조사에서 자료 링크, 공개 코드/문서 및 대회 규정을 확인했으며 zip 다운로드·설치·외부 solver 실행이나 TAKT 시드 실험은 수행하지 않았다.

## 1. 공개 자료를 연결할 결정 규약 (검증에 필요한 최소 정의)

### 1.1 결정의 정보 경계

TAKT 조건(사용자 제공 및 프로젝트 브리프, 내부 잠정 정보): 허브/공급사 → 부품 공장 → 조립 공장, Leipzig 24,780틱, 1틱=30초, 달력 1일=2,880틱. 약 8.6042일은 정의에서 계산한 값이다. 배차 후보 a=(차량, 출발지, 목적지, 품목별 수량, 실제 사용 가능 입고 ETA, 경로). 결정 시에는 그 시점까지 발행된 작지와 BOM, 계획 가동시간, 현물 재고, 확정 입고, 차량 가용/제약을 사용한다. 미래 고장·주문 실현값·oracle 수요는 평가 전용. 이 규약은 VN2 순차 공개 및 OR-Gym의 주문 후 수요 실현 순서와 비교 가능하도록 제안한다. 출처 https://supchains.com/vn2-inventory-competition/ ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py .

| 최소 데이터 계약 | 기호 및 단위 | 외부 검증 가능성 |
|---|---|---|
| 현재고·확정 운송·미충족 | I, O, B [품목 수량] | OR-Gym/HDPO는 일부 상태를 보존 |
| 신규 잠재 요구와 실제 지급 | D*, Y [품목 수량/버킷] | 인공 생성 수요 또는 정상구간의 마스킹 정답, 실제 결품 잠재수요는 not found |
| 가용 여부 및 결품 원인 | flag, batch_id, request_id, BOM revision | LT/VN2는 소매 재고 표시; 제조 공동 결품은 내부 계측 필요 |
| 생산 캘린더·BOM·자원·납기 | start, due [tick], b [개/배치] | TABLETS/frePPLe 모델로 구조 검증 |
| 도착·출발·납기창 | ETA, earliest, latest [tick] | Renault/Air Liquide의 다른 운송 경계와 단위를 어댑터에서 변환 |
| 비용·작지 코호트 | ledger [비용], Q [개], due [tick] | TAKT 독자 정의; 공개 장부로 대체 불가 |

### 1.2 기준량 및 비교할 산식

아래 식은 외부 자료를 동일한 검증 단위로 연결하기 위한 프로젝트 제안/정의이지 해당 공개 자료에 그대로 존재하는 공통 필드가 아니다.

단일 품목, 버킷 중 수령 없음, 부분 지급 가능, 독립 신규 수요라는 제한된 인공 시험에서는

$$Y_t=\min(D_t^*,A_t),\qquad U_t=D_t^*-Y_t.$$

A는 그 버킷에서 충족 가능한 공급량, U는 신규 미충족량. OR-Gym 소매단은 이전 backlog를 신규 수요에 더한 다음 가용재고로 판매를 제한하므로 그 경우 D*와 이전 B를 분리해야 한다. https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py .

조립에서는 한 배치에 필요한 모든 k의 동시 가용량을 사용한다. 단일 제품 j만 생산하는 고정 시점에서

$$K_{ij}=\min_{k:b_{kj}>0}\left\lfloor\frac{I_{ik}^{usable}}{b_{kj}}\right\rfloor.$$

b는 배치 1개당 투입량, K는 생산 가능한 완전 배치 수. 복수 제품이 같은 재고를 사용하면 각 K의 합은 공동 가용량이 아니며 배분이 필요하다. frePPLe의 operation material(시작·종료 소비/생산 부호) 예가 이 검증의 구조를 제공한다. https://frepple.com/docs/current/model-reference/operation-materials.html .

검열 보정의 단순 비교에는 다음을 사용한다.

$$IP=I+O-B,\quad DOC_{on}=\frac{I}{\widehat{\mu}_{day}},\quad q_{BS}=[S-IP]^+,$$
$$S_{ik}(\alpha)=\inf\{s:\widehat{\Pr}(X_{ik,L+R}\le s\mid\mathcal F_t)\ge\alpha\}.$$

I는 예약을 중복 차감하지 않은 가용재고, O는 확정 미수령(ETA 보존), B는 I에서 아직 차감되지 않은 미충족량, \(\widehat{\mu}_{day}\) 는 결품 검열을 보정한 신규 요구/달력일(가동일이면 별도 필드), S는 목표 수량, X는 보호기간 신규 요구 합, L은 사용 가능 입고까지의 기간, R은 재검토 간격, α는 해당 보호기간 요구를 충족할 확률 목표(OTIF와 다름), F는 당시 공개 정보. 0 분모는 unknown/no-demand를 분리하여 NA 처리; 유효한 양의 요구가 있는데 관측 소비만 0인 경우 무한 DOC로 취급하지 않는다. Base-stock과 echelon 정책이 다른 비교 클래스라는 근거: https://github.com/MatiasAlvo/Neural_inventory_control ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py . 모든 식의 최적성 조건은 기존 일반 조사 범위를 따르며, 이 데이터로 자동차 네트워크 최적성을 입증하지 못한다.

후보의 부족분 감소:

$$G(a)=[S-IP]^+-[S-IP-q_a]^+.$$

G의 단위는 해당 품목의 수량이며 화폐가 아니다. ETA가 요구 시점 뒤에 있거나 원천 재고 부족이면 이 식만으로 순위를 결정하지 않는다. 실제 가치 비교는 같은 상태·외생 시나리오에서 실행/보류의 장부 차이:

$$V(a)=E[C^{hold}-C^a\mid\mathcal F_t]$$

C에는 정지·지각·차량·보유비를 포함하고 공통 비용은 상쇄한다. 공개 대회들은 자신의 별도 목적을 가지고 있으므로 점수를 V로 환산하지 않는다. Renault 목표/제약은 https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf ; Air Liquide 목표는 https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf . TAKT의 V는 프로젝트 독자 제안이다.

## 2. 수요 복원과 순차 의사결정에 직접 쓸 신규 공개 데이터

### D1. VN2 Inventory Planning Challenge (가장 직접적인 외부 순차 평가기)

**출처/서지:** Nicolas Vandeput (2025), VN2 Inventory Planning Challenge, SupChains 주최, Flieber·Daybreak·SupChains 후원. 논문이 아니라 운영자 공개 대회 및 재현 자료. https://supchains.com/vn2-inventory-competition/ . 참가 규칙: https://www.datasource.ai/en/home/data-science-competitions-for-startups/vn2-inventory-planning-challenge/rules .

**접근·라이선스·크기:** 주최자 페이지의 다운로드 링크를 이용한다. 공개 설명은 데이터 무료 사용 및 대회 인용을 요청한다. 명시적인 표준 데이터 라이선스, 상업 재배포 조항 및 공식 simulator 코드 라이선스: not found. 다운로드 zip의 실제 바이트와 해시: not found(이번 조사에서 다운로드하지 않음). 주최자 발표: 599개 점포×품목 조합, 297품목, 67점포, 판매 이력 157주, 6회 주간 주문과 이후 입고 평가, 2주 리드타임. 데이터는 익명 소매사 이력이다. https://supchains.com/vn2-inventory-competition/ .

공개 구성은 다음과 같다(운영자 배포 설명; 직접 파일 실행 아님).

| 파일 | 역할 |
|---|---|
| Week 0 - Sales.csv | 과거 주별 판매량 |
| Week 0 - In Stock.csv | 과거 재고 가용 표시 |
| Week 0 - Master.csv | 상품·점포 계층 |
| Week 0 - Initial State.csv | 초기 보유재고와 미도착 주문 |
| Week 1 to 8 - Sales.csv | 각 라운드 후 추가로 공개되는 판매량 |
| vn2_play.py | 순차 정책 호출 및 결과 보고 |
| vn2_simulate.py | 공식 주문 평가 |
| vn2_benchmark.py | 기준 정책 |
| README.md | 규칙과 데이터 안내 |

출처 https://supchains.com/vn2-inventory-competition/ . 구 대회 규정 페이지와 다른 주소의 페이지 https://datasource.dev/en/home/data-science-competitions-for-startups/vn2-inventory-planning-challenge-b5f9bcf7-1b97-4139-a70c-ca7e89e565d7/rules 는 우승 코드의 외부 배포 허용 범위에 서로 다른 문구를 담고 있다. 참가 제출 코드와 나중에 공개된 공식 다운로드, 별도 MIT 공개 구현을 구분해야 한다. 참가 규정만으로 모든 자료의 재배포 권한을 추론하지 않는다.

**정확한 비교 문제:** 각 주 첫 주문 시점의 현재고, 파이프라인, 과거 판매 및 당시 가용 표시를 입력으로 하고, 그 주 미래 판매를 열지 않고 599개 주문량을 반환한다. 유실 판매와 잔여 재고 보유비를 합산한다. 독립적인 참가자 저장소에 보존된 대회 안내는 보유비 0.2 EUR/(개·주), 공급 부족비 1 EUR/개, 2주 입고, 운송 중 보유비 없음, 유실 수요 및 6회 주문/8주 결과를 기재한다. 원 규칙 파일과 실제 공식 simulator에서 다시 일치 여부를 확인한 뒤 재현 기준으로 채택할 것. 출처 https://github.com/jpmcdonald/vn2/blob/main/docs/Instructions.md ; https://github.com/jpmcdonald/vn2 ; 운영자 https://supchains.com/vn2-inventory-competition/ .

단일 품목·단일 주·이전 미충족을 이월하지 않는 경우의 평가식(위 규칙을 식으로 표현):

$$C_{VN2}=\sum_{k,t}\left(h[I_{kt}+A_{kt}-D_{kt}]^++p[D_{kt}-I_{kt}-A_{kt}]^+\right).$$

여기서 I는 해당 주 수령 전 재고, A는 수령량, D는 평가기에 주어진 그 주의 수요 입력(실제 소매 잠재수요와 동일하다고 단정하지 않음), h=0.2 EUR/개·주, p=1 EUR/개라는 규칙은 위 안내 기준이다. t 합의 정확한 평가 주와 주문/입고 처리순서는 공식 평가기에서 확인할 것. 1기간 newsvendor의 단순 비용비는 p/(p+h)=5/6이지만, 2주 지연·다기간 정책의 최적 목표 분위수라고 단정하지 않는다.

**보고 결과:** 운영자는 공식 baseline 4,334 EUR, 1위 3,763 EUR, 13.2% 감소를 보고한다. 두 비용의 차이는 571 EUR이며 571/4,334≈13.17%이다(공개 수치의 계산). 우승 수치를 범용 효과 크기로 사용하지 않는다. https://supchains.com/vn2-inventory-competition/ .

**할 수 있는 검증:** 판매 및 in-stock 표시를 이용한 DOC/목표 추정기의 시계열 비교, 시점별 정보 누출 방지, 예측 정확도와 경제 목적 차이, 공식 기준 비용 재현, 잔여 보유비/부족비 분리. **할 수 없는 검증:** 다품목 BOM 결품, 원천 재고 제한과 물류 차량 선택, 작업 지시 지각, 실제 잠재 판매의 식별. 특히 원시 판매 관측과 평가 라운드 수요가 역사적 결품 중 진짜 수요인지 독립적으로 확인하지 못했다(not found). 따라서 공식 cost replay와 실제 수요 복구 정확도를 분리한다. **알려진/확인된 한계:** 참가자 수·상금 등 페이지가 판본마다 다를 수 있으므로 금액/규칙의 소스 버전을 기록; 데이터의 잠재수요 정답 보장 없음; 공개 결과는 최적해 인증이 아니다.

**재현 절차(제안):** 원본 zip을 보관하고 해시/README를 기록. 기준 스크립트부터 실행해 4,334 EUR가 보고된 반올림/버전의 비용인지 검사한다. 이후 동일한 6개 주문 라운드에 (1) 실판매 평균 목표, (2) 결품 표시 제외·복원 목표, (3) 분포 기반 보호기간 목표를 각각 호출한다. 미래 라운드 파일을 정책 프로세스에 읽기 권한으로 주지 않는다. 비용 개선만으로 실제 검열 복원 정확도가 입증됐다고 하지 않는다.

### D2. FreshRetailNet-LT (50K와 다른 장기 자료; 공급자는 동일)

**서지:** Dingdong-Inc (2026-02-02), FreshRetailNet-LT v1.0, 공개 데이터 카드. 카드의 기술 보고서는 미게시 문구와 가짜 자리표시자 arXiv 번호(26xx.xxxxx), 저자 Anonymous Author(s)를 사용한다. 따라서 확정된 논문 저자/학술지/보고서 DOI: not found; 해당 자리표시자를 출처로 쓰지 않는다. 출처 https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT .

**접근 및 크기:** Hugging Face 공개 Parquet. 카드가 안내한 호출은 다음과 같다.

    from datasets import load_dataset
    ds = load_dataset("Dingdong-Inc/FreshRetailNet-LT")

카드의 v1.0 행수: train 7,869,549, eval 70,000, 총 7,939,549일별 행, 총 파일 크기 표시 317 MB. 점포×제품 시계열 20K 초과, 점포 1,057, 18개 도시, 576 SKU, 자연 발생 결품 약 20%라는 공급자 기술. 한 행의 시간대 판매 및 결품 표시 배열을 시간대 수준으로 풀 수 있다. 라이선스 CC BY 4.0(출처, 라이선스 표시 및 변경 표시 등 조건). https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT ; https://creativecommons.org/licenses/by/4.0/legalcode .

**데이터 계약:** 키 후보 city_id, store_id, product_id, dt; sale_amount 및 hours_sale은 정규화 판매량; hours_stock_status, stock_hour6_22_cnt는 결품 표시/시간 수; discount, activity_flag, holiday_flag, 기상 공변량이 있다. 카드의 예제와 필드 정의로 결품 표시 방향을 확정한 후 길이, 일별 합, 결측, 날짜 중복, 영업 외 시간 및 구간 경계를 확인한다. 행을 시간대 수준으로 확장하는 과정에서 샘플 키나 집계를 중복하지 않는다. https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT .

**검증 가능:** 단일 소매 품목의 관측 검열 처리, 계절/요일 등 상태별 수요 복원의 일반화, 긴 이력과 짧은 이력의 비교. **검증 불가:** 절대 부품 수량(정규화 계수/원시 수량은 not found), 작지 ID, 재고 수량 자체, 타부품 결품, 트럭 운행, 결품 중 진짜 수요. 50K와 같은 데이터 공급자이며 실제 행·SKU·기간 중복률 not found; 독립 외부 소스라고 부르지 않는다.

**알려진 결함 및 범위:** 기술보고서가 카드에 아직 자리표시자로 남아 있어 결품 라벨 산정 방법의 독립 검증과 데이터 생성 프로토콜을 완전히 확인할 수 없다. eval은 원래 가용성과 판매 이력이지 인공 검열 전 정답을 뜻하지 않는다. 데이터 카드의 ~20%는 실제 관측 현황 설명으로, TAKT의 결품율을 20%로 설정해야 한다는 근거가 아니다. 제안하는 인공 검열 실험은 정상 관측된 시간대만 뽑아 평가자에 원래 값 D*를 봉인하고 가상 용량 A를 적용한 후 Y=min(D*,A)를 정책에 공개한다. 진짜 결품 시간대는 정확도 평가가 아니라 불확실성/민감도 평가에 사용한다.

## 3. 검열·다단계 재고 알고리즘의 오픈소스 재현 자료

### T1. lifelines — Kaplan–Meier의 독립 수치 오라클

Cameron Davidson-Pilon (2019), lifelines: survival analysis in Python, Journal of Open Source Software 4(40), 1317, https://doi.org/10.21105/joss.01317 . 소스 https://github.com/CamDavidsonPilon/lifelines ; MIT 코드 라이선스 https://github.com/CamDavidsonPilon/lifelines/blob/master/LICENSE ; 함수 계약 https://lifelines.readthedocs.io/en/latest/fitters/univariate/KaplanMeierFitter.html . Python 패키지 설치 또는 버전 고정 clone으로 접근. 실재고 벤치마크 크기가 아닌 알고리즘 라이브러리이고 전체 설치 용량/고정판 바이트는 not found.

재고 검열에 적용할 때 durations를 시간 대신 요구량으로 해석하고, 정확히 관측된 경우 event_observed=True, 오른쪽 검열이면 False를 전달한다. 문서의 기본값은 event_observed 미제공 시 모두 정확 관측이므로, 이 인자를 빼면 목적과 다른 계산을 한다. 단일 품목 우측 검열 및 독립성 가정 하에서 product-limit 식의 값만 비교한다.

$$\widehat S_D(x)=\prod_{v\le x}\left(1-\frac{e_v}{n_v}\right),\qquad
S_{\alpha}=\inf\{x:1-\widehat S_D(x)\ge\alpha\}.$$

e_v는 v에서 정확 관측된 사례 수, n_v는 v 시점 위험집합 크기. 수요가 정수인 경우 경계의 D>=A와 D>A 차이가 중요하다. 아래는 독립 계산 가능한 인공 자료(정답은 정의에서 도출):

    from lifelines import KaplanMeierFitter
    km = KaplanMeierFitter().fit([1, 2, 3, 4],
                                event_observed=[True, False, True, False])
    # survival at 1 = 3/4; at 3 = (3/4)*(1/2) = 3/8
    assert abs(float(km.predict(1)) - 0.75) < 1e-12
    assert abs(float(km.predict(3)) - 0.375) < 1e-12

이 자료에서 최대 관측 이후 남은 확률 질량 0.375를 어디에 둘지 데이터만으로 결정하지 못하므로 0.9 요구 분위수를 임의 값으로 확정하면 실패. 구현체가 무한대/NA를 반환하는 경우 이를 정책에서 별도 처리. 이는 수치 함수 검증이지 결품 기간에 소비가 0인 공장의 잠재 수요가 KM으로 식별된다는 근거가 아니다. 공급량에 충분해 보이는 품목이 타부품 결품으로 소비되지 않은 경우 별도 공동 검열이다. **알려진 범위:** 문서는 단일 변수 오른쪽 검열을 지원; 이 테스트에서 라이브러리의 구체적 계산 버그는 not found, 직접 실행하지 않았다. 소스의 구간 검열 함수는 실험적 기능임을 명시한다. https://github.com/CamDavidsonPilon/lifelines/blob/master/lifelines/fitters/kaplan_meier_fitter.py .

보조 선택지: SciPy CensoredData https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.CensoredData.html . 공식 문서는 연속 단변량 분포의 fit에 전달하는 API라고 명시한다. 개수형 Poisson/음이항의 검열 우도에 자동 적용된다는 가정은 금지. 단위/분포 적합성 확인 후 별도 이산 우도를 구현하고 toy oracle과 비교한다. 본 보고서에서는 SciPy의 라이선스/용량을 별도 자원으로 상세 확인하지 않았으므로 핵심 재사용 대상으로 채택하지 않는다.

### T2. OR-Gym — 실제 수요를 잃지 않는 단순 다단계 비교 엔진

Christian D. Hubbs, Hector D. Perez, Owais Sarwar, Nikolaos V. Sahinidis, Ignacio E. Grossmann, John M. Wassick (2020), OR-Gym: A Reinforcement Learning Library for Operations Research Problems, arXiv:2008.06319 (preprint), https://arxiv.org/abs/2008.06319 . 저장소 https://github.com/hubbs5/or-gym (MIT). 관련 AIChE 2020 발표 https://proceedings.aiche.org/conferences/aiche-annual-meeting/2020/proceeding/paper/402a-or-gym-reinforcement-learning-library-operations-research-problems .

**크기/접근:** clone 후 README 설치 및 환경 등록 확인. 기본 비교 클래스 InvManagement-v0(backlog), InvManagement-v1(lost sales), NetworkManagement-v0/v1. 단일 직렬 구현은 https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py . 기본 임의 설정 30기간, 3개 유한재고 단계와 1개 무제한 원재료 공급단, 초기재고 [100,100,200], 생산용량 [100,90,80], 리드타임 [3,5,10] 기간, Poisson 평균 20개/기간, 할인율 0.97이다. 단위는 추상 기간과 수량이며 물리적 일/시간·자동차 부품 데이터가 아니다. 코드 주석도 기본값을 임의값이라고 표시한다. 고정 데이터셋 대신 생성 환경이고 사용자 수요 벡터 user_D를 주는 모드가 있다. 파일 총 용량 및 모든 연구 결과 재현 성공률 not found. https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py .

**이 자원의 특별한 가치:** 구현이 수요 D, 판매 S, backlog B, lost sales LS, 현재고 I, 파이프라인 T, 주문 R 등을 분리한 배열로 기록한다. 생성 D를 평가 정답으로 둔 뒤 정책에는 공개 상태만 보여주는 대조군을 만들 수 있다. 코드 순서는 주문/원천재고 및 용량 제한 → 과거 주문 입고 → 말단 수요 발생 → 판매 → 잔여·미충족 업데이트이다. 이 순서 자체도 외부 oracle 테스트 대상이다.

기본 직렬 코드의 단순한 소매단 보존(코드의 배열을 이름 바꿔 표현):

$$D^{total}_t=D^{new}_t+B_{t-1},\quad
Y_t=\min(I_t+A_t,D^{total}_t),$$
$$I_{t+1}=I_t+A_t-Y_t,\quad U_t=D^{total}_t-Y_t.$$

backlog 모드에서는 B_t=U_t, LS_t=0; 유실 모드에서는 B_t=0, LS_t=U_t. 단위 개. 생산/원천 단계의 다른 출고에도 해당 모드의 제한을 적용한다. 코드의 echelon 포지션은 하류에서 상류 방향으로 I+T-B를 누적한다. q=z-IP를 0 이상, 원천 가용량, 용량으로 제한하는 정책을 참조할 수 있다. 출처 위 소스.

**주의할 실제 코드 위험(정적 판독, 실행 검증 아님):** 초기재고 검사에서 np.all(self.init_inv) >= 0 형태가 보인다. np.all은 Boolean이므로 각 수량이 비음수인지 직접 검사하는 식과 다르다. 음수 입력 거부 fixture로 검사한다. 또한 _update_state의 action_log는 요청을 기록하고, 별도 R은 용량·원천재고로 잘라낸 실제 보충량이다. 따라서 observation의 과거 action history를 실제 확정 입고와 동일시하면 안 된다. base_stock_action의 _update_base_stock_policy_state는 별도 I/T/B 내부 배열에 접근하므로 이 환경의 참조 정책보다 정보가 적은 정책을 비교할 때 정보 경계를 동일하게 하거나 oracle로 분리한다. 소스 https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py . 기존 Gym API와 README의 Ray 1.0.0 조건은 의존성 고정 필요성을 나타낸다(https://github.com/hubbs5/or-gym). 버그의 수정 여부는 이후 버전별로 확인할 것. 외부 엔진을 그대로 실제 코드에 병합할 필요는 없다.

**검증 가능:** 같은 D 경로에서 원천 결품, 리드타임, backlog와 lost-sales의 차이, 초기 파이프라인 및 재고 보존, 단계별 base-stock의 참조 구현. **검증 불가:** 1:1 단일 품목 변환을 여러 필수 부품으로 확장할 때의 공동 제약, 가변 트럭 ETA/도크/운전 규칙, 시뮬레이터의 정지/완료 지각 비용. OR-Gym의 할인 이익을 TAKT 비할인 총비용과 직접 비교하지 않는다.

### T3. Neural_inventory_control / VN2 구현 — 동일 수요 경로 및 알려진 최적해에 대한 비교

Matias Alvo, Daniel Russo, Yash Kanoria (2023 최초 등록), Neural Inventory Control in Networks via Hindsight Differentiable Policy Optimization, arXiv:2306.11246, https://arxiv.org/abs/2306.11246 . Columbia 기관의 2025 working paper 기록 https://business.columbia.edu/faculty/research/neural-inventory-control-networks-hindsight-differentiable-policy-optimization ; 판본별 제목/저자 변동 가능. 저장소의 현 README 제목은 Deep Reinforcement Learning for Inventory Networks: Toward Reliable Policy Optimization이다. 여기서 확정 학술지 출판 서지는 not found로 둔다.

- 접근: https://github.com/MatiasAlvo/Neural_inventory_control ; MIT 코드 라이선스(README 및 LICENSE). 설정, 수요 시나리오 생성, 환경, 손실, 학습, 노트북 및 일부 모델 파일이 공개된다. terminal 실행 형식은 README의 예시인 python3 main_run.py train one_store_lost vanilla_one_store 또는 test 모드.
- 크기: README에 9개 명명된 setting(교육용 파일 읽기 예제를 포함)과 여러 baseline이 열거된다. 실데이터 복수 창고 예시는 창고 3개, 점포 21개(Favorita 판매 자료); arXiv 초기 소개에서는 알려진/경계 있는 최적해의 4개 문제와 최대 60차원 원시 상태를 보고한다. 서로 다른 판본의 개수는 혼합하지 않는다. 전체 데이터 byte 및 원본 소매 데이터 재배포권 not found; 코드 MIT를 데이터 전체에 자동 적용하지 않는다. https://github.com/MatiasAlvo/Neural_inventory_control ; https://arxiv.org/abs/2306.11246 .
- 공개 VN2용 파생 구현 https://github.com/MatiasAlvo/vn2 (MIT 코드 라이선스, 노트북 main_run.ipynb 및 vn2_data_analysis.ipynb, config, 데이터 처리·환경·학습 코드). 대회에서 특정 제출 코드가 배포 가능하다고 일반화하지 않는다. 이 저장소가 운영자 제공 파일과 같은 버전인지 검증 후 사용. 데이터의 개별 이용권 및 해당 구현의 독립 성과 재현 not found.

비교 클래스(README): 단일 점포 backlog의 base-stock, 유실 판매의 capped base-stock, 직렬 backlog의 echelon-stock, 고정 분위수/일반화 newsvendor, GNN과 미래를 보는 just_in_time oracle. 음수 주문 허용 returns_nv 역시 실제로 허용되지 않는 비교 정책으로 설명된다. https://github.com/MatiasAlvo/Neural_inventory_control .

이 중 현실 정책과 oracle을 나누는 관례가 핵심이다. 저자 설명의 offline 반사실 경로 최적화는 모델이 알려져 있을 때 같은 수요 경로에 대한 비용을 비교하는 구조다. 본 보고서의 검증 목적으로는 RL 도입보다 다음 oracle gap을 먼저 기록한다.

$$Regret_r(\pi)=C_r(\pi)-C_r(\pi_{oracle}).$$

r은 봉인 시나리오, C는 그 외부 문제의 동일 목적 비용. 단, pi_oracle이 최적해인지 아니면 미래 정보를 가진 특정 휴리스틱인지는 구분한다. 최적성 인증이 없다면 단순 참조 정책과의 차이지 항상 비음수인 regret라고 보장하지 않는다. 원 논문의 특정 가정하의 결과와 TAKT 정책 성능을 구분한다. **검증 가능:** 참조 base-stock, capped/echelon 정책 및 시간순 데이터 분할, 같은 경로의 반사실, oracle과 현실 비교. **한계/결함:** README가 명시적으로 비허용이라고 하는 미래 수요 및 음수 주문 정책을 실제 배차에 연결하면 정보/행동 누출이다. 실제 판매 자료의 결품 중 잠재 수요는 not found. 외부 코드의 구체적 수치 버그와 성능 재현 여부는 확인하지 못했다.

## 4. 제조 BOM 및 단계별 목표를 대조할 공개 자료

### M1. TABLETS_MANUFACTURING — 실공장 기반 다단계 lot sizing

Michael Simonis, Stefan Nickel (2023), Generalized data model for real-world capacitated lot-sizing problems with linked lot sizes and backorders, Data in Brief 49, 109440, https://doi.org/10.1016/j.dib.2023.109440 ; 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10405180/ . 데이터: Michael Simonis (2023), Mendeley Data V1, https://doi.org/10.17632/mm7yr6t7pp.1 ; 다운로드 https://data.mendeley.com/datasets/mm7yr6t7pp/1 . CC BY 4.0.

**크기:** 익명화된 실제 정제 제조 공정의 5개 다단계 instance, data.xlsx 165 KB라는 공개 데이터 검색 결과, Excel 11탭. 논문은 일반화 데이터 모델 9개 테이블로 설명하며 4개 단일단계 포장과 5개 다단계 공정을 구분한다. 논리 테이블 수와 워크북 탭 수를 같다고 가정하지 않는다. 5개 SET은 각각 포장로봇 2개, 혼합기 2개, 혼합기 2개, 포장로봇 2개, API·혼합·포장 복합 설비 조합이라는 데이터 카드 설명이다. 단일 단계 대조군은 Michael Simonis (2022), PACKAGINGROBOTS, V1, https://data.mendeley.com/datasets/wt4s58xwj3/1 (4개 포장로봇, CC BY 4.0; 파일의 바이트는 not found). 출처는 위 DOI 및 각 카드.

**재사용:** Excel을 다운로드하고 읽기 전용 원본 해시를 기록한다. BOMItem 탭을 포함한 표를 작업/품목/자원/기간의 명시적 키로 변환. 원문과 필드 단위를 확인한 뒤 실제 수요, BOM, setup 및 용량 제약을 TAKT의 축약 공정으로 매핑한다. 단일단계에는 BOMItem 데이터가 없다는 카드 설명을 fixture의 negative control로 이용한다. https://data.mendeley.com/datasets/wt4s58xwj3/1 .

정답에 필요한 보존 제약을 예시하면

$$I_{k,t}-B_{k,t}=I_{k,t-1}-B_{k,t-1}+P_{k,t}+A_{k,t}-D^{ext}_{k,t}-\sum_j b_{kj}x_{j,t}.$$

이 식은 해당 논문의 식을 그대로 옮긴 것이 아니라 우리 변환기가 검증할 순재고 보존 정의이다. P는 해당 버킷 내 완료 수량, A는 외부 입고, Dext는 외부 신규 요구, x는 해당 버킷에 투입하는 배치 수, b는 해당 배치의 소모량, 모두 단위를 동일하게 맞춘다. B는 미충족량을 양수로 기록한다. 같은 품목·기간에 양의 I와 B가 함께 존재할 수 있는지 예약·가용 조건을 별도 명시한다. 물리적 투입과 계획의 가상 부족을 혼동하지 않는다. 기초 데이터 모델 근거는 위 Data in Brief 및 데이터 카드.

**검증 가능:** 실제 산업 자료에서 순요구와 종속 요구를 분리하고, 단일단계/다단계 변환, BOM 및 setup/생산용량 제약, backlog 보존을 검사. 5번 SET을 다른 네 SET과 분리해 보류 fixture로 사용하는 것이 제안이다. **검증 불가:** 해당 제조사가 실시간으로 결품 시 무엇을 소비했는지, 자동차 JIT 트럭 리드타임, 목표 DOC나 기종별 원가율, 직접적인 배차 정답. **확인 한계:** 익명화 자료이며 raw MES 타임스탬프, 잠재 생산 요구/실제 소비 paired 정답, 최적해 전체 파일, 입력 단위 상세 및 독립적인 데이터 오류 신고는 not found 또는 파일 미열람. 공개 논문의 일반화 구조와 입력 카드만 확인했으므로 재현 전에 엑셀 검사를 거쳐야 한다. 실제 자동차 물류 측정 자료라고 부르지 않는다.

### M2. frePPLe Community — 요구/공급경로의 실행 가능한 참조 모델

프로젝트 frePPLe, Community Edition, 소스 MIT; https://github.com/frePPLe/frepple . 공개 release https://github.com/frePPLe/frepple/releases/ ; 공식 Community container https://github.com/orgs/frePPLe/packages/container/package/frepple-community ; 실제 사용자 문서 https://frepple.com/docs/current/modeling-wizard/concepts.html . 코드/릴리스와 예제는 제조 및 유통 계획 도구이고, 실데이터셋 전체 행수·고정 버전 설치 크기 not found. 예제 색인 https://frepple.com/docs/current/examples/index.html .

**실행 모델 및 수치 예:** 공식 operation material 예제는 공정 Op가 시작 시 A 2, B 1을 소모하고 종료 시 C 3을 생산하는 레코드를 제시한다. 각 수량의 단위는 해당 예제의 추상 개수/공정 실행량이다. https://frepple.com/docs/current/model-reference/operation-materials.html . 이 구조를 사용하면 A가 넉넉하지만 B가 없을 때 C가 생산되지 않는 fixture를 만들 수 있다. 내부의 원천→완제품 공급경로와 역방향 where-used를 검사할 수 있다. https://frepple.com/docs/current/user-interface/plan-analysis/supply-path-where-used.html .

문서는 time-based safety stock을 post-operation safety time으로, 수량 목표를 buffer의 minimum/minimum_calendar로 표현할 수 있다고 설명한다. https://frepple.com/docs/current/model-reference/operations.html . 별도 예제는 두 공정 사이 버퍼에 3일 posttime, 평일 9~17시 가동, 4개 판매 주문을 사용한다. 늦은 첫 주문은 목표 완충시간을 위반해 바로 다음 공정으로 보내고, 이후 주문은 완충시간을 지키는 사례다. 이는 목표가 soft constraint인 예제이지 자동차 권장 재고 3일이 아니다. https://frepple.com/docs/current/examples/operation/operation-posttime.html .

결품 표시 처리에 대해서도 제조 계획 도구의 공식 예제는 실제 결품을 no-data로 표시한 품목과 일반 0 판매 품목의 예측 차이를 설명하고, 저회전 품목의 진짜 0을 전부 결측으로 바꾸지 말라고 보여준다. 예제 Excel 링크 https://frepple.com/docs/current/examples/forecasting/forecast-with-missing-data.html . 잠재 요구 정답을 제공하는 실험인지, 내부 보완 알고리즘과 전체 엑셀 수치는 not found(공식 예제의 설명만 확인).

**중요한 라이선스/기능 경계:** Community MIT라고 해서 모든 공식 UI·알고리즘이 무료인 것은 아니다. 공식 Inventory planning screen 문서는 해당 모듈이 Enterprise/Cloud 전용이라고 명시하며, 종속 요구, 리드타임, 예정 입고, reorder point, 시간축 projected inventory를 설명한다. https://frepple.com/docs/current/user-interface/plan-analysis/inventory-planning.html ; https://frepple.com/pricing/ . 그러므로 상용 안전재고 최적화기 코드를 사용할 수 있다고 가정하지 않고 Community의 생산/운송/BOM 모델과 공개 예제 중 실제 실행 가능한 범위만 비교한다. forecast/no-data 예제의 정확한 에디션과 소스 경로도 설치 후 확인한다.

**검증 가능:** 공장×품목 공급경로, 부호와 생산 시작/완료 시각, make/buy/transfer 구분, 계획 요구와 실소비를 구분하는 계약, 수량 및 시간 목표의 구별. **검증 불가:** 계획 엔진이 생성한 주문을 TAKT 30초 이벤트의 유일 정답으로 삼는 것, 임의의 stochastic truck dispatch 효과, 실제 BMW 단계별 기준. **알려진 범위:** 유한/무한 buffer를 구분하지 않으면 전개가 중단될 수 있음(https://frepple.com/docs/current/model-reference/buffers.html); 상용 기능 경계가 실질적 재사용 제약. 특정 Community 버그와 독립 수치 재현은 not found.

## 5. 자동차 인바운드 및 운송의 공개 대회 자료

### R1. Renault ROADEF/EURO Challenge 2022 — 가장 가까운 자동차 물류 운송 모듈

Alain Nguyen, Mohamed-Amine Khatouf, Christian Serrano (2022-08-29), Challenge EURO/ROADEF 2022: Truck loading, v1.6, 공식 대회 규격(학술 논문 아님), https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf . 대회 https://roadef.org/challenge/2022/en/ ; 인스턴스와 검사기 https://roadef.org/challenge/2022/en/instances.php ; Renault 공개 배포 저장소 https://github.com/renault-iaa/challenge-roadef-2022 . 공식 결과 https://roadef.org/challenge/2022/en/finalresult.php .

**크기와 범위:** 규격에 따르면 각 포장 item은 earliest/latest arrival time의 1~5일 배송창을 가지며, 큰 인스턴스는 7주, 최대 260,000 items 및 5,000 planned trucks 규모다. item은 포장 단위이며 동일한 자동차 부품 1개와 같지 않다. 차량 및 인스턴스 규모가 TAKT 판과 다르므로 잘라내거나 합성한 자료는 별도 파생 fixture라고 표시한다. 출처 위 v1.6 §1–2.

**취득 및 접근:** 공개 A/B, C1~C3, X1~X5 zip, Java checker, Windows visualizer(toy instance와 해 포함). README의 checker.bat 또는 checker.sh와 instances.csv를 통해 검사기를 호출. 대회 공식 제출 형식은 input_parameters.csv, input_items.csv, input_trucks.csv와 output_items.csv, output_stacks.csv, output_trucks.csv이다. https://github.com/renault-iaa/challenge-roadef-2022 ; https://roadef.org/challenge/2022/en/instances.php ; https://roadef.org/challenge/2022/en/qualification.php . 공개 archive 바이트, 개별 데이터 라이선스 및 checker 소스/바이너리의 자유 재배포 명문: not found. 공식 규칙 https://roadef.org/challenge/2022/en/rules.php 와 저장소의 Rule_Challenge_2022.pdf를 사용 전에 점검한다. 코드가 공개 저장소에 있다고 MIT로 간주하지 않는다.

**목적식(규격 §3.2):**

$$\min\ \alpha_T\sum_{t\in T_{used}}TC_t+\alpha_I\sum_{i\in I}IC_i(IDL_i-ida_i).$$

TC는 규격상의 트럭 비용(추가 트럭의 비용 차이 포함), IC는 item의 조기 보유 일일 단가, IDL은 최종 허용 도착일, ida는 선택한 도착일, αT/αI는 비용 가중계수. 도착일의 차이는 일 단위이며, 모든 item은 배송창 내 적재·운송되어야 한다. 공식 규격의 별도 extra truck 비용 계수 αE와 TC의 정확한 관계도 해당 인스턴스 버전에서 계산한다. 예를 들어 latest day보다 2일 이른 item은 inventory term에서 2×IC_i(가중 전)가 된다. 규격 §3.2–3.3: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf .

**공개 정답의 종류:** 결과 페이지의 C-AS 1,737,148 및 X-AS 1,912,475는 공식 best-found 예시이다. 동일 AS 문자열이 서로 다른 데이터셋에 존재하므로 인스턴스 ID는 (dataset, instance, version) 복합키로 둔다. 위 숫자는 공식 목적 단위이며 TAKT 비용과 비교하지 않는다. 최적성 인증/독립 최적해 전체는 not found. https://roadef.org/challenge/2022/en/finalresult.php .

**검증 가능:** 보충 배송의 조기 입고 보유비 trade-off, 운반량·차량 적재·중량·도크 순서 제약, 반드시 배송해야 하는 수요 창의 적시 충족, 수량·차량·시간의 데이터 계약 및 독립 checker. **검증 불가:** 이 item의 최신 도착일을 실제 생산 결품 발생 시각으로 보는 것, 공장에 소비 검열이 있는지, 배치의 모든 BOM 요구, 제조 정지·작지 완료 지각, 자유 경로 탐색과 자체 법규 모형 전체. 이 문제에서 납기창은 hard constraint이며 초과 재고를 보상해 tardiness 비용을 줄이는 TAKT 장부와 다르다. 알려진 구조적 한계는 planned/extra truck의 제공과 미납 허용 불가; 버전별 checker 오류의 실제 목록과 고친 판본은 not found. 검사기 출력과 내부 변환기의 계산을 비교해야 한다.

**재현 권고:** visualizer toy→A(변환 및 디버깅)→C(개발)→X(봉인 평가)의 경로. 공식 checker가 오류를 보고한 해는 TAKT score가 좋아도 해당 적재 제약 검증 실패로 기록한다. X는 이미 공개 결과가 있어 역사적 의미의 hidden set이지 오늘 새로 숨겨진 자료가 아니다. 개발자에게 X 해/결과를 보이지 않는 내부 봉인 프로토콜로 재설정하되 과거 누출 가능성을 기록한다.

### R2. Air Liquide ROADEF/EURO Challenge 2016 — 소비율, 재고 바닥, 운행비의 재현

Air Liquide R&D·ROADEF/EURO (2015–2016), Inventory Routing Problem description, version 2.2, https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf . 주최자 Eric Bourreau, Vincent Jost, Safia Kedad-Sidhoum, David Savourey (2015-07-10), 공식 규칙 https://roadef.org/challenge/2016/files/Challenge_ROADEF_EURO_AL_2016_rules_120715.pdf . 산업 가스 운송 대회이지 자동차는 아니다.

**접근·크기:** https://roadef.org/challenge/2016/en/instances.php 에 A(v2.1), B(v2.5), X, v2.2 checker(A/B용), v1.1 A 및 checker 아카이브가 있다. 규격의 규모: v1은 차량/기사 1~4, 고객 50~200, 기간 1주~1개월(소개 수준 범위); v2는 차량/기사 1~8, 고객 50~300, 기간 1주~1개월. 이는 규격에 적힌 범위이며 실제 zip 전수 최솟값·최댓값은 not found. 모델은 여러 공급원의 단일 가스, 무제한 공급, 고객별 예측 소비/탱크, 시간창 및 기사/트레일러 제약을 갖는다. 공식 결과 페이지의 최종 B/X 20개 instance ID V_2.12~V_2.31과 best ratios를 확인할 수 있다. https://roadef.org/challenge/2016/en/finalResults.php .

데이터와 검사기의 표준 OSS 라이선스/재배포 허용 문구 및 총 파일 용량 not found. 규칙 §4는 참가 프로그램의 권리가 참가자에게 있고 제3자가 동의 없이 참가 프로그램을 사용하지 못한다고 명시한다. 공개 규격과 점수를 참조하되 참가 프로그램 및 데이터의 사용 권리를 별도 확인한다. 위 공식 규칙 URL.

**정확한 수치 계산(규격 §4.3.1):**

$$LR=\frac{\sum_s Cost(s)}{Q_{delivered}},$$
$$Cost(s)=c_d(trailer(s))\,dist(s)+c_t(driver(s))\,work(s)+LayoverCost(s).$$

분자는 거리비·근무시간비·숙박비를 합한 비용, 분모는 전체 배송량(가스 수량, 단위는 원본 인스턴스에서 확정), LR의 차원은 비용/배송수량이다. 규격 한 문장에 €/km라고 적힌 부분이 있지만 §1 및 식은 배송량 분모이며 단위를 그 문장대로 거리로 바꾸면 잘못이다. 규격은 Q_delivered=0이면 LR=0이라고 정의하므로, 빈 해의 비교는 재고/서비스 제약 및 대회 채점 규칙까지 적용해야 한다. VMI 고객의 탱크 level≥safety level 제약, v2의 배송 가능 시간창·최소 배송량·layover 등은 별도 hard constraints다. https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf .

공식 규격 §4.3.2는 짧은 planning horizon에서 바로 이후의 부족을 무시하는 종료 효과를 지적하고 horizon을 바꾸어 시험하도록 설명한다. 이 점은 8.6일 TAKT에서 상류 입고가 종료 이후 하류 생산을 해제할 수 있다는 반례의 직접적인 설계 참고다. 대회의 정확한 terminal 규정을 자체 시뮬레이터에 복제하라는 의미는 아니다.

**평가 방법의 재현:** 공식 qualification 페이지는 실행기에 time limit, instance, output 및 seed를 전달하도록 하고 버전별 비교 점수를 공개한다. https://roadef.org/challenge/2016/en/qualification.php . 참가자는 제한 시간에 한 번 실행된 방식이므로 확률적 알고리즘의 분산까지 입증하지 않는다. TAKT는 독립 시드 짝을 보존하면서 독립 checker와 실행시간 제한의 철학을 가져온다.

**검증 가능:** 수요 곡선에 따른 time-to-stockout, ETA와 차량 가용/근무, 시간과 거리 원가, horizon 민감도, 검사기와 비용의 교차 검증. **검증 불가:** 다품목 생산 BOM과 유한 공급, 결품 시 생산 소비 검열, TAKT의 배치 정지·작지 지각·OTIF. 특히 연속 탱크 소비와 discrete batch 투입은 다르다. **알려진 한계:** V1/V2 규격 변경 및 checker 버전 차이, Q=0 특례, 강제 기지 복귀 조건이 TAKT의 빈 복귀 정책 실험과 다를 수 있음. X에 대한 checker 호환 여부와 개별 사례 파일의 결함은 not found; 확인 전 정답으로 사용하지 않는다.

### R3. 후속 확보 후보: 새로운 IRP 270개 인스턴스

Jørgen Skålnes, Mohamed Ben Ahmed, Lars Magnus Hvattum, Magnus Stålhane (2024), New benchmark instances for the inventory routing problem, European Journal of Operational Research 313(3), 992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 ; 출판사 https://www.sciencedirect.com/science/article/pii/S037722172300615X . 저자 초록에 따르면 실무 유사한 270개 instance, 고객 10~200, 최대 12기간, 비정상 수요·차량 규모·지리 분포·보유/운송비를 다양화했고 하한/상한을 제공한다. 기존 고전 IRP의 설계 편향을 보강하려는 벤치마크다. **그러나** 실제 다운로드 데이터의 고정 위치/파일, 데이터 라이선스, byte, known defects, 독립 checker와 해 접근을 이번에 확인하지 못했다(not found; 출판사 직접 열기는 403). 초록에서 알려진 범위만 기재하고 즉시 사용 가능한 자원 수에 넣지 않는다. 검열 정답·BOM·상류 제조에 대한 증거도 아니다. 확보 후에는 하한 LB>0과 타당 해 비용 UB에 대해 (UB-LB)/LB를 별도 기록하되 논문 고유 gap 정의와 일치하는지 확인한다. 먼저 R1/R2로 검증을 진행하는 것이 합리적이다.

## 6. 수치 이전 가능성 — 측정 범위와 연구 가설을 섞지 않는다

아래 수치는 원자료의 규격/제공자 발표/소프트웨어 기본값이지 자동차 공장의 검증된 재고일수가 아니다.

| 수치 | 단위와 조건 | TAKT로 이전 가능한 것 | 출처 |
|---|---|---|---|
| VN2 2주 리드타임, 6회 주문, 8주 결과; 0.2/1 보유·부족 비용 | 주, EUR/개·주 및 EUR/개, 소매 유실 수요 | 순차 replay와 비용 비대칭, 수치 자체는 이전 불가 | https://supchains.com/vn2-inventory-competition/ ; https://github.com/jpmcdonald/vn2 |
| VN2 기준 4,334, 우승 3,763 | EUR, 해당 대회 규칙/데이터 | replay 재현 목표만, TAKT 개선율은 not found | https://supchains.com/vn2-inventory-competition/ |
| LT 결품 약 20% | 공급자 설명의 자연 발생 결품 관측 | 인공 검열 강도 설정 참고, 실제 공장 결품 비율은 not found | https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT |
| OR-Gym L=[3,5,10], 평균 수요 20 | 추상 기간 및 개/기간, 임의 기본값 | 이벤트 보존 테스트, 실무 리드타임 아님 | https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py |
| frePPLe 3일 완충, 평일 9~17시 | 두 공정 공식 교육 예제 | 가동 캘린더와 soft target 위반 테스트 | https://frepple.com/docs/current/examples/operation/operation-posttime.html |
| Renault 배송창 1~5일; 대형 7주 | 포장 item 배송 허용창, 전체 계획기간 | ETA/조기 배송 비용 검사, DOC와 동일하지 않음 | https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf |
| Air Liquide v2 1~8 차량/기사, 50~300 고객, 1주~1개월 | 단일 산업가스 VMI 규격상 범위 | 소진·배송창·horizon 민감도, 부품 목표로 이전 불가 | https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf |
| Leipzig/Regensburg/Škoda/Mikawa/Asan/Spartanburg별 검열 보정 후 최적 상류 DOC | 공장×품목×단계, 달력일/가동일 | **not found** | 공개 동시 관측 데이터 not found |

특히 재고일수, 주문 리뷰기간, 공급 리드타임, 배송창의 폭, 안전시간은 서로 다른 양이다. 외부의 범위 1~5일을 상류 재고 목표 1~5일로 그대로 넣으면 단위는 같아도 의미가 틀린다(위 공개 규격의 정의 차이에서 도출).

## 7. TAKT에서 실행할 독립 검증 묶음 (제안, 실제 실행 결과 아님)

### 7.1 재현 자료 수집과 버전 고정

각 공개 자원은 독립적으로 획득·고정하고 원본을 편집하지 않는다. 다음은 제안하는 산출물이며 이번 커밋에는 보고서만 포함한다.

| 산출물 | 계약 |
|---|---|
| sources manifest | resource_id, authors/year/venue, URL, downloaded_at, release/tag/commit, sha256, bytes, data_license, code_license, restrictions, status |
| data dictionary | 원본 필드·단위, 변환 대상, 기본값 사용 여부, missing reason, 관측/정답/미래 공개시각 |
| adapter tests | 합/단위/키, ETA 변환, invalid fixture, 원본 checker와의 일치 |
| trace | scenario/event_id, visible_at, source, request_id, truth (평가 전용), observation, action, receipt, backlog |
| evaluator | 고정 ledger 원가, OTIF 코호트, seed split, 허용 오차, runtime, 코드 해시 |
| results | baseline/candidate, 비용 분해, 외부 checker, 수요 정확도, 신뢰구간, 실패 이유 |

라이선스가 명확한 데이터 및 코드는 표기 조건을 준수; 권리 확인 안 된 자료는 내부 테스트용 별도 디렉터리로 격리하고 공유 산출물에는 재배포하지 않는다. 다운로드가 안 되면 status=not_found 또는 inaccessible이지 숫자를 채워 넣는 단계가 아니다. 원본 기간 단위가 day라면 2,880틱으로 변환 가능하나 소매 주간 및 추상 period는 목적에 맞게 집계해 비교하며, 주간 수량을 30초마다 균등 수요로 쪼개 실제 소비라고 주장하지 않는다.

### 7.2 최소 독립 모듈 시험과 기대 정답

| ID / 참조 자료 | 개발 입력 | 보류 또는 반례와 정답 |
|---|---|---|
| D-MASK / LT | 정상 영업 관측만 정답으로 봉인, 일정 용량에서 Y=min(D*,A) | 다른 날짜와 다른 점포/품목; 전체 결품, 부분 결품, 진짜 0; 검열 추정기가 0을 무조건 양수로 만들면 실패 |
| D-SEQ / VN2 | 공식 기준 스크립트, 과거 데이터만 공개 | 순차 6회 주문, 기준 4,334 재현 여부; 미래 파일을 숨겨도 동일 결정이어야 함 |
| I-STAT / lifelines | 4개 인공 수요 [1,2,3,4], 검열 표시 [정확,검열,정확,검열] | S(1)=0.75, S(3)=0.375, 90% 분위수 식별 불가; 경계 동점의 별도 fixture |
| I-PIPE / OR-Gym | 사용자 지정 고정 D; I/T/R/B/LS 기록 | 요청 10, 원천 가용 3일 때 실제 확정 입고는 최대 3; 10을 입고로 계상하면 실패 |
| I-ORACLE / HDPO | 직렬 backlog, 단일 말단 수요 경로, reference policy | 같은 경로 holdout에서 정책 입력에 미래 D를 넣으면 실패. oracle은 별도 표시 |
| M-BOM / TABLETS, frePPLe | 단일 단계·SET1~4 변환, A 2+B 1→C 3 | SET5 보류, A=20,B=0이면 완전 배치 0, B=2를 입고 후 최대 2배치(C 6개, 다른 제약 없을 때) |
| T-PACK / Renault | toy/A/C, 정상 적재 및 원가 계산 | X 미사용 인스턴스; 틀린 창/중량/중복배송을 만든 해를 checker가 거부해야 함 |
| T-TIME / Air Liquide | A/B, 탱크 소비와 ETA·운행 비용 | X, 서로 다른 horizon; 부족 직전과 바로 이후 입고 비교, 버전 불일치 감지 |

출처: https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT ; https://supchains.com/vn2-inventory-competition/ ; https://lifelines.readthedocs.io/en/latest/fitters/univariate/KaplanMeierFitter.html ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; https://github.com/MatiasAlvo/Neural_inventory_control ; https://data.mendeley.com/datasets/mm7yr6t7pp/1 ; https://frepple.com/docs/current/model-reference/operation-materials.html ; https://roadef.org/challenge/2022/en/instances.php ; https://roadef.org/challenge/2016/en/instances.php . 표의 인공 수량은 외부 실측이 아닌 시험 작성자의 명시적 입력이다.

추가로 **공동 검열 차단 fixture**를 아래처럼 외부 단일 품목 benchmark의 통과와 별도로 둔다(모든 수치 가상). 4개 버킷에 각 1배치 A2+B1을 요구, 초기 A=8,B=2, 외부 입고 없음. 버킷당 요구를 한 번 기록하고 마지막 두 버킷은 B 결품으로 정지. 평가자 정답: A 신규 요구 8, B 신규 요구 4; 관측 소모 A4, B2; A 재고 4, B 재고 0; 미시작 두 배치(A4,B2 요구)가 남는다. A는 직접 재고가 0이 되지 않아도 소비 검열이 발생한다. A만 4개 더 보내면 추가 완전 배치 0, B2개를 즉시 보내면 추가 완전 배치 2(가용라인 가정). 단일 품목 censored likelihood가 A의 정답을 복원했다고 주장하려면 이 케이스가 필요하다.

### 7.3 마스킹 데이터의 사전등록

인공 검열 실험의 핵심은 관측 부족이 무작위인지 수요 의존적인지 다르게 만드는 것이다. 다음은 모두 실험자 선택값, 보고된 산업 범위가 아니다.

- 개발 데이터: 정상 가용 시간대를 날짜순으로 분할하고 앞부분에서만 분포·보정 파라미터를 정한다. 시계열 키와 날짜 중복을 검사.
- 보류 데이터: 이후 날짜와 미사용 점포/품목을 두 유형으로 나누며, LT와 50K의 중복 여부가 불명확하면 같은 제공자를 독립 증거로 세지 않는다.
- 검열 팔: 0%, 20%, 50%, 80%의 버킷을 가상 결품 대상으로 지정; 선택된 버킷에서 A=0(완전 결품) 또는 D*의 사전 고정 절단값(부분 결품). 완전 결품, 용량 상한이 고정된 검열, 고수요 시 발생하기 쉬운 검열(정보적 검열)을 따로 평가한다. D*로 만든 마스크 선택 규칙은 평가자만 알고 추정 정책은 flag와 관측값만 알도록 한다. 생산계획이 공개된 내부 실험에서만 해당 작지와 BOM을 정책에 공개한다.
- 대조군: 가용/결품을 무시한 Y 평균, 가용 시점만 이용한 상태층별 평균, 단순 KM 또는 censored likelihood(가정이 맞는 팔만), 계획/BOM 기반 복원(내부), oracle D* (상한 참고 전용).

정확도와 과소추정은 다음 식으로 평가한다.

$$WAPE=\frac{\sum_{n\in E}|\hat D_n-D^*_n|}{\sum_{n\in E}D^*_n},\quad
Bias=\frac{\sum_{n\in E}(\hat D_n-D^*_n)}{\sum_{n\in E}D^*_n}.$$

E는 고정 평가 관측 집합, 분자는 같은 품목 수량, 분모 0이면 NA. 단위 정규화가 다르면 품목별 계산 후 macro 또는 사전 고정 가중을 사용한다. 참 0에서의 양수 오예측률은 별도 보고한다. 이러한 metric은 실험 규약이고 산업 결과가 아니다. 실제 결품 라벨만으로 위 식을 계산하지 않는다. LT의 라벨 정의 근거 https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT .

### 7.4 자체 시뮬레이터에서 경제적 반증

외부 benchmark를 통과하더라도 TAKT 전역 성능은 별도로 검증한다. 프로젝트에 있는 실제 기준 배차·판정 계약을 수정하지 말고 봉인한다. 아래 팔과 시드 지정은 본 연구 제안이며 기존 승인된 실험 계약이 아니다.

| 팔 | 분모 / 목표 / 최종 선택 |
|---|---|
| B0 | 현재 기준 배차 코드(그대로) |
| B1 | 동일 배차/후보 예산, 실제 소모 평균으로 동일 정의의 DOC/base-stock(검열 무시 대조군) |
| B2 | 결품 가용 표시 보정, 나머지는 B1과 동일 |
| B3 | 공개 작지·BOM 신규 요구 + 미충족 별도, 동일 단계 목표 |
| B4 | B3 + 단계별 보호기간과 ETA + BOM 공동 가용 후보 |
| B5 | B4와 같은 후보에 제한된 do/hold 짝 분기 가치 비교 |
| O | 외생 미래 실현 수요 공개한 별도 oracle; 승격 후보 아님 |

B1/B2/B3의 차이를 수요 분모 복원의 효과로 읽기 위해 같은 후보 생성, 목표 기간, 가중치, 타이브레이크, 계산시간 제한을 쓴다. B4/B5에서만 변경을 허용하고 함께 조정한 요소를 기록한다. 초기재고/트럭 수/비용률/시프트/도크/판 종료 시각 동일. 외생 난수는 seed 뿐 아니라 event-type별 key로 고정해 배차 분기 순서가 바뀌어도 수요/고장/교통 생성 경로가 달라지지 않도록 한다(프로젝트 제안, 구현 미검증).

구체적 개발·보류 설계(새 시험용으로 선택한 예): Leipzig 및 Škoda 판의 새 시드 1001~1015로 개발, 이후 잠금. Leipzig 시드 2001~2015는 동일 판 내 보류, Asan 시드 3001~3015 및 Spartanburg 4001~4015는 외부 판 보류. 실제 사용 중인 시드/판 이름과 충돌 여부를 사전 점검하고 필요한 경우 사전등록 전에만 대체. Toyota-area Mikawa 또는 Regensburg는 추가 확장 확인용으로 별도 봉인 가능. 모든 팔에 같은 외생 event ledger와 같은 horizon. 15쌍은 시험 규모 제안이지 검정력 보장이나 최종 적정 샘플 수가 아니다. 독립 시드쌍 수가 부족하면 결과를 불확실로 유지.

장부는 사용자의 원 정의 그대로 기록하고, 열린 작업이 지각비를 발생시키지 않는 문제를 분리 평가한다. 프로젝트의 close-time 지각료와 별개로 아래 발생분을 평가할 것을 제안한다.

$$C^{accrued}_{late}(T)=\sum_o r_oQ_o[\min(c_o,T)-due_o]^+.$$

c_o는 완료 틱(미완료면 +∞), due_o는 납기 틱, Q_o는 작지 수량, r_o는 비용/(개·틱). 판 시작 전 이미 지각된 작지를 포함하면 시작 시점 누적분을 차감하여 판 안 증가분만 계산하거나 기존 정의와 동일한 cohort로 제한한다. 부분 완료 작지를 수량별로 따로 과금하는 정책은 별도 변경이므로 적용 전 확인한다. 정지비는 프로젝트 조건이 충족된 tick마다 비용률을 누적한다. OTIF는 납기가 판 안인 공통 외생 작지 중 납기까지 완료한 수/전체 해당 작지 수(미완료 실패, 분모 0이면 NA)로 원 정의와 함께 확인한다.

독립 시드 r의 상대 비용차 x_r=(C_{candidate,r}-C_{baseline,r})/C_{baseline,r}(분모>0), OTIF차 y_r=100(OTIF_candidate-OTIF_baseline) percentage point. 절대 비용차도 보고한다. 짝 평균과 근사 신뢰구간:

$$\overline{x}\pm t_{1-\gamma/2,n-1}\frac{s_x}{\sqrt n}.$$

n은 독립 시드쌍 수, s_x는 짝 차이 표준편차, gamma는 사전 결정한 오류 확률. 비대칭이 크면 시드쌍 단위 bootstrap을 보조로 사용하고 다중 팔 비교를 사전에 조정한다. 위 식은 본 평가 규약의 표준 짝 차이 계산이며 외부 대회 단일 해 점수와 비교하지 않는다. 기존 일반 조사에서 통계 근거를 다뤘으므로 여기서는 외부 reference checker를 추가하는 데 집중한다.

### 7.5 채택을 무효화할 결과

| 가설 | 무효화 조건 |
|---|---|
| 데이터/변환 신뢰 | 공식 baseline/checker 재현 실패, 잘못된 단위·기간·수량 보존·미래 노출 확인. 원인을 해결하기 전 결과 채택 금지 |
| 검열 보정이 필요량을 더 잘 추정 | 사전 지정 인공 검열 보류 구간에서 B2/B3가 B1보다 WAPE/Bias 개선이 없거나 무수요를 지속 과대추정. 전체 결품 구간의 식별 불가를 임의로 채우면 실패 |
| 단계 목표가 좋은 배송을 찾음 | 완전 키트가 늘지 않는데 부족분 감소를 즉시 정지 해소로 점수화하거나, B4의 목표충족 개선이 전역 비용/OTIF 악화로 나타남 |
| 제한된 비교가 최종 배차 개선 | B5 vs B4의 평가 시간/법규/차량 제약이 악화하거나 기준 대비 비용·서비스 계약 불통과 |
| 일반화 | 개발판만 통과하고 고정 보류판에서 효과가 소실/반전. 보류판으로 재튜닝하면 그 판은 더 이상 holdout이 아님 |
| 경제적 정당성 | 기존 지각 장부에서만 개선되고 열린 작지 발생분 포함 장부에서 개선이 사라지면 종료 편향으로 의심. 채택 보류 |
| 안전 | 새 법규 위반/새로 차단된 작지가 기존 판정 계약 허용범위를 벗어남 |

정량적 비열등 마진은 기존 프로젝트 계약에서 읽거나 사전 승인해야 한다. 이 계약의 정확한 수치가 이번 요청에 없으므로 not found. 제안하는 기본 판정은 비용차 CI 상한≤δ_C, OTIF차 CI 하한≥−δ_O, 기존 법규/차단 계약 통과 및 사전 정의한 실질적 이득이 적어도 하나 존재할 때 채택 후보로 둔다. 반대로 비용차 CI 하한>δ_C 또는 OTIF차 CI 상한<−δ_O이면 악화 확인, 구간이 경계를 가로지르면 불확실. 단위시험과 외부 checker 실패는 통계적 우월성과 관계없이 구현 실패로 처리한다. 어떠한 실험도 이번 보고서에서 실행하지 않았으므로 실제 성과 수치와 채택 여부는 not found.

## 8. 근거 등급과 미해결 사항

**확립/확인:** 공개 코드의 구조 및 API, 데이터 카드의 제공 규모·라이선스, 대회의 규격·공식 checker 배포·결과표. 위 출처에서 확인할 수 있다. 특히 실제 수요를 별도로 생성·기록할 수 있는 OR-Gym과, 시간순 공개 및 경제 평가기까지 배포하는 VN2의 시험 구조를 활용할 수 있다. 단, 제공자 발표가 독립 재현을 대체하지 않는다.

**실무 사례/조건부:** Renault의 배송창 및 3D 적재, Air Liquide VMI 탱크 재고·운행, frePPLe 교육용 제조 공급경로, TABLETS 익명 제조 데이터를 이용한 구조 시험. 서로 다른 물류·생산 경계와 비용 정의를 갖는다. 외부 재고 정책이 실제 자동차 제조 공동 결품에서도 우월하다는 독립 실증: not found.

**선택/한계 공개:** 본 연구는 기존 보고서에서 이미 다룬 공개 자원을 반복하지 않고 VN2/LT/lifelines/OR-Gym/HDPO/TABLETS/frePPLe/두 ROADEF 대회(9개 신규 중심 자원, Skålnes는 확보 후보)를 선별했다. 개별 사이트의 최신 커밋, 압축 파일 SHA, 실제 데이터 집계 및 독립 실행 결과는 not found. LT는 50K와 공급자가 같으며 자료 중복률이 확인되지 않았다. VN2 운영자 페이지는 웹 검색 본문에서 확인했으나 직접 열기 cache miss, TABLETS의 데이터 카드는 열었으나 PMC 원문 직접 열기에 브라우저 검증 화면, Skålnes 출판사 직접 접근은 403, frePPLe 일부 예제 직접 열기는 cache miss였다. Renault v1.6 및 Air Liquide v2.2/규칙은 PDF 텍스트를 열어 수식/버전/정의를 확인했고 해당 페이지 이미지 요청은 cache miss로 실패했다. 공식 데이터, checker 및 코드의 실제 다운로드·실행 없이 접근 정보와 코드 판독을 근거로 한 조사이므로 독립 검증 완료로 표시하지 않는다. 부품별 원자료 및 기준 DOC/정확한 최적 base-stock/효과 크기 not found. 마스크 강도, seed split, 보류판, 팔 구성 및 판정 규약은 재현을 구체화하기 위한 제안으로 사용자 승인값이 아니다.

## 9. 이 관점이 우리 사례에서 바꾸는 것 — 최종 권고와 출처

| 우리 사례에 적용할 변경 | 지원 출처 URL |
|---|---|
| 수요 복원기를 먼저 순차 공개된 소매 데이터 및 마스킹 정답으로 비교하고, 실제 결품 중 잠재 수요를 정답이라고 가정하지 않는다. | https://supchains.com/vn2-inventory-competition/ ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-LT |
| 검열 수학 및 분모 0/꼬리 미식별을 독립 함수와 인공 fixture로 검사한다. | https://lifelines.readthedocs.io/en/latest/fitters/univariate/KaplanMeierFitter.html ; https://doi.org/10.21105/joss.01317 |
| 생성 요구, 실제 소비, 요청, 실제 확정 수령, backlog와 lost sales를 별도 원장에 기록한다. | https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py |
| 단계 목표, 현실 정책, 미래를 보는 oracle을 구분하고 동일 경로의 참조 비용과 비교한다. | https://arxiv.org/abs/2306.11246 ; https://github.com/MatiasAlvo/Neural_inventory_control |
| 다단계 BOM·순요구·공동 배치 가능·생산 시작/완료를 실제 제조 자료와 MIT 공개 계획 모델로 별도 검증한다. | https://data.mendeley.com/datasets/mm7yr6t7pp/1 ; https://frepple.com/docs/current/model-reference/operation-materials.html ; https://github.com/frePPLe/frepple |
| 자동차 운송 적재/납기창/조기 보유비 및 차량 시간·거리 제약에 독립 checker를 붙인다. | https://roadef.org/challenge/2022/en/instances.php ; https://roadef.org/challenge/2016/en/instances.php |
| 상류 배송의 판 종료 이후 가치와 비용 장부의 종료 편향을 별도 반증하며, 다른 공장 보류판이 통과해야 전역 정책으로 승격한다. | https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf (§4.3.2); TAKT 장부/보류판 규약은 프로젝트 독자 제안, 동일 현장 검증은 not found |
