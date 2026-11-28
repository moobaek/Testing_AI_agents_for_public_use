---
id: S121-astra
question_id: S121
domain: semiconductor-processes
source: astra
title: 패키지 마킹 가독률과 트레이 추적 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MARK_PACK 행의 공정 모델·실측 연결 한계
---
# S121 · 패키지 마킹 가독률과 트레이 추적 누락

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:52 KST
- 질문 문서: queue/S121-package-trace-readability.md

## 요약

관행·모델 제안 — 제품을 옮길 때마다 마크의 판독 결과와 실제 포켓의 점유 상태를 한 쌍으로 기록한다. 읽지 못한 제품, 다른 제품 번호를 읽은 경우, 올바른 번호를 다른 포켓에 연결한 경우가 서로 다른 출력이다. [1–4]  
확립·관측 — 유리섬유 복합재 실험에서는 검증 등급이 0.0인 코드도 해독됐다. 반대로 가장 높은 품질의 코드라도 트레이를 돌려 끼웠을 때 포켓 지도를 고치지 않으면 번호와 위치의 대응은 틀릴 수 있다(후자는 지도 모델에서의 유도). [2–4]

## (a) 마킹·판독·이송의 경계

| 관행·제안 항목 | 어떻게 관측하는가 |
|---|---|
| 참식별자 | 마킹 전에 발급된 고유 번호와 장비가 실제로 각인한 내용을 별도로 기록한다. 판독 성공 문자열은 기대 번호와 대조한다. 제품 번호가 적히지 않은 품목은 개별 판독률의 분모에서 분리한다. [1,3,4] |
| 셀 크기와 대비 | 데이터 매트릭스(Data Matrix)의 모듈(module)은 격자 한 칸이다. 보정된 물체면에서 여러 칸의 중심 간 거리/간격 수로 X·Y 피치(µm/칸)를 구한다. 화상 배율로 픽셀/칸을 별도 기록하고, 마크 대비는 판독기 자동 노출값과 함께 보존한다. [1,2] |
| 판독 조건 | 광축과 표면 법선 사이의 판독 각도(°), 조명과 표면 평면 사이의 입사각(°), 조명 방향 수·파장·조리개·거리·노출을 저장한다. 두 각도의 기준면을 기록하지 않으면 같은 숫자가 다른 배치를 뜻한다. [1,5] |
| 트레이 좌표 | 트레이 고유 ID, 레이아웃 판, 기준 모서리, 행·열 증가 방향, 회전·반전, 실제 빈 포켓을 보존한다. 픽업 원점과 배치 목적지, 이벤트 순번, 개체 ID를 기록하고 종점에서 독립 스캔이나 실물 대조를 수행한다. [3,4] |

## (b) 광학과 위치를 연결하는 계산

확립·대비 — ISO/IEC 29158:2025 §8.2 식 (1)의 셀 대비(cell contrast)는 C=(M_L−M_D)/M_L이다. M_L과 M_D는 규정된 영상 처리로 얻은 밝은 셀과 어두운 셀의 평균 신호, M_L은 목표 밝기로 조정된 기준이다. C는 무차원이고 백분율은 100C다. 국부 균일성·고정 패턴 손상·오류정정 여유 등 개별 항목도 등급에 영향을 준다. [1,2,5]

관행·판독 모델 — 조건층 x=(대비 구간, 픽셀/칸, 판독·조명 각도, 재료, 판독기)마다 첫 판독을 무응답 U, 오독 W, 정확 C의 세 범주로 집계한다. pU=nU/n, pW=nW/n, pC=1−pU−pW이고 n은 시도한 실제 마크 수다. 조건층이 희박하면 확률 대신 표본 수와 불확도를 표시하고, 재시도 횟수별 전이를 별도 추정한다. 검증기의 등급을 이 확률로 치환하는 표준식은 아니다. [1,2,5]

관행·상태 전이 — 시점 t의 지도 Mₜ(트레이,행,열)는 고유 ID, 빈칸, 미확인 중 하나다. 이동 확인 후 출발 포켓과 도착 포켓을 같은 사건으로 갱신한다. 재전송된 동일 사건은 한 번만 적용하고, 출발 ID 불일치·중복 목적지·이미 사용된 ID는 추적 충돌로 남긴다. 실물 대조 없이는 전산 지도끼리 일치해도 물리적 위치를 확정할 수 없다. [3,4]

확립·모델에서의 유도 — 올바르게 읽고 올바르게 배치될 확률은 pC·P(배치 일치∣정확 판독,x)다. 공통 원인인 회전·반사를 고려해 조건부 확률을 유지한다. 완결률은 독립 실물 검사에서 ID와 포켓이 모두 맞은 수/예정 적재 수다. ‘잘못 연결된 수/확정 연결 수’와 ‘미확정 수/예정 적재 수’도 함께 내면 미판독품을 제외해 성능이 높아지는 오류를 피할 수 있다. [1–4]

## (c) 발행 수치와 적용 범위

| 확립·관측값 또는 규정 | 모델에서의 사용 |
|---|---|
| ISO/IEC 29158:2025의 30Q·45Q 등은 조명 각도와 방향을 나타낸다. 예를 들어 두 방향 조명의 지정 입사각 공차는 ±3°다. [1] | 이는 배치 공차다. 현장 각도 오차의 표준편차로 쓰지 않는다. 조명·카메라 배치를 바꿀 때 기준 마크의 등급과 첫 판독률을 다시 측정한다. [1,5] |
| Sales-Contini 등(2024)의 PBT/유리섬유 표본 VIII는 19 W, 30 kHz, 1,000 mm/s, 겹침 30%에서 모든 항목 4.0이었다. 표본 V는 최소 반사율 4%로 해당 기준 5%에 못 미쳐 종합 0.0이었으나 해독됐다. [2] | 같은 실험의 장비·재료·조건에 한정한 관측이다. 실제 몰딩 패키지의 등급별 미판독·오독 회귀계수 또는 트레이 오배치 전이율의 공개 범위는 찾지 못함. [2–5] |

논쟁·적용 한계 — 등급을 미판독 확률로 곧바로 해석하는 것은 위 표본 V와 맞지 않는다. 반복해서 같은 코드만 읽거나 한 리더의 한 방향 데이터만 수집한 경우, 표면 재료·조명·렌즈가 다른 라인으로 일반화할 근거가 부족하다. [1,2,5]

## (d) 실제 등급표와 대조 가능한 지도

확립·공개 자료 — Sales-Contini 등의 그림 2에는 실제 표시 선·사각형의 길이 측정이 있고 표 2에는 공정 조건, 표 3에는 REA VeriCube로 측정한 시편별 광학 영상·품질 결과가 있다. 논문 시험판은 ISO/IEC 29158:2020이다. 해당 값은 특정 오토바이 부품용 성형 재료에서 얻었다. 2025년판에 따라 재등급한 결과로 표기하지 않는다. [1,2]

확립·지도 위치 — SEMI는 E142의 기판 배치·지도 교환 목적을 설명한다. Critical Manufacturing의 공개 예제는 개별 위치의 DeviceIdMap, 출발·도착을 잇는 TransferMap과 레이아웃의 관계를 보여 준다. 이는 실제 생산 트레이에서 오배치를 센 원표와는 용도가 다르다. [3,4]

관행·자료 공백 — 동일 트레이에 대해 교정된 검증기 등급과 그 불확도, 독립 실물 ID·포켓의 전후 대응, 재장착·재판독 및 조정 이력을 함께 공개한 자료는 찾지 못함. 검증기의 파장·조리개·조명 각도와 기준 심벌 반복 산포를 기록해 계측 불확도를 평가한다. [1–5]

## (e) 보류 트레이 검증안

관행·사전 설계 — 학습에 쓰지 않은 표면 로트와 트레이를 통째로 남긴다. 독립 관찰자가 실물의 원래 ID·행·열을 봉인한 후, 실제 판독 각도·조명·픽업 순서·회전·재시도를 입력한다. 빈 포켓과 두 제품이 위치만 바뀐 경우를 포함한 대조 트레이도 준비해 수량만 맞는 잘못된 지도를 검출하는지 본다. 인위적 교환의 검출력과 자연 발생률은 따로 보고한다. [1–4]

관행·허용치 — 예측한 첫 미판독 수(개), 오독 수(개), 최종 포켓 오연결 수(칸)와 독립 감사 결과를 대조한다. 단위는 트레이당 개수, 전체 적재 자리 대비 퍼센트포인트, 출하 백만 개당 오연결 수다. 보류 결과를 보기 전에 허용 추적 누락 예산과 작업 정체를 유발하는 미판독 한계를 별도로 정한다. 관측 오연결이 0이라도 같은 트레이의 집단 오류를 감안한 상한이 예산 이내인지 확인한다. [1–5]

## 출처

[1] ISO/IEC · 29158, Bar code symbol quality test specification — Direct part mark (DPM) · 2025, 표준 원문 공개 발췌 §6–8 · <https://standards.iteh.ai/catalog/standards/iso/c13642b8-21cd-495d-85b8-a155eb111424/iso-iec-29158-2025>

[2] R. C. M. Sales-Contini 등 · Influence of laser marking parameters on data matrix code quality on polybutylene terephthalate/glass fiber composite surface using microscopy and spectroscopy techniques · 2024 · <https://www.aimspress.com/aimspress-data/aimsmates/2024/1/PDF/matersci-11-01-009.pdf>

[3] SEMI · Standard for Substrate Mapping Recently Updated · 2020 · <https://www.semi.org/en/standards-watch-2020Sept/revision-to-semi-e142>

[4] Critical Manufacturing · Substrate Mapping, 지도 구성 및 실행 예시 · 발행연도 확인 못 함 · <https://help.criticalmanufacturing.com/tutorials/modules/mapping/substratemapping/>

[5] Cognex · DataMan 475 Verifier Reference Manual, ISO/IEC 29158 2006 Grading Parameters · 설명서 발행연도 확인 못 함 · <https://docs.cognex.com/dmst_631/web/EN/DM475V_Manual/Content/Topics/DM475V/TruCheck/AIM_DPM.htm?TocPath=Report+Tab%7C_____4>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 검증 등급·판독 성공·기대 문자열 일치를 개별 기록한다. | [1](https://standards.iteh.ai/catalog/standards/iso/c13642b8-21cd-495d-85b8-a155eb111424/iso-iec-29158-2025), [2](https://www.aimspress.com/aimspress-data/aimsmates/2024/1/PDF/matersci-11-01-009.pdf), [5](https://docs.cognex.com/dmst_631/web/EN/DM475V_Manual/Content/Topics/DM475V/TruCheck/AIM_DPM.htm?TocPath=Report+Tab%7C_____4) |
| 이동의 양 끝과 회전 정보로 개체–포켓 지도를 갱신한다. | [3](https://www.semi.org/en/standards-watch-2020Sept/revision-to-semi-e142), [4](https://help.criticalmanufacturing.com/tutorials/modules/mapping/substratemapping/) |
| 보류 트레이에서 양품을 서로 바꾼 경우까지 독립 감사한다. | [2](https://www.aimspress.com/aimspress-data/aimsmates/2024/1/PDF/matersci-11-01-009.pdf), [3](https://www.semi.org/en/standards-watch-2020Sept/revision-to-semi-e142), [4](https://help.criticalmanufacturing.com/tutorials/modules/mapping/substratemapping/) |
