---
id: X062-webgpt-adjacent
question_id: X062
domain: development-management
source: webgpt-adjacent
title: 독립 재빌드와 산출물 출처 검증
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #39 — 검토한 소스와 실제 실행한 산출물이 동일한 계보를 갖는지 독립적으로 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X062 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 검토된 소스와 실제 배포 산출물의 연결을 증명하는 방법 — 이웃 분야 · 최근 동향

조사일: 2026-11-29 (한국 시간). 조사 범위: 2021–2026년의 자동차 OTA, 원격 증명, 인증 투명성, 제조 디지털 스레드, 우주항공 M&S, 의료기기 생산 품질관리, 금융 모델 위험 관리, 경영과학, 통계적 실험계획, 기계학습·과학 계산·경제학의 재현성. 일반 웹 검색과 공개 원문 열람, 별도의 소형 시험을 직접 수행했다. Deep Research 미사용.

## 0. 기존 보고서와의 관계, 결론

기존 일반 조사 X062를 GitHub master에서 읽었다. 파일 blob SHA: 053a4a16ed72c1fc632510dc95debe0ce3ad85f7. 기존 보고서는 이미 소스·빌드 입력·산출물 지문, SLSA 스키마와 레벨, in-toto, npm lockfile, 재현율, Nix/Maven/Debian/Arch 및 OSS Rebuild 연구, 독립 재빌더, 시간·경로·의존성 변경 시험, 소형 chroot 실험, 그래프와 상태 관리까지 다룬다. 따라서 이 보고서는 그 내용을 재작성하지 않고, 다른 분야에서 증거의 독립성·현재성·사용 목적·검사 비용·복구 가능성을 처리하는 방법을 추가한다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt.md

**핵심 결론 [제안]: 빌드 증명과 배포 승인을 서로 다른 역할로 나누고, 산출물 지문이 같아도 현재 승인 정책·입력·배포 대상·검증 목적이 다르면 재승인한다. 재빌드의 독립성과 음성 대조의 검출력을 검증하고, 산출물 동일성과 모델 사용 적합성을 별도 판정한다.** 이 원칙은 자동차 Uptane의 역할 분리, IETF RATS의 증거 평가와 승인 분리, NASA M&S의 개발 능력 및 사용 결과 평가, 금융의 객관적 모델 도전, NIST 조합 시험으로부터 도출했다. 출처: https://uptane.org/docs/2.1.0/standard/uptane-standard ; https://www.rfc-editor.org/rfc/rfc9334.html ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm ; https://csrc.nist.gov/pubs/cswp/26/ordered-t-way-combinations-for-testing-state-based/final

구분:
- [확립] 규격·공식 문서가 규정한 내용, 명시한 가정에서 직접 도출되는 수학식, 혹은 논문에서 해당 표본에 대해 관찰한 결과.
- [관행] 공개 분야에서 제안되거나 구현·사용되는 방식. 전체 산업의 강제 요건 또는 보급률로 해석하지 않는다.
- [논쟁/한계] 외삽이 곤란하거나 보증이 추가 가정에 의존하는 사항.
- [제안] 우리 프로젝트에 맞게 번역한 설계, 지표 또는 시험 계약. 원래 규격이 강제한 것으로 간주하지 않는다.
- [실측] 이번 채팅의 소형 시험 결과. 제품 실측과 구별한다.
- not found: 확인 가능한 증거를 찾지 못했거나 현재 자료와 권한으로 실제 제품에 대해 관측하지 못한 사항.

가정: 실제 제품의 승인 commit, 배포 이미지, 공식 빌드 명령, 비밀 키, 배포 호스트는 지정되지 않았다. 연구 저장소를 운영 빌드 저장소로 간주하지 않는다. 프로젝트 설명에 근거해 물류 판과 비용 장부, TAKT/AMS, 공통 물리 엔진의 모델·FMU·자산·계산 결과를 서로 다른 검증 대상으로 본다. 대상은 소스/빌드/실행 증명이지 물리 정확도 자체가 아니다. 실제 운영 아티팩트의 증명 여부: not found. 시험은 임시 디렉터리의 고정 Git 리비전으로 제한했다.

## 1. 2021–2026년 이웃 분야의 진전과 이식 가능성

| 연도 | 1차 근거(저자·기관·발표처) | 해당 분야의 관찰·해결 방식 | 우리 프로젝트로 이식하는 부분 / 한계 |
|---|---|---|---|
| 2021 | Gleixner, Hendel, Gamrath 외, Mathematical Programming Computation 13, 443–490, MIPLIB 2017. https://doi.org/10.1007/s12532-020-00194-3 | [확립] 후보 5,721개 중 collection 1,065개, benchmark 240개를 데이터와 최적화로 선정 | 고정된 검증 세트와 다양한 실패 유형을 커버하는 선택 재검증. MIP 해의 최적성과 빌드 바이트 동일성은 다름 |
| 2021 | Pineau, Vincent-Lamarre, Sinha, Larivière, Beygelzimer, d'Alché-Buc, Fox, Larochelle, JMLR 22(164), 1–20. https://www.jmlr.org/papers/v22/20-303.html | [확립] NeurIPS 2019 프로그램을 분석, 코드 제출·재현 도전·체크리스트를 결합 | 사람/다른 에이전트의 재실행과 결과 기록. 유사한 수치가 동일한 실행 파일임을 증명하지는 않음 |
| 2021 | Laurie, Messeri, Stradling, IETF RFC 9162(Experimental). https://www.rfc-editor.org/rfc/rfc9162.html | [확립] 인증서 발행을 추가 전용 로그와 Merkle 증명으로 감사 | 과거 승인/철회 기록의 변경 탐지. 로그 포함 자체는 승인 정당성 증명이 아님 |
| 2021 | UN Regulation No.156, Official Journal of the EU L82, 60–74, 2021/388. https://eur-lex.europa.eu/eli/reg/2021/388/oj/eng ; https://unece.org/transport/documents/2021/03/standards/un-regulation-no-156-software-update-and-software-update | [확립] 차량 소프트웨어 업데이트 및 관리 시스템의 형식 승인 규정 | 배포 대상과 변경 영향의 추적을 고려. 해당 법규가 TAKT에 적용된다고 주장하지 않음 |
| 2022 | Kuhn, Raunak, Kacker, NIST CSWP 26. https://csrc.nist.gov/pubs/cswp/26/ordered-t-way-combinations-for-testing-state-based/final | [확립] 상태와 입력 순서에 의존하는 실패를 조합 시험으로 다룸 | timestamp/path 상호작용, 승인 후 정책 변경, 순서 의존 오류 검출 |
| 2023 | Uptane Standard 2.1.0, 2023-06-06. https://uptane.org/docs/2.1.0/standard/changelog ; https://uptane.org/docs/2.1.0/standard/uptane-standard | [확립] 역할별 키, Director/Image 저장소 및 차량 측 full verification | 빌드 등록과 환경별 배포 허가의 분리. 차량 ECU 전용 절차는 그대로 복제하지 않음 |
| 2023 | Birkholz, Thaler, Richardson, Smith, Pan, IETF RFC 9334(Informational). https://www.rfc-editor.org/rfc/rfc9334.html | [확립] Attester, Verifier, Relying Party, reference values 및 별도의 평가 정책 | 에이전트 생성 기록을 그 자체로 승인하지 말고 검증자/배포 제어기의 권한을 분리 |
| 2023 | ICH Q9(R1), FDA 최종 가이드, 2023-05. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q9r1-quality-risk-management | [관행] 의약품 품질 위험 관리에서 형식성·주관성·위험 기반 의사결정 문제를 명시 | 변경 영향과 추가 재검증의 이유를 위험 수준별로 기록. 특정 등급을 우리 기준으로 강제하지 않음 |
| 2024 | NASA-STD-7009B, 2024-03-05. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf | [확립] M&S 생애주기에서 개발 및 사용의 신뢰성 평가를 분리하고 범위·자료·가정·검증 기록을 요구 | 같은 바이너리라도 새 판·목적·경계조건의 검증 적합성은 따로 판단 |
| 2024 | Leo, Crusoe, Rodríguez-Navas 외, PLOS ONE 19(9):e0309210. https://doi.org/10.1371/journal.pone.0309210 | [확립] Workflow Run RO-Crate로 연구 워크플로의 실행 출처 및 관련 객체를 함께 묶음; 6개 워크플로 시스템 구현 사례 | 빌드와 시뮬레이션 시험을 함께 복구할 수 있는 증거 패키지. 패키지 자체는 진위 인증을 대신하지 않음 |
| 2024 | Thurman, Trainer, Barnard Feeney, Astheimer, Hardwick, Hedlind, NIST 연구(2024-07-16). https://www.nist.gov/publications/research-results-and-recommendations-universally-unique-identifiers-product-data | [확립] 제품 데이터 표준에서 지속적 UUID와 사람용 식별자의 병용 필요성 및 지원 부족을 분석 | 동일 요구/모델의 논리적 ID와 특정 버전 지문 분리 |
| 2024 | Standfield, Holterfield, Waddell, NIST 공개 연구(2024-04-25). https://www.nist.gov/publications/spatial-and-temporal-data-alignment-disparate-sources-feature-association | [확립] STEP AP242, NC, MTConnect, QIF로 설계·계획·실행·품질 자료를 공간/시간상 연계 | CAD 형상/면/영역의 변경과 검증 근거를 연결. 단순 파일명 매칭을 피함 |
| 2025 | Lundblade, Mandyam, O'Donoghue, Wallace, IETF RFC 9711(Standards Track). https://www.rfc-editor.org/rfc/rfc9711.html | [확립] Entity Attestation Token의 nonce 및 개별 엔터티 식별 등 명시 | 설치 후 측정 증거의 신선도와 인스턴스 ID. TPM/TEE 보증은 실제 지원하는 환경에서만 |
| 2025 | Brodeur, Sung, Miguel, Vilhuber, Hoces de la Guardia, NBER Working Paper 33753, 2025-05. https://www.nber.org/papers/w33753 ; https://escholarship.org/uc/item/8zk2h520 | [관측/작업논문] SSRP 초기 487건, 최근 연구의 기본 계산 재현성 약 30%라는 이질적 결과 | 실패한 재현 기록도 표준화해 남김. 표본과 정의가 다른 빌드 재현율과 비교 금지 |
| 2026 | FDA, Computer Software Assurance for Production and Quality Management System Software, 2026-02. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software | [관행] 2025-09-24 가이드를 대체하고 생산/품질관리 소프트웨어의 위험 기반 보증을 권고 | 위험 높은 배포 경로·판정 장부·모델의 시험 엄격성 강화. 의료기기 법적 적합성 판단은 별개 |
| 2026 | NASA-HDBK-7009B, 2026-02-03, NASA Technical Handbook. https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 | [관행] 2024 표준의 요구를 구현하는 예시·기법을 안내 | 공통 물리 엔진과 판정 결과의 사용별 신뢰도 설명에 활용 |
| 2026 | FRB/OCC/FDIC, SR 26-2, 2026-04-17. https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm ; https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm | [관행] 기존 SR 11-7 및 21-8을 대체, 물질성·객관적 challenge·상호의존 모델 위험·지속 검증 | 공통 solver나 비용 모형을 여러 제품이 공유하는 위험 평가. 생성형·에이전트 AI는 해당 가이드의 직접 적용 범위 밖 |
| 2026 | Jędrzejewski-Szmek, Cavalca, van der Waa, Fedora 46 Change 제안(2026-09-10 갱신). https://fedoraproject.org/wiki/Changes/Package_builds_are_expected_to_be_reproducible | [관측/제안] 작성자는 약 90% 도달을 보고하고 99% 이상 목표, 역사 빌드 복구·rebuilderd·패키지별 결함 보고를 제안 | 자동 교정 및 재빌드 서비스와 관리 지표. 원본 전체가 아니라 일부 메타데이터 제외 기준이며 99%는 달성 실적 아님 |

이 표는 선정 문헌의 연표이며 각 분야를 전수 조사했다는 뜻이 아니다. 2026년 문서는 확인한 발행일/문서 상태를 사용했으며 제안·가이드와 시행 규격, 심사 논문과 작업논문을 구분했다.

## 2. 자동차 OTA와 제어·원격 증명: 등록된 파일과 허가된 설치는 다른 주장이다

### 2.1 역할 분리와 대상 지정

[확립] Uptane 2.1.0의 기본 구조에서 Image repository는 이미지와 관련 메타데이터를 제공하고 Director repository는 차량/ECU의 재고 및 소프트웨어 버전 정보를 바탕으로 설치할 이미지를 지정한다. 5.4.4.2의 full verification은 같은 이미지에 대한 두 저장소의 Targets 메타데이터를 대조한다. 5.4.3.4는 하드웨어 식별자, release counter와 이미지 hash 등의 확인을 포함한다. Primary ECU는 설치 전에 full verification을 해야 하며 Secondary는 가능하면 수행한다. 설치 이미지 정보를 차량 manifest로 다시 보고하는 경로가 있다. 출처: https://uptane.org/docs/2.1.0/standard/uptane-standard

[제안] 같은 원리를 작은 소프트웨어 프로젝트에 적용할 때 세 주체를 둔다. (i) 빌더가 서명한 빌드 기록, (ii) 별도의 검토 승인자/배포 승인자가 서명한 릴리스 계약, (iii) 배포 대상이 보고한 현재 실행 산출물. 기존 에이전트가 보고서를 쓴 것과 별개의 기계 승인 검사를 통과해야 한다. 하나의 운영자가 두 역할을 담당하더라도 공통 키와 공통 관리자에 의한 위험을 명시하며 진정한 독립 운영 조직이라고 주장하지 않는다.

수학식 [제안]:

$$
h_S=H(S),\quad h_I=H(C(I)),\quad h_A=H(A)
$$

$$
\begin{aligned}
G_{\rm admit}(A,P_b,P_r,X,t)={}&
{\rm Verify}_{K_b}(P_b)\land{\rm Verify}_{K_r}(P_r)\\
&\land[P_b.subject=h_A=P_r.subject]\\
&\land[P_b.input=h_I^{actual}=h_I^{approved}=P_r.input]\\
&\land{\rm SourceRecipeBuilderOK}(P_b,X)\\
&\land{\rm TargetOK}(P_r,X)\land{\rm FreshOK}(P_r,X,t)\\
&\land{\rm RebuildOK}\land{\rm TestsCurrent}.
\end{aligned}
$$

H는 SHA-256(256 bit 출력), S는 선언된 소스 바이트 집합, A는 실제 배포 후보 바이트, I는 소스·의존성·toolchain·build recipe·설정의 manifest, C는 사전 합의된 정규 직렬화, P_b/P_r은 각각 빌드 출처 증명과 배포 승인(별도 서명 메시지), K_b/K_r은 승인된 역할별 신뢰 루트, X는 기대값 및 배포 대상 계약, t는 평가 시각(UTC 초 또는 명시된 표준 시간), 각 항은 참/거짓/미확인으로 평가하며 미확인은 통과하지 않는다. SourceRecipeBuilderOK에는 승인 canonical source와 commit, recipe/workflow, 빌더/서명자 신원, 허용 입력, target과 일치 여부를 포함한다. 설계 근거: https://uptane.org/docs/2.1.0/standard/uptane-standard ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://csrc.nist.gov/pubs/fips/180-4/upd1/final

배포 후에는 별도 식으로 검사한다.

$$
G_{\rm live}=G_{\rm admit}\land[H(A_{\rm observed})=h_A]\land[H(C(I_{\rm runtime}))=h_{I,\rm runtime}^{approved}]\land {\rm FreshMeasurementOK}
$$

A_observed는 해당 인스턴스의 실제 관측 파일/이미지 식별 대상, I_runtime은 동적으로 불러오는 모델·계수·설정·데이터·FMU 등의 목록이다. 배포 전 승인과 실제 가동 확인이 완료되기 전의 상태를 구분한다. 동일 파일을 다시 승인해도 다른 환경에 설치하는 권한이 자동 발생하지 않는다. 이는 Uptane/RATS를 이용한 자체 설계이지 차량 규격이 소프트웨어 일반에 강제하는 절차는 아니다. 출처: https://uptane.org/docs/2.1.0/standard/uptane-standard ; https://www.rfc-editor.org/rfc/rfc9334.html

### 2.2 신선도: 오래된 진짜 서명과 새로운 가짜 서명을 구별

[확립] RATS RFC 9334는 증거 생성, 증거 평가, 평가 결과 이용을 다른 역할로 정의한다. Verifier는 evidence, reference value, endorsement 및 appraisal policy로 평가하며 relying party는 결과에 자체 정책을 적용한다. 10절에서는 nonce·시간 기반 신선도 등을 논의한다. RFC 9711은 2025년 EAT 표준에서 nonce의 최소 엔트로피를 64 bit로 명시하고 개별 엔터티 식별, 프로파일별 신선도 메커니즘을 다룬다. 출처: https://www.rfc-editor.org/rfc/rfc9334.html ; https://www.rfc-editor.org/rfc/rfc9711.html

[제안] 승인 기록의 현재성은 단순 최신 날짜가 아니라 승인에 사용한 정책 세대와 의존성의 일치로 판정한다.

$$
{\rm FreshOK}(P_r,X,t)=[e_r=e_X]\land[t_{start}\le t<t_{expiry}]\land{\rm NotRevoked}(P_r,t)
$$

e_r/e_X는 승인 기록과 현재 정책에 지정된 세대 번호(무차원 정수); t_start/t_expiry는 승인 효력의 시간 범위(UTC 초); 폐기·철회·예외 여부는 별도 검사한다. 만료 정책은 사용자의 실제 운영 요구에 맞춰 지정해야 하며 모든 조직에 적합한 기간: not found. 과거 감사는 당시 e_X 및 신뢰 루트를 복구해 계산하고 현재 배포는 현재 정책을 사용한다. 과거 판정이 정당했다는 것과 지금도 승인 가능하다는 것을 구별한다.

실제 실행의 freshness가 중요한 대상은 verifier가 발행한 1회성 nonce를 포함한 관측 응답을 사용한다. 단순 서버가 과거 저장 digest와 nonce를 되돌려 주는 것으로 실제 로드된 코드의 무결성을 보증할 수 없다. 측정과 서명의 결합 및 측정 신뢰 경계를 검증해야 한다. hardware attestation 구축 전에는 software observation으로 표시한다. 출처: https://www.rfc-editor.org/rfc/rfc9334.html ; https://www.rfc-editor.org/rfc/rfc9711.html

| 증거 | 배포 전 관측해야 할 내용 | 신뢰 경계/결손 처리 |
|---|---|---|
| 소스 | 실제 checkout의 commit/tree/내용 digest 및 review decision digest | 소스 자체 승인과 build provenance 분리 |
| 빌드 입력 | 의존성 URI/version/digest, 실제 도구/이미지, workflow digest, buildType, externalParameters | 불명 입력은 unknown; 출력이 같더라도 입력 변경 검출 |
| 빌더 | builder.id, signer/issuer, 신뢰 경계, invocationId | 문자열만 믿지 않고 인증 신원과 allowlist 대조 |
| 출처 증명 | subject digest와 서명된 predicate, 원문·정책·검증기 버전 | 서명 검증과 승인 기대값 검사를 별도 수행 |
| 배포 승인 | artifact/input digest, 환경·제품·epoch·유효기간·검토/시험 근거 | 빌더와 다른 승인 역할의 신원 |
| 실제 관측 | 배포 인스턴스, artifact/runtime digest, 시각 또는 nonce | 인증된 측정 범위 명시; 없으면 predeploy만 확인 |

표는 프로젝트 추가 계약이다. SLSA 필드와 자동차·RATS 설계 근거: https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://uptane.org/docs/2.1.0/standard/uptane-standard ; https://www.rfc-editor.org/rfc/rfc9334.html

### 2.3 SLSA 보증과 신뢰를 혼동하지 않기

[확립] 시드 문서 3개를 다시 열었다. Reproducible Builds는 동일 소스·환경·명령으로 지정 산출물의 동일 비트를 다시 만들 수 있는지를 정의한다. SLSA v1.2 build provenance는 buildDefinition과 runDetails, builder.id 등 빌드의 출처를 전달하고 외부 파라미터를 소비자가 검증해야 한다. 실제 predicateType은 https://slsa.dev/provenance/v1 이다. FAQ는 verified reproducible build가 독립 플랫폼에 의해 출처를 상호 뒷받침하는 보증 방식이며 필수 SLSA 요구 그 자체는 아니라고 설명한다. 소스·의존성·배포 위협은 재현성만으로 해결되지 않는다. 출처: https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/faq

[확립] Build L1은 provenance 존재, L2는 hosted build platform의 서명 provenance, L3는 더 강한 위변조 방지 및 빌드 간 격리 등 플랫폼 보호를 다룬다. Source track은 별도 보증 범위이고 resolvedDependencies의 완전성은 best effort이다. 자세한 규격 술어와 필드는 기존 보고서에 있다. 따라서 이 보고서의 입력 폐쇄성, 두 역할 서명, 독립 재빌드, 배포 후 확인은 별도의 프로젝트 요구이며 SLSA L3라는 이름만 붙여 충족했다고 할 수 없다. 출처: https://slsa.dev/spec/v1.2/build-track-basics ; https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/source-requirements ; https://slsa.dev/spec/v1.2/build-provenance

[논쟁/한계] 같은 제어 평면이 둘의 결과와 키를 모두 바꿀 수 있다면 두 빌드 일치나 서명 두 개만으로 독립성을 확보하지 못한다. 두 조직이 공통으로 사용하는 컴파일러·상위 공급망도 별도의 위험이다. 프로젝트의 현재 SLSA level, builder/signer의 독립 신뢰 경계: not found.

## 3. 인증서·제조 디지털 스레드: 판정의 현재성과 복구 가능성을 분리한다

[확립] RFC 9162의 Certificate Transparency v2는 2021년 발행된 Experimental RFC로 인증서 기록과 로그 감사를 Merkle tree로 지원한다. 일관성 증명은 이전 로그가 이후 로그의 접두 기록임을 확인하도록 하고, 서로 다른 참가자에게 다른 로그 뷰를 제공하는 문제는 별도 대응이 필요하다. 출처: https://www.rfc-editor.org/rfc/rfc9162.html

[제안] 지식 기반의 검토 승인, 출시 계약, 철회 기록을 추가 전용 감사 원장에 넣고, 정기적으로 로그 root를 별도 관리자가 보관한다. 다음 식은 RFC 9162 §2.1의 도메인 분리 해시 방식에 근거한 예시이다.

$$
\begin{aligned}
MTH([])&=H(\epsilon),\\
MTH([d])&=H(0x00\parallel d),\\
MTH(D_n)&=H(0x01\parallel MTH(D_{0:k})\parallel MTH(D_{k:n})).
\end{aligned}
$$

D_n은 순서가 있는 n개의 기록(바이트열) 목록, n은 건수, k는 n보다 작은 최대 2의 거듭제곱(n>1), d는 한 기록의 canonical bytes, epsilon은 빈 바이트열, 0x00/0x01은 각각 leaf/internal node를 구별하는 1-byte prefix, H는 SHA-256이다. 포함 증명과 이전 root→새 root의 일관성 증명 및 서명된 root를 보관한다. 기록의 진위, 내용의 과학적 타당성, 원본 파일의 가용성은 별도 문제이다. 원장에 개인 데이터·비밀 키·사내 원문 자체를 노출하지 않고 권한이 있는 원본 저장소의 digest와 제한된 메타데이터를 저장한다. 외부 증인 수, 보관 비용, 적정 주기: not found. 출처: https://www.rfc-editor.org/rfc/rfc9162.html

[확립] 제조 디지털 스레드에서 NIST 연구 Thurman 외(2024)는 영속적 UUID와 사람용 식별자가 요구 정보 추적에 필요하다는 점과 기존 제품 데이터 시스템의 지원 공백을 분석한다. Standfield 외(2024)는 여러 설계/제조/품질 데이터의 공간·시간 정렬을 보여 준다. 출처: https://www.nist.gov/publications/research-results-and-recommendations-universally-unique-identifiers-product-data ; https://www.nist.gov/publications/spatial-and-temporal-data-alignment-disparate-sources-feature-association

[제안] 우리 지식 그래프에는 안정적인 논리 ID와 불변 버전 ID의 두 층이 필요하다.

| 논리 ID | 불변 버전 ID의 예 | 변경 시 처리 |
|---|---|---|
| 물류 판 | board-id@manifest-digest | 도로·공장 수요·비용 항목의 입력 변경 확인 |
| 공정 물리 모델/자산 | model-id@model-digest, face-role-id@geometry-version | solver·CAD topology·면 역할·단위 변화 재검증 |
| AMS 판정 계약 | contract-id@policy-digest | 같은 결과라도 정책 변경 시 재판정 |
| 검토 결정 | review-id@decision-digest | 승인·철회·예외 관계를 append-only로 보존 |
| 배포물 | release-id@artifact-digest | 동일 릴리스 이름으로 다른 파일을 덮지 않음 |

ID 재사용은 기록의 논리적 연속성을 의미하고 동일 내용의 증명은 digest로 한다. CAD에서 같은 형상 의미가 다른 직렬화나 topology ID를 가질 수 있으므로 의미 매핑과 원본 해시를 분리한다. 출처: 위 두 NIST 연구 및 https://reproducible-builds.org/docs/definition/

[제안] 감사 지표 세 가지를 분리한다.

$$
R_{\rm recover}=\frac{\#\{j:\text{당시 자료·정책·검증기 회수 및 판정 재계산 가능}\}}{N_{\rm audit}}
$$

$$
R_{\rm decision}=\frac{\#\{j:\text{회수 성공 및 재계산 판정=기록 판정}\}}{N_{\rm audit}},\qquad
R_{\rm current}=\frac{\#\{j:\text{현재 정책에서 필수 근거 전부 유효}\}}{N_{\rm active}}
$$

N_audit는 사전 확정한 감사 대상 결정 수, N_active는 현재 활성 결정 수; 각 비율은 무차원(×100하면 %), 미회수는 분모에 남으며 분모 0이면 not found/정의 불가로 보고한다. 과거 승인과 현재 승인 상태의 차이는 오류라고 단정하지 않는다. 원문 불가, 지문 불일치, 정책 부재, verifier 부재, 증거 누락, 철회·변경이라는 원인을 나눈다. 근거: https://www.rfc-editor.org/rfc/rfc9334.html ; https://www.rfc-editor.org/rfc/rfc9162.html ; https://www.researchobject.org/workflow-run-crate/

## 4. NASA·의료기기·금융 모델 리스크: 검토된 빌드라고 해서 승인된 사용은 아니다

### 4.1 NASA M&S 표준의 직접적 이식

[확립] NASA-STD-7009B(2024) 4.2.1의 [M&S 45]는 개발에 사용한 자료 및 지원 소프트웨어 유지, [M&S 46]은 단위와 좌표계 기록, [M&S 11–14]는 가정·추상화·수학·한계·허용 사용의 기록을 요구한다. 4.2.5의 [M&S 18]은 validation domain 기록, 4.3.1의 [M&S 26]은 허용된 사용과 검증 범위 내에서의 실행 또는 벗어난 범위·영향에 대한 경고를 요구한다. 4.3.6의 [M&S 31/49]는 사용 결과 신뢰성 및 위험 평가를 다룬다. 2026년 NASA-HDBK-7009B는 구현을 안내한다. 출처: https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009

[제안] 실제 적용에선 다음 두 증명 대상을 따로 묶는다.

$$
V_{\rm build}=G_{\rm live}
$$

$$
V_{\rm use}(u)=V_{\rm build}\land[u\in U_{\rm allowed}]\land[x(u)\in D_{\rm validated}]\land{\rm VVCriteriaPass}(u)
$$

u는 시뮬레이터의 구체적 사용 목적·운전 조건, x(u)는 입력 조건 벡터(예: kg/s, Pa, K, s, 상대습도 무차원 등 각 물리량의 단위 포함), U_allowed는 승인된 사용 목적 집합, D_validated는 측정·검증이 적용되는 입력 영역, VVCriteriaPass는 그 사용 목적의 검증/확인 조건이다. 바이트 동일성이 사용 영역의 확장을 허용하지 않는다. D_validated가 부분적으로만 알려졌다면 unknown을 부여하고 자동 승격하지 않는다.

프로젝트 예시(입력은 프로젝트 브리프, 아래는 적용 제안):
- 물류 판: 운송 정책 코드와 기준판이 같더라도 비용 장부나 수요·납기 조건의 변경은 별도의 판정 계약 변경으로 본다.
- TAKT/AMS: 센서 분석 실행 파일이 같아도 센서 채널과 공정 상태 또는 장애 주입 조건, 평가 판정 계약이 달라지면 기존 성능 증거가 여전히 적용되는지 검토한다.
- 공통 물리 엔진: FMU·solver·재료계수·CAD face 역할이 다르면 이전 열·물질전달 시험을 자동 승계하지 않는다. 고정 유량/특정 기하에서 확인된 결과는 임의 3D 기하 및 가변 유량까지 입증하지 않는다.

출처: https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf . 이 예시는 외부 연구가 우리 제품을 평가했다는 뜻이 아니다.

### 4.2 위험 기반 재검증과 독립적인 challenge

[관행] FDA의 2026-02 CSA 가이드는 의료기기 생산/품질관리 자동화에서 위험 기반 보증과 필요한 추가 엄격성을 제안한다. ICH Q9(R1)(2023)은 품질 위험 관리의 형식성, 의사결정, 주관성 문제를 다룬다. FRB/OCC/FDIC의 SR 26-2(2026) 가이드는 모델의 위험을 사용 목적·노출·복잡성 등에 맞춰 관리하고 공통 가정·자료 및 모델 사이의 연쇄 위험과 객관적 challenge를 고려한다. 직접 범위는 금융 모델이고 생성형/에이전트 AI는 제외한다. 출처: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q9r1-quality-risk-management ; https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm

[제안] 위험을 단일 합산 점수로 만들어 암호학적 검증 실패를 상쇄하지 않는다. digest mismatch, 서명 오류, 승인 입력 변경, 만료 승인 등은 강제 거절. 비용/시간 기반 우선순위는 이 강제 조건을 지킨 뒤 추가 시험을 어떤 순서로 할지 결정하는 데만 사용한다.

| 변경 | 기본 검사 | 추가 검증을 크게 해야 하는 이유 |
|---|---|---|
| 문서 오탈자 | 변경된 문서 digest 및 영향 확인 | 문서가 실제 번들/빌드 입력에 포함되면 예외가 아님 |
| 패키지/toolchain 변경 | 새 input manifest, 독립 재빌드, provenance 재검증 | 공통 의존성 영향의 전파 |
| solver·비용 장부·AMS 알고리즘 변경 | 위 검사 + 영향받은 모델·기준판/판정 계약 회귀 | 결정의 경제·물리적 영향이 클 수 있음 |
| 배포 정책/신뢰 루트 변경 | 서명 및 정책 재평가 | 산출물 변경 없이 과거 증명 무효화 가능 |
| 의존성 그래프 누락 | 추적 복구 또는 보수적 전체 검증 | 영향 없음의 부정확한 추정 방지 |

선택적 검증을 위한 표는 프로젝트 제안이다. 근거: 위 FDA 및 금융 가이드와 https://slsa.dev/spec/v1.2/faq ; https://standards.nasa.gov/node/263

## 5. 경영과학·통계·상태 기반 시험: 검증 횟수보다 어떤 실패를 검출하는가

### 5.1 OR의 benchmark 설계와 제한 예산

[관측] Gleixner 외(2021), MIPLIB 2017 논문은 5,721개 후보에서 1,065개 collection과 240개 benchmark를 도출했다. 문제의 특징·난이도·다양성을 최적화에 반영한다. 사이트는 실행 스크립트, 해 검사기 및 인스턴스를 제공하며 자료의 오류 가능성도 명시한다. 출처: https://doi.org/10.1007/s12532-020-00194-3 ; https://miplib.zib.de/

[제안] X062는 빌드·승인·실행 증거에 대한 독립 시험 카탈로그를 두고 다수의 제품이 공유하는 결함 유형과 변경에 의해 영향받는 항목을 우선 포함한다. 테스트 카탈로그는 일반적인 벤치마크와 이전에 실패했던 영구 회귀 세트를 구분한다.

$$
\min_{x_i\in\{0,1\}}\sum_i c_i x_i
$$
$$
\text{s.t. }\sum_i a_{ij}x_i\ge k_j\quad(j\in J_{\rm required}),\quad x_i=1\ (i\in T_{\rm mandatory})
$$

i는 시험 항목, j는 요구 검출 유형/영향받은 증거 영역, c_i는 실행 비용(초 또는 동일 통화/비용 단위), x_i는 선택 여부, a_ij는 그 시험의 j 검출 커버리지(0/1, 사전 정의), k_j는 요구되는 커버 수(정수), T_mandatory는 승인 필수 시험. 예산 B(초)를 별도 제약으로 둘 수 있으나 불가능하면 검증 미완료로 판정한다. a_ij는 시험 설계와 실제 검출 결과로 갱신하고 단순 에이전트의 자신감 점수로 대입하지 않는다. 이 식은 MIPLIB 자체의 선정식 복제가 아니라 데이터 기반 테스트 선정 원리를 옮긴 제안이다. 출처: https://doi.org/10.1007/s12532-020-00194-3 ; https://csrc.nist.gov/pubs/cswp/26/ordered-t-way-combinations-for-testing-state-based/final

### 5.2 조합과 사건 순서 검증

[확립] Kuhn, Raunak, Kacker(2022), NIST CSWP 26은 상태 기반 시스템에서 입력의 값뿐 아니라 순서가 실패를 결정할 수 있음을 다룬다. NIST는 ACTS 및 조합 커버리지 도구를 공개하고 있다. 2024 CT4AIES 도구 페이지는 제약을 지원하는 ACTS와 coverage 도구를 안내한다. 출처: https://csrc.nist.gov/pubs/cswp/26/ordered-t-way-combinations-for-testing-state-based/final ; https://csrc.nist.gov/projects/combinatorial-testing-for-ai-enabled-systems/downloadable-tools ; https://github.com/usnistgov/combinatorial-testing-tools

[제안] 각 인자의 가능한 수준을 미리 정의한다: 시간/mtime, 빌드 위치, OS 이미지, 의존성 버전, 로케일, 파일순서, 공유 캐시/네트워크 허용 여부, signer, 승인 대상, 정책 세대. 이 중 빌드에 영향을 주어도 되는 것은 I에 넣고 무관해야 할 변수만 perturbation E로 다룬다.

$$
C_t=\frac{|\{u\in U_t:\exists i,\ u\text{가 실행 완료 시험 }i\text{에서 커버됨}\}|}{|U_t|}
$$

U_t는 제약을 만족하는 t개 인자의 값 조합 전체 집합, C_t는 무차원 커버율. 실행되지 않은 케이스는 커버되지 않은 것으로 남긴다. 순서가 중요한 경우 U_t를 유효 사건 순서 패턴 집합으로 바꿔 별도의 ordered coverage를 기록한다. t=2를 초기 실무값으로 제안하지만 t=3 이상 또는 특정 전체 조합이 필요한지 실제 오류 관측에 따라 추가한다. t-way 커버는 전수 보증이 아니다. 이식 근거: https://csrc.nist.gov/pubs/cswp/26/ordered-t-way-combinations-for-testing-state-based/final ; https://csrc.nist.gov/Projects/automated-combinatorial-testing-for-software/acts-library/covering-array-library

필수 순서 대조 [제안]:
1. build → review → approve → deploy: 정확히 허용된 파일과 대상이면 통과.
2. build → review → approve → dependency change → deploy: 입력이 변경되므로 거절.
3. build → approve → policy revision → old approval replay: 현재 세대에서 거절.
4. build → approve → deployment → revoke → restart: 재시작/재배포 전 현재 정책 평가.
5. build → rebuild mismatch → normalize → deploy: 설명되지 않은 원본 차이를 숨기면 거절.
6. build → approve target A → deploy target B: 타깃 불일치로 거절.

### 5.3 엄격 재현율, 검출률과 통계적 불확실성

$$
Q_{\rm strict}=\mathbf1[H(A_1)=H(A_2)],\quad
R_{\rm all}=\frac{N_{\rm match}}{N_{\rm scheduled}},\quad
R_{\rm cond}=\frac{N_{\rm match}}{N_{\rm compare}},\quad
R_{\rm compare}=\frac{N_{\rm compare}}{N_{\rm scheduled}}.
$$

N_scheduled는 사전 지정한 동일 선언 입력의 원본/재빌드 비교 수, N_compare는 양쪽 산출물을 확보하여 실제 비교한 건수, N_match는 비교 결과 원본 digest가 동일한 건수. 비교 실패/미실행은 R_all 분모에 남긴다. 단위는 비율 또는 %. N_compare=0인 조건부 비율은 not found. 입력을 일부러 바꾼 대조는 동일 입력 재현율의 분모가 아니다. 원본과 정규화 비교는 다른 지표이다. 출처: https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/faq

검증기 자체에 대한 지표 [제안]:

$$
D_{\rm neg}=\frac{N_{\rm correctly\ rejected}}{N_{\rm injected\ invalid}},\quad
P_{\rm pos}=\frac{N_{\rm correctly\ admitted}}{N_{\rm known\ valid}}
$$

N_injected invalid는 입력 바꿔치기·출력 불일치·잘못된 역할 서명·정책 replay 등 고의 불합격으로 사전 명시한 시험 수, N_known valid는 정상 대조 수. 실제 시험이 완료되지 않은 음성 대조를 통과 처리하지 않는다. 오류 종류별 분모와 수행 커버를 별도 표시한다.

[확립/수학적 도출] 독립이고 같은 실패 확률 p를 가진 Bernoulli 시험 n회에서 실패 0회일 확률은 (1-p)^n이다. 따라서 one-sided exact binomial 상한(신뢰수준 1-alpha)은

$$
p_U=1-\alpha^{1/n}.
$$

예시(실제 제품 실적 아님, alpha=0.05): n=2이면 77.64%, n=10이면 25.89%, n=30이면 9.50%, n=59이면 4.95%, n=299이면 1.00% 미만이다. n은 독립 비교 건수이고 p_U는 실패 확률 상한(무차원). 분포 가정에 근거한 직접 계산이며 NIST의 exact binomial 방법을 참고했다. 출처: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm

[논쟁/한계] 동일 호스트, 공통 컴파일러와 고정한 결함 인자의 여러 실행을 독립 확률표본처럼 처리하면 신뢰구간의 의미를 잃는다. 알려진 공격 유형을 모두 거절했다는 기능 시험과 일반 공격 확률의 추정은 구분한다. 위 수식은 적절한 표본 모델을 수립한 경우의 예이지 재현 가능한 파일이 악성일 확률을 추정하는 식이 아니다. 보안에 대한 제품 고유 실패 확률 및 관리 도메인 상관성: not found. 독립성 한계 출처: https://slsa.dev/spec/v1.2/faq

## 6. ML·과학 계산·경제학: 산출물 재현성과 의사결정 재현성을 구분

[확립] Pineau 외(2021), JMLR은 코드 제출 정책, 커뮤니티 재현 도전, 체크리스트를 결합한 NeurIPS 프로그램을 보고했다. 이 분야의 재현성 정의는 동일 코드/자료에서 유사한 연구 결과를 얻는 것으로, 소프트웨어 패키지 바이트의 완전 동일성과 다르다. 출처: https://www.jmlr.org/papers/v22/20-303.html

[관행] PyTorch 문서는 부동소수점 연산 순서 및 CPU/GPU·릴리스·플랫폼 차이 때문에 수학적으로 같은 계산의 비트 단위 동일성이 보장되지 않을 수 있음을 설명한다. 출처: https://docs.pytorch.org/docs/main/notes/numerical_accuracy.html ; https://github.com/pytorch/pytorch/blob/main/docs/source/notes/randomness.md

[제안] 시뮬레이터 배포 파일의 해시 동일성은 엄격 비교하고, 실행 수치의 재현 여부는 별도 규약으로 비교한다.

$$
V_{\rm numerical}=\bigwedge_{j=1}^{m}
\left[|y_j-y_j^{ref}|\le a_j+r_j|y_j^{ref}|\right]
$$

m은 사전 선택된 측정량 수, y_j와 y_j^ref는 동일 단위(예: Pa, K, kg, 비용 단위)의 관측값, a_j는 해당 단위의 절대 오차 허용치, r_j는 무차원 상대 허용치. 영 기준값에는 a_j를 통해 판정한다. 실제 tolerance는 측정 정확도와 의도한 용도에 근거해 사전 설정한다. 제품의 승인 tolerance: not found. 수치 비교의 합격으로 원본 바이너리 해시 불일치를 덮지 않는다. 근거: https://docs.pytorch.org/docs/main/notes/numerical_accuracy.html ; https://standards.nasa.gov/node/263 ; https://reproducible-builds.org/docs/definition/

[확립] Leo, Crusoe, Rodríguez-Navas, Sirvent, Kanitz, De Geest, Wittner, Pireddu, Garijo, Fernández, Colonnelli, Gallo, Ohta, Suetake, Capella-Gutierrez, de Wit, Kinoshita, Soiland-Reyes(2024), PLOS ONE 19(9):e0309210은 Workflow Run RO-Crate를 제안하고 6개 워크플로 시스템 구현과 영상 분석 사례를 보고한다. 공개 프로파일은 process/workflow/provenance run의 세 수준을 제공한다. 출처: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0309210 ; https://www.researchobject.org/workflow-run-crate/ ; https://w3id.org/ro/wfrun/process/0.5 ; https://w3id.org/ro/wfrun/workflow/0.5 ; https://w3id.org/ro/wfrun/provenance/0.5

[제안] RO-Crate 같은 교환 구조에 실행 당시의 artifact digest, input manifest, 테스트 계약과 결과, 기준판 및 데이터 원문, verifier 버전, 리뷰의 증거 포인터를 포함한다. 요약 보고서를 증거 원본으로 대체하지 않는다. 해시 및 서명 envelope는 별도로 유지하며 RO-Crate를 SLSA attestation으로 오인하지 않는다.

[관측/한계] 경제학의 Brodeur 외(2025), NBER WP33753은 공개 SSRP 초기 487개 재현 보고서를 요약하고 최근 연구의 기본 계산 재현성이 약 30%라는 결과를 제시한다. 이번 열람에서 NBER 페이지 직접 열기는 403, 대학 저장소는 봇 제한이 있었으며 공개 저자/저장소 초록에서 수치와 서지를 대조했다. 전체 논문의 해당 세부 분모 및 표본의 선별 과정을 독립 확인한 결과: not found. 이 작업논문 수치를 소프트웨어의 strict reproducibility 비율로 바꾸거나 전체 경제학 분야의 모집단으로 단정하지 않는다. 출처: https://www.nber.org/papers/w33753 ; https://doi.org/10.3386/w33753 ; https://escholarship.org/uc/item/8zk2h520

[제안] 에이전트가 내린 판정은 최종 요약만 남기는 대신 판정에 들어간 원래 실행 명령, 테스트 지표, 근거 링크·해시, 적용된 규칙 버전, 실행 오류, 반대 증거까지 보존한다. 다른 에이전트/검증자가 원문에서 같은 결정까지 재구성할 수 있는지 별도 평가한다. 연구 재현성 공동체 방식의 이식이며, 에이전트 답변의 문장 단위 동일성을 강제하지 않는다. 근거: https://www.jmlr.org/papers/v22/20-303.html ; https://www.researchobject.org/workflow-run-crate/ ; https://www.nber.org/papers/w33753

## 7. 2024–2026 재현 빌드 운영 동향: 원인별 개선과 역사 재빌드

[관행] Fedora의 ReproduciblePackageBuilds(2024 변경 문서)는 add-determinism으로 파일에 포함된 가변 메타데이터의 결정성을 개선하려고 한다. 2026 Fedora 46 변경 제안은 2023년 mtime clamp와 Python bytecode 처리, 2024년 add-determinism을 이전 작업으로 언급하며 역사 Koji 빌드 재실행 및 패키지별 문제 보고를 제안한다. 90%는 제안 작성자의 보고치, 99% 이상은 목표이다. 예외에 build timestamp, 서명 및 관련 메타데이터가 포함되므로 원본 전체 strict 동일률로 해석하면 안 된다. 표본 건수 및 목표 실현의 독립 검증: not found. 출처: https://fedoraproject.org/wiki/Changes/ReproduciblePackageBuilds ; https://fedoraproject.org/wiki/Changes/Package_builds_are_expected_to_be_reproducible

| 불일치 원인/위험 | 확인 가능한 자료 | 프로젝트 처리 |
|---|---|---|
| 파일 mtime 및 생성 메타데이터 | Fedora 2024/2026 변경 문서; https://fedoraproject.org/wiki/Changes/ReproduciblePackageBuilds | 사전 규정된 SOURCE_DATE_EPOCH 및 아카이브 정책. 실제 배포 후보의 원본 digest는 계속 기록 |
| 빌드 경로 | 공개 RB 문서; https://reproducible-builds.org/docs/build-path/ | 다른 경로로 재빌드하고 결과 대조 |
| 시간과 경로의 상호작용 | NIST의 조합 시험 원리; 본 보고서 §8의 고의 결함 시험 | 단일 인자뿐 아니라 결합 시험 |
| 의존성의 교체·재해석 | SLSA schema와 FAQ; https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/faq | 실제 의존성 지문이 다르면 원본 출력이 같아도 새 승인 |
| 계산 플랫폼/연산 순서 | PyTorch 수치 정확도 문서; https://docs.pytorch.org/docs/main/notes/numerical_accuracy.html | 빌드 파일의 차이와 실행 수치의 차이를 별도 분석 |
| 도구가 알려진 메타데이터를 제거한 뒤 일치 | Fedora 제안의 예외 정의; https://fedoraproject.org/wiki/Changes/Package_builds_are_expected_to_be_reproducible | 정규화 정책 자체를 버전 고정. 설명 없는 원본 차이는 거절 |
| 실제 제품 원인별 발생 비율 | not found | 임의 비율을 부여하지 말고 최초 출시부터 원인별 원본 비교·빌드 실패를 계측 |

공개 자료/도구의 역할을 분리한다. 재현 가능 정의: https://reproducible-builds.org/docs/definition/ . SLSA provenance 스키마: https://slsa.dev/spec/v1.2/build-provenance . 독립 재빌드 보증 한계: https://slsa.dev/spec/v1.2/faq . 독립 패키지 검증: https://github.com/kpcyrd/rebuilderd (기존 보고서에서 이미 확인). 새 참고 도구/문서: Fedora add-determinism 및 역사 재빌드 제안 https://fedoraproject.org/wiki/Changes/Package_builds_are_expected_to_be_reproducible ; NIST ACTS와 ordered test 도구 https://csrc.nist.gov/projects/combinatorial-testing-for-ai-enabled-systems/downloadable-tools ; Workflow Run RO-Crate https://www.researchobject.org/workflow-run-crate/ . 마지막 두 도구는 각각 시험 설계 및 기록 묶음용이며 독립 빌더나 서명 검증기를 대신하지 않는다.

## 8. 직접 실행한 추가 실험 — 시간×경로 상호작용 및 역할/정책 replay

기존 일반 보고서가 시간·경로를 개별 교란하고 의존성을 바꾼 소형 실험을 이미 수행했다. 이번에는 NIST 조합 시험과 Uptane/RATS 관점을 추가한다. 실제 제품의 승인 revision은 not found. 다음은 이번 채팅 Linux 환경에서 실행한 별도 소형 fixture이며 실제 TAKT 배포 증명이 아니다.

### 8.1 설정과 결과

[실측] 고정된 Git 리비전 a69e7ca47416a1d0384fe213c7d367ee979317e4, source tar SHA-256 6cfab230ef6d6637c818efdfe338636c281ed9c7398bace7f28b84f638ffa587. 각 실행마다 새 chroot 파일시스템을 만들어 BusyBox와 필요한 라이브러리를 복사하고 unshare -Urn으로 별도 사용자/네트워크 namespace에서 실행했다. 실제 두 root 이상이 사용되었으나 호스트 커널·관리자·toolchain이 공통이다. 독립 조직/독립 호스트의 증거 또는 SLSA L3 인증이 아니다. 시스템 시계를 실제로 변경하지 않고 build.sh의 mtime을 조작했다.

| 요소 | 수준 |
|---|---|
| T | 0=1767225600, 1=1790000000 (mtime, Unix 초) |
| P | 0=/short, 1=/long/path |
| V | 0=version=1, scale=2; 1=version=2, scale=2; 2=version=2, scale=3 |
| MODE | clean: 경로·시간 비의존; interaction: T=P=1일 때만 경로 누출하도록 고의 결함 삽입 |
| 결과 | /out/result.txt의 원본 SHA-256, newline 포함 |
| 선언 manifest | rev/archive/tool/dep/mode/locale/tz/target; T,P는 출력에 무관해야 하는 교란으로 분류 |

입력/출력 전체 지문(아래 이름은 표의 약어):

| 이름 | SHA-256 |
|---|---|
| I0 clean, V=0 | 56bf74aed92c9cbed4d4ae8f43e2312c2496d5f8d0ae7982de757b96ef424f52 |
| I1 interaction, V=0 | 689932323a986ed060752a8424a7bcb4a1843687f57579da71b329361e24f363 |
| I2 clean, V=1 | a876d833db1b04eacd038918e1aa38978dca55ec6b73ce2b245956ae367fb2c8 |
| I3 clean, V=2 | 4ea01c7c87e5f72f59b1ddafdefce0259574c8259cf77efca4111817f945ba48 |
| A0 scale=2 | 8ecea5285082d26dbfb1a233b88fa294bf96702aacf3da8aa566a38cd508f809 |
| A1 scale=2 + unexpected=/long/path | cd867ec5e3de59f07ee400f375d43495839358e49bab06a88c25cdb34e6acebb |
| A2 scale=3 | f4106bfa77cf1a63ee7abe97ede32c72ced75dea0647bb2bdd13eb27f1002e37 |

| MODE | T | P | V | 입력 | 출력 | 각 모드 V0,T0,P0 대비 |
|---|---:|---:|---:|---|---|---|
| clean | 0 | 0 | 0 | I0 | A0 | 기준 |
| clean | 0 | 1 | 0 | I0 | A0 | 일치 |
| clean | 1 | 0 | 0 | I0 | A0 | 일치 |
| clean | 1 | 1 | 0 | I0 | A0 | 일치 |
| interaction | 0 | 0 | 0 | I1 | A0 | 기준 |
| interaction | 0 | 1 | 0 | I1 | A0 | 일치 |
| interaction | 1 | 0 | 0 | I1 | A0 | 일치 |
| interaction | 1 | 1 | 0 | I1 | A1 | 불일치 |
| clean | 0 | 0 | 1 | I2 | A0 | 입력 변경, 출력 동일 |
| clean | 0 | 0 | 2 | I3 | A2 | 입력·출력 변경 |

clean은 기준 대비 3/3, interaction은 2/3의 동일 입력 비교에서 strict 일치했다. interaction의 단일 인자 교란 두 경우는 2/2 일치하지만 전체 2×2 조합의 교란 중 하나는 실패했다. 이 값은 시험 설계의 실측이고 모집단 재현율 추정이 아니다. 두 모드 자체는 선언 입력이 다르므로 서로 비교한 재현율을 만들지 않는다.

이진 실패 지표 z_TP=1[출력≠같은 모드 기준 출력]로 두면, interaction 모드의 교차 대비

$$
\Delta_{TP}=z_{11}-z_{10}-z_{01}+z_{00}=1-0-0+0=1
$$

clean 모드는 0이다. 모든 z 및 대비는 무차원이며 본 예시는 결함을 의도적으로 만든 것이므로 실제 오류 빈도/인과 일반화가 아니다. 출처: 이번 직접 실행, 재현 코드 §8.3, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-adjacent.md ; 시험 원리 https://csrc.nist.gov/pubs/cswp/26/ordered-t-way-combinations-for-testing-state-based/final

### 8.2 분리된 서명과 정책 게이트의 음성 대조

[실측] 별도 Ed25519 키 두 개를 임시 생성하여 builder claim과 approver claim에 각기 서명하고 OpenSSL로 실제 검증했다. input, artifact, target, epoch를 대조한다. target은 test, epoch는 7로 고정한 학습용 정책이다. 아래 결과의 두 키는 같은 호스트에서 생성되었으므로 진정한 독립 신뢰 도메인을 뜻하지 않는다. DSSE/in-toto/SLSA 정식 구현 또는 TPM 측정이 아니라 역할 분리 및 거절 술어의 기능 시험이다.

| 시험 | 기대 | 관측 |
|---|---|---|
| clean 기준 | 통과 | 통과 |
| 별도 root의 T=P=1 clean 재빌드 | 통과 | 통과 |
| version 변경, 출력 동일 | 거절 | 거절 |
| version/scale 변경, 출력 변경 | 거절 | 거절 |
| target production에 test 승인 재사용 | 거절 | 거절 |
| 현재 epoch=8에서 유효 서명의 epoch=7 승인 재사용 | 거절 | 거절 |
| builder 키로만 승인 서명 | 거절 | 거절 |
| interaction 모드에서 정상 기준의 유효 서명과 달리 T=P=1 출력이 변화 | 거절 | 거절 |

정상 2/2 통과, 고의 음성 6/6 거절. 오래된 승인 서명 자체가 위조된 것이 아니라 현재 정책과 맞지 않기 때문에 거절한다. 잘못된 입력에서 빌더가 실제 사용 재료를 숨기면서 신뢰 제어 평면까지 장악하는 공격, verifier 자체 침해, 실제 제품의 서명·원격 증명 및 복구 테스트: not found. 시험한 gate는 승인 manifest의 실제 관측 값이 신뢰 가능하다는 가정이 있다. 출처: 본 보고서 §8.3 직접 실행; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-adjacent.md ; 설계 근거 https://uptane.org/docs/2.1.0/standard/uptane-standard ; https://www.rfc-editor.org/rfc/rfc9334.html

### 8.3 재현 코드

Linux x86_64, Git, Python 3, BusyBox, tar, unshare/chroot 및 OpenSSL(Ed25519 지원)이 필요하다. root/namespace 권한을 가진 전용 테스트 환경에서 실행한다. 실험은 임시 파일시스템만 사용한다. 다른 Git 설정 또는 BusyBox와 libc 버전에 따라 source/tool/input digest가 달라질 수 있고, 결과의 내용과 교란 비교 성질을 확인한다. 원래 ephemeral 키는 공개하지 않는다. canon은 이 fixture의 문자열/정수 manifest 전용이며 정식 RFC 8785 구현은 아니다.

~~~python
import hashlib as h, json, os, pathlib as p, shutil, subprocess as s, tempfile, itertools
R=p.Path(tempfile.mkdtemp(prefix='x062-adj-')); repo=R/'repo'; repo.mkdir()
def run(args,**kw): return s.check_output(args,**kw)
def H(b): return h.sha256(b).hexdigest()
def D(f): return H(f.read_bytes())
def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
(repo/'build.sh').write_text('''#!/bin/sh
set -eu
b=/bin/busybox
v=$($b sed -n 's/^scale=//p' /dep)
printf 'scale=%s\\n' "$v" > /out/result.txt
if [ "$MODE" = interaction ] && [ "$PWD" = /long/path ] && [ "$($b stat -c %Y build.sh)" = 1790000000 ]; then
 printf 'unexpected=%s\\n' "$PWD" >> /out/result.txt
fi
''')
env=dict(os.environ,GIT_AUTHOR_NAME='fixture',
         GIT_AUTHOR_EMAIL='fixture@example.invalid',
         GIT_COMMITTER_NAME='fixture',GIT_COMMITTER_EMAIL='fixture@example.invalid',
         GIT_AUTHOR_DATE='2026-01-01T00:00:00Z',GIT_COMMITTER_DATE='2026-01-01T00:00:00Z')
run(['git','init','-q',str(repo)])
run(['git','-C',str(repo),'add','.'])
run(['git','-C',str(repo),'commit','-qm','adjacent fixture'],env=env)
rev=run(['git','-C',str(repo),'rev-parse','HEAD']).decode().strip()
tar=run(['git','-C',str(repo),'archive','--format=tar',rev])
libs=['/lib/x86_64-linux-gnu/libresolv.so.2','/lib/x86_64-linux-gnu/libc.so.6',
      '/lib64/ld-linux-x86-64.so.2']
files={'/bin/busybox':'/usr/bin/busybox',**{l:l for l in libs}}
tool={dst:D(p.Path(src)) for dst,src in files.items()}; rows={}
def build(mode,t,q,v):
    name=f'{mode}-{t}{q}{v}'; root=R/name; root.mkdir()
    path=['/short','/long/path'][q]; d=root/path[1:]
    d.mkdir(parents=True); (root/'out').mkdir()
    for dst,src in files.items():
        f=root/dst[1:]; f.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(src,f); f.chmod(0o755)
    (root/'bin/sh').symlink_to('busybox')
    run(['tar','-xf','-','-C',str(d)],input=tar)
    epoch=[1767225600,1790000000][t]; os.utime(d/'build.sh',(epoch,epoch))
    dep=['version=1\nscale=2\n','version=2\nscale=2\n','version=2\nscale=3\n'][v]
    (root/'dep').write_text(dep)
    run(['unshare','-Urn','chroot',str(root),'/bin/busybox','env','-i',
         'PATH=/bin','LC_ALL=C','TZ=UTC',f'MODE={mode}',
         '/bin/sh','-c',f'cd {path}; /bin/sh build.sh'])
    M={'rev':rev,'archive':H(tar),'tool':tool,'mode':mode,'dep':D(root/'dep'),
       'locale':'C','tz':'UTC','target':'linux/x86_64'}
    rows[name]={'input':H(canon(M)),'artifact':D(root/'out/result.txt'),
                'output':(root/'out/result.txt').read_text().strip()}
for mode,t,q in itertools.product(['clean','interaction'],[0,1],[0,1]):
    build(mode,t,q,0)
for v in [1,2]: build('clean',0,0,v)
print(json.dumps({'revision':rev,'source':H(tar),'tool':tool,'rows':rows},indent=2))

# 같은 호스트의 실험용 역할 분리; 정식 SLSA attestation 아님
for role in ['builder','approver']:
    k=R/(role+'.key'); pub=R/(role+'.pub')
    run(['openssl','genpkey','-algorithm','ED25519','-out',str(k)])
    run(['openssl','pkey','-in',str(k),'-pubout','-out',str(pub)])
def sign(role,msg):
    f=R/'msg'; f.write_bytes(canon(msg))
    return run(['openssl','pkeyutl','-sign','-rawin','-inkey',str(R/(role+'.key')),'-in',str(f)])
def valid(role,msg,sig):
    f=R/'msg'; g=R/'sig'; f.write_bytes(canon(msg)); g.write_bytes(sig)
    return s.run(['openssl','pkeyutl','-verify','-rawin','-pubin','-inkey',
                  str(R/(role+'.pub')),'-in',str(f),'-sigfile',str(g)],
                 stdout=s.DEVNULL,stderr=s.DEVNULL).returncode==0
base=rows['clean-000']
claim={'builder':'laboratory-A','input':base['input'],'artifact':base['artifact']}
approval={'input':base['input'],'artifact':base['artifact'],'target':'test','epoch':7}
bs=sign('builder',claim); aps=sign('approver',approval)
def gate(row,target='test',epoch=7,cl=claim,cs=bs,ap=approval,ps=aps,ref=base):
    return all([valid('builder',cl,cs),valid('approver',ap,ps),
                cl['builder']=='laboratory-A',
                row['input']==cl['input']==ap['input']==ref['input'],
                row['artifact']==cl['artifact']==ap['artifact']==ref['artifact'],
                ap['target']==target,ap['epoch']==epoch])
ic=dict(claim,input=rows['interaction-000']['input'])
ia=dict(approval,input=rows['interaction-000']['input'])
checks={'baseline':gate(base),'second_root':gate(rows['clean-110']),
 'changed_dependency_same_output':gate(rows['clean-001']),
 'changed_dependency_changed_output':gate(rows['clean-002']),
 'wrong_target':gate(base,target='production'),
 'stale_signed_approval':gate(base,epoch=8),
 'builder_signed_but_no_approver_signature':gate(base,ps=sign('builder',approval)),
 'joint_time_path_leak':gate(rows['interaction-110'],ref=rows['interaction-000'],
                           cl=ic,cs=sign('builder',ic),ap=ia,ps=sign('approver',ia))}
print(json.dumps(checks,indent=2))
~~~

실측 tool digests:
| 파일 | SHA-256 |
|---|---|
| /bin/busybox | eb7c19bbe1311b43608fc0ae032abc87bd3122fe895a5dec54261d0d1feff19f |
| /lib/x86_64-linux-gnu/libresolv.so.2 | d41dd4adacf5a35df426461dd8a92d7bdd5ba29bb61a1c3531bec0ada386f8dd |
| /lib/x86_64-linux-gnu/libc.so.6 | fa430b8f298f817a266046af84a77533185ad6fc4406c7d3787b5a0a0c207826 |
| /lib64/ld-linux-x86-64.so.2 | 438c546d8e8cc48496bf3a95f753051afd9db66a629a74e31a9ded71586b56e0 |

출처: 이번 채팅에서 직접 실행한 프로그램과 관측값, 본 보고서. 외부 독립 재실행 검증: not found. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-adjacent.md

## 9. 실제 제품 적용 순서 및 반례 계약

[제안] 기존 X062-R01~R12를 변경하지 않고, 다음 사항을 추가한다.

1. 실제 릴리스 후보의 approved revision, source/input/artifact digest, 서명자/빌더, recipe, 타깃, 승인 정책과 사용 목적을 개발 기록의 불변 근거로 저장한다. 원본 파일과 증거를 회수 가능하게 유지한다.
2. 운영 빌더 및 독립 재빌더의 공통 관리자·공통 CI·캐시·네트워크 및 공급망을 문서화하고, 다른 관리 도메인의 새 환경에서 동일 pinned revision 및 입력으로 빌드한다. 두 출력뿐 아니라 실제 후보 파일의 원본 digest를 대조한다.
3. 정상 대비 timestamp와 path를 각각 변경하고 함께 변경한다. 정규화 규칙이 보안 관련 차이를 숨기지 않는지 diff를 검토한다. 의존성 version 및 실제 bytes를 바꾸는 음성 대조는 산출물이 달라지는 경우와 동일한 경우를 모두 포함한다.
4. 현재 정책 epoch, target, 독립 승인 서명, nonce 또는 시간 조건을 검사한다. 과거의 유효 서명 replay 및 승인 후 변경 시나리오를 포함한다.
5. 실제 배포 후 실행 이미지/파일 및 동적 모델/계수의 digest를 신뢰 가능한 경로에서 관측한다. 배포 전 증거만 있으면 실제 배포 검증 완료로 승격하지 않는다.
6. 요구 및 검증 그래프에서 변경된 digest의 영향받는 제품·시험·결정을 추적하고 필요한 V&V를 다시 수행한다. 모형 사용 범위가 달라졌다면 빌드 동일성과 별개로 새 사용을 평가한다.
7. 검증 실패 및 미실행도 원장에 기록하며 감사자는 당시 정책/자료와 현재 정책/자료로 두 번 재계산할 수 있어야 한다. 알려진 음성 대조 하나라도 미검출하면 provenance 승인 계약을 거절하고 보완한다.

근거: https://uptane.org/docs/2.1.0/standard/uptane-standard ; https://www.rfc-editor.org/rfc/rfc9334.html ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://reproducible-builds.org/docs/definition/ ; https://standards.nasa.gov/node/263 ; https://csrc.nist.gov/pubs/cswp/26/ordered-t-way-combinations-for-testing-state-based/final

### 명시적으로 이식하지 않을 것과 조사 한계

- [한계] 은행의 규제 기준이나 의료기기 가이드를 우리 제품의 법적 인증 기준으로 도입하지 않는다. 위험 기반 시험 계획과 객관적 검토라는 원리만 이용한다.
- [한계] 과학 분야의 통계·수치 재현과 Fedora의 일부 메타데이터 제외 기준은 strict artifact equality를 대신하지 못한다.
- [한계] 로그의 Merkle 증명, 빌더의 서명, 두 독립 빌드의 digest 일치 모두 그 자체만으로 소스 안전성/올바른 물리/실제 운영 신원을 증명하지 못한다.
- [한계] 기존 자료가 없으면 과거 산출물에 새로운 SLSA 수준을 소급 부여하지 않는다.
- not found: 실제 TAKT/AMS/공통 엔진의 운영 소스·빌드·배포 digest, signer의 키/인증 신원, 독립 관리 도메인, 완전한 의존성 계측, 실제 모델별 위험 비용과 재검증 최적화 성능, 운영 원격 측정, 재현율 및 원인 분포.
- not found: 조사 범위에서 이웃 산업의 방식들을 통합하여 실제 우리 시스템과 동일 조건으로 검증한 논문 및 보편적으로 유효한 비용/재현율 목표.
- 조사 접근 제한: NBER 원문 직접 접근 403 및 대학 저장소 봇 차단, EUR-Lex 본문 열람 봇 차단(공식 서지와 UNECE 규정 공개 페이지를 확인했으므로 R156의 상세 조항 인용은 생략), Fedora 공식 가이드 페이지 접근 제한. Fedora 변경 문서와 NASA 공개 표준 원문(표지 screenshot 포함), JMLR·PLOS·Springer 논문 페이지, IETF RFC HTML, NIST·FDA·FRB 공식 문서 등으로 확인 가능한 범위만 사용했다. 실험용 fixture 선택, 역할 및 정책 세대 예시, 조합 수준과 모델 위험 식은 조사자의 제안이다. 실제 독립 호스트와 제품 배포에서의 실측은 하지 않았다.

## 10. 최종 권고–근거 대응표: 이 시각이 우리 사례에서 바꾸는 것

| 추가 권고 | 이웃 분야·최근 동향이 바꾸는 설계 및 검증 조건 | 직접 근거 URL |
|---|---|---|
| X062-A01 | 빌드 출처 증명과 환경별 배포 승인 역할·키 분리; 입력과 산출물 digest 둘 다 승인 계약에 결합 | https://uptane.org/docs/2.1.0/standard/uptane-standard ; https://slsa.dev/spec/v1.2/build-provenance |
| X062-A02 | 현재 정책·대상·신선도와 실제 실행 관측 검증; valid signature인 replay도 거절 | https://www.rfc-editor.org/rfc/rfc9334.html ; https://www.rfc-editor.org/rfc/rfc9711.html |
| X062-A03 | 논리 ID와 불변 digest 분리, 과거 결정의 append-only 포함/일관성 감사 | https://www.rfc-editor.org/rfc/rfc9162.html ; https://www.nist.gov/publications/research-results-and-recommendations-universally-unique-identifiers-product-data |
| X062-A04 | build identity와 모델의 허용 사용·검증 영역을 각각 판정, 런타임 모델 지문 포함 | https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |
| X062-A05 | 위험에 따라 추가 시험을 선택하고 독립적인 challenge, 공유 solver·입력의 연쇄 영향 평가. 필수 거절 조건은 유지 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/computer-software-assurance-production-and-quality-management-system-software ; https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm |
| X062-A06 | 고정 benchmark와 비용 제약 커버리지 최적화, 시간×경로 및 상태 전이 교란 테스트 도입 | https://doi.org/10.1007/s12532-020-00194-3 ; https://csrc.nist.gov/pubs/cswp/26/ordered-t-way-combinations-for-testing-state-based/final |
| X062-A07 | 재현율의 분모·검출률·미실행 분리, 독립성 검토; 시험 몇 건의 성공을 확률적 안전 보증으로 과장 금지 | https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm ; https://slsa.dev/spec/v1.2/faq |
| X062-A08 | 실행 수치의 허용오차 계약과 원본 build digest equality 분리; 과학 결과와 배포 파일에 별도 증명 | https://www.jmlr.org/papers/v22/20-303.html ; https://docs.pytorch.org/docs/main/notes/numerical_accuracy.html ; https://reproducible-builds.org/docs/definition/ |
| X062-A09 | 연구 실행 패키지·원문·검증기 버전·실패 기록을 보존하여 결정 복구율 측정 | https://doi.org/10.1371/journal.pone.0309210 ; https://www.researchobject.org/workflow-run-crate/ ; https://www.nber.org/papers/w33753 |
| X062-A10 | 역사 빌드의 재실행 서비스와 원인별 자동/수동 결함 관리, 정규화 비교를 별도 표시 | https://fedoraproject.org/wiki/Changes/Package_builds_are_expected_to_be_reproducible ; https://fedoraproject.org/wiki/Changes/ReproduciblePackageBuilds ; https://github.com/kpcyrd/rebuilderd |
| X062-A11 | 실제 제품의 두 격리 환경에서 timestamp/path 조합·dependency 변경·역할/epoch/target 음성 대조 실행; 출력 동일이어도 입력 변경 시 거절 | https://slsa.dev/spec/v1.2/build-provenance ; https://csrc.nist.gov/pubs/cswp/26/ordered-t-way-combinations-for-testing-state-based/final ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-adjacent.md |
