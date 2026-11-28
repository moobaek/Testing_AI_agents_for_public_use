---
id: S108-webgpt-data
question_id: S108
domain: semiconductor-processes
source: webgpt-data
title: 원자층 증착의 사이클별 전구체·퍼지 가스 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ALD 행의 공정 모델·실측 연결 한계
---
# S108 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S108 연구 보고서 — ALD 사이클별 공장 물질 사용량 모델을 검증할 재사용 가능 증거

조사일: 2026-11-29. Deep Research 미사용. 일반 웹 검색으로 공개 논문 본문·저자 원고·데이터 저장소·코드 README·대학 데이터 카탈로그를 조사했다.

## 0. 결론: 어떤 자료를 무엇의 정답지로 쓸 것인가

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S108/webgpt.md (master에서 읽은 blob 71cf31f87066e6bfaa0010cfea7f16a16bd50ce7)는 계량 적분, 제품 편입, 벽·기체 저장, 배기 및 독립 계측 계약을 제안했다. 이번 보고서는 그 모델 설명을 반복하는 대신, 실제로 내려받거나 재현할 수 있는 증거를 추가한다.

**결론: 공개 실측 자료로 공급부터 절대 배기까지 한 번에 검증하려 하지 말고, 서로 다른 정답지를 검증 대상별로 분리한다.** TMA–H₂O 실측 포화 프로파일(V0001), DReaM-ALD와 그 CSV 결과, ALDReactor의 레시피/가상 센서, Argonne의 합성 최적화 벤치마크, LiHMDS 계열의 실측 QMS·SE·XPS 데이터가 서로 다른 역할을 맡는다. 동일 웨이퍼 런의 원료병 감소량·종별 절대 유입량·종별 절대 배기량·막 질량·벽/잔류량과 계측 불확도를 모두 갖춘 공개 데이터는 이번 조사에서 **not found**. 따라서 전체 공장 물질수지의 독립 정확도 검증 완료를 선언할 수 없다.

| 판정 대상 | 이번에 추가된 우선 자료 | 판정 |
|---|---|---|
| 공간 반응·수송·GPC | Puurunen/Ylivaara V0001, Yim 등 2020 | 실측 부분 검증 |
| 수치 계산과 파라미터 변화 | DReaM-ALD v1.0.0, Yim 등 2022 CSV | 계산 재현·코드 대조 |
| 레시피·단위·시간·저장 복원 | ALDReactor 및 아래 해석적 테스트 | 코드 검증, 실험 아님 |
| 배기 신호와 성장의 관계, 실패 모드 | Pieters 등 2024 4TU 자료 | 다른 화학의 실측 부분 검증 |
| 정량 배기 교정 방법 | Nguyen 등 2025 RGA 보충자료 | 분말 반응기 계측 방법, 웨이퍼 검증 아님 |
| 레버 탐색·노이즈 내성 | aldopt, saturationdataset, plasmaml | 합성 벤치마크 |
| 파라미터 후보 검색 | 문헌 추출 DB, Schema-Miner, ALD 분말 문헌 자료 | 탐색·스키마 전용 |
| 양산 장비의 완전한 물질 수지 | not found | 신규 독립 계측 필요 |

가정: 기존 보고서와 같은 시간 분리형 열 ALD, TMA–H₂O/Al₂O₃를 기본 화학으로 한다. Li·Cu·분말·PEALD 자료는 측정/실패 모드/알고리즘 시험에만 쓰고 기본 화학의 계수로 전용하지 않는다. 구매 재고를 계산하는 경계(B0), 반응기(B1), 펌프/트랩/저감 이후(B2)는 별도다. 사용자 장비의 실측 데이터는 없다. 실험 장비·온도·표면 상태가 바뀌면 별도 적용 창이다.

근거 등급: E = 실험 데이터(해당 관측량에 한정); C = 시뮬레이션 출력(코드 검증, 물리 검증 아님); P = 재현 코드/계측 방법; L = 문헌 메타/집계; D = 본 보고서가 제안한 설계·수학적 도출. 공개 등록과 실제 바이너리 다운로드/파싱은 구별한다. 라이선스가 확인되지 않으면 not found로 두며 접근 가능을 재배포 허가로 간주하지 않는다. 아래 자료의 개별 압축 파일은 이번 채팅에서 내려받아 실행하지 않았다. 수량은 저장소가 표시한 파일 총량 또는 논문/README에 명시한 표본 단위이며, 행 수를 확인하지 못했으면 not found로 기록한다.

## 1. 신규 공개 실험 데이터 — 파일 단위 증거

### E01. TMA–H₂O의 실측 포화 프로파일: V0001

- Riikka Puurunen, Oili Ylivaara (2021; Aalto 카탈로그에는 J. Marles도 creator로 표기), Zenodo, v1.0.0, 2021-05-31. DOI https://doi.org/10.5281/zenodo.3974438
- 데이터 및 입수: https://zenodo.org/records/3974438 의 Files, 공개 총 124.6 kB. 파일별 이름/행 수는 이번 접근에서 not found. CC BY 4.0은 기관 카탈로그에서 확인: https://research.aalto.fi/en/datasets/ald-al2o3-thickness-profile-in-microscopic-rectangular-channel-tm/
- 대응 논문: J. Yim, O. M. E. Ylivaara, M. Ylilammi, V. Korpelainen, E. Haimi, E. Verkama, M. Utriainen, R. L. Puurunen (2020), Physical Chemistry Chemical Physics 22, 23107–23120, https://doi.org/10.1039/D0CP03358H ; 본문 및 Table 1, 2, Fig. 8–9 https://pubs.rsc.org/en/content/articlehtml/2020/cp/d0cp03358h ; 표본 매핑 Table S3 https://www.rsc.org/suppdata/d0/cp/d0cp03358h/d0cp03358h1.pdf (보충 PDF의 내용 전체를 직접 열어 대조하지는 못함).
- 조건: Picosun R-150, 300°C, 약 3 hPa, 논문에서 N₂ 150 sccm의 운반·퍼지 유량 표기, 기본 레시피 TMA 0.1 s / purge 4 s / H₂O 0.1 s / purge 4 s, 500회, 설계 높이 H=500 nm, layout v1b. V0001은 논문 Table 1의 sample 8. 각 점에 위치, 적합된 두께, 적합도 정보가 있다. 이는 순수 TMA 몰유량 데이터가 아니다. 출처: 위 DOI 및 Zenodo.
- **결함/불확도:** 반사계 50배에서 spot 직경 추정 5–6 µm; 기판 자연산화막이 Al₂O₃ 두께에 합산될 수 있으며 거칠기, 막 굴절률 모델, 입구 막 제거 실패가 영향을 준다. 원본 x=0은 측정 중앙이지 채널 입구가 아니다. 입구 이동 및 잔막에 의한 낮은 적합도의 제외를 사전 규칙으로 남겨야 한다. 점별 추적 가능한 두께 표준불확도, 절대 도즈, 출구 trace, 정확한 면적당 원료 소비 및 전체 센서 공분산은 not found. 출처: https://zenodo.org/records/3974438
- 검증 가능: 위치별 누적 두께, GPC, 침투 깊이, 프로파일 기울기와 표면 수송 모델의 적용성. 불가: B0 병 감소량, 절대 종별 B1 배기, 전체 Al 이용률, B2 배출.

논문 Table 1에서 소량의 비교용 수치를 추출하였다(데이터 파일 파싱 결과 아님). 단위와 분모를 그대로 유지한다.

| sample | H 설계 nm | N cycles | TMA pulse s | 채널 외부 GPC nm/cycle | 채널 초기 GPC nm/cycle | 50% 깊이 µm |
|---|---:|---:|---:|---:|---:|---:|
| 8 (V0001) | 500 | 500 | 0.1 | 0.0934 | 0.102 | 106 |
| 10 | 500 | 250 | 0.1 | 0.0970 | 0.104 | 115 |
| 11 | 500 | 1000 | 0.1 | 0.0947 | 0.0993 | 95 |
| 9 | 2000 | 500 | 0.1 | 0.0906 | 0.0976 | 375 |
| 13 | 500 | 500 | 0.2 | 0.0962 | 0.100 | 133 |

출처: https://pubs.rsc.org/en/content/articlehtml/2020/cp/d0cp03358h (Table 1, series C/D/E). Sample 8 외의 개별 원시 데이터 파일과 해당 런의 동기화된 분압 이력은 not found. 별도 표본과 동일한 런을 구분해야 한다.

**계수 및 적용 창:** 같은 논문 Table 2의 300°C, 500 nm, 500-cycle LHAR 결과에서 lumped sticking coefficient는 TMA 4×10⁻³, H₂O 3×10⁻⁴(무차원)이다. 전자는 sample 2,4,8,12의 평균, 후자는 sample 14에서 산출된 값이다. 500 nm 구조의 수력 직경 약 1 µm 기준 계산 Knudsen 수는 각각 40, 100이다. Table 2는 다른 장치의 TMA 추정값 0.1(200°C, 거시 LHAR), 0.02(200°C, 다른 미세 구조), 5.72×10⁻³(300°C, 다른 밀도 가정), (0.5–2)×10⁻³(275°C 설정)를 비교한다. 이것은 장치·모델·기하 의존적 추정의 차이지 전구체 이용률의 범위가 아니다. 위 추정은 profile에서 역산한 것이므로 동일 profile의 독립 검증에 사용할 수 없다. 완전히 독립적인 계수 확보에는 별도 실험이 필요하다. 출처: https://doi.org/10.1039/D0CP03358H ; https://pubs.rsc.org/en/content/articlehtml/2020/cp/d0cp03358h .

100 nm 채널에서 약 50 nm 막의 양쪽 성장이 입구를 막았고, 저자는 특성 profile 해석에 충분히 열린 채널(채널 채움 비율 10% 미만 선호)과 Knudsen 영역을 조건으로 제안했다. 이는 저자 권고이지 보편 ALD 공정 합격 기준이 아니다. 물 반응의 가역 성분은 purge 변화의 가능한 설명이며 기구의 유일한 확정은 아니다. 출처: 같은 논문 Fig. 9 및 결론 https://doi.org/10.1039/D0CP03358H .

### E02. 성장과 배기 신호가 함께 공개된 원시 데이터: LiHMDS

- M. J. Pieters, L. Bartel, C. A. A. van Helvoirt, M. Creatore (2024), Journal of Physical Chemistry C 128(46), 19638–19647. https://doi.org/10.1021/acs.jpcc.4c05987 ; 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11587086/
- 데이터: 4TU.ResearchData, 2024-11-07, https://doi.org/10.4121/06bf96d9-18a7-4738-a1d8-efa8abbc7154 ; 다운로드 페이지 https://data.4tu.nl/datasets/06bf96d9-18a7-4738-a1d8-efa8abbc7154/1 ; 기관 카탈로그 https://research.tue.nl/en/datasets/data-underlying-the-publication-role-of-the-coreactant-on-the-dua-2/ . CC BY 4.0. 카탈로그는 원시 SE, XPS, QMS와 처리 데이터를 명시한다. 다운로드 페이지 직접 접근이 cache miss였으므로 파일명, 바이트 수, 표본 수, 열/시간 형식은 not found. 입수 시 DOI와 버전을 고정하고 데이터 내 README의 파일 매핑을 우선 확인할 것.
- 논문 위치: Fig. 1 성장 두께 대 사이클; Fig. 3 H₂O 반응의 시간 분해 QMS, 100회 중 처음과 마지막 각각 10회; Fig. 5 O₂ plasma QMS; Fig. 6–7 순차 plasma 조합; SI Fig. S1 saturation 및 S9 반복 QMS. Table 1 조성, Table 2 m/z 할당. 출처 https://pubs.acs.org/doi/full/10.1021/acs.jpcc.4c05987 .
- 조건부 실측: 200°C에서 LiHMDS 6 s 및 O₂ plasma 3 s를 선택한 경우 1.2 Å/cycle의 선형 성장, H₂O 공반응에서는 초기 20–50회 느린 성장 뒤 약 5–8 Å/cycle의 빠른 성장 구간이 보고된다. 이 결과는 일정 GPC 또는 모든 화학에 동일한 포화식이 성립한다는 주장을 반박하는 용도다. 논문은 Si 함유 생성물 재침적의 가능성을 논의한다. 성장률·압력/파형의 인과 관계를 검토할 수 있으나, 1.1 s로 계산한 plasma 체류시간은 독립 추적가스 실측 τ가 아니다. 출처: 같은 논문 Fig. 1, 3, 5 https://doi.org/10.1021/acs.jpcc.4c05987 .
- 결함: m/z 신호에는 복수 화학종의 fragmentation 및 압력에 의한 변화가 있다. 특히 H₂*→O₂* 조합은 Fig. 7과 SI Fig. S9 사이 반복성 문제가 보고되었다. 장비마다 조성 차이도 있다. 절대 QMS mol/s 교정행렬, 총 배기 유량, 순수 전구체 절대 유량, 불확도 및 SE/QMS 공통 run_id의 동기화는 not found(이번에 원시 압축파일 내부를 확인하지 못했음). 동시 실측임을 임의로 가정하지 않는다.
- 검증 가능: 반 사이클 이벤트, 상대 QMS peak/tail, 성장 모드 전환 및 XPS 조성의 일관성. 불가: TMA–H₂O 계수·절대 배기 질량·웨이퍼 공장 재고. 이 자료는 연구 목적의 공개 실험 세트라는 점에서 기존 일반 보고서의 그림 기반 근거에 비해 추가 가치가 있다.

### E03. 구리 ALD의 실측 TOF-MS 원시 자료

A. Figura-Jagoda, C. Minzoni, K. Maćkosz, A. Szkudlarek, M. Sikora (2026), Jagiellonian University RODBUK, v1.1로 표시되는 데이터 레코드 https://doi.org/10.57903/UJ/58IJY5 ; https://uj.rodbuk.pl/dataset.xhtml?persistentId=doi%3A10.57903%2FUJ%2F58IJY5 . 연결 논문 Chemical Materials (2025), https://doi.org/10.1021/acs.chemmater.5c01521 . 파일명에 표시된 논문 식별 정보 이상의 페이지 범위는 not found.

입수: 공개 Download ZIP. 라이선스 CC0 1.0. 00_readme.txt 6.6 kB (MD5 e10716ef485c094057998aebbfddbffe), RODBUK_Minzoni2025_ChemMater37_7264.zip 5.8 MB (MD5 9cc91e88a3f9134466c17f0147f25763). 저장소 설명상 XAS, TOF-MS 원시 데이터와 SEM/AFM 처리 이미지. Cu(hfac)₂와 diethylzinc 공정이다. 위 레코드의 파일 목록 확인, 압축 내부 파일 직접 확인은 하지 않았다.

검증 가능한 후보는 MS 시간/종 신호와 막/재료 특성의 연관성, 상이한 반응물로의 어댑터 확장이다. 시간 정렬, 절대 유량 변환, GPC 표/그림의 정확한 매핑, 센서별 uncertainty, wafer 전체 물질 수지에 필요한 독립량: not found. 현재 판정은 E-후보이며 데이터 내부 검수 전 quantitative gate를 주지 않는다. Al 계수 전용 금지.

### E04/P01. 정량 배기의 교정 및 오차전파 보충자료

J. A. Nguyen, K. J. Warren, J. W. DuMont, D. R. Conklin, W. M. Paulson, D. Mejic, A. W. Weimer (2025), Chemistry of Materials 37(24), 9633–9645, https://doi.org/10.1021/acs.chemmater.5c02268 ; https://pubs.acs.org/doi/full/10.1021/acs.chemmater.5c02268 .

공개 Supporting Information 링크에서 PDF를 얻을 수 있다. 출판사 초록·SI 설명 및 일부 텍스트를 확인했다. SI의 내용은 NMC811 분말 SEM, RGA 이온화 설정, 빈 bed 및 ALD 시험 교정곡선, 오차전파 상세. 본문은 유료 표시가 있었으며 raw 숫자 파일, SI 용량, 재배포 라이선스, 절대 배기 교정계수의 구체적 수치/신뢰구간 및 GPC 동일 실험 raw pairing: not found. SI 무료 접근과 개방 라이선스는 별개다.

TMA–물 반응에서도 NMC811 분말의 CO₂ 생성량을 반 사이클별로 정량하는 방법을 제시한다. 따라서 CH₄만을 모든 조건의 반응 부산물로 간주하지 말고, 종별 검출기 교정과 오차전파 모듈을 검증하는 자료로 활용한다. 분말의 표면 화학과 유동층 배기량을 웨이퍼 반응기로 직접 이전할 수 없다. 출처: 위 논문 초록 및 SI 안내.

### 기존 일반 보고서의 자료와 연결

Larrabee 등 (2013), Review of Scientific Instruments, https://doi.org/10.1063/1.4774042 의 Fig. 8(b)는 상대 QMS와 QCM 면적질량을 연결한 TMA–물 실험이며, Kangas-Riikonen (2025), Aalto 석사논문 https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content 는 병 사용량과 GPC 비교의 핵심이다. 다만 둘 다 원시 파일 및 동일 런 절대 물질수지 자료는 기존 조사에서도 not found였다. 이번에 발견한 E01–E04와 동일 실험으로 합치지 않는다. 원문 파일의 도표를 독립적으로 추출·검증한 것은 아니다.

추가 반례: C. Morales 등 (2023), Inorganics 11(12), 477, https://www.mdpi.com/2304-6740/11/12/477 은 Ti 기판 초기 Al₂O₃ 연구의 데이터 가용성에 raw data는 요청으로 제공한다고 명시한다. 따라서 논문 접근 가능이 공개 원시 다운로드를 뜻하지 않는다.

## 2. 합성 벤치마크와 오픈소스 — 실행 가능한 것과 물리 증거의 경계

### C01/P02. DReaM-ALD + 논문 재현 데이터 (최우선 수치 대조)

E. Verkama, R. L. Puurunen (2023), DReaM-ALD v1.0.0, Zenodo https://doi.org/10.5281/zenodo.7759195 ; https://zenodo.org/records/7759195 ; https://github.com/Aalto-Puurunen/dream-ald . 8.9 kB ZIP, MD5 ec878f878ccf379bb75553838c3f9633. MIT 표기 https://github.com/Aalto-Puurunen/dream-ald/blob/main/.zenodo.json . MATLAB 구현이며 의존 실행기의 라이선스는 코드 라이선스와 별개. 원 모델: M. Ylilammi, O. M. E. Ylivaara, R. L. Puurunen (2018), Journal of Applied Physics 123, 205301, https://doi.org/10.1063/1.5028178 .

입수: 버전 ZIP 또는 git clone 후 ALDoriginal.m 실행. dthetadt.m(가역 단일 사이트 Langmuir)과 dpAdt.m(부분압 근사), MATLAB ODE23, x_steps 및 t_span 조정. 주요 출력은 거리 x와 두께 s. 파라미터가 메인 파일에 하드코딩되어 있고, 여러 높이의 선택도 주석으로 조정한다. Python/TS 이식 시 입력·출력 어댑터와 단위를 먼저 고정한다. 원 코드의 정확한 restart 지원 및 시험 커버리지는 not found. 소스: 위 GitHub README.

짝 데이터:

| 레코드 | 파일/크기 및 라이선스 | 검증 대상/결함 |
|---|---|---|
| E. Verkama, J. Yim, J. Piironen, R. L. Puurunen (2020), Zenodo https://doi.org/10.5281/zenodo.4354345 ; https://zenodo.org/records/4354346 | CC BY 4.0, 개별 파일명·크기/행수 not found; https://research.aalto.fi/en/datasets/examples-of-ald-saturation-profiles-in-rectangular-channel-lhar-s/ | pulse, 부분압, sticking의 계산 민감도. 실측 아님 |
| J. Yim, E. Verkama, R. L. Puurunen (2023), Zenodo https://doi.org/10.5281/zenodo.6997243 ; https://zenodo.org/records/6997243 | 총 766.9 kB, baseline CSV 12.6 kB, Fig4a–i의 9 변수별 결과; CC BY 4.0 https://research.aalto.fi/en/datasets/simulated-thickness-profiles-of-ald-film-in-a-wide-microchannel-o/ | Fig. 4 재현, 파라미터 스윕, 이식 코드 비교. 실측 아님 |

연결 논문: J. Yim, E. Verkama, J. A. Velasco, K. Arts, R. L. Puurunen (2022), PCCP 24, 8645–8660, https://doi.org/10.1039/D1CP04758B ; https://pubs.rsc.org/en/content/articlehtml/2022/cp/d1cp04758b . 원문은 두 모델 비교와 slope법의 역추정이 설정값보다 체계적으로 높을 수 있음을 보여준다. 따라서 계산 정답지의 자체 일치가 coefficient의 실제 정확도는 아니다.

C01의 2020 레코드 기본 계산 입력: H=500 nm, 250°C, 250 cycles, inert 부분압 500 Pa, A 몰질량 100 g/mol, inert 28 g/mol, 분자직경 A 0.600 nm/inert 0.374 nm, adsorption capacity 4 metal atoms/nm², 밀도 3.5 g/cm³, pulse 0.1 s, A 부분압 100 Pa, sticking 0.01. 출처: 위 Aalto 2020 레코드. 이 숫자는 **합성 설정값**으로 실측된 TMA 계수가 아니다.

2022 논문은 다른 계산 조건에서도 c를 10⁻⁴, 10⁻³, 10⁻², 10⁻¹, 1로 스윕한다. 예시 조건 H=0.1 µm, T=523.15 K, 한 사이클, pulse 2 s, A 초기 분압 10 Pa; 2023 Fig.4의 500 nm CSV 기본 조건과 혼합 금지. 이 범위는 수치 안정성 시험 영역이지 물리적 ALD 유효 창이 아니다. 출처: https://pubs.rsc.org/en/content/articlehtml/2022/cp/d1cp04758b .

권고: baseline으로 정규화, 단위, 침투 길이를 먼저 대조한다. 다음으로 압력·펄스·반응·밀도 변화 각각을 분리한다. 마지막에 E01을 별도 실험 표본으로 평가한다. DReaM 모델이 같은 데이터에 적합되어 있다면 E01을 독립 검증이라 부르지 않는다.

### P03. ALDReactor — 공장 레시피와 공급/반응 연결 코드 후보

https://github.com/awwerbro/ALDReactor ; MIT (저장소 LICENSE/README 표시). 개발자 계정 awwerbro, 학술 논문과의 공식 매핑·배포 버전·코드 총 용량은 not found. 입수: git clone, Python 3.10 환경, pip install . . README의 examples, configs/reactor_configs, configs/recipes 확인. JSON reactor 설정, 텍스트 valve/MFC/temperature recipe, JSON metadata, HDF5 공간·시간 출력 및 CSV 가상 센서 자료를 지원한다고 문서화되어 있다.

장점: 반응기 convection-diffusion, 표면 반응 및 증착·bubbler 잔량 추적이라는 인터페이스가 우리 경계 모델의 구현 참조에 적합하다. 문서에 적시된 한계: 런 사이 표면 상태는 기억하지만 압력 프로파일을 보존하지 않으며 온도 변화가 즉시 일어난다. 이는 완전한 state save/restore 계약에 맞지 않는다. 실제 장비 계측을 재현한 독립 자료·오차·입출구 원소수지 테스트의 합격 근거는 not found. README가 생성한다고 설명하는 센서 CSV는 실제 설비 로그가 아니다. 사용 전 버전, 라이선스, 코드 테스트, 결과 단위를 별도로 확인한다.

재사용할 레시피 fixture(README에서 유도): Ar 50 sccm 연속, 초기 10 s, 5회 × (A 1 s / purge 10 s / B 1 s / purge 10 s), 3회 × (A 2 s / purge 10 s / B 2 s / purge 10 s), reactor 500 K, bubbler 350 K. 출처: https://github.com/awwerbro/ALDReactor . 이 조건은 코드 예제이며 실제 운전 추천 레시피가 아니다. 산술 정답: cycle durations 22 s 및 24 s, 전체 시간 192 s; 연속 Ar 18.333 및 20.000 standard cm³/cycle, 초기 포함 총 160 standard cm³. 계산: 50×(10+5×22+3×24)/60. carrier와 precursor의 분리를 검증하는 fixture이며 TMA 실측 질량 정답은 not found. 초기·pulse 중의 purge gas도 장부에서 빠지지 않게 한다.

### P04. aldFoam — 고해상도 대조용, 상시 실행 엔진이 아님

A. Yanguas-Gil, J. A. Libera, J. W. Elam, Reactor scale simulations of ALD and ALE, Journal of Vacuum Science & Technology A (연결 저자 preprint 2021), https://arxiv.org/abs/2106.07132 ; 코드 https://github.com/aldsim/aldFoam . GPLv3. master는 OpenFOAM-10, openfoam6 branch는 OpenFOAM-6용이라고 명시한다. 코드/mesh 전체 파일 크기와 정답 파일 수 not found. 입수: 해당 버전 OpenFOAM에서 git clone 후 firstorder, dose, aldFoam 디렉터리에서 wmake.

원통형 및 300 mm 웨이퍼 cross-flow 반응기의 공간 수송 계산과 저차 모델의 오차 원인을 살피는 고해상도 참조다. core solver는 단일 전구체 reactive transport이며 경쟁 부산물 및 soft-saturation의 구현 상태가 제한적이라고 README가 설명한다. 최신 OpenFOAM 호환성도 보장하지 않는다. 절대 실측 B0/B1/B2 수지 데이터와 코드-데이터 전체 재현 결과 not found. GPLv3와 MIT 코드의 통합/배포 조건을 구분한다. 별도 실행 모듈 후보로 평가할 수 있지만 별도 실행이라는 이유만으로 라이선스 의무가 사라진다고 가정하지 않는다.

### C02/P05. aldopt — 레버 탐색용 비교 벤치마크

N. H. Paulson, A. Yanguas-Gil, O. Y. Abuomar, J. W. Elam (2021), ACS Applied Materials & Interfaces, 공개 저자 원고 https://www.osti.gov/servlets/purl/1839075 ; 코드 https://github.com/aldsim/aldopt ; Apache-2.0 표시 https://github.com/aldsim . 논문 DOI는 이번 조사에서 확인하지 못함(not found).

입수: git clone. Python 3.7.6, numpy 1.19.2, scipy 1.4.1 등 README 고정 의존성을 별도 환경에 구성. ALDmodel.py, physicsmodel.py, uptake_curve.py, ald_cost_sensitivity.py, ald_opt.py 및 반복·초기조건 민감도 스크립트. 파일 maximin_lhs_l2_10_4d.csv 및 maximin_lhs_l2_20_4d.csv는 4차원 10/20점 실험설계. 4개 모의 ALD 과정과 3개 탐색 정책(무작위, 전문가 규칙, Bayesian optimization), 노이즈 스윕. 논문 Fig. 1,4–10 및 SI 재현 스크립트의 대응은 README에 기재. 총 파일 크기와 모든 반복 수 not found.

검증 가능: 동일 평가 예산에서 도즈/퍼지 시간 변경으로 합성 GPC 및 비용 목표를 얼마나 빨리 달성하는지, 노이즈 민감도. 장비 정확도/실제 재료 절감률을 검증할 수 없다. C02의 비용함수와 우리 실제 구매 원장 정의를 동일시하지 않는다. 오래된 의존성 및 재현 미실행이 결함/제약이다.

### C03. saturationdataset — 제공된 train/test 분할

A. Yanguas-Gil, J. W. Elam (2022), JVST A 40(6), 062408, https://doi.org/10.1116/6.0001973 ; preprint https://arxiv.org/abs/2205.08378 ; 코드/데이터 https://github.com/aldsim/saturationdataset . 저장소 MIT 표시; 데이터에 별도 예외 라이선스가 있는지는 not found. 정확한 N별 배열 크기/행 수/바이트 수는 이번 검색에서 not found. 데이터 디렉터리와 README에서 받는다.

제공 파일: profiles_train_N.npy, dose_train_N.npy, sat_train_N.npy, 대응 test 3개, readdataset.py, aldnets.py, train_shallow.py, train_1deep.py, train_2deep.py. N은 각 profile의 두께 관측값 개수. README에서 profiles 및 dose를 모두 dose time 파일이라고 설명한 부분은 모호하므로 실제 loader와 npy shape를 대조하기 전 의미를 확정하지 않는다. 논문상 입력은 trial dose time과 위치별 막 두께, 출력은 포화 도즈 시간이다. 모델은 특정 reactor geometry에 종속된다.

합성 독립 test 분할에서 일반화 성능을 평가할 수 있으나, 새로운 장치/화학/절대 공급량에 대한 독립 실험 검증은 아니다. 포화 시간은 실제 순수 전구체 질량과 다르므로 공급량 환산에 별도 계량 이력이 필요하다.

### C04. plasmaml — PEALD 실패 모드 분류용 합성 벤치마크

A. Yanguas-Gil, J. W. Elam (2025), Physics of Plasmas, https://doi.org/10.1063/5.0275766 ; 기관 초록 https://www.anl.gov/argonne-scientific-publications/pub/195898 ; preprint https://arxiv.org/abs/2506.09313 ; https://github.com/anglyan/plasmaml (또는 https://github.com/aldsim/plasmaml). 라이선스: 명시 LICENSE not found, 재배포 보류. 파일 수/바이트/행 수 not found. git clone 후 dataset 및 readdataset.py.

train/test 자료는 2개 두께 profile, ALD 반응확률 beta, plasma 표면 재결합 확률 betarec, 완전 포화 필요 시간 배수 labels를 포함한다. 논문 초록의 10% 이내 포화시간 예측과 99% 재결합 지배 분류 정확도는 저자 합성 평가 결과다. 분포 이동한 실제 장비에서 성립한다는 근거가 아니다. 우리 기본 열 ALD는 이 수치로 합격 처리하지 않는다.

### P06. 기타 Argonne 코드 후보

https://github.com/anglyan/aldsim 및 https://pypi.org/project/aldsim (2024 copyright, BSD 계열; 조직 목록 https://github.com/aldsim 에 BSD-3-Clause 표시). 설치 pip install aldsim; 문서·examples·tests·src/aldsim. https://github.com/aldsim/machball (BSD-3-Clause 조직 표시) — 나노구조 self-limited reactive transport. 정확한 릴리스의 크기, 모델별 실행법, 테스트 정답 데이터와 실측 검증 범위 not found. aldsim은 개발 중이라고 스스로 표시한다. C01/P03처럼 구체적으로 파일 입출력이 확인된 후보를 우선하고, 이들은 차후 코드 조사 대상으로 둔다.

## 3. 문헌 검색 데이터베이스와 메타데이터 (실험 데이터가 아닌 L 등급)

| 자료 및 입수 | 규모·라이선스 | 재사용·결함 |
|---|---|---|
| S. Kim, Y. Kim, H. Park (2026), ALD process parameter database v2.9, https://doi.org/10.5281/zenodo.23027494 ; https://zenodo.org/records/23027494 ; NLM 카탈로그 https://datasetcatalog.nlm.nih.gov/dataset?q=0003341776 | ZIP 1.1 MB, MD5 40415fb810f018c90fb51a3a0e127a50, CC BY 4.0; 1,050 처리 대상 논문 중 597편에서 하나 이상 값, 3,884 article-field rows/5,565 개별 값 | 재료·전구체·공반응물·온도·GPC·압력·pulse·purge 탐색. 추출 모델의 오류, 논문 단위 편향 및 레시피 간 잘못된 조합 위험. span provenance 및 수동 gold로 검수. 공통 run_id의 절대 유량/원소수지 자료 아님. |
| 같은 DB의 관련 소프트웨어 https://doi.org/10.5281/zenodo.23027495 | Zenodo 데이터 레코드의 관련 software 링크만 확인. 크기·라이선스·정확한 실행환경 not found | 원문 추출 파이프라인 후보. 추출 정확도와 물리 예측 정확도 구별 |
| S. Sadruddin, J. D'Souza, E. Poupaki, A. Watkins, H. B. Giglou, A. Rula, B. Karasulu, S. Auer, A. Mackus, W. M. M. Kessels (2025), Schema-Miner, https://doi.org/10.5281/zenodo.16603412 ; https://zenodo.org/records/16603412 | v2, 실험/시뮬레이션 2범주 JSON schema; 파일 개수/크기/라이선스 not found | 필드 구조·의미·제약 참고. LLM+전문가 추출 스키마는 센서 데이터나 검증 정답이 아님 |
| P. M. Piechulla, M. Chen, A. Goulas, R. Puurunen, J. R. van Ommen (2025 v2), https://doi.org/10.5281/zenodo.14832687 ; https://zenodo.org/records/14832687 | 797 논문, XLSX 90.0 kB, 라이선스 not found. 이전 802편 버전은 제한 표시 https://zenodo.org/records/12700976 | 분말 반응기 검색; 영어 DOI 문헌 및 분말 지지체 한정. 최종 논문 https://doi.org/10.1021/acs.chemmater.5c01919 의 799편 집계와 v2 목록을 혼동하지 않음 |
| A curated dataset of thermal stability measurements for atomic layer deposition precursor compounds (2026), Computational Data Collection으로 단정하지 않음; 논문 DOI https://doi.org/10.1016/j.cdc.2026.101241 ; 저장소 https://doi.org/10.5281/zenodo.19369337 | 저자 명단·권호/바이트 not found; 논문 데이터 안내의 raw 1,117×21, cleaned 566×16, CC BY 4.0; 원자료 및 정제 CSV, 스키마, 사전, 출처표, README | 전구체 분해 경고 및 후보 선별. 75 SADT 혼입, 6 극단값, 21 상충 중복 그룹을 정제 과정에서 확인했다는 저자 설명. TGA/DSC/SDS 조건 이질적. 분해온도를 장비 ALD window로 사용 금지 |

자료 접근 제한: v2.9 Zenodo 직접 open cache miss, NLM 카탈로그 및 검색에서 확보한 저장소 정보로 제한; Schema-Miner 및 분말 자료는 내부 파일 미검수; 마지막 자료의 저장소 직접 다운로드 미수행. 메타데이터 자체의 확인 범위를 넘어선 개별 원문 정확도, 전체 행의 재현성: not found.

공개 ALD/ALE 전문 문헌 인덱스의 한 예인 AtomicLimits DB 관련 2026년 perspective (Chemistry of Materials, https://doi.org/10.1021/acs.chemmater.6c02250)는 수동 수록의 제한적 정보량을 명시한다. 이 DB 전체의 공개 dump, 데이터 라이선스 및 run-level 수지 검증 자료: not found. 데이터 탐색에는 유용하지만 별도의 원문 검증을 요구한다.

## 4. (a,b) 데이터가 지원하는 최소 공장 모델 및 측정 계약

일반 보고서의 방정식을 여기에서는 데이터 입력/출력 어댑터의 관점으로 한정한다. 공정 모델은 ① 레시피 이력 → ② 계량된 양의 적분 → ③ 반응/표면 상태 → ④ 제품 및 비제품 축적 → ⑤ 절대 또는 미확정 배기. 재고와 반응기 경계를 나누고 측정 여부를 명시한다. 방정식은 물질수지와 이상기체식에 의한 유도(D); 계측 근거 Maslar, Kimes, Sperling (2019), J. Res. NIST 124, https://doi.org/10.6028/jres.124.005 ; NIST Gas Flow Standards https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; J. Yim et al. https://doi.org/10.1039/D0CP03358H .

| 데이터 필드 | 정의 및 단위 | 어떤 자료로 검사 |
|---|---|---|
| cycle_id, phase_id, t_start, t_end | 이벤트 시간 s, 반열린 구간 | P03 recipe |
| q_set, q_actual, species, T_std, P_std, Z_std | 설정값과 실제 표준 유량 sccm, 기준 K/Pa/무차원; gas composition 포함 | P03 명령 시험; NIST 교정 실험 별도 |
| precursor_reservoir_mass, run_id | 순질량 kg, 병 계량/보충·교체 ID | 기존 보고서 병 소비 자료; raw not found |
| p_i, p_total, T, A, V | 화학종 분압/전체압 Pa, K, m², m³ | C01 합성 입력, E01 형상, 실제 절대 trace not found |
| N, h(x), density, element_fraction | cycle 수, 두께 nm, kg/m³, 원소 질량분율 | E01 두께, E02 SE/XPS; 밀도·면적 독립 계측 필요 |
| I_mz(t), response_matrix, out_flow | 상대 QMS 신호 또는 교정 계측값, 응답행렬, mol/s | E02/E03 상대 신호, E04 방법 |
| quality_flag, calibration_id, uncertainty | 제외 사유, 교정판, 단위별 표준불확도와 covariance | E01 적합도, E04 교정; 전체 행 not found |

유량 변환과 적분:
$$u_i(t)=\frac{P_s}{Z_sRT_s}\frac{10^{-6}}{60}q_{i,s}(t),\quad
m_{i,c}^{in}=M_i\sum_k u_{i,k}\Delta t_k.$$

q_i,s는 해당 화학종의 실제 표준 cm³/min, P_s [Pa], T_s [K], R [J/(mol·K)], Z_s 무차원, u_i [mol/s], M_i [kg/mol], Δt_k [s], m [kg/batch-cycle]. 10⁻⁶/60은 단위 변환. 조성이 y_i인 측정 총유량에서만 q_i,s=y_i q_mix,s. 병/기화기 앞 MFC의 캐리어 값을 TMA 몰유량으로 해석하지 않는다. 시간 변화가 있을 때 설정값과 실제 유량의 차이는 별도 센서 검증 대상이다. 근거 https://doi.org/10.6028/jres.124.005 ; SEMI E17 transient test 안내 https://store-us.semi.org/products/e01700-semi-e17-guide-for-mass-flow-controller-transient-characteristics-tests .

반응과 성장:
$$g(x)=\frac{h_{\rm end}(x)-h_{\rm start}(x)}{N},\quad
m_{f,c}=\int_{A_{\rm prod}}\rho_f(x)g_c(x)dA,\quad
A_{\rm prod}=\sum_w\pi(D_w/2-e_w)^2.$$
g [m/cycle], h [m], N 횟수, ρ_f [kg/m³], A_prod [m²], D_w 직경·e_w edge exclusion [m], m_f [kg/batch-cycle]. 기하학은 평탄 앞면 예제이며 패턴 면적/벽/뒷면은 별도로 합산한다. E01의 h는 자연산화막/광학 모델 영향이 있으므로 h_start를 알 수 없으면 논문과 일치하는 apparent GPC와 순증착 GPC를 구별한다. 출처 https://zenodo.org/records/3974438 ; https://doi.org/10.1039/D0CP03358H .

$$r_{e,c}=\sum_i a_{ei}n_{i,c}^{in}-\sum_i a_{ei}n_{i,c}^{out}
-\Delta E_{e,prod}-\Delta E_{e,wall}-\Delta E_{e,stored}-E_{e,other}.$$
a_ei 화학종 i당 원소 e 원자 개수, n [mol-species/cycle], E와 r [mol-atoms/cycle]. other는 명시된 경계 누출/기타 유출, 음의 순축적 허용. r≈0은 코드 보존 검사이며 입력을 가정한 결과가 독립 실측 검증이 되는 것은 아니다. 제품 Al 이용률은 ΔE_Al,prod / E_Al,in, 분모를 B0 혹은 B1 중 명시한다. 모델상 계산된 배기 잔차와 센서로 교정된 배기량을 구분한다. 근거: C01의 표면 반응 구조 https://doi.org/10.1063/1.5028178 및 기존 물질 분배 연구 https://doi.org/10.1115/1.4001686 .

배기 계측식(D: 역문제 추상화):
$$I_j(t)-b_j(t)=\sum_i K_{ji}p_i(t)+\epsilon_j(t),\qquad
n_i^{out}=\int y_i^{out}(t)\dot n_{tot}^{out}(t)dt.$$
I_j [A 또는 문서화된 detector signal], b_j 동일 단위 baseline, K_ji [signal/Pa]의 선형 교정 근사, p_i [Pa], ε 잡음, y_i=p_i/p_tot (동일 위치·조건에서 이상혼합 근사), dot n_tot [mol/s]. 반응기와 센서 사이 지연·샘플 분기·비선형 응답을 별도 calibration model로 둔다. K가 식별되지 않거나 전체 유량이 없으면 상대 QMS 신호를 mol/s로 바꾸지 않는다. 절대 배기량은 not found/unknown. 이 식은 Nguyen 논문의 구체 교정식 복제가 아니라 데이터 어댑터 제안이다. 근거: https://doi.org/10.1021/acs.chemmater.5c02268 ; https://doi.org/10.1021/acs.jpcc.4c05987 .

## 5. (c) 계수·운영 창의 자료별 해석

| 값/범위 | 근거 유형과 조건 | 사용 제한 |
|---|---|---|
| c_TMA=0.004, c_H2O=0.0003 | E01 논문 300°C LHAR 역추정, Table 2 https://doi.org/10.1039/D0CP03358H | 동일 profile의 역적합 및 독립 검증에 동시에 쓰지 않음 |
| c_TMA=(0.5–2)×10⁻³, c_H2O=(0.8–2)×10⁻⁴ | Arts 등 (2019), JVST A 37, 030908, 별도 LHAR 실험 https://doi.org/10.1116/1.5093620 (기존 보고서 계수) | 온도/표면 다름, 공장 구매 이용률 아님 |
| c=0.0001–1 | Yim 등 (2022), 합성 계산 스윕 https://doi.org/10.1039/D1CP04758B | 계산 stress 범위, 실측 계수 아님 |
| 4 metal atoms/nm², 3500 kg/m³ | C01 2020 baseline 설정 https://doi.org/10.5281/zenodo.4354345 | 실제 웨이퍼 막의 독립 측정값이 아님 |
| 300°C, 500 nm, 250–1000 cycles | E01 논문 Table 1 series D https://doi.org/10.1039/D0CP03358H | 고정 기하 모델에서는 채널 좁아짐의 영향 별도 |
| LiHMDS 200°C의 서로 다른 성장 모드 | E02 Fig.1 https://doi.org/10.1021/acs.jpcc.4c05987 | OOD fixture, TMA 계수로 전용 금지 |

공통 열 ALD 온도 창, 실제 장비의 공급 gain/lag, 챔버 기체 체류시간, wall sticking 및 wall capacity, 실제 precursor 사용률, 절대 exhaust calibration matrix의 재사용 가능한 독립 측정 파일: **not found**. 전구체의 열분해 후보 데이터는 운전 경계를 사전에 선별하는 L 등급이며 반응기·표면 화학을 합친 유효 창을 대체할 수 없다. 특히 LHAR 채움, 가역 흡착, CVD 성분, 응축, 불완전 purge를 창 외 경고로 분리한다(근거 https://doi.org/10.1039/D0CP03358H ; https://doi.org/10.1021/acs.jpcc.4c05987 ). 모델 간 slope 역추정 bias는 확정적으로 보편 계수가 동일하다는 주장에 반대되는 조건부 계산 결과이다(https://doi.org/10.1039/D1CP04758B).

## 6. (d) 실제 공개된 자료의 조합 가능성

| 자료 | 기체 입력/배기 | 성장 | 연결의 수준 | 불확도 및 결손 |
|---|---|---|---|---|
| E01 V0001 | 명령 timing/조건, 절대 trace not found | raw 광학 두께/적합도 | 같은 표본의 recipe↔성장 | spot 및 광학 편향; 수지 불가 |
| E02 4TU | 시간 분해 QMS raw 등록 | SE raw, XPS raw 등록 | 같은 연구의 성장 모드와 QMS Fig.3/5/6/7, run_id 동기화 미확인 | 절대 유량 및 표준불확도 not found |
| E03 RODBUK | TOF-MS raw 등록 | XAS 및 SEM/AFM, GPC pairing not found | 같은 연구 자료 | 센서 교정/정확한 pairing not found |
| E04 ACS SI | RGA 교정곡선, CO₂ 정량 방법 | wafer GPC not found | 분말 반응기 교정 | 구체적 전체 raw/uncertainty 수치 not found |
| 기존 Larrabee Fig.8(b) | 상대 QMS | QCM | 동일 그림, 원시 CSV not found | 절대 species flow 없음 |
| C01–C04 및 P03/P04 | 계산량/명령·가상 trace | 계산 profile | 재현용 입력↔출력 | 합성 참값, 계측 오차 아님 |

행별 출처: E01 https://doi.org/10.5281/zenodo.3974438 ; E02 https://doi.org/10.4121/06bf96d9-18a7-4738-a1d8-efa8abbc7154 ; E03 https://doi.org/10.57903/UJ/58IJY5 ; E04 https://doi.org/10.1021/acs.chemmater.5c02268 ; Larrabee https://doi.org/10.1063/1.4774042 ; 계산 자료 https://doi.org/10.5281/zenodo.6997243 ; https://github.com/aldsim/aldopt ; https://github.com/aldsim/saturationdataset ; https://github.com/anglyan/plasmaml ; https://github.com/awwerbro/ALDReactor ; https://github.com/aldsim/aldFoam .

**완전한 (d) 조건의 공개 정답지: not found.** 가장 중요한 새 사실은 QMS와 성장 측정의 원시 파일이 함께 등록된 다른 ALD 화학계 자료가 존재한다는 것이다. 이는 우리가 인터페이스, 데이터 정렬, 성장과 신호의 동시 평가를 준비할 수 있게 하지만 TMA 물질사용량 검증의 빈칸을 채우지는 않는다.

## 7. (e) 사전 등록 검증 묶음 — 합성·실험·보존식 분리

아래는 설계 제안(D)이며 실행 결과가 아니다. 공개된 논문 값은 이미 열람했으므로 이를 blind holdout이라고 주장하지 않는다.

### H0: 레시피 및 해석해 unit test (코드 검증)

P03의 예제 192 s 및 Ar 160 standard cm³를 이벤트 시간 fixture로 등록한다. 큰 factory tick에 반응 phase가 여러 번 들어오더라도 이벤트 경계에서 분할 적분해야 한다. 출처 https://github.com/awwerbro/ALDReactor .

별도 순수 비반응 기체 test: V와 S_eff 일정, λ=S_eff/V [s⁻¹], 일정 u [mol/s], n [mol]. D(선형 물질수지 해):
$$n_{k+1}=n_k e^{-\lambda\Delta t}+u(1-e^{-\lambda\Delta t})/\lambda,\qquad
n_{out,k}=u\Delta t+n_k-n_{k+1}.$$
λ=0일 때 n_{k+1}=n_k+uΔt. 임의 fixture λ=1 s⁻¹, u=2 µmol/s, n₀=0, Δt=1 s이면 n₁=1.2642411 µmol, out=0.7357589 µmol. 물리식에서 유도한 인공 정답이지 실제 챔버 파라미터가 아니다. 부동소수 허용차(제안) 10⁻⁹ mol 이하와 수지 정규화 잔차 10⁻⁸ 이하 중 요구 단위에 맞는 기준을 사전 설정(작은 도즈에서 절대차만으로 합격하지 않도록 함). n₀+in=out+n₁를 독립 확인한다. checkpoint/restore 시 recipe pointer, gas, surface, reservoir, 누적 원장을 모두 직렬화한다.

### H1: 공개 계산 재현과 별도 제공 test

- C01 2023 baseline 및 Fig4a–i CSV: 원 코드와 우리 구현에 같은 설정값을 전달하고 thickness(x) [nm]를 비교한다. 출력과 수치 설정을 동결 후 CSV 비교. 한 변수별 변화, n(x)≥0, θ∈[0,1], 수지 보존을 각각 판정한다. 원래 모델과의 오차는 코드 이식 오차이다. 입력 이력은 레코드의 p_A와 pulse, 형상, 온도, 용량/밀도 조건. 절대 공급/배기 정답은 없다.
- C03: 제공 train 파일로만 학습하고 test의 sat labels를 평가 단계까지 읽지 않는다. 입력은 profile과 trial dose time, 출력 saturation time [s]. 모델 선택/하이퍼파라미터 조정에는 train 내부 검증만 쓴다. 다른 화학/형상으로 넘어가는 시험을 별도 그룹으로 둔다. 데이터가 이미 공개되었으므로 파일 분리 기반 held-out이며 외부 독립 실험은 아니다. 출처 https://github.com/aldsim/saturationdataset ; https://doi.org/10.1116/6.0001973 .

### H2: 공개 실험 retrospective holdout 후보

E01 sample 8/V0001는 도표와 기본 관측값을 열람했으므로 재현 목표만 가능하다. 추가 공개 Table 1에서 sample 9(2000 nm) 및 sample 11(1000 cycles)을 형상/누적 사이클 외삽 검사로 격리한다. sample 8과 유사 조건이지만 새 조건에서는 실제 채널 높이 변화가 반응에 영향을 준다. 레시피 입력: 300°C, 약 3 hPa, 0.1/4/0.1/4 s, 500 또는 1000 cycles; 출처 https://doi.org/10.1039/D0CP03358H . 명령만으로 순수 p_A(t) 이력을 알 수 없으므로 별도 계수·경계 분압 추정 사용 시 provenance/불확도와 예측 대상의 독립성 표시. 실험 관측은 GPC nm/cycle, 침투 깊이 µm 및 접근 가능한 전체 두께 profile nm. 이미 공개된 수치를 봤으므로 모델 고정 후 비교하더라도 완전 blind 아님. sample 8 외 전체 원시 파일 not found; 실제 예측 및 오차 not found.

$$g_{\rm app}(x)=h(x)/N,\quad \tilde x=x/H,\quad
f(\tilde x)=g_{\rm app}(\tilde x)/g_{\rm entrance},\quad
PD_{50}=x:f(x/H)=0.5.$$
H는 설계 또는 실측 채널 높이(같은 정의), x와 PD_50 [m 또는 µm], f 무차원, g_entrance는 사전에 정의한 입구 plateau 기준. 이 지표는 Yim 등 2020의 scaled/normalized profile에 따른 것이다(https://doi.org/10.1039/D0CP03358H). 입구 부근 잔막/자연산화막과 spot convolution을 사전 규칙으로 처리한다. 예측에 동일 test의 측정 profile을 사용해 계수를 맞추고 정답이라고 선언하지 않는다.

### H3: 신규 봉인된 실제 공장 물질수지 검증

기존 보고서 H1/H2와 별도로 이 데이터 관점의 **새 실험 프로토콜**을 제안한다. 대표 장비는 계측 가능한 TMA–물 시간분리 열 ALD, 평탄 wafer 및 기존 성장막. 공장 안전·운영 레시피는 장비 승인 범위에서만 선택한다. 신규 run_id, 동일 장비에서 독립 도즈 교정/blank chamber/purge tail/막밀도·조성/벽 쿠폰 먼저 확보하고 고정. 대표 예제는 E01의 연구조건을 참고한 300°C, 500회, TMA 0.1 s, purge 4 s, H₂O 0.1 s, purge 4 s, 승인된 carrier setpoint; 이 값은 공개 실험 조건이지 사용자 장비 적합성 주장이 아니다. 두 번째 조건은 승인된 창 내 다른 pulse 또는 wafer load로 선택. 장비 및 면적은 실제 사양을 데이터에 기록한다. 정량 유량 데이터는 아직 없으므로 입력 history의 실제 파일은 not found. 출처 https://doi.org/10.1039/D0CP03358H ; https://doi.org/10.6028/jres.124.005 .

| 시험 | 고정 입력 | 숨겨 둘 관측 및 오차 |
|---|---|---|
| 공급 | valve/MFC 명령, 병 초기조건, 온도·압력 | 독립 화학종 유량 [mol/s], pulse 적분 [µmol], 병 감소 [g/run] |
| 반응 | 실제 종별 공급 이력, 온도, 반응면적, 초기 표면 상태 | thickness map [nm], GPC [Å/cycle], 막질량 [mg/cycle] |
| 배기 | 고정 공급/반응 모델과 같은 초기 상태 | 교정 QMS/FTIR+총 출구 유량, [µmol/cycle] 및 [mol/s] |
| 전체 수지 | 위 독립 관측, 벽/트랩/잔류량 추가 | Al/O/C/H 원소 잔차 [mol-atoms/cycle 및 % input] |
| 모드 전환 | 별도 E02 LiHMDS 자료(전용 화학 어댑터) | 성장 기울기/상대 QMS 타이밍, 실제 절대 배기 합격과 분리 |

QMS 데이터 정렬은 압력/밸브 공통 시계 또는 사전 교정된 지연값으로 고정. test 결과로 자유 time-shift를 골라 오차를 숨기지 않는다. GPC는 최소한 별도 SE/XRR/조성 계측을 사용한다. 불확도 방법은 JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E 및 JCGM 106:2012 https://doi.org/10.59161/JCGM106-2012 참고. 신규 실험 실행/오차/합격: not found.

### 7.1 공통 오차 지표 및 허용치 계약

관측 j의 예측 ŷ_j, 독립 측정 y_j, e_j=ŷ_j−y_j. 단위는 원래 y와 동일. N_obs는 유효 관측 수(위치점, pulse, cycle, 또는 run을 구분).
$$MAE=\frac{\sum_j|e_j|}{N_{\rm obs}},\quad
RMSE=\sqrt{\frac{\sum_j e_j^2}{N_{\rm obs}}},\quad
B_{\rm rel}=100\frac{\sum_j e_j}{\sum_j y_j}.$$
마지막 식은 동일 단위, 양의 총량의 편향 %; 분모 0이면 NA. 비균일 시간 trace는 사전 정의된 시간 가중치로 적분한다:
$$RMSE_t=\sqrt{\frac{\sum_j e_j^2\Delta t_j}{\sum_j\Delta t_j}},\qquad
\eta_e=\frac{\Delta E_{e,prod}}{E_{e,in}}.$$
서로 다른 크기의 batch를 합산할 때 per-cycle, per-wafer, per-batch 분모 혼용 금지. QMS 상대 신호는 동일 장치 교정 후 normalized peak 및 delay를 사전 정의하며 이를 절대 mass error와 합산하지 않는다.

허용치는 실험 결과를 보기 전에 정한다. 막 두께 요구 δ_h [nm], N cycles이면 δ_g=δ_h/N [nm/cycle]; 원료별 비용 오차 예산 B_i [원/run]와 단가 c_i [원/kg]에서 δ_m=B_i/c_i [kg/run]. 총 예산 Σ B_i 이내. 실제 장비의 δ_h, B_i, c_i 및 공장 합격 규격은 not found. 데이터 노이즈와 모델/입력 오차를 분리한다.

$$u_e^2=u_{\hat y}^2+u_y^2-2\,{\rm cov}(\hat y,y),\qquad U_e=k u_e.$$
선형화 가능한 측정식 f에서 u_y²≈∇fᵀΣ∇f. Σ는 입력 공분산 행렬, k는 선정된 확장계수. 제안 판정: |e|+U_e≤δ_req이면 PASS, |e|−U_e>δ_req이면 FAIL, 나머지 INCONCLUSIVE. 불확도가 없거나 커서 판단할 수 없으면 미검증이다. 확장계수 k를 조건 없이 정확 95%라고 하지 않는다. 근거 https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 .

구체적인 사전 기준 예시(D, 미승인): C01 코드 대조는 수치 오차 예산으로 정규화 RMSE 1% 이내, 단위가 있는 penetration error도 별도 제한; H3 신규 실제 GPC 오차 0.005 nm/cycle와 재료별 배치 상대 편향 5%를 잠정 목표로 둔다. 물리적으로 충분한지 확인한 뒤 test를 열어야 한다. 이 값은 논문이나 표준의 합격 수치가 아니다. 공개 sample 8·9·11에 이 예시 기준을 사후 적용해 합격을 주장하지 않는다.

## 8. 재사용 라이브러리 등록 및 경쟁/벤치마크 조사 판정

### 8.1 권장 evidence manifest (제안)

각 자료를 다음 속성으로 한 번만 등록한다. 예시 ID: S108-E01, S108-C01, S108-P03, S108-H3. 원시 bytes와 변환 bytes의 해시를 별도로 저장한다.

| 필드 | 내용 |
|---|---|
| source_url, version, author, year, venue | DOI 및 릴리스/commit, 데이터 버전 |
| artifact_path, sha256, original_md5 | 파일명/경로, 실제 다운로드 뒤 계산. 게시 MD5를 SHA256으로 기입 금지 |
| license, access_status | 명시 라이선스 및 허용 범위, unknown 구분 |
| evidence_kind, measured_fields, simulated_fields | 실험/합성/문헌 집계/가상 센서 |
| boundary, species, units, T_std/P_std | B0/B1/B2, 몰질량 및 원자 등가 정의 |
| reactor_geometry, surface, recipe, run_id | 동일 런/별도 런, 초기상태, 정확한 recipe |
| uncertainty_model, instrument_id, known_defects | 독립 교정, 불확도 및 유효 데이터 제외 사유 |
| train_group, test_group, frozen_model_hash | 같은 반응기·recipe·paper 자료가 train/test를 가로질러 누출되지 않도록 그룹 |
| prediction_target, tolerance, decision | 대상, 판정 기준, 합격/실패/판단유보 및 not found |

원래 데이터가 raw라고 표기되어도 물리량으로 보정되지 않은 원시 센서 signal일 수 있다. 원문 figure digitization은 변환 자료로 따로 저장하고 digitizer의 픽셀/축 변환 오차를 추가한다. DOI나 원문 figure locator가 없는 파라미터는 검증 라이브러리의 확정 계수에 올리지 않는다.

### 8.2 공개 대회 여부와 실행 우선순위

이번 검색 범위에서 ALD의 공장측 kg/cycle, 절대 종별 유입/배기, 독립 막 성장 및 불확도를 한데 묶어 리더보드/참가자 holdout으로 운영하는 공개 대회·표준 인스턴스는 **not found**. C02–C04는 저자 배포 벤치마크이지 공개 경쟁 대회로 간주하지 않는다. E01 연구도 conformality benchmark를 제안하지만 공장 물질 사용량 대회는 아니다(https://doi.org/10.1039/D0CP03358H ; https://github.com/aldsim/aldopt ; https://github.com/aldsim/saturationdataset ; https://github.com/anglyan/plasmaml ).

우선 시행 제안:
1. E01, C01/P02 파일을 DOI 버전으로 확보해 해시·라이선스와 행 수를 확인한다. 실측과 계산을 별도 evidence로 관리.
2. P03와 H0로 recipe/timing/purge 적분, 중간 저장 및 복원, 공급·벽·막 장부 일치의 코드 검증.
3. E02 데이터를 입수해서 파일 단위 run_id와 측정 형식을 확인하고 절대량 없는 QMS의 signal-only 어댑터 구현.
4. 실제 장비의 독립 질량/유량/성장/벽/배기 계측을 설계해 H3 수행. 미측정 출력은 unknown.
5. aldopt 및 saturationdataset으로 레버 최적화 평가를 별도로 수행. 합성에서의 최적 비용이 현장 실적이라는 표기 금지.

근거와 권고의 구분: 보존 및 단위 변환은 확립된 물리식, 교정과 사전 판정은 계측 관행, E01/E02 결과는 조건부 관측, 가역 반응 기구와 추정 계수 전이 가능성은 미확정이다. 코드 이식 선택, 잠정 수치 허용치, 위 H0–H3 및 데이터 manifest는 연구자의 제안이며 사용자 승인·장비 시험을 대신하지 않는다.

조사 한계: 공개 웹 검색의 일부 출판사/Zenodo/4TU 페이지가 접근 제한, cache miss, 429 또는 CAPTCHA를 반환했다. 해당 자료의 기관 카탈로그, 검색 가능한 원문 텍스트 및 레코드 메타데이터를 근거로 삼았으며 압축파일 자체 파싱이나 수치 재현을 완료하지 않았다. 논문 HTML과 저장소 설명을 사용했고, 별도 PDF 도표의 직접 판독에 의존한 신규 수치는 넣지 않았다. 출처가 없는 파일명, 용량, 라이선스 및 불확도는 not found로 두었다. 모든 추천 자료가 완전한 공장 물질수지 정답지는 아니며, 구체적인 독립 계측의 공백을 그대로 남긴다.

## 9. 최종 대응표 — 이 시각이 우리 사례에 바꾸는 것

| 변경/권고 | 근거 URL |
|---|---|
| 원료 장부와 제품 성장의 검증 상태를 분리하고, 절대 배기를 미검증으로 표시 | https://doi.org/10.6028/jres.124.005 ; https://doi.org/10.1063/1.4774042 ; https://doi.org/10.1021/acs.chemmater.5c02268 |
| 실제 TMA–H₂O LHAR 두께 정답지 V0001 추가; 입구 보정·광학 오차 명시 | https://doi.org/10.5281/zenodo.3974438 ; https://doi.org/10.1039/D0CP03358H |
| DReaM-ALD/CSV로 공통 엔진 확산·반응 및 공간 성장 모듈 검증(실측과 별개) | https://doi.org/10.5281/zenodo.7759195 ; https://doi.org/10.5281/zenodo.6997243 ; https://doi.org/10.1039/D1CP04758B |
| ALDReactor 예제로 phase 분할·연속 purge 적분·상태 복원 시험 | https://github.com/awwerbro/ALDReactor |
| 상대 배기 trace와 성장 raw를 별도 화학 테스트에 연결하고 절대 신호 교정 자료 추가 | https://doi.org/10.4121/06bf96d9-18a7-4738-a1d8-efa8abbc7154 ; https://doi.org/10.1021/acs.jpcc.4c05987 ; https://doi.org/10.57903/UJ/58IJY5 ; https://doi.org/10.1021/acs.chemmater.5c02268 |
| CFD는 별도 대조 엔진, 코드·배포 라이선스 검토 | https://github.com/aldsim/aldFoam ; https://arxiv.org/abs/2106.07132 |
| 레버 정책을 고정 예산의 합성 test로 비교, 실험 정확도와 분리 | https://github.com/aldsim/aldopt ; https://www.osti.gov/servlets/purl/1839075 ; https://github.com/aldsim/saturationdataset ; https://doi.org/10.1116/6.0001973 ; https://doi.org/10.1063/5.0275766 |
| 문헌 추출값은 provenance 있는 후보만 등록하고 공장 운전 창을 별도 검증 | https://doi.org/10.5281/zenodo.23027494 ; https://doi.org/10.5281/zenodo.16603412 ; https://doi.org/10.1016/j.cdc.2026.101241 |
| 신규 실제 holdout에 구매·막·배기·벽 독립 계측 및 사전 허용오차 적용 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.1021/acs.chemmater.5c02268 |
