---
id: Q101-webgpt
question_id: Q101
domain: logistics
source: webgpt
title: 수요 사전 통보와 예측 오차의 분리
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 예측 오차 크기 레버 없음
---
# Q101 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a554d-1d40-83ee-a2a4-a320a5fa7229](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a554d-1d40-83ee-a2a4-a320a5fa7229)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 배송까지 남은 시간별 예측오차 모델링에 대한 근거

## 결론과 운영적 정의

배송·생산 의사결정에서 예측오차를 하나의 고정 분포로 두기보다 **동일한 목표 수요기간(target delivery period)에 대해 배송까지 남은 시간 \(h\)별로 조건부 분포를 다르게 두는 것**은 이론적으로도, 자동차 공급망의 실증자료에서도 근거가 있다. 가장 직접적인 고전적 근거는 Heath & Jackson의 *Martingale Model of Forecast Evolution*이다. 그들은 시점 \(s\)에서 미래 시점 \(t\)의 수요예측을 \(D_{(s,t)}\)로 정의하고, 같은 목표 \(t\)에 대한 연속 예측의 변화
\[
\epsilon_{s,t}=D_{(s,t)}-D_{(s-1,t)}
\]
를 정보 도착에 따른 forecast update로 모델링했다. 예측이 당시 정보집합에 대한 조건부기대값이라면 이러한 연속 예측은 마팅게일을 이루고, 예측 업데이트의 공분산 구조가 안전재고 분석의 핵심 입력이 된다. 이 논문은 David C. Heath & Peter L. Jackson, 1994, *IIE Transactions*, 26(3), “Modeling the Evolution of Demand Forecasts with Application to Safety Stock Analysis in Production/Distribution Systems”이다. (<https://www.math.cmu.edu/~heath/download/JournalArticle.pdf>) DOI/원문: https://doi.org/10.1080/07408179408966604 ; https://www.math.cmu.edu/~heath/download/JournalArticle.pdf

당신의 시뮬레이션에 대응시키면 관측 단위는 **plant × item × target delivery/consumption bucket × forecast vintage**가 가장 자연스럽다. 목표기간 \(t\)에 실제로 소비·요구된 수량을 \(Y_t\), 목표까지 \(h\) 틱 또는 시간 남은 시점에 보인 예측을 \(\hat Y_{t|t-h}\)라 두면
\[
e_{t,h}=Y_t-\hat Y_{t|t-h}
\]
가 \(h\)-단계 예측오차다. 중요한 점은 \(h\)가 다른 관측들이 **서로 다른 목표기간의 rolling forecast가 아니라 같은 \(t\)를 향하는 fixed-event vintages**여야 한다는 것이다. Nordhaus가 forecast revisions의 효율성을 분석할 때도 바로 이 구분을 강조하며, 동일 사건에 대한 예측 수정(fixed-horizon/fixed-event forecasts)을 서로 다른 사건에 대한 rolling forecasts와 구별한다. William D. Nordhaus, 1987, *Review of Economics and Statistics*, 69(4), 667–674. (<https://elischolar.library.yale.edu/cowles-discussion-paper-series/1015/>; <https://ideas.repec.org/a/tpr/restat/v69y1987i4p667-74.html>) https://doi.org/10.2307/1935962

의사결정 시점의 정보집합은 반드시 “그때 실제로 알 수 있었던 것”으로 제한해야 한다. 예를 들어 현재 재고, 이미 출발한 트럭, 당시 공개된 생산계획·call-off, 캘린더, 확정 주문, 당시 이용 가능했던 ETA 등이 포함될 수 있지만, 이후 수정된 주문·향후 트럭 지연·실현 수요는 포함하면 안 된다. Heath–Jackson의 모델은 이 정보집합이 시간에 따라 증가하고, 조건부기대 예측이 새 정보에 따라 수정되는 구조를 명시한다. (<https://www.math.cmu.edu/~heath/download/JournalArticle.pdf>)

또 하나의 구분이 중요하다. **수요 예측오차**, **shipment quantity error**, **truck ETA error**는 별개의 확률변수다. 예를 들어 고객이 100개를 요구할지 130개를 요구할지는 demand uncertainty이고, 100개가 예정대로 발송되었는지는 fulfillment uncertainty이며, 그 트럭이 90분 늦는지는 ETA uncertainty다. 공개 전력부하 forecast 자료는 첫 번째만 검증할 수 있고, 자동차 운송 ETA의 보정값으로 직접 이식해서는 안 된다. 자동차 고유 ETA 오차의 공개 calibration 자료는 이번 조사에서 **not found**였다.

## 조건부 분포 보정과 revision bias는 별도로 검정해야 한다

“리드타임별 오차폭이 다르다”와 “예측이 체계적으로 한 방향으로 수정된다”는 서로 다른 문제다. 따라서 추천 모델은
\[
F_h(e\mid x)
=P(e_{t,h}\le e\mid H=h,X=x)
\]
처럼 horizon \(h\)와 당시 관측 가능한 공변량 \(x\)에 조건부인 오차분포를 추정하되, revision bias는 별도 진단하는 방식이다.

**확립된 방법 — 확률적 calibration.** 예측분포가 \(F_{t,h}\)라면 probability integral transform
\[
u_{t,h}=F_{t,h}(Y_t)
\]
가 연속분포의 이상적 조건에서 \(U(0,1)\)이어야 한다. 더 강한 조건부 quantile calibration은
\[
P(Y_t\le q_{\tau,t,h}\mid X_t,H=h)=\tau
\]
로 쓸 수 있다. Gneiting, Balabdaoui & Raftery는 calibration과 sharpness를 구분하고, PIT·calibration diagnostics와 proper scoring rules로 확률예측을 평가하는 표준 틀을 정립했다. Tilmann Gneiting, Fadoua Balabdaoui & Adrian E. Raftery, 2007, *Journal of the Royal Statistical Society Series B*, 69(2), 243–268. (<https://rss.onlinelibrary.wiley.com/doi/abs/10.1111/j.1467-9868.2007.00587.x>; <https://rss.onlinelibrary.wiley.com/doi/pdf/10.1111/j.1467-9868.2007.00587.x>) https://doi.org/10.1111/j.1467-9868.2007.00587.x

분포 간 비교에는 proper score를 쓰는 것이 표준적이다. 연속분포의 대표적인 CRPS는
\[
\operatorname{CRPS}(F,y)
=\int_{-\infty}^{\infty}
\big(F(z)-\mathbf 1\{y\le z\}\big)^2\,dz
\]
이고, 낮을수록 좋다. Proper scoring rule은 보고된 분포 자체를 정직하게 최적화하도록 설계되므로, 단순 RMSE보다 분산·꼬리 calibration까지 평가할 수 있다. Gneiting & Raftery, 2007, *Journal of the American Statistical Association*, 102(477), 359–378. (<https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf>; <https://www.tandfonline.com/doi/abs/10.1198/016214506000001437>) https://doi.org/10.1198/016214506000001437

**확립된 방법 — revision efficiency/bias.** 같은 목표 \(t\)에 대해
\[
r_{t,h}
=
\hat Y_{t|t-h}-\hat Y_{t|t-(h+1)}
\]
를 한 단계의 forecast revision이라고 하자. 효율적인 forecast라면 과거 정보로 revision의 방향을 체계적으로 예측할 수 없어야 한다. Nordhaus의 weak-efficiency 검정은 현재 revision을 이전 revision들에 회귀하여 예측가능성이 남아 있는지 본다. 예를 들어
\[
r_{t,h}=\alpha+\beta r_{t,h+1}+\varepsilon_{t,h}
\]
에서 \(H_0:\alpha=0,\beta=0\)을 검정할 수 있다. 예측오차를 과거 revision에 회귀하는 형태도 가능하다. Nordhaus의 핵심 조건은 효율적인 forecast의 revision과 과거 revision이 상관되어 있지 않아야 한다는 것이다. (<https://ideas.repec.org/a/tpr/restat/v69y1987i4p667-74.html>; <https://www.elibrary.imf.org/view/journals/001/2014/031/article-A001-en.xml>)

따라서 **zero-mean revision을 강제한 MMFE를 곧바로 적용하는 것은 논쟁의 여지가 있다.** Heath–Jackson의 additive MMFE는 forecast-change vector를 평균 0의 iid multivariate normal로 두며, 실제 historical forecasts와 demand로 covariance matrix를 추정할 수 있다고 제시한다. (<https://www.math.cmu.edu/~heath/download/JournalArticle.pdf>) 하지만 실제 고객 forecast가 보수적·낙관적이거나 MRP 규칙 때문에 방향성 있게 수정되면 이 마팅게일 가정은 깨진다. 최근 production-planning 연구도 기본 MMFE의 unbiased update와 biased forecast-update를 구분해 모델링한다. (<https://www.sciencedirect.com/science/article/pii/S1569190X23000187>) 따라서 당신의 경우에는 먼저 \(E[r_{t,h}]\)와 revision autocorrelation을 검정하고, 통과할 때만 zero-drift MMFE를 쓰는 것이 맞다.

## 리드타임에 따라 오차를 달리 둬야 한다는 수치적 근거와 전이 한계

자동차 산업에서 “horizon이 길수록 모든 경우 오차분산이 단조롭게 커진다”는 보편법칙은 **확립되어 있지 않다**. 오히려 실제 MRP·frozen horizon·order-life-cycle 때문에 비단조 패턴도 가능하다. 이 점은 당신의 모델에서 \(h\mapsto\sigma_h\)를 임의의 선형·제곱근 함수로 고정하지 말아야 할 이유다.

자동차 OEM의 2017–2019년 약 1,650만 schedule records를 사용한 Shurrab et al.의 2024 연구는 2·4·8·12주 planning horizons별 schedule inaccuracy를 별도로 분석했다. 5% error threshold에서 “accurate”로 분류된 관측은 각각 132,757/211,092, 111,935/212,087, 82,064/204,116, 88,401/201,129이었다. 즉 이 논문의 표를 그대로 계산하면 약 **62.9%, 52.8%, 40.2%, 44.0%**로, horizon 효과가 크지만 8→12주 구간은 단조 감소하지 않는다. 10% threshold에서도 각각 약 **69.3%, 59.0%, 43.9%, 49.8%**다. 연구는 horizon별 feature effects와 decoupling point를 강조한다. (<https://www.emerald.com/ijopm/article/44/13/34/1236670/What-are-the-root-causes-of-material-delivery>) 논문: Shurrab et al., 2024, *International Journal of Operations & Production Management*, 44(13), 34–68. https://doi.org/10.1108/IJOPM-12-2022-0806

동 논문이 인용하는 이전 자동차 schedule 연구에서는 세 OEM schedule의 평균 accuracy가 **3주 horizon 약 70%, 8주 horizon 약 50%**였고, 90% 미만인 schedule의 비율도 horizon이 길수록 커졌다고 보고한다. 이 수치는 weekly planning bucket과 해당 연구의 schedule-accuracy 정의에만 적용되며, 30초 틱 기반 component demand의 Gaussian sigma로 변환해서는 안 된다. (<https://www.emerald.com/ijopm/article/44/13/34/1236670/What-are-the-root-causes-of-material-delivery>)

또 다른 유럽 자동차 실증연구는 22개 value streams를 조사했고, 1개월 전 OEM forecast와 실제 delivery-day call-off를 맞춰 order volatility를 계산했다. 각 product에 대해 26개의 순차 weekly observations를 이용했으며, 결과 분포의 절반이 20% 이내 volatility 구간에 있었다. 이는 “동일 delivery target의 forecast와 realized call-off를 맞춘다”는 운영정의에는 직접적인 근거가 되지만, 하나의 1개월 horizon만을 사용하므로 horizon별 분산 곡선을 제공하지는 않는다. Childerhouse, Disney & Towill, 2008, *International Journal of Production Economics*, 114(1), 2–13. (<https://orca.cardiff.ac.uk/id/eprint/19652/1/On%20the%20impact%20of%20order%20volatility%20in%20the%20European%20automotive%20sector%20pre-print.pdf>) https://doi.org/10.1016/j.ijpe.2007.09.008

반대로 2019년 유럽 1차 협력업체 자료 연구는 VDA가 기대하는 “delivery에 가까울수록 schedule instability가 감소”하는 패턴과 달리, 일부 데이터에서 **dispatch 직전에 instability가 증가**했다고 보고했다. 이는 freeze-zone, late engineering changes, batching, MRP recalc 같은 운영 메커니즘이 단순한 “farther = noisier” 가정을 깨뜨릴 수 있다는 반례다. *Horizontal Bullwhip Effect – Empirical Insights into the System Dynamics of Automotive Supply Networks*, *IFAC-PapersOnLine* 52(13), 1266–1271, 2019. (<https://www.sciencedirect.com/science/article/abs/pii/S2405896319313527>; <https://www.sciencedirect.com/science/article/pii/S2405896319313527>) https://doi.org/10.1016/j.ifacol.2019.11.372

따라서 자동차 문헌에서 전이 가능한 것은 **숫자 자체가 아니라 구조**다: 같은 target에 대한 vintages를 보존하고, forecast horizon을 explanatory variable로 두고, frozen horizon·order life cycle·volume·pickup frequency 같은 정보집합 변수를 조건부 모델에 넣어야 한다는 점이다. 다른 자동차 OEM에서 얻은 3주 70%, 8주 50% 같은 값은 당신의 Leipzig/Regensburg/Asan 등 시나리오의 calibration parameter로 직접 쓰기에는 근거가 부족하다. 자동차 공장별 공개 forecast-vintage calibration 자료는 이번 조사에서 **not found**다.

## 공개 검증자료와 접근조건

가장 재현성이 좋은 공개자료는 영국 NESO와 미국 EIA/PJM이다. 이들은 자동차 데이터가 아니므로 **방법 검증용**이지 자동차 parameter 추정을 위한 자료는 아니다.

NESO는 2018년 이후의 day-ahead national demand forecasts를 forecast timestamp, target date, days-ahead, forecast MW와 함께 공개한다. 2–14일 forecast archive도 2020년부터 존재하며 forecast timestamp와 target date를 포함한다. 데이터는 CSV와 CKAN API로 공개되고 NESO Open Data Licence가 적용된다. (<https://www.neso.energy/data-portal/1-day-ahead-demand-forecast/historic_day_ahead_demand_forecasts>; <https://www.neso.energy/data-portal/2-14-days-ahead-national-demand-forecast/historic_2-14_day_ahead_demand_forecasts>; <https://www.neso.energy/data-portal/2-14-days-ahead-national-demand-forecast>)  
1-day archive: https://www.neso.energy/data-portal/1-day-ahead-demand-forecast/historic_day_ahead_demand_forecasts  
2–14-day archive: https://www.neso.energy/data-portal/2-14-days-ahead-national-demand-forecast/historic_2-14_day_ahead_demand_forecasts  
실현값: https://www.neso.energy/data-portal/historic-demand-data

실현 National Demand는 half-hourly settlement-period 단위 MW로 공개되며, 2025 파일만 해도 17,520 half-hour observations를 가진다. NESO는 historical demand가 사후 보정될 수 있음을 명시한다. 또한 day-ahead archive의 일부 forecast timestamp는 데이터 overwrite 후 이메일에서 복원된 경우가 있어 실제 forecast creation time보다 늦을 수 있다고 명시한다. (<https://api.neso.energy/api/3/action/datastore_search?limit=5&resource_id=b2bde559-3455-4021-b179-dfe60c0337b0>; <https://www.neso.energy/data-portal/1-day-ahead-demand-forecast/historic_day_ahead_demand_forecasts>; <https://www.neso.energy/data-portal/historic-demand-data>) 따라서 vintage chronology 검증에서는 `FORECAST_TIMESTAMP` 이상치를 감사해야 한다.

미국 EIA Form EIA-930은 각 balancing authority가 **다음 날 매 시간의 day-ahead demand forecast**와 actual demand를 제출하도록 하고, API·CSV·XLS로 공개한다. 데이터 정의상 `DF`는 day-ahead demand forecast, `D`는 actual demand다. (<https://www.eia.gov/electricity/930-content/about.html>; <https://docs.catalyst.coop/pudl/en/v2025.2.0/_downloads/2297feef7fae5877a95f4a67bdc3cab2/eia930_instructions_2026-07-31.pdf>) https://www.eia.gov/electricity/930-content/about.html  
EIA의 한계는 기본 공개 forecast가 사실상 day-ahead 한 horizon이어서, 1일 대 7일처럼 horizon profile을 학습하기에는 부족하다는 점이다. 또한 EIA는 이 고빈도 자료를 balancing authorities로부터 받은 대로 공개하며, 다른 EIA 통계와 동일 수준의 통계적 검증을 거치지 않는다고 설명한다. (<https://www.eia.gov/electricity/930-content/about.html>)

PJM은 더 좋은 multi-vintage 검증자료를 제공한다. Historical Load Forecasts에 각 operating day당 **전일 4회 + 운영일 당일 4회, 총 8개의 forecasts**가 보존되고, Seven-Day Load Forecast는 다음 7일을 위한 hourly MW forecast다. 다만 API의 system-to-system 이용은 PJM 계정이 필요하다. (<https://dataminer2.pjm.com/feed/load_frcstd_7_day/definition>; <https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.ashx>; <https://www.pjm.com/markets-and-operations/data-dictionary>) https://dataminer2.pjm.com/feed/load_frcstd_7_day/definition

공개 자동차 데이터셋 가운데 “SKU/item별 OEM forecast vintages + 동일 target delivery-period + realized call-off”를 다운로드할 수 있는 자료는 이번 조사에서 **not found**다. 검토한 자동차 연구들은 실제 transactional schedule data를 쓰지만 기업 case data를 공개하지 않는다. 예를 들어 Yildiz et al.은 자동차 부품업체의 real order-release information을 사용하지만 논문은 모델·결과를 공개할 뿐 원 데이터 공개를 명시하지 않는다. Hakan Yildiz, Scott DuHadway, Ram Narasimhan & Sriram Narayanan, 2016, *IEEE Transactions on Engineering Management*. (<https://pdxscholar.library.pdx.edu/busadmin_fac/46/>) https://doi.org/10.1109/TEM.2016.2560162

## 재고분산과 리드타임 비교: 무엇을 실제로 검증해야 하는가

재고분산과 연결할 때 가장 중요한 것은 **per-period forecast error variance와 lead-time demand forecast-error variance를 혼동하지 않는 것**이다. 리드타임 \(L\) 동안의 누적수요를
\[
D_t^{(L)}=\sum_{j=1}^{L}D_{t+j}
\]
라 하고 그 예측오차를
\[
E_t^{(L)}
=
D_t^{(L)}-\widehat D_t^{(L)}
=
\sum_{j=1}^{L}e_{t,j}
\]
라 하면 정확한 분산은
\[
\operatorname{Var}(E_t^{(L)})
=
\sum_{j=1}^{L}\operatorname{Var}(e_{t,j})
+
2\sum_{1\le j<k\le L}
\operatorname{Cov}(e_{t,j},e_{t,k}).
\]
따라서 단순히 \(\operatorname{Var}(E^{(L)})=L\sigma^2\)로 두려면 동일 분산·무상관 같은 추가 조건이 필요하다.

Prak, Teunter & Syntetos는 평균수요를 추정해 사용하는 경우, demand 자체가 iid여도 여러 미래기간의 forecast errors가 공통 parameter-estimation error 때문에 양의 상관을 가질 수 있어 “1-period error variance × lead time”이 안전재고를 과소평가할 수 있음을 보였다. 그들의 수치실험에서는 전통적 절차가 필요한 safety stock을 **최대 약 30% 낮게** 만들 수 있었다. Dennis Prak, Ruud Teunter & Aris Syntetos, 2017, *European Journal of Operational Research*, 256(2), 454–461. (<https://pure.rug.nl/ws/files/77757714/On_the_calculation_of_safety_stocks_when_demand_is_forecasted.pdf>; <https://www.sciencedirect.com/science/article/pii/S0377221716304568>) https://doi.org/10.1016/j.ejor.2016.06.057

Babai et al.은 autocorrelated demand와 stochastic lead time에서 세 가지 lead-time variance 추정법을 비교했고, per-period error variances를 단순 합산하는 classical strategy가 특히 positive autocorrelation에서 가장 부정확하고, 더 높은 inventory cost와 더 낮은 service level을 낳는 경우가 많다고 보고했다. Zied Babai, Yong Dai, Qinyun Li, Aris Syntetos & Xun Wang, 2022, *European Journal of Operational Research*, 296(3), 846–861. (<https://ideas.repec.org/a/eee/ejores/v296y2022i3p846-861.html>; <https://www.sciencedirect.com/science/article/pii/S0377221721003313>) https://doi.org/10.1016/j.ejor.2021.04.017

따라서 당신의 DES에서 비교해야 할 것은 “실현 inventory level의 raw variance” 자체가 아니라 먼저 **forecast-driven net-inventory error의 variance**다. 추천 baseline은 horizon을 무시한 pooled residual model,
\[
e_{t,h}\sim \widehat F_{\rm pooled},
\]
이고 제안 모델은
\[
e_{t,h}\sim \widehat F_h(\cdot\mid x_t),
\]
또는 full MMFE covariance model이다. 두 모델 모두 동일한 실제 demand path와 동일 random seeds에서 base-stock 또는 현재 정책을 운영한 뒤, \(L\)별로 다음을 비교하면 된다:
\[
V_L^{\rm err}=\widehat{\operatorname{Var}}(E_t^{(L)}),
\qquad
V_L^{I}=\widehat{\operatorname{Var}}(I_t),
\]
단 \(V_L^{I}\)는 정책·lot size·capacity·transport effects까지 포함하므로 \(V_L^{\rm err}\)의 대체물이 아니라 downstream outcome이다.

**재현 가능한 공개 프로토콜은 다음처럼 만들 수 있다.** NESO 2020–2024 vintages를 train/calibration으로 쓰고, 2025를 held-out year로 고정한다. 동일 target date와 동일 cardinal/fixed point만 매칭하고, 각 horizon별 \(e_{t,h}\)를 만든다. baseline은 모든 \(h\)의 residual을 풀링하여 한 분포로 fit하고, proposed model은 horizon별 empirical distribution 또는 \(\sigma_h\)+cross-horizon covariance를 fit한다. 그 다음 held-out actual demand를 stylized base-stock system에 넣고 lead time \(L=1,\dots,14\)별 inventory variance, stockout frequency, CRPS/log score를 비교한다. NESO의 forecast와 realized demand 정의 및 데이터 구조는 공개 API에서 재현 가능하다. (<https://www.neso.energy/data-portal/1-day-ahead-demand-forecast/historic_day_ahead_demand_forecasts>; <https://www.neso.energy/data-portal/2-14-days-ahead-national-demand-forecast/historic_2-14_day_ahead_demand_forecasts>; <https://www.neso.energy/data-portal/historic-demand-data/historic_demand_data_2025>)

```python
# 제안 프로토콜 — 이번 답변에서 실제 계산한 결과가 아님.
train = vintages[(target_date >= "2020-01-01") & (target_date < "2025-01-01")]
test  = vintages[(target_date >= "2025-01-01") & (target_date < "2026-01-01")]

# 같은 target period에 forecast vintage와 realized demand를 결합
df["err"] = df["actual_MW"] - df["forecast_MW"]

# baseline: horizon 무시
F_pool = fit_empirical_or_normal(train.err)

# proposed: horizon 조건부 + 필요시 revision covariance
F_h = {h: fit_empirical_or_normal(train.loc[train.h == h, "err"])
       for h in horizons}
Sigma = covariance_of_same_target_revisions(train)

for L in horizons:
    # 동일 held-out target들에서 누적 lead-time forecast error
    E_pool = simulate_or_reconstruct_cumulative_error(test, L, F_pool)
    E_h    = simulate_or_reconstruct_cumulative_error(test, L, F_h, Sigma)

    report[L] = {
        "error_var_pool": var(E_pool),
        "error_var_h": var(E_h),
        "coverage_pool": interval_coverage(E_pool),
        "coverage_h": interval_coverage(E_h),
        "CRPS_pool": crps(E_pool),
        "CRPS_h": crps(E_h),
        "inventory_var_pool": run_base_stock(test, L, F_pool).inventory.var(),
        "inventory_var_h": run_base_stock(test, L, F_h, Sigma).inventory.var()
    }
```

이번 조사에서는 NESO 원자료를 이 환경에서 직접 다운로드·실행할 수 없어 위 2025 비교수치는 **실제 계산 결과가 아니라 제안된 reproducible protocol**이다. 자료 위치와 schema는 확인했지만 실행된 held-out RMSE/variance 값은 **not found**다.

이 방법을 **무효화하는 결과**도 미리 정의할 수 있다. 첫째, held-out data에서 horizon-conditioned model이 pooled baseline보다 CRPS 또는 log score를 개선하지 않거나 악화시키면 \(h\) 조건부 분포를 추가할 실증근거가 없다. 둘째, \(F_h\)의 nominal 90% interval coverage가 horizon별로 오히려 더 나빠지면 calibration 방식이 실패한 것이다. 셋째, paired DES에서 horizon-conditioned model이 lead-time error variance는 잘 맞추더라도 inventory variance·stockout·OTIF·cost를 개선하지 않으면 운영적 이점은 입증되지 않는다. 넷째, revision regression에서 강한 drift/autocorrelation이 검출되면 zero-mean MMFE는 기각하고 biased-update model을 써야 한다. 이러한 평가철학은 probabilistic calibration/proper scoring과 forecast-efficiency 문헌에 부합한다. (<https://rss.onlinelibrary.wiley.com/doi/abs/10.1111/j.1467-9868.2007.00587.x>; <https://www.tandfonline.com/doi/abs/10.1198/016214506000001437>; <https://ideas.repec.org/a/tpr/restat/v69y1987i4p667-74.html>)

## 유한 horizon과 censoring이 당신의 검증에 주는 영향

내부 ledger 정의만으로도 한 가지 중요한 비대칭이 생긴다. 시뮬레이션 종료시점 \(H\)에 열린 주문이 tardiness를 “close될 때 한 번”만 과금받는다면, \(H\) 이전에 이미 늦어진 주문도 종료시점에는 tardiness charge가 0이다. 따라서 어떤 정책이 backlog를 \(H\) 너머로 미루면 관측된 total cost를 인위적으로 낮출 수 있다. 이것은 외부 문헌의 추정치가 아니라 현재 ledger 정의에서 직접 따라오는 산술적 결과다.

다만 OTIF는 다르다. 당신의 정의가 “due date가 run 안에 있는 주문 중 due date까지 close된 비율”이라면, \(d_i\le H\)인 주문이 \(H\)까지 안 닫혔을 경우 이미 due date를 놓친 것이므로 on-time indicator는 확정된다. 즉 **OTIF 자체는 due-inside-run 주문에 대해 우측 검열되지 않는다.** 반면 최종 tardiness magnitude
\[
T_i=\max(0,C_i-d_i)
\]
에서 \(C_i>H\)인 open order는 \(T_i\)가 \(H-d_i\)보다 크다는 것만 알 수 있으므로 right-censored다. 우측검열 시간자료의 표준 비모수 추정은 Kaplan–Meier estimator다. E. L. Kaplan & Paul Meier, 1958, *Journal of the American Statistical Association*, 53(282), 457–481. (<https://www.tandfonline.com/doi/abs/10.1080/01621459.1958.10501452>; <https://www.mindat.org/reference.php?id=9319382>) https://doi.org/10.1080/01621459.1958.10501452

하지만 여기서 Kaplan–Meier로 ledger를 “고치는” 것을 1순위로 권하지 않는다. 시뮬레이터에서는 종료 이후를 실제로 계속 돌릴 수 있으므로, 더 깨끗한 검증은 \(H\)에서 신규 order release를 막고 **\(d_i\le H\)인 주문이 모두 close될 때까지 drain-down**하여 terminal tardiness를 완전히 관측하는 것이다. 그 후 비용을 “evaluation-window operating cost + 해당 window에서 발생한 주문의 최종 tardiness”로 귀속시키면 정책이 미완료 주문을 horizon 밖으로 밀어 비용을 회피하는 현상을 제거할 수 있다. 이것은 project-specific accounting recommendation이다.

또한 line-stoppage cost도 \(H\)까지만 누적되므로, horizon 직전 shortage를 만든 정책은 이후의 stoppage를 장부 밖으로 밀 수 있다. 따라서 paired-policy test에서는 동일 warm-up, 동일 arrival cutoff, 동일 drain-down 규칙을 사용해야 한다. 당신이 말한 사전등록 cost bound와 OTIF margin은 그대로 유지하되, **open-order terminal penalty가 없는 기존 total-cost를 단독 primary endpoint로 쓰는 것은 권장하지 않는다.**

마지막으로 forecast calibration용 데이터도 동일한 censoring 규칙을 따라야 한다. forecast target date가 \(H\) 이후인 vintage는 realized \(Y_t\)가 관측되지 않았으므로 training/evaluation sample에서 제외하거나 다음 run으로 이어 붙여야 한다. 반면 target date가 \(H\) 이전인 demand forecast error는 realized demand가 이미 관측됐으면 검열이 아니다. 이 distinction을 지키면 “forecast vintage censoring”과 “work-order completion censoring”을 혼동하지 않게 된다.

## 우리 사례에 대한 권고

| 우리 사례의 권고 | 근거 |
|---|---|
| 같은 target delivery period의 vintages를 저장하고 \(e_{t,h}=Y_t-\hat Y_{t|t-h}\)로 정의 | Heath & Jackson 1994 MMFE; Nordhaus 1987 fixed-event forecasts (<https://www.math.cmu.edu/~heath/download/JournalArticle.pdf>; <https://elischolar.library.yale.edu/cowles-discussion-paper-series/1015/>) |
| 하나의 고정 sigma 대신 horizon별 conditional distribution을 추정하되 형태는 데이터로 결정 | 자동차 schedule accuracy가 horizon에 따라 크게 달라지고 비단조성도 존재 (<https://www.emerald.com/ijopm/article/44/13/34/1236670/What-are-the-root-causes-of-material-delivery>; <https://www.sciencedirect.com/science/article/abs/pii/S2405896319313527>) |
| PIT/coverage/CRPS로 calibration을 평가 | Gneiting et al. 2007; Gneiting & Raftery 2007 (<https://rss.onlinelibrary.wiley.com/doi/abs/10.1111/j.1467-9868.2007.00587.x>; <https://www.tandfonline.com/doi/abs/10.1198/016214506000001437>) |
| revision drift와 autocorrelation을 별도 검정; 실패 시 zero-mean MMFE 사용 금지 | Nordhaus 1987 forecast-efficiency tests (<https://ideas.repec.org/a/tpr/restat/v69y1987i4p667-74.html>; <https://www.elibrary.imf.org/view/journals/001/2014/031/article-A001-en.xml>) |
| lead-time variance를 \(L\sigma^2\)로 단순 확대하지 말고 cross-horizon covariance 포함 | Prak et al. 2017; Babai et al. 2022 (<https://www.sciencedirect.com/science/article/pii/S0377221716304568>; <https://www.sciencedirect.com/science/article/pii/S0377221721003313>) |
| 공개 방법검증은 NESO vintages/outturn으로 하고 자동차 파라미터는 내부 데이터에서 재추정 | NESO는 timestamped 1–14 day vintages와 realized demand 공개 (<https://www.neso.energy/data-portal/1-day-ahead-demand-forecast/historic_day_ahead_demand_forecasts>; <https://www.neso.energy/data-portal/2-14-days-ahead-national-demand-forecast/historic_2-14_day_ahead_demand_forecasts>; <https://www.neso.energy/data-portal/historic-demand-data>) |
| baseline=pooled error, proposed=horizon-conditioned error; 2020–24 train / 2025 holdout처럼 시간순 split | 확률예측은 held-out proper scores와 calibration으로 검증해야 함 (<https://rss.onlinelibrary.wiley.com/doi/abs/10.1111/j.1467-9868.2007.00587.x>; <https://www.tandfonline.com/doi/abs/10.1198/016214506000001437>) |
| run 종료 시 신규 주문을 막고 due-inside-run 주문을 drain-down하여 tardiness를 완전히 기록 | 현재 ledger의 open-order tardiness는 right-censored; censoring의 표준 정의는 Kaplan–Meier 1958 (<https://www.tandfonline.com/doi/abs/10.1080/01621459.1958.10501452>) |
