---
id: L103-webgpt-practice
question_id: L103
domain: dispatch-loading
source: webgpt-practice
title: 고박에 필요한 마찰·가속도 가정
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 고박 레버의 물리 근거
---
# L103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# L103 — 자동차 인바운드 물류의 적재물 구속 마진: 현장 실무·표준·벤더 근거 보고서

조사 기준일: 2026-11-29. 범위: 도로용 일반 화물차·세미트레일러, 팔레트·부품 랙·적재 용기 및 일부 특수 화물. 기존 L103 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L103/webgpt.md, blob 81223ecd9cac4815c9627133ea594faf6bf48944)를 GitHub에서 열람하였다. 그 보고서가 이미 다룬 CTU Code, MariTerm 2007/VERIFY, GDV의 기본 정적 모델을 다시 종합하기보다는, 이번에는 자동차 OEM의 실제 출하 규정, 트레일러 인증, 북미의 법정 검사와 실물 시험, 장비 라벨, 정차 후 재검사 조건에 초점을 맞춘다. GDV 사례는 원래 보고서의 단위를 점검하고 기준군/보류군을 확장하는 교차 검증에 한해 재사용한다. Deep Research는 사용하지 않았다.

## 0. 결론과 증거의 성격

**우선 구현할 것은 운송 적합성을 매 정차 후 다시 평가하는 구속 계획 검사기다.** 단순 적재율이나 마찰계수 하나로 평가하는 것이 아니라, (1) 관할·화주별 적용 규정, (2) 실제 차체와 고정장비의 인증 및 잔존 상태, (3) 화물의 형상·질량·무게중심·포장 강도, (4) 화물 사이의 접촉 및 빈자리, (5) 방향별 힘/모멘트 잔차, (6) 재고정 조치와 시간창을 분리한다. 가장 직접적인 근거는 Mercedes-Benz Load Securing 9.5(2023) §§3, 5, 6 및 10과 DVSA의 부분 적재 안내이다. https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars

증거 등급을 아래처럼 사용한다.

| 등급 | 의미 | 이번 보고서에서의 예 |
|---|---|---|
| 확립(규정) | 명시된 관할·판본·적용 범위 내의 요구 | 미국 49 CFR 393.102의 파단강도와 WLL 조건 분리 |
| 확립(시험) | 특정 실험과 조건의 측정 결과; 모든 화물에 대한 일반화 아님 | CCMTA의 접촉쌍 마찰시험 |
| 일반 관행(지침/벤더) | 정부 안내, OEM 공급계약 규칙, 제조사 제품 사양 | 부분 하역 뒤 간격 메우기, 장비 검사 |
| 논쟁적/조건부 | 규정 간 수치 차이, 모델의 가정, 근거가 제한된 전이 | 정적 마찰과 운동 마찰을 어느 구속 방식에 적용할지 |
| 제안 | TAKT 설계 또는 본 보고서의 계산·합성 테스트 | stop-state 그래프와 보수적 UNKNOWN 처리 |

법적 요구는 실험 측정값이 아니고, 제품 인증은 모든 적재 배치의 검증이 아니며, 본 보고서의 계산 예시는 실제 운송 허가가 아니다. 프로젝트 내부 가정: 화물·트랙터·트레일러·정차 이벤트는 분리 가능하고, 노선 시뮬레이션은 30초 틱으로 처리한다. 실제 화물의 충격·미끄럼 운동을 30초에 걸쳐 적분하는 것은 범위 밖이며, 짧은 물리 시간축을 별도로 사용한다. 자동차 OEM 규칙은 명시된 화주와 차체·용기에만 적용하고 BMW, Škoda, Toyota, Hyundai의 자체 기준이라고 간주하지 않는다.

## 1. 관할·표준·화주 요구를 별도의 프로파일로

### 1.1 법정 요구와 검사 기준

| 관할/출처(발행기관·판본) | 전방 / 후방 / 횡방향 | 추가 제약과 의미 | 원문 URL |
|---|---|---|---|
| 미국, FMCSA, 49 CFR §393.102(a)(1), 2025 CFR판 | 0.8g / 0.5g / 0.5g | 각각 별도 적용하며 장치에 작용하는 최대 힘이 제조사 파단강도를 초과하지 않아야 함 | https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol5/xhtml/CFR-2025-title49-vol5-sec393-102.html |
| 미국, §393.102(a)(2) | 0.435g / 0.5g / 0.25g | 별도 적용하는 WLL(working load limit) 기준; 비완전수용 화물에는 §393.102(b)의 하향력 0.2×화물 중량 요구도 있음 | https://www.law.cornell.edu/cfr/text/49/393.102 |
| EU, Directive 2014/47/EU Annex III(2014) | 0.8g / 0.5g / 0.5g | 미끄럼 및 전도를 막는 도로 검사 원칙; 관련 EN 표준 참조 | https://eur-lex.europa.eu/eli/dir/2014/47/oj |
| 영국 DVSA, Securing loads on HGVs and goods vehicles §2(2023, 이후 개정) | 1.0g / 0.5g / 0.5g 상당 하중 | 도로 운용 안내에서 전방 중량 전부에 상당하는 힘을 요구; EU의 0.8을 무조건 복사하지 않음 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| 호주, NTC Load Restraint Guide 2018, NHVR 2025 안내 | 0.8g / 0.5g / 0.5g | 마찰 또는 수직 움직임 제한에 의존하면 상대 수직 가속 0.2g 조건; 2025 안내는 2018판도 유효하다고 설명 | https://www.ntc.gov.au/sites/default/files/assets/files/Load-Restraint-Guide-2018.pdf ; https://mta-sts.nhvr.gov.au/road-access/loading/load-restraint-guide |
| 한국, 화물자동차 운수사업법 제11조제20항, 시행규칙 제21조의7, 별표 1의3(2022 개정) | 동일 형태의 전국 공통 방향별 g 수치: not found | 적재물 이탈 방지 조치, 폐쇄형 적재함 내 편하중 방지, 개방형 화물의 고정 및 특정 원형단면 등의 고임목 조건 명시 | https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1033345459 ; https://law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lspttninfSeq=140892 ; https://www.law.go.kr/LSW/flDownload.do?bylClsCd=110201&flSeq=159868577&gubun= |
| 일본, 국토교통성 MLIT 트럭 운전자 교육자료 | 전국 공통 정량 g 법규 원문: not found | 화물 편하중·荷崩れ 방지, 빈틈 충전, 주행 중 고정상태 점검 안내 | https://www.mlit.go.jp/jidosha/anzen/03safety/resourse/data/truck_honpen_miekeshi.pdf ; https://www.mlit.go.jp/jidosha/anzen/03safety/resourse/data/truck_ouyou.pdf |

미국의 두 설계조건은 동일한 강도 등급을 의미하지 않는다. 파단강도 기준을 일반 사용 허용력으로 승격해서는 안 된다. 또한 미국 §393.106(d)는 tiedown의 WLL 합산 하한을 화물 중량의 절반으로 정하고, 끝단 연결 방식에 따라 합산 가중치가 다르다. §393.110의 최소 개수도 별도 조건이다. 따라서 잔차가 양수라 해도 해당 규정의 의무 개수와 용량을 충족하지 못하면 법정 적합성이 확보되지 않는다. 출처: https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol5/xhtml/CFR-2025-title49-vol5-sec393-106.html ; https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol5/xhtml/CFR-2025-title49-vol5-part393.html ; https://www.fmcsa.dot.gov/regulations/cargo-securement/cargo-securement-rules

미국의 §392.9(b)는 출발 전 확인 외에 출발 후 처음 50 mile(약 80.5 km) 이내, 이후 duty status 변경·3시간·150 mile(약 241.4 km) 중 먼저 도래하는 때에 재검사하도록 한다. 봉인되어 열 수 없거나 검사하기 곤란한 적재에는 해당 항의 예외가 있다. 출처: https://www.govinfo.gov/content/pkg/CFR-2024-title49-vol5/xhtml/CFR-2024-title49-vol5-part392.html (FMCSA, 2024 CFR판). 이 기준은 미국 판의 검사 이벤트를 생성하는 근거이며 타 관할에 자동 적용하지 않는다. UK DVSA는 운송 중 점검, 장력 소실 가능성 및 심한 제동·회피조작 후 점검을 안내한다. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security

한국 별표의 특정 고임목 치수는 화물 직경의 1/10 이상이다. 일본 교육자료 역시 원형단면 화물의 고임목 높이로 직경의 1/10 이상을 권장한다. 전자는 해당 법령의 적용조건 내 요구, 후자는 교육자료의 권고다. 회전·구름은 단순 블록 미끄럼 검사와 별개의 상태로 분리한다. https://www.law.go.kr/flDownload.do?bylClsCd=110201&flSeq=159748707&gubun= ; https://www.mlit.go.jp/jidosha/anzen/03safety/resourse/data/truck_honpen_miekeshi.pdf

### 1.2 표준의 역할과 접근

| 표준/발행기관 | 실무에서의 모델링 역할 | 접근 및 한계 | URL |
|---|---|---|---|
| EN 12195-1:2010(+AC:2014), CEN | 구속력 산정 규칙, 계수·안전계수의 판본 식별 | 상용 표준; 본문 전체를 확보하지 않음. 완전한 규격 적합 계산이라고 선언하지 않음 | https://knowledge.bsigroup.com/products/load-restraining-on-road-vehicles-safety-calculation-of-securing-forces |
| EN 12195-2, EN 12640, EN 12642, EN 12641 | 웨빙 스트랩, 앵커, 차체, 커튼 등 장비와 구조 검증의 역할 구분 | DVSA/MB 공개 안내로 역할 확인; 각 표준 전체 수식·시험 인증 원시값 not found | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/4-ways-to-secure-a-load-in-an-hgv-or-goods-vehicle ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| VDI 2700 Blatt 14 (2011-09), VDI | 특히 미끄럼 마찰계수 측정, 시험기관용 | 공식 공개 초록 및 상용 20쪽 본문. 2027-08 예정 개정 프로젝트는 현재 발행판이 아님 | https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-2700-blatt-14-securing-of-loads-on-road-vehicles-determination-of-coefficients-of-friction-1 ; https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-2700-blatt-14-securing-of-loads-on-road-vehicles-determination-of-coefficients-of-friction |
| VDI 2700 Blatt 15 (2009-05), VDI | 미끄럼 방지 재료 | 공식 시리즈 목록; 후속 개정 프로젝트와 구분 | https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/default-c3ca1f59235068b090130ffa4f764361 |
| ASTM D3953-97, WSTDA-T1 (1998) 등 | 미국 §393.104(e)에서 참조하는 특정 구성품 제조 표준 | 미국 법령에 인용된 판본; 최신 상업제품 판본과 혼동 금지 | https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol5/xhtml/CFR-2025-title49-vol5-part393.html |
| VDA KLT 및 MB Policy 5/9.5 | 자동차 물류용 포장과 적재 단위의 호환성 | MB 공개 지침이 VDA-KLT와 규격화된 자사 용기를 명시; VDA 원문 전체/범용 구속마진 계수 not found | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |

ISO·IEC·SEMI의 범용 도로 화물 구속 마진을 직접 산정하는 표준으로 이번 질문에 적합한 독립적인 원문: not found. SAE 관련 실측 연구는 §4에서 다루며 그 수치는 법정 기준이 아니다. 구매 또는 라이선스가 필요한 표준 전문은 연구 저장소에 복제하지 않는다. 현지 규정의 적용 법률·차량 중량범주·예외는 별도 법률 검토가 필요하다.

## 2. 실제 자동차 공급망에서 쓰이는 배치·고정 규칙

### 2.1 Mercedes-Benz Load Securing 9.5 (Mercedes-Benz AG, April 2023)

이 공개 공급사 지침은 Mercedes-Benz 사업장 등의 상·하차 운송에서 해당 회사 규격의 적재 용기를 다루며, DEKRA Neumünster의 실무 시험 및 인증을 바탕으로 작성되었다고 명시한다. 다른 화물이나 배치에서는 EN 12195-1 또는 독일 VDI 2700을 사용하도록 범위를 구분한다. 출처: §1, https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf

아래는 지침의 관련 수치 일부이며, 실측 모집단 평균이 아니라 적용 조건·요구 사양이다.

| 대상 | 수치/조건 | TAKT에서의 의미 | 출처 |
|---|---|---|---|
| §5.2 부분 적재 | 전방 벽부터 최하층이 맞물리는 배치, 용기·적재공간 공차로 남는 틈 최대 30 mm | 부분 적재에서도 단순 체적이 아니라 접촉 경로를 확인 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| §5.2 상층 취약 화물 | 중앙 CoG인 폭/높이 비 0.8 미만의 전도 위험 용기 등, 상층 맞물림 부족 시 전방 downholder 요구 | 상층을 별도 화물군으로 취급 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| §5.1 후방 간격 | 해당 차체에서 150 mm 미만이면서 rear stake 종방향 길이보다 작은 간격은 비문제; 큰 간격에는 별도 고정 | 150 mm를 모든 gap 또는 이동 허용치로 쓰지 않음 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| §6.2 스트랩 예시 | 9 m, 직선 2,500 daN; 신율 ≤4% 권장; STF 500 daN 장척 레버/표시기 권장(단척은 통상 STF 250 daN) | LC, STF, 실제 장력, 신율을 별도 필드로 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| §3.2.4 앵커 | 최소 허용 인장 2,000 daN/점, 종방향 간격 최대 1,000 mm | 스트랩의 2,500 daN를 앵커에 그대로 적용 불가 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| §6.3 미끄럼 방지 매트 | 최소 두께 6 mm, 미끄럼 마찰계수 ≥0.6; 영구 변형/절단 징후 시 교체 | 물성값뿐 아니라 상태 검사·교체가 필요 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| §6.4 부분 적재용 빔 | 지정 구성에서 최대 15 t 화물; 적어도 2개 조정식 chock, 개별 최소 7,500 daN | 부품별 등급과 시스템 허용 화물량을 이중 적용 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |

특히 §5.5는 빈차의 axle load와 fifth-wheel load를 제조사로부터 얻어 적재 분포도를 작성하도록 하고, 부분 적재에서도 허용 축중·총중량·CoG를 점검한다. 트랙터는 연결부 및 차축 하중을, 트레일러는 자체 중량과 지지점 위치를, 화물은 위치·질량을 제공해야 한다. 구속 마진과 축중 마진을 별도로 저장할 근거다. 출처: https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf

### 2.2 일반 트레일러 제조사의 제품 인증과 실무 적용

- Schmitz Cargobull S.CS UNIVERSAL: 판매 사양에 EN 12642 Code XL, 음료 운송 추가 인증, VDI 2700 적합성을 구분한다. 예시 사양은 길이 13.62/14.92/16.37 m, 내부 폭 2,480 mm, 유럽 팔레트 34/37/40자리이며 인증 및 사양은 실제 선택 모델에 연결해야 한다. https://www.cargobull.com/en/use/beverages/s-cs-universal
- S.CS COIL은 MB Directive 9.5 및 특수용도 인증을 따로 표기한다. 범용 커튼사이더에 모든 코일 운송 능력이 자동 부여되는 것이 아님을 보여준다. https://www.cargobull.com/en/use/paper-and-steel-rolls/s-cs-coil
- KRONE의 TÜV Nord 연계 온라인 인증 안내에는 차체 증명서 연장과 2년마다 재인증, 양도 불가 등의 조건이 있다. 이는 해당 서비스 안내의 조건이며 모든 EN 12642 인증에 같은 2년을 적용하라는 의미가 아니다. https://www.krone-trailer.com/en/360-services/service-partners/online-certification
- DVSA §5는 XL 차체의 형상 맞물림(positive fit)을 전후 30 cm 이내, 양측 8 cm 이내, 종방향 단일 또는 누적 간격 30 cm 이하 등으로 판단한다. 부분 하역 후 빈 공간은 차단 또는 추가 구속이 필요하며 XL 커튼만 일반 차체에 달아서는 XL 차체로 보지 않는다. 이는 영국 안내의 적용 조건으로 MB 30 mm 기준과 상호 대체할 수 없다. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars

**벤더 적용 경계:** 인증 유형, 대상 차종, 유효성, 전제한 하중 분포, 화물군, 설치된 부품, 점검 상태를 일치시켜야 한다. 마케팅 페이지로 실제 차량 개별 인증서, 실측 최대 내력, 구속재의 피로/손상 분포를 확인한 것은 아니다. 해당 차량의 VIN별 인증서·원시 파괴시험 데이터: not found. 근거: 위 제조사 안내와 DVSA §5.

## 3. 관측 단위와 힘·모멘트 모델

### 3.1 이벤트 시점 및 정보 소유권

판정 단위는 stop 완료 후 출발 직전의 (stop_id, trailer_id, coupled_tractor_id, arrangement_revision, freight_unit_or_group_id, direction, rule_profile_id)이다. 재검사에서 장력·위치 변경도 arrangement_revision을 증가시킨다. 화물 자체의 영구 자산과 일시적 적재 배치를 구분한다. DVSA의 운송 계획에는 화물 무게, 위치, 고정방법, 하역 지시, 사진 등이 포함될 수 있다(§1). https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security

| 소유자 | 출발 전 관측 가능한 변수(제안) | 관측 불능/미확인일 때 |
|---|---|---|
| freight | 실제 포장 포함 질량 kg, CoG 좌표 m, 지지면 다각형, 적층 단위, 발/팔레트 접촉재, 압축 허용력, 적재용기 형식 | 추정 CoG 범위/불확실 표시, 확인되지 않은 포장 강도는 미확인 |
| trailer | 빈차 질량·CoG·지지점, 바닥 재질/상태, 차체 등급과 인증 ID, 앵커 위치/허용력, 잠금빔·벽·매트의 설치 상태 | 미확인 앵커/벽에 구속력 부여 금지 |
| tractor + combination | 결합 ID, fifth-wheel 허용력, 축별 허용력, 브레이크 상태 및 별도 실제 가속도 이력 | 법정 설계가속도는 유지; 실측 이력 없으면 동적 이동량 미판정 |
| securement plan | 각 스트랩 양측 장력, LC/STF/WLL, 방향·각도·접속점, 사용부품, 슬랙, 차단재 간격·공유경로 | 라벨의 STF를 실측 장력이라고 표시하지 않음 |
| stop / rule | 추가/삭제 화물, 용기 재배치, 보조재 제거/추가, 재고정 작업시간, 관할 및 화주 규칙, 증명 상태, 출발·납기 | 검사 전 출발을 보류하고 작업 가능한 후보 생성 |

이 표는 본 보고서의 설계 제안이다. 필드의 실무 근거: MB §§3,5,6 https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf ; DVSA §4 https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/4-ways-to-secure-a-load-in-an-hgv-or-goods-vehicle ; CCMTA Report 20 https://www.ccmta.ca/web/default/files/PDF/Report-20.pdf

### 3.2 최소 준정적 물리와 분모

좌표계는 트레일러에 고정하고 +x 전방, +y 좌측, +z 위로 잡는다. $d$는 하중을 평가할 수평 방향, $c_d$는 해당 방향 관성가속도 크기를 $g$로 나눈 무차원값이다. 실제 차량의 제동 가속도는 뒤쪽이지만 화물에 작용하는 겉보기 관성력은 전방이다. $g=9.81$ m/s²를 사용한다. $m$은 화물 또는 평가되는 화물군의 질량 kg(트랙터나 트레일러 총중량 아님), $N$은 접촉 정상력 N이다.

힘 평형에서 미끄럼 검사를 위한 간단한 식은 다음과 같다.

$$D_d=m g c_d,\quad N=m g c_z+\sum_j T_{0j}\sin\alpha_j,\quad F_{\mathrm{fric,max}}=\mu N$$
$$R_{s,d}=\mu N+B_d+L_d-D_d,\qquad M_{s,d}=\frac{R_{s,d}}{D_d}\quad(D_d>0)$$

$c_z$는 해당 시험 하중조합의 유효 수직 중량계수, $T_{0j}$는 각 tie-down 구간의 실제 장력 N, $\alpha_j$는 바닥과의 각, $\mu$는 무차원 접촉 마찰계수다. $B_d$는 실제 접촉하는 blocking의 방향 저항 N, $L_d$는 별도 direct restraint의 방향 저항 N이다. $R_s$ 단위 N, $M_s$ 무차원. 양수는 해당 단순 계산에서 구속능력 여유, 음수는 부족, 0은 경계이며 불확실성과 장치 규칙을 따로 검토한다. $D_d=0$이면 정규화하지 않는다. 이 식은 EN 표준 전체를 옮긴 것이 아니라, GDV 및 CTU의 기본 힘평형을 구조화한 제안이다. https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ ; https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

구간 단위 tie-down에서 양측 힘을 별도 입력하면 $\sum_j$는 두 구간을 포함한다. 양측 장력 합을 이미 입력했다면 다시 2를 곱하지 않는다. 일반 direct lashing은 화물 접속점에서 앵커로 향하는 단위벡터 $\hat u_j$를 사용하고, 평가 방향 반대쪽 투영을 취한다.

$$L_d=-\sum_j T_j(\hat u_j\cdot\hat e_d)$$

이는 실제 가능한 장력 상태를 사용한 합이다. 각 방향의 유리한 구간만 독립적으로 최대화하면 같은 앵커·스트랩을 중복 사용하거나 불리한 구간을 삭제할 수 있으므로, 실제 평형 풀이는 $T_j\ge0$, 접촉반력의 방향성 및 공유 한계를 함께 적용해야 한다. 단일 방향 screening은 검증된 활성 저항만을 합산한다. 직접 라싱의 하향성분을 정상력에 추가할 경우 그 벡터 성분을 일관되게 포함하고 이미 tie-down 장력으로 합산한 부분과 중복하지 않는다. GDV가 설명한 작은 이동/신장 효과와 CCMTA의 장력 비대칭 결과가 이러한 제한의 근거다. https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ ; https://www.ccmta.ca/web/default/files/PDF/Report_18.pdf

전도는 전도 모서리/축 $p$마다 다음 모멘트 조건을 검사한다.

$$R_{t,d,p}=m g c_z b_p-m g c_d h_p+\sum_j \tau^{rest}_{j,p}$$
$$M_{t,d,p}=R_{t,d,p}/(m g c_d h_p)\quad(c_d h_p>0)$$

$b_p$는 CoG에서 전도축까지 중력의 복원 레버암 m, $h_p$는 해당 축 위 CoG 높이 m, $\tau^{rest}_{j,p}$는 고정장치 실제 힘의 축에 대한 부호 있는 모멘트 N·m이다. 각각의 힘 $\mathbf F_j$와 축에서 작용점으로의 벡터 $\mathbf r_j$를 쓰면 $\tau_{j,p}=(\mathbf r_j\times\mathbf F_j)\cdot\hat e_p$이며 축 부호는 복원 방향을 양수로 정한다. 하향력도 실제 레버암으로 계산한다. 수직 상향의 직접 라싱 성분 등은 불리한 모멘트로 반영한다. $R_t$ 단위 N·m, $M_t$ 무차원. 마찰만 충분한 키 큰 화물도 전도에 취약할 수 있으므로 $M_s$로 대체하지 않는다. 식의 기본 근거: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf ; 실무상 별도 전도 위험 용기 취급: https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf

동시 제동과 회전이라는 별도의 물리 시험에는 $\|\mathbf F_{\rm friction}\|_2\le \mu N$의 마찰원 제약을 쓸 수 있다(등방 Coulomb 가정). 각 방향의 마찰 최대치 $\mu N$을 동시에 전부 사용할 수 없다. 이는 본 연구의 단순화이며 법정 프로파일의 별도 방향 시험을 임의로 합성한 새로운 법규는 아니다. 이방성 표면과 진동 시 마찰원 자체의 정확도: not found. 접촉 방향과 하중 효과의 검증 출처: Strauss 등 2002, https://doi.org/10.4271/2002-01-3104 ; CCMTA https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf

### 3.3 장비의 강도 한계와 미리 작동하지 않는 구속

LC는 직선 인장 사용 능력, STF는 조임으로 얻는 기준 예장력, WLL은 적용 규정/장비의 작업하중 한계이다. 서로 치환하지 않는다. 예를 들어 MB의 2,500 daN 스트랩과 최소 2,000 daN 앵커의 조합에서 동일 직선 힘을 받는 단순 계통의 보수적 상한은 2,000 daN = 20 kN이며 이것도 앵커의 허용 방향, 장비 상태 및 연결부가 일치하는 경우에만 유효하다. 실제 두 끝에 각각 2,000 daN이 허용된다고 단일 스트랩 장력을 4,000 daN로 부풀리지 않는다. UK 안내는 통상 STF 350 daN 이하인 스트랩과 필요에 따라 500 daN 이상 장비를 언급한다. 출처: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/4-ways-to-secure-a-load-in-an-hgv-or-goods-vehicle ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf

공유 앵커 $k$에는 다음을 추가한다(구현 제안).

$$\left\|\sum_{j\in A_k}\mathbf F_{j,k}\right\|\le C_k,\qquad T_j\le C_j$$

$A_k$는 앵커를 사용하는 구속 연결 집합, $C_k$는 해당 방향에 대해 검증된 앵커 용량 N, $C_j$는 스트랩/후크/접속부 중 적용 가능한 최소 용량 N이다. 방향별 허용치가 다르면 벡터 허용영역으로 교체한다. 벽·빔도 비슷하게 동일 부품에 전달되는 하중을 합산한다. MB는 한 점에 여러 후크가 연결되어도 허용하중을 초과하지 않도록 명시한다. https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf

실제 접촉면에 틈 $q$가 있을 때 강체 blocking의 최대 힘이 출발 직전부터 작용한다고 가정하지 않는다. 예시 동적 접촉 법칙은 $B(x)=\min(C_B,k_B\max(0,x-q))$이다. $x,q$는 m, $k_B$는 N/m, $C_B$는 N. $q>0$이면 접촉 전에는 $B=0$. 실제 빔 강성, 하중 속도별 변형과 충격 파괴 곡선: not found. 위 식은 가설적 선형 스프링 모델이지 시험으로 보정된 법칙이 아니다. 차체 인증상 특정 간격이 허용된다는 것과 무이동 힘평형에서 이미 접촉한다는 것은 서로 다른 판정이다. 근거: DVSA positive fit 및 CCMTA의 비선형 구속 분석 https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars ; https://www.ccmta.ca/web/default/files/PDF/Report_18.pdf

### 3.4 축중과 시간창 — 적재물이 줄어도 부적합해질 수 있다

단순 두 지지점 모델에서 세미트레일러의 kingpin을 $x=0$, 유효 axle group을 $x=L$로 놓으면:

$$Q_{ax}=g\frac{m_{tr}x_{tr}+\sum_i m_i x_i}{L},\quad Q_{kp}=g(m_{tr}+\sum_i m_i)-Q_{ax}$$

$m_{tr}$는 빈 트레일러 질량 kg, $x_{tr},x_i,L$은 m, $Q_{ax},Q_{kp}$는 N. 트랙터 지지점 간 거리 $L_t$, 자체 질량 $m_t$, 자체 CoG 거리 $x_t$, fifth-wheel 거리 $x_f$이면 단순 정적 트랙터 후축 반력 $Q_{rear}=(m_t g x_t+Q_{kp}x_f)/L_t$, 전축 반력 $Q_{front}=m_tg+Q_{kp}-Q_{rear}$. 복수 축·현가장치·동적 하중이동은 이 식의 적용범위 밖이다. MB §5.5의 실제 적재 분포도와 DVSA diminishing load 안내가 재계산의 실무 근거이다. https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics

다음 출발시각은 본 프로젝트의 정의로 $t^{dep}_k=\max(t^{arr}_k,t^{open}_k)+s^{unload}_k+s^{load}_k+s^{secure}_k+s^{check}_k$ (동시 작업이 아닌 경우)이다. 모든 시간 단위는 초 또는 틱 중 하나로 통일하고, $t^{dep}_k\le t^{close}_k$ 등 판의 시간 제약과 함께 적용한다. 재고정 시간이 0이거나 모든 운송에서 같은 상수라는 공개 산업 데이터: not found. 작업 시간이 현장별 측정될 때 장비 종류·작업자·정차에서 제거하는 화물군별로 모델을 보정할 것을 권고한다. DVSA의 다중 하역 책임·하역 지시·재고정 요구가 이벤트 설계 근거다. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/3-what-to-do-if-a-load-becomes-unstable-during-a-journey

## 4. 마찰계수와 제동 데이터: 실제로 측정된 수치, 전이 범위

### 4.1 북미 실물 접촉 시험 — 기존 조사에 없던 주요 데이터

J.R. Billing, C.P. Lam (1997), Friction Coefficients Between Typical Cargo and Truck Decks, CCMTA Load Security Research Project Report #7, Ontario Ministry of Transportation, April 1997, ISBN 0-921795-35-1. 공개 PDF: https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf

7종 deck, 9종 skid, 5종 표면상태 조합 중 실무상 90개 조건을 시험했다. 유압식 수평 인장 약 8.3 mm/s, 개별 당김 약 7.5 cm, 통상 5회; 첫 pull을 제외하고 미끄럼 직전 최대 힘과 안정 구간의 2초 평균을 사용했다(§3). 마른 바닥의 정적 계수 전체 범위는 0.13–0.71이다. 해당 시험체의 범위일 뿐 안전설계 일반 범위가 아니다. 아래는 pp.13–14 Table 2·3에서 선정한 일부 조건이다(무차원, 분모는 정상력).

| 바닥 / 화물 지지면 | 조건 | 정적 $\mu_s$ | 미끄럼 $\mu_k$ | 출처 |
|---|---|---:|---:|---|
| 거친 oak / plastic skid | 청결·건조 | 0.25 | 0.20 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |
| 거친 oak / plastic skid | 기름 | 0.20 | 0.12 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |
| 거친 oak / plastic skid | 고무 매트 개재·건조 | 0.51 | 0.49 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |
| 거친 oak / machine feet | 청결·건조 | 0.29 | 0.25 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |
| 거친 oak / machine feet | 습윤 | 0.39 | 0.26 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |
| 매끈한 oak / steel | 청결·건조 | 0.50 | 0.46 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |
| 매끈한 oak / steel | 기름 | 0.28 | 0.15 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |
| 매끈한 oak / plastic skid | 청결·건조 | 0.20 | 0.16 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |

(시험 결과는 원문 추출 표를 읽어 정리했다. PDF 스크린샷 요청은 서버 cache miss로 실패했다는 점을 남긴다. 따라서 실제 fixture 승인 전 원문 표를 사람이 대조할 것.)

기름 오염, 고무 매트, 습윤 등은 재질쌍에 따라 효과가 다르다. 여기서 습윤 machine feet의 계수가 상승했다고 해서 젖은 모든 바닥이 유리하다고 결론 내리지 않는다. 설계 데이터에는 실험의 정상하중, 접촉압력, 움직임 방향, 속도, 표면 거칠기/상태, 매트 제품과 노후도, 시험방법이 붙어야 한다. https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf

수평 인장 시험의 정의(본 보고서의 단위 일관 정리):

$$\mu_s=\frac{F_{\rm peak,pre-slip}}{N},\quad
\mu_k=\frac{\overline{F_{\rm sliding}}}{N}$$

$F$와 $N$은 N, $\mu$는 무차원, 수평 인장이고 수직 외력이 없다면 $N=mg$. 기울기 시험에서는 미끄럼 개시각 $\theta_s$에서 $\mu_s=\tan\theta_s$ (다른 구속과 전도 없음). 측정 표준용 보정계수와 이 물리적 정의를 혼합하지 않는다. 예를 들어 Confederation of European Paper Industries의 산업 안내는 특정 EN 12195-1:2010 맥락에서 경사시험 결과에 0.925를 곱하는 산정 방식을 제시한다(5회 중 중간 3회 사용). 출처: https://thecpi.org.uk/library/PDF/Public/Publications/Guidance%20Documents/12-Cargo%20securing%20instruction%20CEPI%20guidelines.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; https://www.ntc.gov.au/sites/default/files/assets/files/Load%20Restraint%20guide%202004.pdf . CEPI 수치는 공개 문서의 검색 추출에 근거하며 본 보고서가 EN의 전체 시험조건을 직접 확인한 것은 아니다.

### 4.2 SAE 산업 기술회의의 팔레트 시험

Mark G. Strauss, James V. Carnahan, Louis V. Inendino, Rashmi Jayswal, C. Adam Senalik, Ericka J. Southcombe (2002), Factors Affecting the Friction Coefficients Between Wooden and Plastic Pallets and the Wooden Floor of a Van-Type Semi-Trailer, SAE International Truck & Bus Meeting & Exhibition, Detroit, technical paper 2002-01-3104. https://doi.org/10.4271/2002-01-3104 ; https://saemobilus.sae.org/papers/factors-affecting-friction-coefficients-wooden-plastic-pallets-wooden-floor-a-van-type-semi-trailer-2002-01-3104

사용된 van-type 세미트레일러 hardwood 바닥에서 종·횡방향 및 다양한 하중을 사용한 공개 초록의 추정값:

| 팔레트 | 정적 / 운동 마찰계수 | 출처 |
|---|---|---|
| HDPE | 0.31 / 0.20 | https://doi.org/10.4271/2002-01-3104 |
| LLDPE | 0.29 / 0.24 | https://doi.org/10.4271/2002-01-3104 |
| hickory | 0.32 / 0.21 | https://doi.org/10.4271/2002-01-3104 |
| oak | 0.35 / 0.25 | https://doi.org/10.4271/2002-01-3104 |

하중 효과가 작지만 통계적으로 유의했다고 보고한다. 따라서 재질명만 일치한다고 다른 트레일러에 같은 계수를 확정하는 것은 부적절하다. 공개 초록은 열람했으나 잠긴 전문, 반복별 원자료, 실제 정상압력별 분산과 신뢰구간: not found. 적용은 해당 사용된 목재 바닥/팔레트 계열의 비교 및 민감도 사례로 한정한다.

### 4.3 실제 조합차량의 제동 파형과 설계가속도

J.R. Billing (1998), Performance Limits of Heavy Trucks, CCMTA Load Security Research Project Report #20, October 1998, ISBN 0-921795-50-5. https://www.ccmta.ca/web/default/files/PDF/Report-20.pdf

| 관측/문헌 요약 | 수치 | 조건 |
|---|---|---|
| 중차량 정지거리로 환산한 평균감속 | 0.45–0.55g가 흔함 | 보고서 당시 자료; 현재 모든 차량을 대표하지 않음 |
| 특정 ABS 시험군 피크 감속 | 0.64–0.75g | 고마찰 습윤 노면, 세 차량 구성 및 각각의 적재 조건 |
| 동일 시험군 평균 감속 | 0.46–0.53g | 정지거리 환산 |
| 예시 무적재 시험 | 61.2 km/h에서 27.7 m 정지, 평균 0.53g, 피크 0.745g | §2.1.3 Fig.4의 5축 ABS 조합차량 |

출처(표 전체): https://www.ccmta.ca/web/default/files/PDF/Report-20.pdf . 정지거리 평균은 $a_{\rm avg}=v_0^2/(2s)$ (초기 속도 $v_0$ m/s, 정지거리 $s$ m, 평균 등가 감속 m/s²)로 산출된다. 마진에 사용하는 실제 순간 최대 $a_{\rm peak}=\max_t|a_x(t)|$와 동일하지 않다. 제동능력을 트랙터 ID만으로 고정하거나 약한 브레이크가 안전한 구속마진을 만든다고 처리하면 안 된다. 법정 설계 입력은 관할 프로파일, 실제 감속은 전체 결합차량의 별도 입력으로 둔다. 2026년 TAKT 대상 차량별 전방/후방/횡/수직 원시 시계열: not found.

## 5. 공개 구속시험 자료의 등록 우선순위와 이용 제한

| 자료(기관·연도) | 공개된 실험·관측 | 접근/한계 | URL |
|---|---|---|---|
| Billing & Lam, CCMTA Report 7 (1997) | 표면쌍별 정적·미끄럼 계수, force-displacement 응답 그림, 시험법 | 무료 열람 PDF, ©1997 CCMTA, 면책 문구. 원래 ASCII/디스크 파일 및 공개 재사용 라이선스 not found | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |
| Billing & Couture, CCMTA Report 18 (1997.07) | 실물 장력·앵커·마찰·목재·코일·전도 등 시험 프로그램의 요약; 예: 비대칭 장력/장력 감소 | 공개 PDF, ©1997 CCMTA. 상세 시험번호별 원시 거리/힘 시계열은 해당 요약에서 not found | https://www.ccmta.ca/web/default/files/PDF/Report_18.pdf |
| E. Heidersdorf & E. Hay, CCMTA Report 3 (1997.04) | 미끄럼 방지 매트 슬립 시험. 요약 보고서에서 조밀한 고무 매트와 부드러운 개방형 매트의 성능 차이 보고 | 공식 목록과 TRID 서지는 확인. 스캔 PDF의 텍스트 및 페이지 화면 열람 실패; 거리 수치 not found | https://www.ccmta.ca/web/default/files/PDF/Report_3.pdf ; https://trid.trb.org/View/541453 ; https://www.ccmta.ca/web/default/files/PDF/Report_18.pdf |
| CCMTA Report 2 / Report 9 | 각각 수직 진동하 마찰, 화물 이동과 라싱 장력 | 목록·PDF 링크 확인. 스캔의 정량 내용 not found, 이번 조사에서 데이터로 채택하지 않음 | https://www.ccmta.ca/en/national-safety-code ; https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_9.pdf |
| Strauss 등 SAE (2002) | 중고 세미트레일러 바닥과 팔레트 마찰 추정값 | 공개 초록, 잠긴 전문; 원시자료/오픈 라이선스 not found | https://doi.org/10.4271/2002-01-3104 |
| FMCSA 2019-07437 (2019, Federal Register) | 농산물 용기·베일의 실물 검증, 대안 구속방법에 대한 한시적 면제의 시험 근거 | 공개 처분 및 시험 요약. 자동차 화물에 직접 전이 금지. 개별 변위 원시자료 not found; 해당 면제의 2026년 현재 연장 상태를 주장하지 않음 | https://www.fmcsa.dot.gov/regulations/federal-register-documents/2019-07437 |
| Mercedes-Benz 9.5 (2023), §§10.1–10.3 | 차체·바닥 정적/하중 시험 절차, 인증 문서 요구 | 공개 PDF, © Mercedes-Benz 2023, 원시 DEKRA 인증시험 데이터 not found | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| GDV/TIS §1.5, 2004 스웨덴 6회 제동시험 | 구속장력, 제동 평균, 45 mm 실측 이동 | 공개 산업 기술문서. 시험 저자·원 논문 식별자/원시 파형/재사용 라이선스 not found. 기존 보고서에 있으나 §6에서 재검산 | https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ |

CCMTA 공식 목록은 앵커 파괴, 나무 blocking 용량, 라싱 장력 균등화 등 별도의 시험문서를 제공한다. 시험 자산을 한 문서에 몰아서 일반 상수를 뽑기보다, 접촉·구속장치·차체·조합차량 시험으로 나누어 등록한다. https://www.ccmta.ca/en/national-safety-code

MB §10.1.1에 명시된 pallet stop strip 시험력은 $F_{\rm test}=0.4P\ell/L$ (P는 설계 payload weight daN, $\ell$은 시험 길이 m, $L$은 적재 길이 m). 예시 $P=27,000$ daN, $\ell=2$ m, $L=13.60$ m에서 $F=1588.24$ daN(원문 반올림 1590 daN), 약 15.9 kN. 시험 뒤 영구변형과 기능 저하가 없어야 한다는 조건도 있다. 이것은 시험 **요구력**의 재현이며 실제 시편이 측정상 합격했다는 데이터는 아니다. 이 힘을 전체 벽의 실제 강성으로 역산하지 않는다. https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf

접근권과 저작권: 공개 읽기와 원자료 재배포 라이선스를 구별한다. 본 보고서는 선택된 수치와 직접 계산 및 링크만 제공하며, 원문 표 전체·사진·인증서를 복제하지 않는다. PDF 본문 추출이 가능한 자료는 이를 검토하고 화면 확인도 요청했으나 CCMTA 일부 및 MB 문서는 cache miss였다. 원본 대조를 fixture 승격의 선행조건으로 남긴다.

## 6. 재현 가능한 비교 — 힘 잔차와 실제 이동의 수준을 나누기

### 6.1 공개 제동시험 재검산 (기존 조사와의 차이: 단위 감사를 하고 전체 여섯 시험으로 확장)

GDV Transport Information Service의 Tie-down lashing 절은 2004년 스웨덴의 600 kg 종이 롤 시험을 기록한다. 양측 합 장력, 평균 감속도, 58.7°의 양측 각, 독립 인장 3회에서 구한 $\mu_s=0.54$가 입력이며 마지막 시험에서 45 mm가 관측되었다. https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

**단위 감사:** 기존 L103은 표 장력을 daN으로 설명하고 동시에 9.81을 곱했다. 실제 GDV 영문 표의 장력 열은 kg라고 표시하고 본문에서는 근사적인 daN으로 논의한다. 표의 notional equilibrium friction 값과 일치하는 해석은 kgf 상당 힘으로 보고 $T_\Sigma=9.81 T_{\rm table}$ N으로 환산하는 것이다. 실제 인증 라벨의 daN은 반드시 10 N/daN을 사용한다. 예: 300 kgf 상당 2943 N, 300 daN 3000 N. 어느 단위로 해석하느냐에 따라 경계 잔차가 바뀔 수 있다. 따라서 원문 레이블과 단위 해석을 둘 다 저장한다. 원 계측기 단위 교정성적서: not found.

기준모델 B0 = 동일 측정 $\mu_s$를 사용하되 restraint를 생략한 질량-바닥 마찰 검사: $R_0=\mu_smg-ma$.
제안모델 B1 = 양측 합 실측 예장력의 수직 성분 포함: $R_1=\mu_s(mg+T_\Sigma\sin58.7^\circ)-ma$.
비교군은 1–4번을 참고군, 5–6번을 보류군으로 사후 구분하고 독립 인장 시험값과 각도를 고정한다. 파라미터를 최적화하지 않는다. 1–4번과 5–6번은 동일 시험 시리즈이고 결과가 이미 알려져 있어 진정한 전향적 블라인드 hold-out은 아니다. 이것은 회귀 fixture 후보 검산이다. $a$는 m/s², 잔차는 N, 정규화 분모는 $ma$.

| 시험 | 구분 | 평균감속 m/s² | 시험 전 양측 합 kgf 상당 | 시험 후 양측 합 kgf 상당 | B0 잔차 N | B1 잔차 N | B1 잔차/요구력 | 실측 이동 |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 기준군 | 6.76 | 600 | 미기재 | -878 | 1838 | 45.32% | 미끄럼 없음 |
| 2 | 기준군 | 6.95 | 600 | 미기재 | -992 | 1724 | 41.35% | 미끄럼 없음 |
| 3 | 기준군 | 6.97 | 500 | 500 | -1004 | 1260 | 30.12% | 미끄럼 없음 |
| 4 | 기준군 | 6.96 | 400 | 400 | -998 | 813 | 19.47% | 미끄럼 없음 |
| 5 | 보류군 | 7.14 | 300 | 310 | -1106 | 252 | 5.89% | 미끄럼 없음 |
| 6 | 보류군 | 7.27 | 250 | 390 | -1184 | -52 | -1.19% | 45 mm 미끄럼 |

표 입력 및 관측 출처: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ ; 잔차는 위 식으로 계산. 소수 반올림. B0는 6건 모두 미끄럼 개시를 예측하여 관측 분류 1/6, 보류군 1/2. B1은 6/6 및 보류군 2/2. 분모는 각각 공개된 6개 시험, 그 중 2개 보류 시험이다. 표본이 작고 같은 시리즈이므로 성능 일반화나 사고확률 추정에 사용할 수 없다. 또한 B0는 의도적으로 스트랩을 무시한 단순 기준이고 완전한 EN 규격 계산이 아니다. 산업 표준의 보수적 구속 계산을 열등하다고 판정한 것이 아님을 명시한다.

45 mm는 출처가 보고한 이동량이며, B1의 예측값은 아니다. 보류 6번의 관측된 예장력 변화는 $(390-250)\times9.81=1373.4$ N이다. 이를 이동 0.045 m로 나눈 $30.52$ kN/m는 양측 합 장력의 사후 겉보기 변화율일 뿐, 고유 벨트 축강성도 수평 저항 강성도 아니다. 이 값을 맞추어 45 mm를 재현한 뒤 독립 검증이라 부르면 순환 논증이다. 더구나 전후 장력은 최고 장력 시계열과 같지 않다. 원시 제동/수직가속도 시간파형, 실제 운동마찰, 벨트 길이 및 힘-신장 곡선, 접촉 강성·슬랙의 동시 기록: not found.

### 6.2 동적 이동거리 테스트의 재현 가능 범위 (신규 측정계수의 합성 입력)

동역학은 이동 시작 후 다음 단순 방정식으로 확장 가능하다.

$$m\ddot x=ma_d(t)-\mu_k N\,\mathrm{sgn}(\dot x)-B(x)-L(x,\dot x)$$

$x$는 초기 상대 위치에서의 이동 m, $a_d(t)$는 실제 운행 또는 시험의 관성가속도 m/s². 정지 중에는 정적 마찰 반력이 요구력 이하에서 균형을 이루도록 stick 상태를 별도 처리한다. $L$은 변위·장력의 관계에서 계산한 수평력 N, $B$는 접촉 후 차단력 N. $\mu_k N$을 정지 상태에 무조건 가하지 않는다. 모델은 1축·수평 강체·전도 없음 조건으로 제한한다. 위 GDV 시험과 CCMTA의 장력 변동 보고가 확장 필요성의 근거이다. https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ ; https://www.ccmta.ca/web/default/files/PDF/Report_18.pdf

**합성 검산(물리 법칙/단위 검증이지 새로운 실물 시험 결과가 아님)**: 1000 kg 강체, 고정장치 없음, 수평면, $a_d=0.4g$가 0.20 s 동안 직사각형 펄스로 작용하고 이후 0, 초기 위치·속도 0. 전도와 충격 제외. CCMTA Report 7의 거친 oak/plastic skid 계수를 사용한다. 기준 B0는 깨끗한 계수 $(0.25,0.20)$를 두 상태에 일률 적용, B1은 보류된 오염 상태의 $(0.20,0.12)$를 입력한다. 출처(계수만): https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf

해석해: $R_s=mg(\mu_s-0.4)$, $\ddot x=g(0.4-\mu_k)=A$ (미끄럼 발생 조건에서), 펄스 길이 $\Delta$, $v=A\Delta$, $x_{\rm pulse}=A\Delta^2/2$, $x_{\rm coast}=v^2/(2\mu_k g)$, $D=x_{\rm pulse}+x_{\rm coast}$. $D$ 단위 m.

| 입력/모델 | 개시 잔차 N | 펄스 중 이동 mm | 정지할 때까지 총 이동 mm |
|---|---:|---:|---:|
| 기준 clean (B0, B1 동일) | -1471.5 | 39.24 | 78.48 |
| 보류 oily, B0(잘못된 clean 재사용) | -1471.5 | 39.24 | 78.48 |
| 보류 oily, B1(오염 상태 계수 사용) | -1962.0 | 54.94 | 183.12 |

이동거리의 차이는 합성 가정에서 나타난 계산 결과다. 실제 0.4g·0.20 s 시험에서 위 화물의 변위를 측정한 자료: not found. 즉 표의 78.48 및 183.12 mm는 실제 관측으로 표시하지 않는다. 해석해를 기준으로 수치적분 구현의 오차를 측정하고, 서로 다른 적분 간격에서 수렴성을 확인하는 데만 활용한다.

### 6.3 측정 지표와 무효화 기준

1. 준정적 판정: $R_{s,d}$와 $R_{t,d,p}$, 차체/앵커/장비 capacity residual을 저장한다. 실제 개시값 $y=1$이면 관측된 상대 미끄럼 또는 전도 개시이고 $\hat y=1[R<0]$는 단순 onset 예측이다. False-safe rate = 실제 실패 중 잘못 안전 판정한 시험수 / 실제 실패 시험수; false-unsafe rate = 실제 비실패 중 잘못 실패 판정한 시험수 / 실제 비실패 시험수. 분모가 0이면 not applicable. 해당 정의는 본 보고서의 평가 계약 제안이다.
2. 평형 오차와 마진은 다른 양이다. 준정적 여유는 $R_s=F_{\max}-D$이고, 실제 물리 잔차는 $\epsilon_F=\|m\ddot{\mathbf x}-\sum \mathbf F_{\rm actual}\|$ (N)이다. $\epsilon_M=\|\dot{\mathbf H}_p-\sum \mathbf M_p\|$ (N·m)는 각운동량 변화까지 포함한 잔차이며, 정적 한계점의 모멘트 여유와 구별한다. 측정/추정한 실제 힘의 시계열이 없으면 $\epsilon_F$를 독립 검증했다고 할 수 없다. 비교 분모는 각 시점의 양의 $mg$ (N), 모멘트에는 $mg h_{\rm ref}$ (N·m) 등 사전 선언한 척도. 본 보고서의 제안이다.
3. 이동 $D_{\max}=\max_t|x(t)-x(0)|$, 종료 이동 $D_{\rm end}=|x(t_e)-x(0)|$ (mm 또는 m); 시험 자료가 어느 값을 보고하는지 구별하고, 불명확하면 'reported displacement'로 저장한다. 이동량 MAE는 $\sum_{i=1}^{n}|D^{pred}_i-D^{obs}_i|/n$ (mm), 분모 $n$은 독립 paired 관측이 있는 시험수. GDV의 45 mm가 엄밀한 maximum인지 end인지: not found. 자료 출처: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/
4. 보류 시험은 가능하면 다른 차체·화물·표면·매트·검사기관을 사용하고, baseline과 proposed는 같은 실제 가속도 및 기하 조건을 사용한다. 독립적으로 정적/운동 마찰, 실제 장력, 앵커 힘, CoG를 사전 측정한다. 시험실 내 위험한 한계조건 검증은 전문 시설에서 수행해야 한다. 물리 계측과 인증의 실무 근거: https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf
5. 반증: 오차 범위 밖에서 반복된 양의 onset 잔차와 실제 미끄럼/전도는 해당 준정적 모델/입력의 기각 사유. 충분히 지속된 시험에서 반복되는 음의 잔차와 실제 무이동은 단순 onset 가정 또는 저항 누락을 재검토한다. 단, 작은 이동 후 정상적으로 저지하는 직접 고정은 onset 실패와 시스템의 최종 containment 실패를 동일하게 취급하지 않는다. B1의 거리 오차가 사전에 합의한 측정 불확실도/운영 허용기준을 반복 초과하면 동적 모듈을 독립적으로 기각한다. 산업 전반의 보편적 허용 변위 mm, 오차 허용치, TAKT 전용 통계적 표본수: not found. 실험 한계의 근거: https://www.ccmta.ca/web/default/files/PDF/Report_18.pdf ; https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

## 7. TAKT 정차 후 판정 계약과 회귀 사례

이 절은 공개 기준을 사용한 합성 시나리오를 설계한 것이며 실제 운송시험 결과가 아니다.

### 7.1 최소 판정 절차

- 출발 후보마다 적재/하역 후 실제 잔여 freight 목록, 위치, 구속 연결, 차체 상태를 스냅샷으로 저장한다.
- 지지·차단·맞물림의 그래프를 재구성한다. 이웃 화물을 제거하면 그 화물이 제공하던 지지력은 즉시 비활성화한다. 같은 벽이나 앵커에는 연결별 힘 합을 검토한다.
- 적용 관할·화주 규칙의 기하, 장비 조건, 최소 라싱 수, 강도 등급 및 하중조합을 각각 검사한다. 동일 물리 상태도 rule_profile에 따라 별도 판정을 낼 수 있게 한다.
- 전체화물뿐 아니라 단일 취약 단위, 상층, 각 축에 대해 미끄럼·전도·구속강도·축중을 검사한다. 조건/필수 입력 미확인은 UNKNOWN으로, 입증된 위반은 FAIL로 구별한다.
- FAIL 또는 필수 UNKNOWN인 경우 운송 비용 최적화로 안전 제약을 우회하지 않고 재적재/재고정/다른 트레일러의 후보를 생성한다. 수정 시간과 운행 시간창을 다시 검토한다.

근거: DVSA §§1,2,5, https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars ; MB §5 https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf

### 7.2 코드 없이 재현 가능한 회귀 카드

| ID | 초기/변경 상태(합성) | 기대 결과/검사 대상 | 근거 URL |
|---|---|---|---|
| P1 | XL 인증 차체, 영국 규칙, 전후·측면 및 내부 간격 충족 → 중간 팔레트 하역 후 종방향 0.5 m 빈틈 | 초기 positive-fit 기하조건 통과 가능, 변경 후 그 조건 실패; 별도 구속/인증 적합 검사를 요구 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars |
| P2 | MB 적용 용기·차체에서 최하층 내부 공차 gap 20 mm → 40 mm | §5.2의 30 mm 조건을 초과, 동일한 부분 적재 방식으로 자동 PASS 불가 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| P3 | 스트랩 LC 2500 daN, 앵커 2000 daN, 해당 방향 요구 인장 2200 daN | 단순 직렬 연결 상한 위반; 스트랩 자체보다 앵커가 제약 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| P4 | 1000 kg rigid item, $h=1.0$ m, $b=0.3$ m, $\mu=0.6$, $c_y=0.5$, $c_z=1$, 별도 restraint 없음 | $R_s=+981$ N이지만 $R_t=-1962$ N·m. 전도 실패, 마찰 양수만으로 안전판정 금지 | https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf |
| P5 | 1000 kg, $\mu=0.6$, $c_d=0.5$, $c_z=1$에서 0.8로 하중조건 변경, 별도 restraint 없음 | $R_s=+981$ N → -196.2 N. 유효 정상력 변화 점검; 호주 수직조건의 단순화된 예시이지 전체 법정 시험 구현은 아님 | https://www.ntc.gov.au/sites/default/files/assets/files/Load-Restraint-Guide-2018.pdf |
| P6 | 트레일러 kingpin/축 지지거리 8 m; 빈차 4000 kg at x=4 m; 화물 4000 kg at x=2 m, 4000 kg at x=10 m. 앞쪽 화물 하역 | 총 질량 12000→8000 kg, axle 반력/중량환산 8000→7000 kg, kingpin 4000→1000 kg. 두 반력은 감소하지만 분포 및 최소 하중 조건은 바뀜. 별도 반례로 지지점 앞 x<0에 있는 화물을 하역하면 axle 반력은 증가 가능 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| P7 | 트랙터만 교체, 동일 trailer/freight/장치 | deck/contact/LC 데이터는 유지, coupling·축중·실제 제동 모델은 갱신. 법정 프로파일 변경이 없다면 설계가속도 불변 | https://www.ccmta.ca/web/default/files/PDF/Report-20.pdf |
| P8 | trailer 교체, 동일 트랙터/화물, 매트 없음 | 접촉쌍·앵커·인증 재판정, 기존 $\mu$ 자동 복사 금지 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |
| P9 | 미국 모델에서 첫 운행 50 mile 또는 후속 검사 조건 도래 | 검사 이벤트 생성 및 필요 조정; 봉인/검사불가 예외 별도 | https://www.govinfo.gov/content/pkg/CFR-2024-title49-vol5/xhtml/CFR-2024-title49-vol5-part392.html |
| P10 | GDV 보류 시험 5/6번 및 CCMTA 오염/건조 합성 펄스 | onset 분류와 이동거리 검증 계약의 차이. 실제 45 mm를 정적식 출력으로 오기하지 않음 | https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ ; https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |

P6의 수치에 대한 산식 확인: 초기 axle equivalent mass는 $(4000×4+4000×2+4000×10)/8=8000$ kg; 앞쪽 하역 후 $(4000×4+4000×10)/8=7000$ kg. 추가 축중 반례로 x=-1 m인 1000 kg 화물을 제거하면 axle equivalent mass가 125 kg 증가한다(동일 지지점 모델, 다른 질량·배치 합성). 이는 특정 차량의 실차 허용 적재를 나타내지 않는다.

최종 출력은 최소 마진 하나뿐 아니라 방향별 $R_s,R_t$, 기준/용량 ID, 문제 앵커와 gap, 관측 여부, 규칙 판정, 해당 화물 ID, 조치 소요시간, 기존 배치와의 변경 근거를 남긴다. 실측 계수와 설계 채택값을 구분하여 등록하고, UNKNOWN을 통과로 변환하지 않는다. 출처: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/4-ways-to-secure-a-load-in-an-hgv-or-goods-vehicle ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf

## 8. 실무와 연구 모델의 차이 및 남은 공백

학술적/기본 물리 모델은 주어진 질량·마찰·장력에서 연속적인 잔차를 계산한다. 실무 규정은 여기에 차체·포장 종류, 인증, 개수·최소 WLL, 정기 검사, 간격 및 적재 순서 같은 이산적 요구를 얹는다. 특히 고정장치의 예장력이 양쪽에서 균등하다고 가정하는 모델과 실제 장력 손실·재배치의 간극이 크다. Billing & Couture (1997), CCMTA Report 18은 한쪽에서 조인 라싱의 장력이 자동 균등화되지 않을 수 있으며 화물이 정착하면서 느슨해지고, 횡단 라싱이 화물의 종방향 이동 전에는 직접 저항을 제공하지 않는다고 기술한다. https://www.ccmta.ca/web/default/files/PDF/Report_18.pdf . 따라서 실제 장력 없이 LC×개수로 시작 마진을 계산하거나 하역 때 화물을 삭제만 하는 방법은 부적절하다.

논쟁적/조건부: EN 및 CTU의 규범적 마찰계수와 물리시험의 정적/운동계수를 서로 대체하지 않는다. GDV의 정적 계수는 해당 tie-down 개시시험을 설명하나, 움직인 후의 동적 거동과 강도 기준에는 별도 검증이 필요하다. 1997년 CCMTA 자료의 계수는 최근 차량과 재료의 검증된 보편상수로 볼 수 없다. https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ ; https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf

이번 조사에서 찾지 못한 항목을 명시한다.

| 요청한 근거 | 상태 및 후속 자료 |
|---|---|
| BMW/Škoda/Toyota/Hyundai 각 사업장의 실제 구속 규정 및 정차별 시간 분포 | not found; MB 지침은 다른 OEM에 자동 적용하지 않음 |
| 공개된 개별 차체·앵커·구속장치 인증의 전후 전체 힘-변위 raw trace | not found; MB 시험 절차는 공개 |
| 실제 다중 배송의 하역 전후 마찰/장력/거리 동시 측정, 트랙터 교체 대조시험 | not found |
| 측정 입력으로 동적 이동 mm를 전향 예측하고 다른 시험군에서 검증한 공개 OEM 데이터 | not found |
| 법적으로 보편적인 이동거리 허용 한계 mm 및 일반적 사고 확률 | not found; 배치의 허용 gap과 실측 이동 한계를 구분 |
| CCMTA Report 3/2/9 스캔 상세 수치, EN/VDI 전문 | not found 또는 접근 제한; 공개 PDF 링크·표준 카탈로그만으로 본문을 읽었다고 하지 않음 |
| 공개 자료의 명시적 데이터 재배포 라이선스 | not found (권리·제공자별 확인 필요) |

본 조사의 일부 PDF 화면 확인은 도구 cache miss로 실패했지만 추출 본문을 이용할 수 있었던 MB·CCMTA 7/18 자료는 그 범위에서 읽었다. 북미 법령 공식 2025 CFR의 검색 추출은 확인했으나 일부 직접 열기 요청은 실패하여 Cornell 및 FMCSA 안내도 교차 참조했다. 호주 2018/2025 자료와 한국·일본 교육/법령 자료는 공개 검색 추출 및 안내 페이지로 범위를 파악했으며 모든 조항의 전문 법적 대조를 완료한 것은 아니다. 검증 fixture 정식 채택 전 원본 및 관할 최신 시행 조항을 확인할 것을 권고한다.

## 9. 이 관점이 우리 사례에 바꾸는 것 — 권고와 출처 매핑

| TAKT에 반영할 변경 | 근거/증거 종류 | 출처 URL |
|---|---|---|
| rule_profile에 관할, 화주, 판본, 강도등급별 가속도 및 검사 요구 분리 | 법정/현장 지침 | https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol5/xhtml/CFR-2025-title49-vol5-sec393-102.html ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| stop 후 빈틈·차단·상층·구속망 재구성, 재고정시간 비용화 | OEM 및 다중 배송 관행 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars |
| trailer 인증/앵커/deck, tractor 결합·제동, freight 질량·CoG·지지면 분리 | 제조사/OEM/실차 연구 | https://www.cargobull.com/en/use/beverages/s-cs-universal ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report-20.pdf |
| LC·STF·WLL·실제 장력·공유 용량을 분리 | 장비 안내/법정 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/4-ways-to-secure-a-load-in-an-hgv-or-goods-vehicle ; https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol5/xhtml/CFR-2025-title49-vol5-sec393-106.html |
| 접촉면별 정적/운동 마찰, 오염·매트·하중·시험법을 데이터화 | 실물시험 및 산업 표준 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; https://doi.org/10.4271/2002-01-3104 ; https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-2700-blatt-14-securing-of-loads-on-road-vehicles-determination-of-coefficients-of-friction-1 |
| 미끄럼·전도·축중·장치 강도 각각의 마진과 fail reason | 준정적 원리 및 OEM 지침 | https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| 미국 검사 이벤트와 가혹 제동 후 재점검 | 법정 및 현장 지침 | https://www.govinfo.gov/content/pkg/CFR-2024-title49-vol5/xhtml/CFR-2024-title49-vol5-part392.html ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security |
| 6회 GDV 데이터의 kgf/daN 명시, 실측값 freeze 및 onset 회귀, 동적 거리 별도 시험 | 공개 시험, 단위 감사 및 제안 | https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ |
| 실제 검증과 합성 수치 검산을 따로 등록하고 원자료 권리·접근·불확실성 명시 | 산업 연구 자료의 제한 | https://www.ccmta.ca/en/national-safety-code ; https://www.ccmta.ca/web/default/files/PDF/Report_18.pdf |
