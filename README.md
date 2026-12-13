# checked-claude-skills

[![check](https://github.com/nabilaraf41/checked-claude-skills/actions/workflows/check.yml/badge.svg)](https://github.com/nabilaraf41/checked-claude-skills/actions/workflows/check.yml)

A short list of Claude skills, where every entry is checked by a script instead of just pasted in.

There are lists with thousands of skills already. This one stays small. To get in, a repo has to:

- contain at least one real `SKILL.md`
- not be archived
- do something I can describe in one line

`check.py` tests the first two through the GitHub API and writes the table below, with the licence and last push date.
It does not test how good a skill is. The `SKILL.md` count skips files inside `test`, `tests` or `fixtures` folders, but it can still include copies for other agents.

The same check runs every Monday. If a repo disappears, gets archived or drops its skills, the badge above goes red.

**Before you install any skill:** read its `SKILL.md` and scripts. A skill can tell your agent to run commands on your machine.

## Pick by job

Don't install everything. Every skill adds to what your agent has to read. Pick your job and look at these first:

| You are... | Look at |
|---|---|
| building an app | superpowers, ponytail, ui-ux-pro-max-skill |
| a student | book-to-skill, academic-research-skills, Understand-Anything |
| a designer | taste-skill, impeccable, diagram-design |
| making content | hyperframes, humanizer, marketingskills |
| job hunting | career-ops, linkedin-skills |
| writing your own skill | anthropics/skills, SkillSpector, SkillOpt |

## The list

<!-- list -->
Last checked: 2026-12-14

### Start here

| Repo | What it does | SKILL.md files | Licence | Last push |
|---|---|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | Anthropic's own skills, good for learning the format | 20 | see repo | 2026-12-04 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | General engineering skills: specs, tests, reviews, shipping | 26 | MIT | 2026-12-03 |

### Coding

| Repo | What it does | SKILL.md files | Licence | Last push |
|---|---|---|---|---|
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Pushes the agent to write less code | 14 | MIT | 2026-12-13 |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | Keeps the plan in markdown files so work survives a context reset | 19 | MIT | 2026-12-13 |
| [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | Full-stack skills split by language and framework | 72 | MIT | 2026-12-11 |
| [wshobson/agents](https://github.com/wshobson/agents) | Big set of plugins, agents and skills, install only what you need | 186 | MIT | 2026-12-12 |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Skills for the Stitch MCP server | 16 | Apache-2.0 | 2026-12-12 |
| [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything) | Moves an app to Rust piece by piece, checked against the original | 3 | MIT | 2026-12-13 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | A working engineer's own skills folder | 40 | MIT | 2026-12-13 |
| [obra/superpowers](https://github.com/obra/superpowers) | A full workflow: plan first, then test, then code | 15 | MIT | 2026-12-12 |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | Splits a big build into planned steps | 57 | see repo | 2026-12-13 |

### Design

| Repo | What it does | SKILL.md files | Licence | Last push |
|---|---|---|---|---|
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Art direction and a browser check for UI work | 1 | MIT | 2026-12-13 |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Design commands such as polish, critique and audit | 27 | Apache-2.0 | 2026-12-13 |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | Stops the generic AI look in web pages | 1 | MIT | 2026-11-11 |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | Skills for designers and engineers | 22 | MIT | 2026-12-13 |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | Editorial-style diagrams | 1 | MIT | 2026-12-13 |
| [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | Logo design process and SVG output | 1 | MIT | 2026-12-07 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | UI and UX guidance for apps and sites | 13 | MIT | 2026-12-13 |
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | Turns a plan or codebase into an interactive diagram | 6 | Apache-2.0 | 2026-12-13 |

### Writing

| Repo | What it does | SKILL.md files | Licence | Last push |
|---|---|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) | Removes common signs of AI writing | 2 | MIT | 2026-12-13 |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | Makes the agent put the answer first | 2 | MIT | 2026-12-10 |
| [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) | LinkedIn posts and comments | 26 | MIT | 2026-12-08 |

### Research and study

| Repo | What it does | SKILL.md files | Licence | Last push |
|---|---|---|---|---|
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Researches a topic across Reddit, X, YouTube and more | 1 | MIT | 2026-12-13 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | Science and data analysis skills | 177 | MIT | 2026-12-07 |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | Paper workflow: research, write, review, revise | 5 | see repo | 2026-12-13 |
| [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill) | Turns a book or document into a skill | 2 | MIT | 2026-12-09 |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | AI research and ML engineering skills | 98 | MIT | 2026-10-11 |
| [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | Lets the agent read and search X, Reddit, YouTube and GitHub | 1 | MIT | 2026-12-12 |
| [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | Turns code into a map you can click through | 9 | MIT | 2026-12-13 |
| [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) | Finds jobs and scores them against your CV | 11 | MIT | 2026-12-13 |

### Notes and docs

| Repo | What it does | SKILL.md files | Licence | Last push |
|---|---|---|---|---|
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | Obsidian's own skills for Markdown, Bases and Canvas | 7 | MIT | 2026-11-26 |
| [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) | Files and links your sources in an Obsidian vault | 16 | MIT | 2026-12-13 |
| [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | Turns a document into a real PowerPoint file | 1 | MIT | 2026-12-13 |

### Video and 3D

| Repo | What it does | SKILL.md files | Licence | Last push |
|---|---|---|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Makes and edits video from HTML | 29 | Apache-2.0 | 2026-12-13 |
| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | Local video editing with FFmpeg | 19 | MIT | 2026-12-12 |
| [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | Blender modelling to render | 190 | MIT | 2026-12-10 |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | Full video production pipelines | 141 | AGPL-3.0 | 2026-12-11 |

### Marketing and product

| Repo | What it does | SKILL.md files | Licence | Last push |
|---|---|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Copywriting, SEO, analytics and growth | 53 | MIT | 2026-12-11 |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | Technical SEO and schema | 41 | MIT | 2026-12-13 |
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | Product management, discovery to launch | 72 | MIT | 2026-11-08 |

### Make and check skills

| Repo | What it does | SKILL.md files | Licence | Last push |
|---|---|---|---|---|
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Scans a skill for malicious patterns before you install it (its `tests` folder holds unsafe samples on purpose, do not install those) | 34 | Apache-2.0 | 2026-12-11 |
| [yusufkaraaslan/Skill_Seekers](https://github.com/yusufkaraaslan/Skill_Seekers) | Builds a skill from a docs site, repo or PDF | 26 | MIT | 2026-12-07 |
| [microsoft/SkillOpt](https://github.com/microsoft/SkillOpt) | Improves a skill's text by testing it | 5 | MIT | 2026-12-13 |

<!-- /list -->

New to this? The format is explained at [agentskills/agentskills](https://github.com/agentskills/agentskills).

## Install one

Copy the skill's folder (the one with `SKILL.md` in it) to `~/.claude/skills/`, or `.claude/skills/` for a single project.
Many of these repos also ship as plugins, so check their README first.

## Add one

Add a line to `skills.tsv` (category, repo, one-line note, separated by tabs), run `python check.py`, open a PR.
You need the [GitHub CLI](https://cli.github.com) logged in.
