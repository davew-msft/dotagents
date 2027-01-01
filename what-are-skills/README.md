## Sample Skill

See [SKILL.md](SKILL.md) for the sample we'll use throughout this tutorial.  This is a _pseudo-real_ skill...I modified one of my real skills I use and _de-identified_ it.  Use that skill file as a reference for the rest of this tutorial.  

## 1. Writing the Initial Skill

Simply have a conversation with mscowork or within vscode/ghcp.  Describe want you want to accomplish at each step and it will attempt to do those things.  You'll need to do a few iterations until it gets things the way you want them.  After it's close to what you want simply tell it "OK, build me a repeatable skill for the task we automated in this conversation."  The result should be a folder with at least a `SKILL.md` file and possibly some supporting code.  

### Here's a way to "map your process" step by step

(more on all of this throughout this tutorial)

When you start thinking about how to leverage conversational AI to build your skill, start with:  

>I want to begin to write a reusable skill, converssationally.  

1. **Map the process, in advance, if you can**.   Write the operational process as stages and hand-offs (plan, grow, deliver, measure). Each hand-off is a candidate skill boundary.

> This is the process, at a high level.  

2. **Name the systems of record**. List where the truth lives (your CRM system, Fabric, sharepoint, email, and Teams) and decide which source wins when they disagree.

> We are going to need to connect to these systems.  Let me know if you can actually do that.

3. **Inherit or build the access skill first**. Start from connectors and plugins others already maintain, such as Microsoft 365 mail, calendar and Teams, your CRM system, Fabric IQ, or existing skills. Build only what is missing: capture the query patterns, pagination and IDs once, and prove it against live data.

> Using my existing skill named x, let's use that as a model for how to get access to the data we need.  

4. **Add process skills one step at a time.** Each one gets one job, a fixed output, and trigger phrases taken from how people actually ask.  If you can't figure this out immediately, you can determine this once the first skill iteration is working.  

5. **Fence the neighbors.** For every sibling that could be confused with it, add a “Do NOT use … use X” line. Update both sides.  Sometimes you only figure this out when the wrong skill is being called.  

6. **Gate every write**. Skills should be read-only by default. Create draft emails first.  Writes to a system need a preview and an approval step.

7. **Validate, save the evals, versioning**. Test with real prompts, including prompts that should not trigger it, and save them with the skill as its eval set. Re-run them on every change. Delete superseded versions.

8. **Package as a plugin.** Group related skills together so a team installs the whole process at once.

9. **Close the feedback loop**. Where a skill's output can be checked later (a draft someone edits, a ranking that gets attached, a match someone rejects), add a feedback agent that compares output with outcome and proposes edits. Approve an edit only after it passes the eval set.


## 2. What a skill is made of

When you look at the `SKILL.md` file that is built you can begin to see how the AI _thinks_ and how it builds the skill file.  

A skill is a written playbook that an AI assistant can use to carry out a task. Its description helps the assistant decide when the playbook is relevant. These six elements help turn a business process into a reusable skill:

<table>
  <tr>
    <td width="16%" valign="top">
      <b>Name</b><br/><br/>
      A distinctive name that identifies the skill's job.<br/><br/>
      <code>crm-sync</code>
    </td>
    <td width="16%" valign="top">
      <b>Description</b><br/><br/>
      What it does, when to use it, example requests, and when to use another skill.<br/><br/>
      <i>Reconcile an engagement folder with CRM. Do NOT use for one-off field updates.</i>
    </td>
    <td width="16%" valign="top">
      <b>Data sources</b><br/><br/>
      The systems it reads or writes, and which one wins on conflict.<br/><br/>
      <code>Engagement folder + CRM record</code>
    </td>
    <td width="16%" valign="top">
      <b>Workflow</b><br/><br/>
      Numbered steps with named tools and queries.<br/><br/>
      <code>1 resolve engagement → 2 read both sides → 3 diff → 4 propose → 5 verify</code>
    </td>
    <td width="16%" valign="top">
      <b>Output</b><br/><br/>
      A fixed format people can rely on.<br/><br/>
      <code>Side-by-side diff and report of updated flags</code>
    </td>
    <td width="16%" valign="top">
      <b>Guardrails</b><br/><br/>
      What it never does: write without approval, overwrite what it can't see.<br/><br/>
      <code>Always show the diff first. Never flips an ahead-in-CRM flag back.</code>
    </td>
  </tr>
</table>

### Where skills come from

<table>
  <tr>
    <td width="25%" valign="top">
      <b>Personal skill</b><br/><br/>
      Lives in your own skills folder. You write it, you change it, and only you have it. Best for your own voice, decisions and experiments.
    </td>
    <td width="25%" valign="top">
      <b>Inherited (team plugin) skill</b><br/><br/>
      Arrives inside a plugin someone else maintains (or you build yourself). Everyone who installs it gets the same version and its updates. To change it, improve the source with its owner rather than keeping a private copy.
    </td>
    <td width="25%" valign="top">
      <b>Plugin</b><br/><br/>
      Not a skill itself: the package. It bundles related skills, and sometimes the connectors they need, so a team installs a whole process at once.
    </td>
    <td width="25%" valign="top">
      <b>Built-in skill</b><br/><br/>
      Ships with the assistant for everyone, such as Word, Excel, PowerPoint, mail and calendar. Your skills hand work to them; you don't edit them.
    </td>
  </tr>
</table>

Automations and agents can decide when a skill runs; the skill describes the method. If both personal and team copies exist, choose a source of truth so changes do not drift apart.


## 3. I have a bunch of skills, How should I arrange them?

Arrange skills along the business process, not by tool or data source.  Data access sits underneath, and you can consider adding a _personal voice_ layer that sits on top.  

When do you take a skill and break it into smaller skills?  Usually when you want to reuse certain functionality, such as connecting to an existing system or getting "status" records.  You do this conversationally by saying "I want to split this skill into a unique unit of work that only does... and then the call that skill from the main skill."  


This is merely one way to organize skills:  

<table>
  <tr>
    <td width="16%" valign="top">
      <b>Data access foundation</b><br/><br/>
      Skills that know how to reach a system of record. Every other skill builds on them.
    </td>
    <td width="16%" valign="top">
      <b>Plan &amp; prepare</b><br/><br/>
      Set up your process.  Skills are like unique units of work in the business process.  
    </td>
    <td width="16%" valign="top">
      <b>Later Workflow Tasks</b><br/><br/>
      As work is done additional skills can be leveraged to change statuses, send update emails, etc.  
    </td>
    <td width="16%" valign="top">
      <b>Measure &amp; report</b><br/><br/>
      Have a dashboard that shows the status of each workflow graphically.  You can build this conversationally in cowork and vscode/ghcp.  
    </td>
    <td width="16%" valign="top">
      <b>Voice &amp; decisions</b><br/><br/>
      A personal layer that sits on top of any skill's output.
    </td>
  </tr>
</table>

## 4. Examples of _Skills Chaining_

A few examples of how you might chain skills together for a complete workflow.  Value comes from chains in which each skill's output becomes the next skill's input.  

```mermaid
flowchart TB
    subgraph c2["<b>CRM lifecycle</b><br/>One CRM engagement, from request to recorded outcome.<br/>Each step is its own skill, so each can be run, tested and improved alone."]
        direction LR
        b1([CRM-initiator]) --> b2([schedule-meetings]) --> b3([agenda-builder]) --> b4([Customer session]) --> b5([CRM-closeout]) --> b7([associate-CRM-opps]) --> b8([CRM-update])
    end

    subgraph c3["<b>Goal attainment loop</b><br/>Measure, find the gap, act on it, then measure again."]
        direction LR
        g1([CRM metrics scorecard]) --> g2([CRM-oppy-hunting]) --> g4([account-team outreach]) --> g5([associate-CRM-opps]) --> g6([Metrics scorecard])
    end

    subgraph c4["<b>Data quality loop</b><br/>Audit read-only, then fix with a separate skill that writes only what a person approved."]
        direction LR
        d1([CRM-business-audit]) --> d2([CRM-oppy-stitching preview]) --> d3([User approves rows]) --> d4([CRM-oppy-stitching link]) --> d5([CRM metrics scorecard])
    end

    subgraph c5["<b>User's inbox rhythm</b><br/>Personal skills compose: find what's waiting, reason it, then say it in my voice."]
        direction LR
        e1([scan-open-decisions]) --> e2([decide-as-me]) --> e3([write-as-me / talk-as-me])
    end

    c2 ~~~ c3 ~~~ c4 ~~~ c5

    classDef step fill:#20252f,stroke:#64b5f6,stroke-width:1px,color:#fff
    class a1,a2,a3,a4,a5,b1,b2,b3,b4,b5,b6,b7,b8,g1,g2,g3,g4,g5,g6,d1,d2,d3,d4,d5,e1,e2,e3 step
```

## 5. Reusable Design Patterns

These patterns show up across the library. Each one makes skills easier to route, safer to run, and easier to build on.

1. **One skill, one process step.** Name each skill after the single job it does (think in terms of _verbs_). Small skills are easier to trigger, test and trust.
2. **Build the data access once.** One skill captures how to reach a given system as well as its _semantics_:  which source is primary, how to page, how to match identifiers, etc. Downstream skills reuse it instead of re-learning it. Where a shared connector or plugin already covers a system, inherit it and build only the gaps.
3. **Draw the fences in the description.** Especially when the wrong skill is being invoked for a given task.  "Do NOT use for X, use Y instead". They tell cowork/ghcp which sibling skill owns a request and are the clearest way to show how skills relate.
4. **Separate finding from acting.** Read-only skills recommend. A different skill writes, and only after approval. 
5. **Draft by default, send on purpose.** When sending emails, prefer the skill to build Outlook drafts and never send. A person stays in the loop on anything that reaches someone else.  Also, check the draft...at the bottom there is usually an entry that says something like "Generated from cowork".  You'll likely want to remove that.  
6. **One default, explicit variants.** Skills will tend to have a lot of overlapping, especially when there are variants for specific scenarios.  Have a "default" skill and the variants are only leveraged when someone asks for them by name. This avoids routing ties.
7. **Keep a memory.** Scorecards and dashboards save dated snapshots and other skils may keep a numbered log, so each run can be compared with the last.
8. **Add a personal layer.** Voice and decision skills sit on top of any output. They shape how the result sounds without changing what it says.
9. **Measure and prune.** After awhile you'll have a lot of skills and many may be outdated and won't be called.  Prune them.  
10. **Let automations call the skills.** Skills are not only for chat. Automation workflows can call the skills by name in the correct order.  
11. **Keep the core lean so agents can run it.** Copilot Studio agents now accept uploaded skills, and Agent Builder agents take up to 8 skills with instructions under 20,000 characters. Large skills port best as a short core plus reference files.  I call this _progressive disclosure_.  
12. **Build in continuous improvement.** Give select skills a feedback agent that compares what a skill produced with what actually happened, then proposes edits for approval. The voice layer is a good example.  `write-as-me` turns feedback into measured rules and `decide-as-me` keeps a decision journal. More below
13. **Prove every change with evals.** Give a skill a small evaluation set: real prompts, each with what a good answer must and must not do. Run it before any change is saved. Feedback says _what_ to improve; evals prove the change helped and broke nothing else. This is what the AI field calls `evaluation-driven development`. More below

## 5. Feedback Agents (making a skill better over time)

_Feedback agents_: what a skill sends out comes back and teaches it. In industry terms, an evaluation-driven improvement loop, with online feedback, offline evals and a person approving each change.

Ideas for feedback-style skills:
* **Skill health check**:  possible monthly review of every skill: when it last changed, stale facts and dates, broken links between skills, feedback loops that are not actually feeding back, duplicate copies across plugins, private skills that must stay off shared pages, and skills that have no eval set yet. It proposes fixes for review; it never edits a skill on its own.
* **drafts vs sent emails**:  compares drafts with what was actually sent.  Turns the manual edits into rules.  This shortens the manual review cycle.  
