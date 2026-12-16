# BA Documentation Toolkit

**An Agent Skill for business analysis and enterprise documentation**

Created by **Rachit Goyal** · Version 1.0.0

Turn business requirements, RFPs and stakeholder notes into structured, traceable BA deliverables. Built for business analysts, product owners, functional consultants, presales teams and delivery teams.

## Capabilities
UD, BRD, FRD, SRS, RFP analysis, clarification queries, WBS, user stories, RTM, process flows, MOM, gap analysis, UAT, change requests, integration requirements, executive summaries and document review.

## Installation
### Claude.ai
Download the [ready-to-upload Claude skill ZIP](ba-documentation-claude-upload.zip), or zip the `business-analysis-documentation` directory (include the directory itself, with SKILL.md directly inside). In Claude settings, locate Skills under Customize or Capabilities (the interface may vary), upload the ZIP and enable the skill. Skills and file generation depend on account capabilities.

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
Initial release candidate. Structure checked locally; behavioral testing in Claude is pending. Examples are synthetic and not customer material.

## Contributing
Open an issue or pull request with a synthetic reproduction, expected behavior and proposed improvement. Do not include confidential client artifacts or personal data.

## License
[MIT License](LICENSE). Independent community project; not affiliated with Anthropic.
