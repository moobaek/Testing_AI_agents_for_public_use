---
id: Q106-webgpt
question_id: Q106
domain: logistics
source: webgpt
title: JIS 순서 변경에 대비한 라인사이드 버퍼
origin: platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md — 고정 버퍼 분과 교란 레버의 현실화
---
# Q106 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a560b-f46c-83e8-bfbb-c2d348c425d4](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a560b-f46c-83e8-bfbb-c2d348c425d4)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# JIS 시퀀스 변경에 대비한 라인사이드 버퍼 크기 산정의 근거

## 핵심 결론

자동차 JIS에서 “시퀀스 변경 때문에 필요한 라인사이드 버퍼”를 직접 산정하는 공개 표준식은 **찾지 못했다(not found)**. 가장 강한 정량 근거는 차량 차체 재시퀀싱 연구에서 나온 **sequence displacement(순서 변위)** 기반의 버퍼 산정법이고, 이를 JIS 부품 버퍼에 적용하려면 “차량 순번 → 해당 차량이 요구하는 부품 variant → 그 variant가 차지하는 실제 공간 → 공급사가 마지막으로 순서를 변경할 수 있었던 시점”을 명시적으로 연결해야 한다. Inman의 AS/RS 연구와 Meissner의 후속 정리는 완전 임의접근(random access) 버퍼에서 원래 순서를 100% 복구하려면 최대 양의 sequence displacement에 1을 더한 크기가 필요하다고 한다. 그러나 이 결과는 **차체 버퍼**에 관한 것이며, FIFO 랙·mix-bank·수동 재배열 한계가 있는 **라인사이드 부품 버퍼**에 그대로 옮길 수는 없다. [1](https://www.tandfonline.com/doi/abs/10.1080/0020754031000069599) [2](https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf)  
원문: Inman, R.R. (2003), *International Journal of Production Research*, 41(5), 847–863, [DOI](https://doi.org/10.1080/0020754031000069599); Meissner, S. (2010), *Logistics Research*, 2, 45–53, [공개 PDF](https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf).

또한 JIS에서 실제로 보호해야 하는 것은 “초기 계획과 최종 조립 순서의 차이 전체”가 아니라 **공급사에게 확정 또는 변경된 JIS call-off가 전달된 뒤 발생한 순서 변경**이다. UN/EDIFACT DELJIT은 고객이 공급사에 “precise delivery sequence”와 JIT 스케줄을 전달하는 메시지로 정의되고, VDA 4986은 자동차 제조사에서 공급사로 보내는 JIS call-off 데이터 교환을 정의한다. Volkswagen의 공개 DELJIT/SYNCRO 가이드는 새 call-off, 변경, 취소, 대체, 재주문 상태와 조립라인 sequence number, recording-point 날짜·시간을 별도 필드로 둔다. 따라서 freeze 이후의 변경 이력까지 기록하지 않으면 “버퍼가 흡수해야 했던 sequence risk”를 관찰할 수 없다. [3](https://service.unece.org/trade/untdid/latest/trmd/deljit_c.htm) [4](https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03) [5](https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/delivery_call_offs/deljit___syncro___jis_call_off_data_v3_1/9_DELJIT_SYNCRO_-_JIS-call-off_data_en.pdf)  
공식 사양: [UNECE DELJIT D.23A](https://service.unece.org/trade/untdid/latest/trmd/deljit_c.htm), [VDA 4986](https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03), [Volkswagen EDI 문서 목록](https://www.vwgroupsupply.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_30.html).

따라서 귀하의 시뮬레이터에서는 현재 `(plant,item)` 단일 재고량만으로는 이 문제를 검증할 수 없다. 필요한 최소 추가 상태는 **release revision별 vehicle/order identity, part variant, sequence position, release timestamp, 실제 point-of-use 순서, 그리고 버퍼 내 각 물리 단위의 위치/접근 가능성**이다. 이는 회계상의 재고 수량 배분과 다른 물리적 identity 상태다. 이 설계는 아래 문헌의 관찰단위와 공식 EDI 정보구조를 직접 반영한 제안이며, 현재 TAKT에서 실증된 결과는 아니다. [6](https://link.springer.com/article/10.1007/s10696-021-09430-x) [5](https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/delivery_call_offs/deljit___syncro___jis_call_off_data_v3_1/9_DELJIT_SYNCRO_-_JIS-call-off_data_en.pdf)

## 결정량, 관찰단위, 의사결정 시점

문헌에서 확립되어 있는 기본 관찰량은 개별 차량 또는 주문 \(i\)의 **sequence displacement**이다. Meissner 및 후속 ILVS 연구에서는

\[
SD_i = pos_i^{actual}-pos_i^{reference}
\]

로 두며, \(SD_i>0\)이면 해당 차량이 기준 순서보다 뒤로 밀린 것이고 \(SD_i<0\)이면 앞당겨진 것이다. 전체 sequence adherence도

\[
SA=1-\frac{1}{n}\sum_{i=1}^{n}v_i
\]

형태로 정의되며, \(v_i\)는 해당 주문이 sequence violation인지 나타내는 지시변수다. [6](https://link.springer.com/article/10.1007/s10696-021-09430-x) [7](https://informs-sim.org/wsc22papers/174.pdf)

귀하의 목적에는 기준 순서를 단순한 “최초 계획”이 아니라 **JIS 공급사가 마지막으로 정상 변경할 수 있었던 release revision**으로 잡는 것이 더 적절하다. 다음과 같이 정의하는 것이 재현 가능하다.

\[
SD_{ik}(t_0)
=
pos^{actual}_{i}
-
pos^{release}_{i}(t_0),
\]

여기서 \(i\)는 차량/작업지시, \(k\)는 JIS 부품 family, \(t_0\)는 공급사가 추가 비용이나 이미 출하된 물류의 재작업 없이 변경할 수 있는 마지막 의사결정 시점이다. \(pos^{release}_i(t_0)\)는 그 시각까지 실제로 공급사가 알고 있던 sequence다. 이는 Volkswagen DELJIT/SYNCRO가 amendment, cancellation, replacement와 sequence number를 별도로 전송하도록 한 정보구조와 일치한다. [5](https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/delivery_call_offs/deljit___syncro___jis_call_off_data_v3_1/9_DELJIT_SYNCRO_-_JIS-call-off_data_en.pdf)

freeze horizon은 문헌에 하나의 보편적 숫자로 정해져 있지 않다. 운영 정의로는

\[
F_{ik}=t^{use}_{ik}-t_0
\]

가 가장 명확하다. \(t^{use}_{ik}\)는 차량 \(i\)가 부품 \(k\)를 실제 장착 지점에서 필요로 할 예정 시각이다. 공급사 생산·적재·수송·하역·라인공급이 이미 되돌릴 수 없는 단계에 들어갔다면 \(t_0\)는 그보다 앞선 마지막 수정 가능 시점이어야 한다. ILVS 문헌은 초기 sequencing이 통상 생산 수일 전에 수행되고 공급사에 전달된다고 보고하며, 공급 정보 리드타임이 부품 배송 리드타임보다 길어야 한다고 설명한다. [6](https://link.springer.com/article/10.1007/s10696-021-09430-x) [8](https://www.sciencedirect.com/science/article/pii/S0377221720308638)

라인사이드 버퍼 결정량은 한 숫자로 끝내지 않는 것이 중요하다. 최소한 \(B_k\), 즉 **차량 등가(vehicle-equivalent) 슬롯 수**, 그리고 \(A_k\), 즉 **실제 허용 바닥·랙 공간**을 동시에 가져야 한다. 부품 variant \(v\)가 차지하는 공간을 \(a_v\), 버퍼에 보유한 수량을 \(x_v\)라 하면 물리적으로는

\[
\sum_v a_v x_v\le A_k
\]

가 필요하다. 이 식 자체는 본 보고서의 모델링 제안이지만, variant별 크기·중량·용기와 line-side space를 명시적으로 고려해야 한다는 것은 자동차 line-feeding 연구에서 확립되어 있다. Sali와 Sahin은 component volume과 variant diversity를 line stocking, kitting, sequencing 선택의 핵심 변수로 모델링했고, Baller 등은 실제 자동차 사례에서 flexible line-side spacing을 MILP의 제약으로 직접 다뤘다. [9](https://www.sciencedirect.com/science/article/pii/S0925527316000104) [10](https://ideas.repec.org/a/eee/proeco/v174y2016icp54-67.html) [11](https://econpapers.repec.org/article/eeeproeco/v_3a222_3ay_3a2020_3ai_3ac_3as092552731930307x.htm)  
참고: Sali, M. & Sahin, E. (2016), *International Journal of Production Economics*, 174, 54–67, [DOI](https://doi.org/10.1016/j.ijpe.2016.01.009); Baller, R., Hage, S., Fontaine, P. & Spinler, S. (2020), *International Journal of Production Economics*, 222.

## freeze, 재시퀀싱 한계, variant 공간을 함께 넣는 방법

**확립된 경우는 random-access AS/RS이다.** 계획순서와 버퍼 진입 직전 실제순서를 비교하여 각 차량의 \(SD_i\)를 계산하고, 완전 복구가 필요할 때 필요한 AS/RS 크기는

\[
B_{100\%}=SD_{\max}^{+}+1,
\qquad
SD_{\max}^{+}=\max_i\{\max(SD_i,0)\}.
\]

Meissner는 이 식을 Inman의 결과로 정리하며, 필요한 입력은 “실제 sequence”와 “복구해야 할 planned sequence” 두 가지라고 명시한다. [2](https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf) [1](https://www.tandfonline.com/doi/abs/10.1080/0020754031000069599)

이 식이 그대로 성립하는 전제는 강하다. 각 저장 위치에 임의접근할 수 있어야 하고, 해당 차량/부품을 정확히 식별할 수 있어야 하며, 목표가 원래 순서의 완전 복구여야 한다. mix-bank는 각 lane이 FIFO이고, pull-off table은 제한된 overtaking만 가능하므로 같은 \(SD_{\max}+1\) 식으로 정확히 크기를 구할 수 없다. Meissner는 mix-bank의 필요한 크기가 buffer configuration, input sequence, buffer content에 동적으로 의존하므로 시뮬레이션이 필요하다고 명시한다. Boysen, Scholl, Wopperer의 2012년 survey도 resequencing 문제를 objective, horizon, trigger, physical mechanism 등에 따라 구분하며, Boysen, Golle, Rothlauf은 pull-off table의 제한적 재시퀀싱을 별도의 조합최적화 문제로 다룬다. [2](https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf) [12](https://www.sciencedirect.com/science/article/abs/pii/S0377221711007284) [13](https://link.springer.com/article/10.1007/BF03342757)  
참고: Boysen, N., Scholl, A. & Wopperer, N. (2012), *European Journal of Operational Research*, 216(3), 594–604; Boysen, N., Golle, U. & Rothlauf, F. (2011), *Business Research*, 4, 276–292, [DOI](https://doi.org/10.1007/BF03342757).

따라서 귀하의 라인사이드 JIS 부품 버퍼에는 **접근 그래프**를 명시하는 편이 안전하다. 예를 들어 FIFO rack이면 선두 unit 외에는 접근 불가, \(r\)-deep pick face이면 앞의 \(r\)개 중 선택 가능, 별도 수동 overflow zone이 있으면 그 zone에 들어간 unit만 임의 교체 가능하다고 정의한다. 그런 다음 실제 release revision의 부품열을 버퍼에 넣고, 실제 조립열을 소비하며, 허용된 동작만으로 필요 variant를 꺼낼 수 있는지를 DES로 평가한다. 이 접근은 “online resequencing은 미래 입력을 완전히 알지 못한 상태에서 매 cycle dispatch 결정을 내려야 한다”는 Lübben, Pries, Sikora의 문제 설정과 일치한다. [14](https://www.sciencedirect.com/science/article/pii/S0360835222008452)  
Lübben, M., Pries, S. & Sikora, C.G.S. (2023), *Computers & Industrial Engineering*, 175, 108857, [DOI](https://doi.org/10.1016/j.cie.2022.108857).

freeze horizon은 이 DES의 scenario 생성 단계에 들어가야 한다. 한 차량 \(i\)에 대해 assembly 24시간 전, 12시간 전, 6시간 전 등 각 시점에 실제 공급사가 받은 마지막 release를 복원하고, 이후 실제 조립 순서까지의 \(SD_i(h)\) 분포를 추정한다. 즉 “전체 공정에서 생긴 sequence scrambling”이 아니라 **해당 horizon 이후에 생긴 residual scrambling**을 사용해야 한다. frozen sequence도 내부 사건과 기술 제약 때문에 실제로 갱신될 수 있다는 자동차 planning 연구와, Volkswagen이 amendment/cancellation을 JIS 메시지에 지원하는 사실이 이 구분을 뒷받침한다. [15](https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/77302/eth-7891-02.pdf) [5](https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/delivery_call_offs/deljit___syncro___jis_call_off_data_v3_1/9_DELJIT_SYNCRO_-_JIS-call-off_data_en.pdf)

variant-dependent space는 sequence capacity와 분리해서 검증해야 한다. sequencing은 line-side inventory와 공간을 줄이는 목적으로 사용되지만, line-side에는 물리적으로 제한된 공간이 있고 variant의 부피·용기 규격에 따라 필요한 footprint가 달라진다. Emde와 Polten은 생산 sequence가 line-side bin 재고의 최대값을 직접 결정한다고 모델링했고, Sali·Sahin 및 Sali·Sahin·Patchong은 component volume과 diversity가 line stocking/kitting/sequencing의 상대 성능을 바꾼다고 보고했다. 따라서 “10 vehicles of buffer”와 “10개의 동일 크기 슬롯”을 동일시하면 안 된다. [16](https://ideas.repec.org/a/spr/jsched/v22y2019i6d10.1007_s10951-019-00606-w.html) [17](https://www.tandfonline.com/doi/full/10.1080/00207543.2014.944630) [18](https://ideas.repec.org/a/taf/tprsxx/v53y2015i5p1439-1459.html)

## 보고된 수치와 전이 가능 조건

아래 수치들은 서로 다른 의사결정 층과 설비를 측정한 것이므로 하나의 보편 범위로 합치면 안 된다.

| 출처의 보고값 | 단위·분모 | 무엇을 의미하는가 | 귀하의 보드로 전이 가능한 조건 |
|---|---:|---|---|
| Meissner의 예제 mix-bank: 총 40 places, 4 lanes×10; 초기 fill 70%; sensitivity 20–90%; 최고 성능은 대략 50%, overtaking lane 포함 시 50–70% | 차체 저장위치 비율 | 제한적 FIFO resequencing의 예제 simulation | lane 구조, overtaking 규칙, input \(SD\) 분포가 유사할 때만. line-side JIS 부품의 직접 benchmark는 아님. [2](https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf) |
| 실제 OEM 사례의 AS/AR: 653 slots, 거의 50%가 resequencing용; \(T=400\) cycles를 ML target threshold로 사용; 목표 \(SA>95\%\) | 차체 slots, assembly cycles | 해당 공장의 physical resequencing capability | site-specific expert 설정. 부품 buffer 크기나 일반 산업표준으로 전이 불가. [6](https://link.springer.com/article/10.1007/s10696-021-09430-x) |
| Mercedes-Benz JIS Monitoring 매뉴얼 예: lineside buffer min 5, max 10 vehicles; 별도 JIS buffer min 5, max 20; transport 10 min = 10 vehicles at 60 s/vehicle; warning 10 min = 10 vehicles | 차량 등가 수, 분 | 공식 supplier-monitoring의 계산 예 | **예시 설정**이지 표준 최소치가 아니다. 동일 takt, transport, unloading 구조일 때 산술 방식만 전이 가능. [19](https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf) |
| 남독일 seat JIS 사례: 15 seat sets/FTL, 평균 약 15분마다 운송, 18 km, takt 55/60/65 s, 이에 따른 delivery period 13.75/15/16.25 min | seat sets/트럭, km, s/vehicle | 실제 JIS 동기화 사례 | seat-like bulky module, shuttle transport, 유사 takt/거리에서만. sequence-change reserve 자체를 산정한 연구는 아님. [20](https://link.springer.com/article/10.1007/s11573-021-01049-6) |
| Hottenrott et al.: 실제 51 shifts; failure probability를 고려한 robust sequence가 industry solution 대비 expected work overload 72%, 기존 literature approach 대비 80% 감소 | 51 shifts, expected overload | sequence를 사전에 robust하게 만드는 효과 | buffer-size 결과가 아니라 “failure-aware planning이 downstream disruption을 줄인다”는 근거. [8](https://www.sciencedirect.com/science/article/pii/S0377221720308638) [21](https://portal.fis.tum.de/en/publications/robust-car-sequencing-for-automotive-assembly/) |

freeze horizon 역시 보고값이 넓다. Meissner는 stable order sequence 개념을 “예: 며칠” 동안 frozen한다고 설명하고, ILVS 사례 연구는 initial sequencing이 최소 3–4일 전에 이루어진다고 보고한다. 한 ETH 자동차 공급망 연구는 약 1주 전 일일 schedule이 “pearl chain”으로 변환되고, 그 1일 생산 sequence가 daily DELJIT call-off로 JIS 공급사에 전달된 사례를 서술한다. 반면 다른 자동차 OEM delivery-schedule 연구에서는 assembly sequence가 2주 동안 고정된다고 보고한다. 이 차이는 오류가 아니라 **서로 다른 planning layer와 기업 프로세스**를 관찰한 것이다. 따라서 귀하의 모델에서 freeze horizon을 3일, 7일, 14일 중 하나로 문헌에서 가져오는 것은 근거가 부족하다. 실제 board에 넣을 값은 해당 supplier signal의 timestamp와 소비 시각에서 직접 측정해야 한다. [2](https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf) [6](https://link.springer.com/article/10.1007/s10696-021-09430-x) [15](https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/77302/eth-7891-02.pdf) [22](https://www.sciencedirect.com/org/science/article/pii/S0144357724000343)

산업적으로도 “sequence가 완전히 고정된다”는 표현은 과도하다. Hottenrott, Waidner, Grunow은 sequence가 수일 전에 공급사에 전달되지만 단기 품질문제·missing parts로 차량이 빠지고 뒤 차량이 당겨지는 현상을 실데이터에서 다루며, 실제 51개 shift로 robust sequencing을 평가했다. 따라서 freeze는 “변경이 물리적으로 불가능해지는 시점”보다 “변경 비용과 공급사 노출 위험이 급격히 커지는 commitment boundary”로 모델링하는 편이 문헌과 더 잘 맞는다. [8](https://www.sciencedirect.com/science/article/pii/S0377221720308638)

## 공개 검증자료와 확인된 한계

실제 날짜가 붙은 **조립 sequence와 그 조립 sequence에 대응하는 supplier JIS release revision history가 함께 들어 있는 공개 운영 데이터셋은 이번 조사에서 not found**였다. 공개된 가장 가까운 자료들은 각각 중요한 일부를 제공하지만, 두 데이터 축을 연결하지는 않는다.

Volkswagen Group의 공개 EDI implementation guide는 실제 시스템에서 쓰는 JIS message semantics를 검증하기에 가장 유용하다. DELJIT/SYNCRO 3.4에는 assembly-line sequence number, 새 레코드·변경·취소·대체·재주문 상태가 정의되어 있고, DTM에 `CCYYMMDDHHMM` 형식의 recording-point timestamp를 사용할 수 있으며 예시 날짜·시간도 실려 있다. 공개 웹에서 문서를 열 수 있다. 그러나 이는 **메시지 규격과 예제**이지 실제 생산기간의 release log가 아니다. [23](https://www.vwgroupsupply.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_30.html) [5](https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/delivery_call_offs/deljit___syncro___jis_call_off_data_v3_1/9_DELJIT_SYNCRO_-_JIS-call-off_data_en.pdf)  
공식 페이지: [Volkswagen Supplier EDI](https://www.vwgroupsupply.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_30.html).

Mercedes-Benz의 JIS Toolbox Supplier Edition 매뉴얼도 공개 접근 가능한 검증자료다. buffer monitoring은 current buffer status, latest delivery, assembly-location vehicle을 보여주며, 매뉴얼 예시는 line-side/JIS buffer와 transport lead-time을 차량 등가로 변환하는 계산을 포함한다. 다만 실제 monitoring 기능의 사용 가능 여부는 해당 공장·JIS commodity·supplier와의 설정에 의존하고, 공개 화면에는 “Tuscaloosa TEST SYSTEM”·simulation mode 같은 예시가 포함되어 있으므로 이를 실제 Tuscaloosa 운영기록으로 취급하면 안 된다. [19](https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf)

ROADEF 2005 Renault car-sequencing benchmark는 공개 재현 실험에는 매우 좋지만 귀하가 요구한 데이터에는 부족하다. 공식 challenge는 A/B/X instance와 checker를 공개하며, Renault가 제공한 실제 factory-derived data를 기반으로 했고 프랑스 페이지는 challenge와 연구 목적으로 제공한다고 명시한다. 그러나 일부 ratio constraint와 objective hierarchy는 새로운 구성을 시험하기 위해 수정되었고, dataset은 static car-sequencing instance이지 시간순 JIS call-off revision이나 supplier release log가 아니다. [24](https://roadef.org/challenge/2005/en/sujet.php) [25](https://roadef.org/challenge/2005/fr/sujet.php) [26](https://roadef.org/challenge/2005/files/review.pdf)  
공식 자료: [ROADEF 2005 Challenge](https://roadef.org/challenge/2005/en/sujet.php).

실데이터를 사용한 연구는 더 많지만 데이터 접근성이 부족하다. Hottenrott et al.은 major European OEM의 51 shift를 사용했지만 공개 raw sequence/release log는 찾지 못했다. 또 한 자동차 OEM 연구는 2017–2019년 1,650만 개 delivery-schedule record를 분석했고, 최근 연구는 supplier별 278,000–11,600,000개 schedule record를 사용했지만, 이들은 수량·demand date·plan-received date 같은 delivery schedule history이며 동일 차량의 assembly sequence와 JIS release history가 연결된 공개 dataset은 아니다. [8](https://www.sciencedirect.com/science/article/pii/S0377221720308638) [22](https://www.sciencedirect.com/org/science/article/pii/S0144357724000343) [27](https://www.tandfonline.com/doi/full/10.1080/09537287.2025.2526606)

따라서 외부 validation의 현실적인 계층은 “공개된 실제 메시지 구조로 instrumentation을 검증 → 공개/static car-sequencing instance로 resequencing 알고리즘을 검증 → 귀하의 simulator에서 timestamped release/assembly histories를 생성하여 end-to-end 성능을 검증”이다. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 이름을 board가 참조한다는 사실만으로 실제 공장 데이터 validation을 주장해서는 안 된다.

## 재현 가능한 OOS·라인손실 비교

귀하의 경우에는 buffer-sizing 방법 자체를 다음과 같이 pre-register하는 것이 가장 깔끔하다. 이는 문헌에서 직접 보고된 알고리즘이 아니라, 위 근거를 귀하의 DES와 paired-seed 실험 구조에 맞춘 **제안 방법**이다.

calibration seed set에서 각 JIS part family \(k\)에 대해 supplier commitment time \(t_0\)의 release sequence와 실제 point-of-use sequence를 보존한다. 각 후보 버퍼 크기 \(B_k\), 물리공간 \(A_k\), 허용 resequencing rule \(R_k\)에 대해 실제 revision stream을 replay하고 다음 두 1차 지표를 계산한다.

\[
OOS_k
=
\sum_{n}
\mathbf 1
\left[
v^{need}_{kn}
\notin
\mathcal A_k(n;B_k,R_k)
\right],
\]

여기서 \(v^{need}_{kn}\)는 assembly position \(n\)에서 필요한 variant, \(\mathcal A_k\)는 그 시점에 버퍼에서 **합법적으로 접근 가능한** variant 집합이다. 한 차량당 하나의 부품을 쓰는 family라면 결과를 “OOS parts per 100 vehicles”와 “OOS parts per sequence-disruption event” 둘 다 보고하면 denominator가 명확해진다. line-side part가 한 차량에 여러 개 쓰이면 unit 수를 그대로 denominator에 사용해야 한다.

두 번째 지표는 disruption \(d\)별 잃은 라인 시간이다.

\[
LM_d
=
0.5
\sum_{t\in W_d}
\mathbf 1
[
\text{line blocked at tick }t
\text{ because required JIS variant is inaccessible}
]
\quad\text{minutes},
\]

귀하의 tick이 30초이므로 계수 0.5가 붙는다. 중요한 점은 “어떤 재료라도 부족해서 batch가 못 뜬 모든 tick”을 JIS 손실로 세면 안 된다는 것이다. batch start가 모든 component 동시가용성을 요구하므로, JIS variant가 원인인 tick을 별도로 instrument하거나, 해당 missing condition만 제거한 counterfactual에서 line이 즉시 start 가능했는지를 판별해야 한다. 그렇지 않으면 기존 line-stoppage ledger와 JIS disruption 효과가 혼합된다.

**baseline**은 현재 line-side capacity를 고정하고 release sequence를 FIFO로 소비하며 추가적인 sequence-change reserve나 resequencing을 허용하지 않는 정책으로 둔다. 현재 simulator에 sequence identity가 없으므로, 먼저 동일 재고량을 유지한 채 identity와 release/arrival event만 추가하는 “instrumentation-only baseline”을 만들어야 한다. 이것이 기존 비용·OTIF를 변화시키지 않는지 확인한 뒤 buffer 정책을 비교해야 한다.

**proposed arm**은 calibration seeds에서 선택한 \(B_k^\*\), \(A_k\), \(R_k\)를 고정한 뒤 held-out seed pairs에 그대로 적용한다. \(B_k^\*\)는 random-access인 경우 \(SD_{\max}^{+}+1\)을 후보 상한으로 둘 수 있고, 실제 line-side가 FIFO 또는 제한적 접근이면 각 후보 \(B\)를 DES로 sweep하여 미리 정한 service target을 만족하는 최소값을 택하는 편이 타당하다. random-access가 아닌 경우 단순히 \(SD\) quantile을 capacity로 치환하는 것은 이론적으로 보장되지 않는다. [2](https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf) [13](https://link.springer.com/article/10.1007/BF03342757) [14](https://www.sciencedirect.com/science/article/pii/S0360835222008452)

held-out case는 **버퍼 크기를 고르는 데 사용하지 않은 전체 seed pairs**여야 한다. 동일 seed에서 baseline과 proposed를 paired 비교하면 귀하의 기존 실험 규약과 맞고, calibration과 evaluation 사이의 정보누출을 막을 수 있다. 추가 stress test로 다른 board를 사용할 수 있지만, 그것은 “site transfer test”이지 원래 board에서의 hold-out validation과 동일하게 취급해서는 안 된다.

이 방법을 반증하는 결과도 사전에 명시할 수 있다. held-out seed pairs에서 proposed buffer가 baseline보다 **OOS parts/disruption을 줄이지 못하거나**, 더 중요하게 **lost line minutes/disruption을 줄이지 못하면**, sequence-displacement 기반 sizing은 귀하의 시스템에 유효하지 않다고 판정해야 한다. OOS가 줄어도 lost minutes가 줄지 않으면 “순서가 더 예뻐졌을 뿐 생산손실을 줄이지 못한 것”이므로 실패다. 또한 효과가 허용 line-side 공간을 초과하거나, 문헌에서 가정하지 않은 임의재배열을 허용해야만 나타나거나, 새 blocked orders·법규 위반을 만든다면 역시 채택 근거가 없다. 마지막으로 terminal에 열린 overdue work order의 tardiness가 0인 현재 장부 의심사항은 JIS buffer 검증과 별도로 open-overdue count를 병기해야 하며, 이 flaw를 고쳐서만 개선이 보이는 경우에는 “기존 ledger하의 정책 개선”이라고 주장하면 안 된다.

## 권고와 근거

| 귀하의 경우에 대한 권고 | 지원 근거 |
|---|---|
| 버퍼를 “재고 개수”가 아니라 `vehicle/order × part-family × release-revision` 단위로 계측하고 release timestamp를 보존 | UN/EDIFACT DELJIT, VDA 4986, Volkswagen DELJIT/SYNCRO의 sequence·amend/cancel 구조. [3](https://service.unece.org/trade/untdid/latest/trmd/deljit_c.htm) [4](https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03) [5](https://www.vwgroupsupply.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/delivery_call_offs/deljit___syncro___jis_call_off_data_v3_1/9_DELJIT_SYNCRO_-_JIS-call-off_data_en.pdf) |
| random-access인 경우만 \(B_{100\%}=SD_{\max}^{+}+1\)을 직접 사용 | Inman (2003); Meissner (2010). [1](https://www.tandfonline.com/doi/abs/10.1080/0020754031000069599) [2](https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf) |
| FIFO/mix-bank/제한적 pick-face는 동일 식 대신 실제 접근규칙을 DES에 넣어 sizing | Meissner의 mix-bank simulation 필요성; Boysen et al. resequencing 연구; Lübben et al. online resequencing. [2](https://www.bvl.de/files/1951/1988/1852/1865/12159_2010_Article_26.pdf) [13](https://link.springer.com/article/10.1007/BF03342757) [14](https://www.sciencedirect.com/science/article/pii/S0360835222008452) |
| freeze horizon은 외부의 “3일/1주/2주”를 복사하지 말고 실제 call-off timestamp에서 측정 | ILVS·pearl-chain 사례와 OEM별 freeze 차이. [6](https://link.springer.com/article/10.1007/s10696-021-09430-x) [15](https://www.research-collection.ethz.ch/bitstream/handle/20.500.11850/77302/eth-7891-02.pdf) [22](https://www.sciencedirect.com/org/science/article/pii/S0144357724000343) |
| 차량등가 capacity와 variant별 물리공간 constraint를 동시에 둠 | Sali & Sahin; Baller et al.; Emde & Polten의 line-side space/inventory 모델. [9](https://www.sciencedirect.com/science/article/pii/S0925527316000104) [11](https://econpapers.repec.org/article/eeeproeco/v_3a222_3ay_3a2020_3ai_3ac_3as092552731930307x.htm) [16](https://ideas.repec.org/a/spr/jsched/v22y2019i6d10.1007_s10951-019-00606-w.html) |
| 최종 판정은 held-out paired seeds에서 `OOS parts/disruption`과 `lost line minutes/disruption`으로 하며, 후자가 줄지 않으면 방법을 기각 | sequence stability가 실제 assembly/material disruption과 연결된다는 Hottenrott et al.의 실증 및 sequence-resequencing 문헌. [8](https://www.sciencedirect.com/science/article/pii/S0377221720308638) [6](https://link.springer.com/article/10.1007/s10696-021-09430-x) |
