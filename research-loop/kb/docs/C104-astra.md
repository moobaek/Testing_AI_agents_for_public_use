---
id: C104-astra
question_id: C104
domain: environment-energy
source: astra
title: 청정실 평균값을 국소 온습도 대신 쓸 수 있는 조건
origin: platform_all/factory_automation_mvp_web/claude/jena-laya-integration-20261010.md — 같은 시점의 실제 국소 관측만 공정에 연결
---
# C104 · 청정실 평균값을 국소 온습도 대신 쓸 수 있는 조건
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:33 KST
- 질문 문서: queue/C104-local-air-representativeness.md

## 요약

**관행·권고** 방 평균으로 장비 작업면의 공기 상태를 대신하려면, 실제 운전 중 두 위치를 동시에 재고 공정이 허용하는 편차와 경보 지연을 모두 만족하는지 확인한다.[1][2][3]
**확립** ISO 시험의 합격 범위는 합의한 구역·시간에 한정된다. 공개 사례의 방 평균 합격만으로 개별 장비의 열원 주변까지 검증할 수 없다.[1][2]
**관행** 상대습도(relative humidity, RH)는 온도에 의존하므로 두 값을 같은 위치·시각에서 기록한다.[3]

## (a) 어느 관측값을 대신하는가

**관행·본 조사 정의** 판단 단위는 장비 한 대의 제품 노출 위치와 한 시각의 쌍이다. 목표값은 그 위치의 건구 공기온도 T(°C)와 RH(%RH)이며, 기준 프로브는 제품 가까이에서 공기를 측정한다. 기판 자체의 표면온도는 별도 측정량이다.[1][2][3]

**관행·비교 설계** 실내 센서 j의 동시 관측값 Xⱼ(t)에 미리 정한 대표 체적 비중 wⱼ를 주어 R(t)=ΣwⱼXⱼ(t), Σwⱼ=1로 정의한다. 센서가 하나면 R은 그 위치의 단일 지시값이라고 명시한다. 시뮬레이터 입력은 현재까지의 R, 장비 운전 상태, 위치·높이이며, 장비 옆 기준값 L(t)은 검증용으로 보관한다.[1][2]

## (b) 공간 구배와 시간 지연을 분리하는 측정

**확립** ISO 14644-3:2019 부속서 B.5와 B.6은 구역별 온도 및 RH 또는 이슬점(dew point)이 합의한 시간 동안 제어 한계에 있는지 평가하고, 적합한 센서 선정에 ISO 7726을 참조한다.[1]

**관행·배치** 실내 기준점, 장비 흡입구, 제품 노출면과 배기측에 좌표·높이(m)를 부여한다. 같은 수평 위치의 두 높이에서 g=(X₂−X₁)/(z₂−z₁)을 기록하면 단위는 °C/m 또는 %RH 포인트/m이다. 정지·가열·정상 운전·냉각을 구분해 같은 높이에서 열원 상류와 하류도 대조한다.[1][2][3]

**관행·설치 오차 확인** 열원에 의한 공기 변화와 뜨거운 표면이 센서에 직접 주는 복사열을 구분한다. 조사 전후 두 프로브를 같은 공기에 나란히 두고 차이를 구한 뒤 위치를 맞바꿔 편차가 장비와 센서 중 어느 쪽을 따라가는지 본다. 프로브 몸체의 열전도, 벽 부착형 전자회로의 자체 발열, 가습기 액적 노출도 기록한다.[3]

**관행·응답 모형** 계단 변화 때 1차 응답을 가정하면 센서 지시값 y의 갱신식은 yₖ₊₁=xₖ+(yₖ−xₖ)exp(−Δt/τ)이다. xₖ는 구간 중 일정하다고 가정한 공기 상태, Δt와 τ는 초(s)이며, τ는 변화량의 약 63%에 도달하는 시간이다. 같은 위치에서 모형을 먼저 맞춘 뒤 실내·장비 측정의 남은 지연을 비교한다.[4][5]

## (c) 옮겨 쓸 수 있는 수치

| 판정 | 출처의 값과 조건 | 적용 범위 |
|---|---|---|
| 확립·계측기 | SHT85의 RH 응답시간은 8 s이며, 2021년 자료의 시험 조건은 25 °C, 풍속 1 m/s이다.[4][5] | 장착함과 실제 풍속이 달라지면 현장에서 τ를 다시 확인한다.[4] |
| 확립·계측기 | 같은 자료의 전형적 온도 정확도는 20–50 °C에서 ±0.1 °C, 전형적 RH 정확도는 ±1.5 %RH다.[4] | 분해능·전형값·설치 후 확장불확도는 용도가 다르므로 각 열에 따로 남긴다.[3][4] |
| 관행·현장 | CleanCube 사례는 작업 높이에서 안정화 후 최소 5분, 적어도 매분 1개 값을 기록했다. 그림 11 청정실 바닥면적은 32.9 m²이다.[2] | 이 간격으로 얻은 분 평균은 그보다 짧은 경보 지연을 판정하기 어렵다.[2][4] |
| 논쟁·적용 한계 | 모든 장비·운전 상태에 공통인 허용 온습도 구배 또는 대표 거리(m)는 찾지 못함. ISO 시험 한계는 적용 구역과 계약 조건을 따른다.[1][2] | 공정 허용치와 설치 후 비교 측정으로 대체 가능 범위를 정한다.[1][3] |

## (d) 공개 검증 자료

**관행** Guardtech의 공개 PDF에서 ‘Temperature Levels’, ‘Humidity Levels’ 및 그림 11을 함께 읽을 수 있다. 장비 배치, 작업 높이, 계측기 교정 여부, 측정 주기와 구역 평균의 합격 여부를 확인할 수 있다.[2]

**근거 공백** 같은 운전 중 실내 기준과 개별 장비 작업면을 공통 시계로 기록한 온도·RH 원시 표 및 그 재사용 허가는 찾지 못함. 공개 도면은 표본 배치의 참고 자료로 쓰고 독립 검증 점수는 현장 쌍 측정까지 미산출로 둔다.[2][3]

## (e) 보류 운전으로 반증하기

**관행·검증안** 학습 구간은 정상·대기 운전일, 보류 구간은 다른 날의 냉간 기동부터 최대 열부하 후 복귀까지의 연속 기록으로 정한다. 기준선은 실내 R 그대로, 후보는 학습 구간에서만 구한 상태별 중앙 편차 median(L−R)를 더한 값이다. 양쪽 모두 동일 타임스탬프의 기록을 사용하고 결측 구간에서 경보를 보간하지 않는다.[1][2][4]

**관행·점수 정의** 변수별 국소 편향 b=Σ(예측−L)/N은 유효한 동시 관측 N쌍당 °C 또는 %RH 포인트로 보고한다. 변화가 있는 구간의 시간 지연은 예측의 특징점 시각에서 동일 기준 특징점 시각을 뺀 초로 정의한다. 상·하한을 최초 통과한 쌍의 시각 오차도 초로 채점하고, 짝이 없는 누락은 기준 사건 수, 오경보는 예측 사건 수를 분모로 별도 보고한다. 사건이 없으면 해당 비율은 산출 불가다.[1][2][4]

**관행·기각 조건** 기준 결과를 열기 전에 공정 책임자가 온도·RH 각각의 편향 한계, 최대 경보 지연, 허용 누락 수를 정한다. 교정 불확도를 고려해도 보류 운전의 한 작업면에서 한계가 깨지면 그 장비·상태에서 대체를 기각한다. 일정한 조건에서 사건이 한 번도 발생하지 않으면 임계 통과 성능은 미검증으로 남긴다.[1][3][4]

## 출처

[1] ISO · ISO 14644-3, Cleanrooms and associated controlled environments — Part 3: Test methods · 2019, 부속서 B.5–B.6 및 C.6–C.7 · <https://mdcpp.com/doc/materialDownload/ISO%2014644-3%202019%20%E6%B4%81%E5%87%80%E5%AE%A4%E5%92%8C%E7%9B%B8%E5%85%B3%E5%8F%97%E6%8E%A7%E7%8E%AF%E5%A2%83-%E7%AC%AC3%E9%83%A8%E5%88%86%EF%BC%9A%E6%B5%8B%E8%AF%95%E6%96%B9%E6%B3%95.pdf>

[2] Guardtech Group · Validation testing – CleanCube · 게시 경로 2023, 시험 연도 확인 못 함 · <https://www.guardtechcleanrooms.com/wp-content/uploads/2023/05/CleanCube-Validation-case-study.pdf>

[3] Jim Tennermann / Vaisala · Ensuring Accurate Humidity Measurement in Cleanrooms · 개별 장 발행 연도 확인 못 함 · <https://www.vaisala.com/sites/default/files/documents/10-Articles-on-Quality-Metrology-and-FDA-Regulations.pdf>

[4] Sensirion · Datasheet SHT85, version 4 · 2021 · <https://sensirion.com/en/media/documents/4B40CEF3/640B2346/Sensirion_Humidity_Sensors_SHT85_Datasheet.pdf>

[5] Sensirion · SHT85 제품 사양 · 웹페이지 발행 연도 확인 못 함 · <https://sensirion.com/products/catalog/SHT85>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 장비가 열을 낼 때 작업면 높이에서 방 기준과 짝 측정한다. | [[1]](https://mdcpp.com/doc/materialDownload/ISO%2014644-3%202019%20%E6%B4%81%E5%87%80%E5%AE%A4%E5%92%8C%E7%9B%B8%E5%85%B3%E5%8F%97%E6%8E%A7%E7%8E%AF%E5%A2%83-%E7%AC%AC3%E9%83%A8%E5%88%86%EF%BC%9A%E6%B5%8B%E8%AF%95%E6%96%B9%E6%B3%95.pdf) · [[2]](https://www.guardtechcleanrooms.com/wp-content/uploads/2023/05/CleanCube-Validation-case-study.pdf) · [[3]](https://www.vaisala.com/sites/default/files/documents/10-Articles-on-Quality-Metrology-and-FDA-Regulations.pdf) |
| 계단 응답과 경보 누락을 따로 확인한 운전 상태에 한해 방 평균을 쓴다. | [[1]](https://mdcpp.com/doc/materialDownload/ISO%2014644-3%202019%20%E6%B4%81%E5%87%80%E5%AE%A4%E5%92%8C%E7%9B%B8%E5%85%B3%E5%8F%97%E6%8E%A7%E7%8E%AF%E5%A2%83-%E7%AC%AC3%E9%83%A8%E5%88%86%EF%BC%9A%E6%B5%8B%E8%AF%95%E6%96%B9%E6%B3%95.pdf) · [[4]](https://sensirion.com/en/media/documents/4B40CEF3/640B2346/Sensirion_Humidity_Sensors_SHT85_Datasheet.pdf) · [[5]](https://sensirion.com/products/catalog/SHT85) |
