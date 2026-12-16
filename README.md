# BA Documentation Toolkit

[![Release](https://img.shields.io/github/v/release/rachitgoyal0504/ba-documentation-skill?style=flat-square&sort=semver)](https://github.com/rachitgoyal0504/ba-documentation-skill/releases/latest)
[![Release downloads](https://img.shields.io/github/downloads/rachitgoyal0504/ba-documentation-skill/total?style=flat-square&label=release%20downloads)](https://github.com/rachitgoyal0504/ba-documentation-skill/releases)
[![Stars](https://img.shields.io/github/stars/rachitgoyal0504/ba-documentation-skill?style=flat-square)](https://github.com/rachitgoyal0504/ba-documentation-skill/stargazers)
[![Forks](https://img.shields.io/github/forks/rachitgoyal0504/ba-documentation-skill?style=flat-square)](https://github.com/rachitgoyal0504/ba-documentation-skill/forks)
[![License](https://img.shields.io/github/license/rachitgoyal0504/ba-documentation-skill?style=flat-square)](https://github.com/rachitgoyal0504/ba-documentation-skill/blob/main/LICENSE)

**An Agent Skill for business analysis and enterprise documentation**

Created by **Rachit Goyal** · v1.1.0 review candidate (stable release: v1.0.0)

Turn business requirements, RFPs and stakeholder notes into structured, traceable BA deliverables. Built for business analysts, product owners, functional consultants, presales teams and delivery teams.

## Capabilities

- Six operating modes: discovery, analysis and reconciliation, documentation, review, targeted revision and delivery.
- 35+ BA deliverable types across presales, requirements, modeling, Agile delivery, governance, traceability, integration and AI discovery.
- Evidence register, source conflict handling, scope protection and optional document quality rubric.
- Eight [industry guides](business-analysis-documentation/references/domains/index.md): insurance, banking/fintech, maritime/logistics, ERP/CRM, digital transformation, HRMS/payroll, LMS/EdTech and government.
- [12 editable templates](business-analysis-documentation/assets/template-index.md): six Word and six Excel formats.

See [SKILL.md](business-analysis-documentation/SKILL.md) for the operating framework.

## Installation
### Claude.ai
For testing this branch only, download the [v1.1.0 candidate ZIP](ba-documentation-claude-upload.zip) using GitHub's download control. This is not a published release asset. For stable usage, follow the instructions below.

Download the [ready-to-upload Claude skill ZIP](https://github.com/rachitgoyal0504/ba-documentation-skill/releases/download/v1.0.0/ba-documentation-claude-upload.zip) from the [official release](https://github.com/rachitgoyal0504/ba-documentation-skill/releases/tag/v1.0.0), or zip the `business-analysis-documentation` directory (include the directory itself, with SKILL.md directly inside). In Claude settings, locate Skills under Customize or Capabilities (the interface may vary), upload the ZIP and enable the skill. Skills and file generation depend on account capabilities.

### Claude Code
Copy the `business-analysis-documentation` directory to `~/.claude/skills/` for personal use or `.claude/skills/` in a project. See the official [skills documentation](https://code.claude.com/docs/en/skills).

## Example prompts
- Analyze these RFP documents and prepare prioritized client clarification queries.
- Create a high-level understanding document with user entities, module scope, assumptions and exclusions.
- Create a ballpark WBS following my template; leave estimation fields blank.
- Create an RTM and UAT scenarios from these approved requirements.
- Review this FRD against the BRD and list exact section-level corrections.

See the [appointment booking example](examples/appointment-booking.md), new synthetic cases for [insurance](examples/insurance/case-study.md), [digital wallet](examples/digital-wallet/case-study.md) and [logistics](examples/logistics/case-study.md), and [50 evaluation scenarios](evaluations/README.md).

## Design principles
Evidence-first scope control, explicit assumptions, stable requirement IDs, reviewable traceability, template fidelity and privacy. No executable scripts or third-party dependencies are required by the skill itself. File generation requires supporting host capabilities. Outputs require BA/stakeholder review and are not automatically approved.

## Status
v1.1.0 is a development candidate awaiting review; v1.0.0 remains the official release. See [validation](VALIDATION.md) and [changelog](CHANGELOG.md). The evaluation scenarios are defined but live Claude execution is pending. Examples are synthetic and not customer material.

## Download statistics
The release-download badge counts downloads of published release assets, not repository clones, individual users, or Claude installations. Badge values are cached and may take time to refresh.

## Contributing
See [contributing guidelines](CONTRIBUTING.md).

## License
[MIT License](LICENSE). Independent community project; not affiliated with Anthropic.
