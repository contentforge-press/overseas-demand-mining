# Changelog

All notable changes to this project are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning: SemVer.

## [1.1.1] — 2026-12-04

### Changed
- Zero active email: email replies only, never initiate.
- Channel test card counts inbound replies, not outbound emails.

## [1.1.0] — 2026-12-04

### Added
- `references/channel-reachability.md`: why cold email fails, channel portfolio, 7-day / 10-touch test, kill/scale rules.
- `SKILL.md` Step 7: validate one channel before outreach.
- Channel test card in the output contract.
- New failure mode: cold-email fantasy.

### Changed
- Stop rules now block scaling outreach without a channel test.
- README and README.zh-CN updated with the channel step.

## [1.0.0] — 2026-12-04

### Added
- `SKILL.md` with the 7-step demand-mining workflow.
- `references/source-map.md`: tiered sources, query patterns, access rules, refresh cadence.
- `references/pain-taxonomy.md`: four pain layers and a 0–5 severity rubric.
- `references/wtp-signals.md`: 12 payment signals and a WTP band format.
- `templates/icp.md`, `templates/interview-guide.md`, `templates/pain-scorecard.csv`.
- `scripts/score.py`: weighted six-dimension scoring with evidence caps.
- `evals/cases.md` (10 cases, 3 adversarial) and `evals/rubric.md` (100-point bar).
- `examples/sample-output.md`: worked example with public pricing anchors.
- `tests/test_score.py`: 7 unit tests.
- GitHub Actions CI and MIT license.

### Known limitations
- English-first source coverage (US/UK/CA/AU).
- Price data must be re-checked monthly.
- Not a legal or tax advisory tool.
