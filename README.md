# BA Documentation Toolkit

[![Release](https://img.shields.io/github/v/release/rachitgoyal0504/ba-documentation-skill?style=flat-square&sort=semver)](https://github.com/rachitgoyal0504/ba-documentation-skill/releases/latest)
[![Release downloads](https://img.shields.io/github/downloads/rachitgoyal0504/ba-documentation-skill/total?style=flat-square&label=release%20downloads)](https://github.com/rachitgoyal0504/ba-documentation-skill/releases)
[![Stars](https://img.shields.io/github/stars/rachitgoyal0504/ba-documentation-skill?style=flat-square)](https://github.com/rachitgoyal0504/ba-documentation-skill/stargazers)
[![Forks](https://img.shields.io/github/forks/rachitgoyal0504/ba-documentation-skill?style=flat-square)](https://github.com/rachitgoyal0504/ba-documentation-skill/forks)
[![License](https://img.shields.io/github/license/rachitgoyal0504/ba-documentation-skill?style=flat-square)](https://github.com/rachitgoyal0504/ba-documentation-skill/blob/main/LICENSE)

**An Agent Skill for business analysis and enterprise documentation**

Created by **Rachit Goyal** · Version 1.0.0

Turn business requirements, RFPs and stakeholder notes into structured, traceable BA deliverables. Built for business analysts, product owners, functional consultants, presales teams and delivery teams.

## Capabilities
UD, BRD, FRD, SRS, RFP analysis, clarification queries, WBS, user stories, RTM, process flows, MOM, gap analysis, UAT, change requests, integration requirements, executive summaries and document review.

## Installation
### Claude.ai
Download the [ready-to-upload Claude skill ZIP](https://github.com/rachitgoyal0504/ba-documentation-skill/releases/download/v1.0.0/ba-documentation-claude-upload.zip) from the [official release](https://github.com/rachitgoyal0504/ba-documentation-skill/releases/tag/v1.0.0), or zip the `business-analysis-documentation` directory (include the directory itself, with SKILL.md directly inside). In Claude settings, locate Skills under Customize or Capabilities (the interface may vary), upload the ZIP and enable the skill. Skills and file generation depend on account capabilities.

### Claude Code
Copy the `business-analysis-documentation` directory to `~/.claude/skills/` for personal use or `.claude/skills/` in a project. See the official [skills documentation](https://code.claude.com/docs/en/skills).

## Example prompts
- Analyze these RFP documents and prepare prioritized client clarification queries.
- Create a high-level understanding document with user entities, module scope, assumptions and exclusions.
- Create a ballpark WBS following my template; leave estimation fields blank.
- Create an RTM and UAT scenarios from these approved requirements.
- Review this FRD against the BRD and list exact section-level corrections.

See [synthetic example](examples/appointment-booking.md) and [manual evaluation prompts](examples/evaluation-prompts.md).

## Design principles
Evidence-first scope control, explicit assumptions, stable requirement IDs, reviewable traceability, template fidelity and privacy. No executable scripts or third-party dependencies are required by the skill itself. File generation requires supporting host capabilities. Outputs require BA/stakeholder review and are not automatically approved.

## Status
Version 1.0.0 is published. Package structure checked locally; behavioral testing in Claude is pending. Examples are synthetic and not customer material.

## Download statistics
The release-download badge counts downloads of published release assets, not repository clones, individual users, or Claude installations. Badge values are cached and may take time to refresh.

## Access to future versions and contributing
The official v1.0.0 release remains publicly available under its original MIT license. Future development and testing are managed privately by Rachit Goyal. To request access to an upcoming version or propose an improvement, contact the maintainer through GitHub or open an issue with a synthetic reproduction and expected behavior. Access to future versions is individually approved; only the maintainer publishes official versions. Do not include confidential client artifacts or personal data.

## License
[MIT License](LICENSE). Independent community project; not affiliated with Anthropic.
