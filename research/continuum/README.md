# YBONES CONTINUUM — public-benefit physical and authorization assurance
**Research increment:** 2026-12-27. **Scope:** local, offline synthetic research.
No public-road, vehicle, safety-controller, CUI, classified, or federal production
operation is authorized. This is not an authorization package approved by an AO,
a conformity certificate, or a safety case accepted by an engineering authority.

## Architectural hypothesis
Keep every earlier branch (PZSF, CIVIC NEXUS, SYNVIA, VIA-SYMBIOSIS, KEF,
AEGIS-KINETICA, OMNIVIA) as a bounded research portfolio. The next hypothesis is
a compositional resource and evidence compiler: verify physical capacity at the
point of competition, over time, and against all necessary constraints; then
bind the resulting evidence to the exact system version, site, and applicability
domain. No optimization score overrides hard constraints or authorization.

1. **Resource exclusivity:** prevent double allocation of shared absorbers, heat
   sinks, power, staff, and emergency reserves. Start with two loads and one pool.
2. **Thermal trajectory:** compare full loading/cooling history to peak limits.
   A real design requires local temperature and rate limits, not just stored energy.
3. **Uncertainty triage:** distinguish proven nonincrease, proven increase, and
   indeterminate risk. Uncertain evidence is never a deployment permission.
4. **Version-bound receipts:** match content against an independently supplied
   SHA-256 pin, validate freshness, scope, version and subject digest, and check
   locally supplied revocation state. Pin authenticity and time/revocation sources
   are external assumptions; there is no signature or identity verifier yet.
5. **Authority separation:** every computed report withholds deployment authority.
   An independently governed assessment process must decide whether deployment
   is appropriate; research CI cannot self-authorize.
6. **No-power continuity:** compare passive safety barriers and approved physical
   alternatives against active options. Retain energy recovery, sensing, advanced
   materials and offline communications as experiments; do not assume coverage.
7. **Repair and recovery:** preserve replaceable modules, independent inspection,
   resource provenance, access, consent, biodiversity and pre-agreed exit pathways.
8. **Local-to-global evidence:** reuse validated methods and counterexamples,
   never automatically deploy designs or assume jurisdictional equivalence.

## Executed evidence
Run from the repository root:
```sh
python -m unittest discover -s research/continuum -v
python research/continuum/mutation_check.py
python -m compileall -q research
python research/via_verify.py
python research/kinetica_verify.py
```

2026-12-27 local Python 3.12.16: 8 test methods, 89,062 bounded cases.
See test source for exact domains. Oracles for shared sinks, thermal histories
and interval comparisons enumerate allocations, contiguous net loads and
possible risk values respectively. Oracles are separately implemented in the
same session, not independently authored or assessed.
- Network capacity: 22,113 network configurations, 66,339 baseline/outage
  comparisons against exhaustive minimum-cut enumeration, 4,086 configurations
  pass nominal service but fail a modeled single-sink outage, 1,879 withstand all
  tested single-sink outages (including vacuous zero-demand cases); 8 invalid inputs rejected.
- Shared resource: 2,560 cases, 74 naive false accepts.
- Thermal history: 19,683 cases, 4,366 endpoint misses at a synthetic capacity of 3.
- Interval: 225 cases, 57 midpoint-only unsupported accepts.
- Receipt: 128 combinations, 1 matching receipt, no actual trust-source validation.
- Malformed / boundary: 38 cases rejected.
- Review: 81 combinations, 1 research-review candidate, 0 authorizations.
All assertions passed. Nine targeted non-equivalent seeded regressions were detected
by the test suite (not comprehensive mutation coverage). Both legacy modules
were downloaded from the confirmed main head and rerun: 945 VIA and 153
KINETICA checks passed. The legacy models retain their original limitations. Counts are not empirical failure probabilities. Local
Ruff installation is unavailable offline; the first remote run installed Ruff
0.17.8 and found one import-order issue. Imports corrected without suppression;
check the new commit CI result, not this static document.
No full-system performance, penetration testing, physical or human studies.

## HRL / TRL promotion
Project HRL: -3 contradicts a physical invariant under stated assumptions;
-2 missing essential mechanism; -1 unbounded / unfalsifiable; 0 hypothesis;
1 defined falsification; 2 necessary-law consistency; 3 executable model;
4 adversarial bounded checks; 5 independent reproduction; 6 controlled physical
evidence; 7 comparative field evidence; 8 multisite reproduction; 9 validated
domain with monitoring. These are project-specific, not official readiness ratings.
A primitive with bounded checks can reach internal HRL 4; physical integrated
technology is currently estimated TRL 1-2, not certified. Authorization, data
rights, operational safety and independent assessment are separate axes.
A negative HRL never becomes a positive result by loosening test thresholds.

## Global sponsorship path
Start with a zero-hardware resource/maintenance and safety-opportunity review of
public or synthetic data. Compare against existing proven interventions, price
lifecycle costs, and disclose counterexamples rather than guarantee prevention.
Seek a university transportation or engineering lab for independent reproduction,
then a road owner for an observation-only site pilot. Keep OEM/vehicle integration
and active infrastructure control in separately bounded projects. Adopt an
approved shadow pilot only after ethics, privacy, accessibility and site review.
No autonomous infrastructure changes or funding transactions.
AI assisted the drafting, implementation and test design. Human maintainers and
independent reviewers must review contribution rights, licenses, baseline validity
and results. No explicit project-wide license was present at inspected head; propose
Apache-2.0 for eligible new software and separate documentation/data/hardware terms
only after rights review. Do not infer contributor sign-off or ownership from a commit. All estimates below
are planning assumptions, exclude paid labor and certification:
- Days 1–15: public data and bounded software; $0–500 incremental.
- Days 16–45: independent reproduction and simulator comparisons; $0–2,500.
- Days 46–90: authorized low-energy material testing or observation; $500–5,000.
- Days 91–120: independently reviewed dossier and decision on next phase.
Actual sponsor, equipment, testing and permit costs require quotes and agreements.

## Assurance families
Preserve BoCA (composition), BoEP (epistemic provenance), BoRA (revocation),
BoCE (alternatives), BoDS (dissent), BoTV (time), BoCAg (cryptographic agility),
BoPR (rights), BoRF (recoverability), BoUA (accessibility); preserve the legacy
rights, lifecycle, regeneration, and physical BOM meanings. Add fields to these
canonical schemas rather than duplicating identifiers. Candidate extensions:
shared-resource allocation; instantaneous delivery capacity; evidence subject
binding; verified time source; failure-domain dependencies; authorization scope;
independent assessment lineage; and revocation continuity. Machine-readable
OSCAL mappings are planned, not a validated OSCAL package. No synthetic Boolean
field is a control assessment or signed approval.

## References (reviewed 2026-12-27)
- WHO Global status report on road safety 2023: https://www.who.int/publications/i/item/9789240086517
- FHWA systemic safety: https://highways.dot.gov/safety/data-analysis-tools/systemic
- NIST RMF: https://csrc.nist.gov/pubs/sp/800/37/r2/final
- NIST 800-53/53A release 5.2.0: https://csrc.nist.gov/News/2025/nist-releases-revision-to-sp-800-53-controls
- NIST OT security: https://csrc.nist.gov/pubs/sp/800/82/r3/final
- NIST SSDF: https://csrc.nist.gov/projects/ssdf
- NIST OSCAL assessment layer: https://pages.nist.gov/OSCAL/documentation/schema/assessment-results-layer/
- DoD cATO criteria: https://dodcio.defense.gov/Portals/0/Documents/Library/cATO-EvaluationCriteria.pdf
- FedRAMP 20x: https://www.fedramp.gov/20x/
- MUTCD 11th Edition Revision 1: https://mutcd.fhwa.dot.gov/kno_11th_Editionr1.htm
- PROWAG: https://www.access-board.gov/prowag/
- ISO 21448: https://www.iso.org/standard/77490.html
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework
- ISO 14040: https://www.iso.org/standard/14040
