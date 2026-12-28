# Authorization boundary and evidence plan (draft)
2026-12-27 — not an SSP accepted by an agency, not an ATO, IATT, cATO,
FedRAMP certification, CMMC assessment, or third-party accreditation.

## Boundary 0: current public research
Included: local Python standard-library modules, synthetic integer data,
tests, public code and GitHub-hosted CI. CI service and workstation are
separate environments with their own owners and controls. Excluded: live
roadway controllers, cameras/surveillance, personal or controlled data, vehicles,
safety actuators, production cloud endpoints, government networks and classified
systems. No network or control interface exposed by the new module. No tokens,
keys, proprietary design data or private observations in public artifacts.
This is a proposed boundary inventory, not a completed FIPS 199 categorization.

## Threats and safety cases
| Threat / failure | Current evidence | Remaining work |
|---|---|---|
| Shared capacity counted twice | Two-load and multi-sink exact cut comparisons | Validated units, time/rate limits, multi-fault dependencies and physical testing |
| Thermal capacity exceeded mid-event | Independent mathematical oracle for finite lumped histories | Multiphysics, material and sensor calibration |
| Uncertain risk declared beneficial | Interval enumeration | Calibrated joint uncertainty and subgroup evidence |
| Evidence tampering or scope replay | SHA-256 pinned receipt and identity/scope checks | Authenticated trust root, signature validation, trusted time, revocation freshness |
| Automated self-authorization | Report cannot grant authority | Formal role separation, AO decision record, governance and incident drill |
| Compromised dependency or runner | New workflow uses read-only permissions and full action commit hashes | Reviewed dependencies, SBOM, provenance signatures, vulnerability and secret scanning, isolation |
| Stale or forged measurements | No live measurements accepted | Signed calibration, independent assessor and source-validation procedure |
| Harm displaced to other users | Prior research and proposed review constraints | Local accessibility, environmental and comparative field assessment |

## Candidate control crosswalk (partial, NOT a compliance assessment)
NIST SP 800-53/53A Rev 5 release 5.2.0. Control IDs are indicative; actual
applicability, parameters, tailoring, evidence and assessment objectives belong
to the authorized system. Status PARTIAL means only a supporting artifact exists.
| Control reference | Supporting artifact | Status / gap |
|---|---|---|
| PL-2, RA-3 | This draft boundary and threat list | PARTIAL; complete SSP, inventory, data categorization and risk analysis |
| SA-8, SA-11, SI-10 | continuum.py, test_continuum.py | PARTIAL; independent assessment, complete test coverage |
| SI-7, CM-3 | Receipt matching and commit review | PARTIAL; signed release, managed change and integrity monitoring |
| AC-6, CM-2 | Read-only CI workflow; SHA pins | PARTIAL; actual access review, baselines and runner controls |
| CA-2, CA-5, CA-6, CA-7 | Tests, open gaps below, scheduled CI plan | PARTIAL; external assessment, formal POA&M, AO action and monitoring |
| SR-4, SR-11 | Source and proposed provenance | OPEN; verified components, rights, SBOM and attestations |
| AU-2, AU-6, IR-4, CP-4 | Proposed logging/response/recovery | OPEN; operational telemetry, exercises and evidence |
| IA-2, IA-5, SC-13 | Model assumes trusted pins; no identity service | OPEN; approved auth, key management and cryptographic requirements |

## Plan of action and milestones (draft, not official)
| Gap | Owner role (unassigned) | Dependency / target | Acceptance evidence |
|---|---|---|---|
| Define real mission and security boundary | System owner | Before any sponsor data, target day 15 | Approved inventory, data flow, FIPS 199 impact determination |
| Trusted evidence and release controls | Security engineer | Target day 45 | Key policy, signed attestations, revocation/time tests, SBOM and scan artifacts |
| CI and governance | Maintainer | Target day 15 | Required reviews, branch protections, passing CI, recovery procedure |
| Independent assessment | SCA / external assessor | After control implementation | Assessment plan/results with findings and POA&M |
| Incident response and contingency | Operations owner | Before field use | Exercise records, tested restoration, alerting and escalation |
| Privacy and safety assessment | Privacy officer and road/OT authority | Before field collection | Approved data plan, physical safety case and site permission |
| Formal authorization | Designated authorizing official | After applicable assessment | Signed scope-bound ATO/IATT decision if required; no promise of issuance |
| cATO | Eligible program and cyber-defense team | After applicable ATO and DoD prerequisites | Continuous monitoring, active cyber defense, mature DevSecOps and authority approval |
| FedRAMP if applicable | Cloud service owner and federal stakeholder | Only for in-scope cloud offering | Required certification/assessment and agency risk decision |

## Applicability and separation
- RMF: prepare, categorize, select, implement, assess, authorize, monitor.
  NIST 800-37 and 800-53/53A provide a structured path, not a self-certification.
- For federal test use, determine whether IATT or another explicit authorization
  is required with the sponsoring authority; test authorization is not production.
- DoD cATO depends on a real authorized boundary, active cyber defense,
  continuous monitoring and DevSecOps/supply-chain evidence; CI alone is insufficient.
- FedRAMP 20x is a separate cloud-service pathway with applicable assessment
  and continuous monitoring rules, not a requirement for a local public code repo.
- CUI/contract requirements (including applicable CMMC and 800-171 baseline)
  are contract-specific. No CUI in this repository; consult contract and authority.
- NIST 800-82 Rev 3 is the current final OT reference identified; Rev 4 initial
  public draft is not treated as final. No live OT control is within this boundary.
- Automotive: applicable vehicle safety and cybersecurity obligations, ISO
  26262/21448, ISO/SAE 21434, UN R155/R156 where adopted, differ by role and market.
- Road devices: obtain local road-owner review and apply applicable MUTCD,
  accessibility and crashworthiness requirements (including MASH where relevant).
- Ecology: use independently reviewed lifecycle and biodiversity baselines;
  use ISO 14040/14044 concepts where applicable; legal environmental and
  accessibility duties vary by jurisdiction.
- AI RMF: research AI assistance is not autonomous control. Disclose AI-assisted
  origins, reproduce tests and independently review. No training data collected.

## What would be stronger than static point-in-time assurance?
Continuously renewable evidence receipts indexed by exact subject/version,
operating context, authority, expiry, independent assessor and open dissent;
signed evidence and monotonic revocation snapshots; counterexample-triggered
reassessment; verified change impact; independent recovery drill; and explicit
human authority for any grant of operation. This is an enhancement proposal to,
not a substitute for, the applicable institutional authorization process.
