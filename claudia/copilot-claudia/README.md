## Overview

Documentation matters now more than ever.  With "HVE tools" (high velocity engineering) tools like ghcp, we need to have good documentation so the AI understands not just the code in the repo, but our team's style, personas, governance approach, tech stack, and environment details.  The problem is, we need a way to ensure everyone on the team is using these tools in a similar-yet-customizable manner to accomplish these goals, yet also do it in a cost-effective manner.  

The goal:  I sit down at any machine and ghcp/vscode/etc all behave the same way, with the same default, the same skills, the same guardrails.  

What follows is how I do this.  It may not be the best way, or most efficient, but it seems to work.  I'll update this repo/approach as my understanding improves, the industry matures, and real-world customer feedback.  

## Install on New Machine

```bash
git clone <repo>/dotagents.git ~/dotagents
~/dotagents/install.sh
```

## Sync Workflow

`sync.sh` manages synchronization between your local config and this repo.  This handles _drift_.  I found that I needed a workflow that makes it obvious what is synced and what is local-only, and that makes adding a new skill or command feel intentional instead of accidental. 

```bash

# show what's sync'd vs local-only
./sync.sh

# Created a new skill locally? Add it to the repo:
./sync.sh add skill my-new-skill

# Same for commands and hooks:
./sync.sh add command my-command
./sync.sh add hook my-hook

# Remove from repo but keep your local copy:
./sync.sh remove skill experimental-skill

# Pull latest changes and reinstall:
./sync.sh pull

# Push your changes:
./sync.sh push "Add new skill for X"

# Restore from last backup
./sync.sh undo         

# Check all skills, commands, hooks
./sync.sh validate     
```


## General Rebuild/Setup
* also see frontier repo
  * sets up ghcp/copilot
  * hubworks
  * phillyworks

## TODO

https://devblogs.microsoft.com/ise/documentation-is-the-new-source-code/
* https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills
https://github.com/richross/NewMachineWhoDis
https://github.com/microsoft/frontiertour27-ILL234-coding-with-agents-in-github-copilot-cli
https://dylanbochman.com/blog/2026-01-25-dotfiles-for-ai-assisted-development
https://github.com/AgriciDaniel/claude-obsidian

Analyz everythig I did in this conversation.  Create a reusable blahskill that capotures the durable workflow, outpout schema, validation gates, stop conditions, and tests.  Keep this invoice's IDs, amounts, vendors, and dates out of the skill's rules.  

## Useful ComandsNotes

* `/copy` : copies last response to clipbd with formatting  
* `share file file.md`:  the whole session as a md file.  A record of the analysis that you can edit or reuse.  Without the path it is saves as copilot-session-id.md in current folder
* `/share html html-file` :  similar, but as an interactive html file
* `/share research path`:  exports just the research report, not the full session
* `/resume`:  recall a previous session and pick up where you left off

## Folder Structure

![alt text](image.png)


CLAUDE.md — and its tool-agnostic cousin, AGENT.md — is an always-loaded instruction file at the root of a
project or repo. It tells the agent things that should be true on every single turn inside that context: coding
conventions, project structure, build commands, files to never touch.

lightweight where a human-owned skill folder carries this feedback.md file as a sort of grievance-log convention. I
mentioned in Chapter 3, where you jot the surprise down in two lines the moment it happens and feed that log
back in when you do a real edit. So, you capture the failure close to where it happened, and route it back into the
skill.


## Custom Instructions/Rules for ghcp/vscode (and claude as well)

Notes:  
* the below may change at any time.  Confirm it first.  
* personal files live on a SINGLE machine at `~/.copilot`

| Claude Code | Copilot / VS Code equivalent | Notes |
|---|---|---|
| `~/.claude/CLAUDE.md` (global instructions) | **Personal instructions**: `~/.copilot/copilot-instructions.md` (CLI). In VS Code, a user-profile `*.instructions.md` file. | Always loaded. |
| `CLAUDE.md` (per project) | `.github/copilot-instructions.md` or `AGENTS.md` | Both are cross-tool. Both tools can also read `CLAUDE.md`, and VS Code has a setting for it. |
| Path-scoped rules | `.github/instructions/*.instructions.md` with an `applyTo: "**/*.py"` glob in the frontmatter | Loaded only when matching files are in play. Claude Code has no direct equivalent. |
| `preferences.md` | No separate file. Fold it into your personal instructions. | Copilot also has account-level personal instructions in the github.com settings, and a Copilot Memory feature that is still in preview. |
| `settings.json` (hooks, plugins) | VS Code `settings.json` (user or workspace). CLI config in `~/.copilot/` (`config.json`, `mcp-config.json`). | MCP servers go in `.vscode/mcp.json` or the CLI's MCP config. Plugins are installed with `/plugin` in the CLI, and VS Code has agent plugins in preview. |
| `skills/` | **Agent Skills** (the `SKILL.md` standard, same as Claude Code): `.github/skills/`, `.claude/skills/`, `.agents/skills/`, or `~/.copilot/skills/` | This is the closest match. Your skills should mostly work as-is. List them with `/skills`. |
| `commands/` (custom slash commands) | **Prompt files**: `.github/prompts/*.prompt.md`, or the user profile prompts folder. Run them with `/name` in VS Code chat. | In the CLI, skills double as slash commands. |
| Subagents | **Custom agents**: `.github/agents/*.agent.md` or `~/.copilot/agents` (`/agent` in the CLI) | They can restrict tools and pick a model. |
| `hooks/` (pre-tool hooks) | **Hooks**: JSON files in `.github/hooks/`, with events such as `sessionStart`, `userPromptSubmitted`, `preToolUse`, `postToolUse` and `sessionEnd` | `preToolUse` can deny a tool call, so a no-`rm` safety hook ports directly. VS Code's hooks are in preview and may also read Claude-style hook configs. |
| Continuous-learning hook | No built-in equivalent | Build it with a `postToolUse` or `sessionEnd` hook that appends to a lessons or `feedback.md` file. |



(regardless of model)

* Personal: `~/.copilot/copilot-instructions.md`
* Shared: `.github/copilot-instructions.md` in a project folder, which keeps a whole team consistent
* Run `/instructions` to see what's active, or /init to generate a starting file.
The AGENTS.md file, typically placed in a repository root or .github/ directory, contains instructions for how AI assistants should interact with your codebase.

## Custom Agents

`/agent Create new agent`:  describe what you want ([docs](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli))

## Skills

* `/skills`

## Skill Helpful Hints

Consider these tips when designing skills:  

* keep any skill initially to one, testable _outcome_.  
* decomposability:  consider multiple skills whenever you need _human-in-the-loop_?  This may be said better as _human-in-control_ or _human-in-command_, ie, whenever you have a decision point or want to verify output.  
* what is out of scope.  What can the skill NOT do?  
* list the acceptance criteria
* list the failure behavior...what is considered a failure and what to do upon failure.  
  * never hallucinate, never make up facts, possibly cite your work, surface what failed, never skip or invent
* design for complete, partial, failed, and unreadable runs.  (Design for every outcome, not the happy path)
  * "if you can't read the pdf, say so", etc
* _When do I migrate to a plugin?_
  * when you want to package a set of skills for distribution to the team.  


## Skill Building Patterns

* _The self-updating skill_:  use the `feedback.md` approach mentioned above.  Once you have a few of these, compile them and ask the AI to _make the skill better with me_.  Why?  You may learn certain teammates work differently and you may decide to decompose a skill further, or at least have a conversation on what the BEST approach is for the team.  

* _the composability skill_:  Like any good dev knows, skills should follow the SRP...and then chain them together to build a workflow. People want to then build the "mega-skill", which is sometimes an anti-pattern:
  * we lose the feedback loop
  * mega-skills tend to degrade vs calling the individual skills serially, especially when human feedback SHOULD be between many of the skill steps.  

* _asynch delegation and checkpointing_:  In many cases you can have "fleets" and "squads" of agents doing independent things and then coordinate them to produce something like a summary.  This is perfectly valid but the agents need to communicate "state".  That's the checkpoint pattern (which is sometimes also needed for single, long-running tasks that sometimes fail midway thru).  
  * there is no industry-approved approach to this.  Consider maybe:  
  * a `status.md` structured file which survives sessions.  You declare how the skills/agents interop in this model.
  * various "tools" build this using binary files or sqllite.  I would avoid these because they aren't human-readable.  

* _session state "status" files_:  you have the agent write a structured status.md file (or any file that reflects the
state of an ongoing process) capturing three things: what was done, what’s pending, and what the next session
needs to know to pick up. The next session reads that file instead of replaying the entire prior conversation.

>Generate a status.md file with what we did in this session, what is still pending and how could I pick it up later with a fresh
new model. Output bulletized

## Links

* [agentskills.io](https://agentskills.io/home)
* [Agent Skills Directory](https://www.skills.sh/)
* [Matt Pocock skills](https://github.com/mattpocock/skills)
* [Awesome Copilot](https://github.com/github/awesome-copilot)
* [ghcp learning hub](https://awesome-copilot.github.com/learning-hub/)
* [dotfiles example](https://dylanbochman.com/blog/2026-01-25-dotfiles-for-ai-assisted-development)



Scope	Default file location
Workspace	.github/prompts folder
User profile	Your user data (specific to your VS Code profile)

A subagent gives a separate worker a role, context boundary, and tool boundary. They can combine — a subagent
can preload a skill, and a skill can run in a forked context — but the work boundary comes first.