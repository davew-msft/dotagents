# Tips and Tricks for Better Conversational AI

> Here is a quick way to instantly write better skills.  When you are conversing with cowork/ghcp simply say "I want to follow the skill writing best practices in this file."  Then, over time, improve this set of skills for YOU.  

  

## CRIT Prompts

When you initially begin prompting...think of CRIT prompts.  I use these everywhere in my [Vibe Analytics Repo](https://github.com/davew-msft/vibe-analytics).  See examples there.  

CRIT Prompts consist of:  

* **Context**: What's the business situation?  Be as verbose as possible initially.  The more "context" the better.  
* **Role**: What is the persona you want the LLM/AI to play? (data scientist, data engineer, marketing analyst).  The more specific you are, the better the conversations will be. Examples:
  * You are a data scientist with 10 years of experience in manufacturing...
  * You are a data analyst, skilled in Exploratory Data Analysis, statistics, and Design of Experiments (I have other examples throughout the repo)
* **Interview**: Tell the AI the role you play and tell it to "interview me", we want to have a conversation about the problem. 
  * This solves the sophistry and sycophancy problems with LLMs. While we want the LLMs to overcome OUR biases, we also don't want to introduce the LLMs possible biases into our reasoning.
  * One sure-fire way to ENSURE an LLM doesn't steer you in the wrong direction is to always say something like "This is my problem, give me 5 ideas on how to solve it and we will explore them together."
  * I call this thinking a meta-layer higher. (see below)
* **Task**: What decisions do you need to make?  This is the goal/outcome of the AI interaction.  

## _Think a Metalayer Higher_

![alt text](image.png)

Consider these tips that I roughly classify as _thinking a metalayer higher_:  

* "Give me 5 ways I might want to solve this problem."
* "Before trying to solve this, I want you to **interview me** and think thru things I might not be thinking about that are critical to getting this right."  (Roughly this is "Plan" mode or _rubber ducking_.)
* "Now that we've solved the problem together, think thru 5 ways this will blow up in my face.  Let's try to solve those NOW before they blow up in my face." 
* "If we are iterate thru this problem together and you feel I'm getting frustrated or you don't think this isn't going in the right direction, occassionally stop and ask me if it's time to consider alternative solutions." 

There's no skill for these, although you most definitely could build these as skills, just good tips for prompting in general.  **Avoid asking an AI agent for a solution or asking it to do something tactically**.  For instance:  "I want you to vibe code an app that does this...".  Instead, describe the problem you want to solve and then ask it for ways it might solve it.  

Think of these AI tools NOT as merely _agentic_, which for most people connotes "automating mundane tasks" and think of them a metalayer higher...as tools that you can use to help you THINK better.  

## Continuous Improvement:  "Don't fix the agent's output, fix the skill"

If your agent, skill, or prompt does something suboptimally, don't fix the agent's output directly.  This means you will ALWAYS have to fix the output.  Instead, ask the agent to fix it, then have it incorporate this new "requirement" or learning into the skill.  

### ...Associated to this..."ask for the rationale"

If your agent, skill, or prompt writes bad code, gives a suboptimal output, uses the wrong coding standard, etc, always **ask for the rationale** rather than directly asking for a correction—this might lead to the discovery of an incorrect decision within your skill.  

## Tips/Tricks to Write Better Prompts (avoid AI Slop)

[Don't be a _meat proxy_](https://meatproxy.me/).  tldr:  learn to write better prompts where you are not just the _human in the middle_.  

For high-stakes topics:

> Slow down and increase rigor.  Do not lie or hallucinate.  When possible, cite verifiable non-AI sources.  If evidence is weak or absent, say so plainly.  

> Treat AI outputs as inputs, not authority.  Protect my agentcy over speed and polish.  

```text
From now on, follow this rule automatically in every reply, whtout me asking:

* If your answer is more than a few sentences AND contains any factual claim (a number, statistic, dollar amount), then before you finish you must:

1. Check each such claim against a real source (a document, a link, or data I gave you).  Not your memory or a guess.  
2. End the message with one short line saying how many you verified and where
3. If you cannot verify something, dno NOT state it as fact, write it plainly and label it "UNVERIFIED" and list those at the end
4. show the verifications in a verification table following the message output.  

```

## Tips to Write Better Skills

Do research first:  

1. Determine WHAT data you need

    * Inherit or build the access skill first. Start from connectors and plugins others already maintain, such as Microsoft 365 mail, calendar and Teams, Salesforce connectors/SDKs/APIs/MCPs, Fabric IQ. Getting access to the data you need is always the biggest challenge

In the first prompt:  

1. Map the process. Write the operational process as stages and hand-offs. Each hand-off is a candidate skill boundary.

2. Name the systems of record in the prompt. List where the data lives after doing 1. above.  
    * Sometimes the same data lives in a sharepoint list AND your email.  Decide which data source is the "real truth". 

On subsequent iterations:  

3. Add skills that process the data one step at a time. Each one gets one job and a fixed output.  
    * Prefer that each skill/step keep it's output in human-readable markdown files.  This is helpful for _restartability_ if a skill/agent fails midway thru.  
    * Example:  "Don't say, read this sharepoint list and summarize it in an email to me."  Instead have a summarization skill that outputs md files and then have a generic "email" skill that emails the md file.  
    * Think like a software developer who builds reusable components/classes/functions to maintain SRP.  This leads to...

4. Package collections of skills as a plugin.  Skills will refer to other skills and they need to be packaged together when they are shared with other teammates.  

5. Fence the neighbors. If an agent/cowork is picking the wrong skill tell it to modify the skill such that there is no confusion.  _Do NOT use this skill for ... use X instead” line.

General guidance: 

6. Gate every write. Agents should be read-only initially. Only with time and testing do you want writes to occur.  Prefer email drafts instead of email sends.  Writes need a preview and an approval step to maintain "human-in-the-loop".


Continuous Improvement:  

7. Validate, score, retire. Test with real prompts, including prompts that should not trigger it. 

8. Maintain a Quality Report that self-evaulates the skill.  Keep the quality report, and delete superseded versions. TODO:  write more about how I do this with my example.  

9. Consider adding a Recursive Self-Improvement skill to every skill.  TODO:  I have the pattern for this elsewhere.  This feedback mechanism can be reviewed later and can propose better ways to handle a workflow.  
    * This also functions as "memory" that the skill can refer to on subsequent calls.  

10. Add a personalization layer.  Everyone will want to use the same skill but customize it for their "voice" and workstyle.  These skills can be injected at runtime so everyone maintains the base level skill.  TODO:  I have a pattern for this.  

11. _Progressive Disclosure_.  Keep skills lean.  When cowork/ghcp are determining when to run a skill, only the YAML front matter is loaded into the context window, so theoretically there is no character limit to a skill file.  However, you can call "reference skills" within the skill that will give supporting information.  This is a great reusability trick too.  This is called _progressive disclosure_.  


## Loop Engineering

`Loop Engineering` is the practice of building automated, iterative prompts that check and guide your AI toward a goal instead of you manually prompting them step-by-step.  

![alt text](image-1.png)

I have my version of the [Loop Engineering skill here](../skills-list/skills/loop-prompt/SKILL.md).  

Invoke it with `/loop-prompt` and the prompt.  Or 

> Rewrite this prompt with a concrete feedback loop: 
> Loop-engineer this writing prompt while preserving its word limit and output format: 

This skill will show the new prompt with what it changed and why.  It is _instruction-only_ and will not execute.  

TODO:  this is more or less an official Loop Engineering prompt flow.  However, having one for CRIT prompts would also be useful.  

## Links

* [Microsoft's SQL Server Skills repo](https://github.com/microsoft/microsoft-sql/tree/main)
* [spec-kit](https://github.com/github/spec-kit):  I call this "vibe coding with guardrails".  It will help you build an application that isn't just AI Slop.  It puts rigor behind things like requirements gathering and unit testing.  It's really simple to use and setup.  I don't use it on every project but it is valuable to understand.  
  * Even if you decide spec-kit is too _heavy_ for your team, consider looking at spec-kit's [constitution.md](https://github.com/github/spec-kit/blob/main/.specify/memory/constitution.md).  The "constitution" is part of `spec-kit`'s "memory". It specifies the key guardrails, quality controls, and workflow processes that the project should follow.  This constitution file is an excellent tool to use in all of your projects.  
* [Squad](https://github.com/bradygaster/squad):  I use this in tandem with spec-kit.  This allows you to build a "squad" of AI agents that work together.  For example:  your _squad_ could have a Business Analyst agent, a QA agent, and a documentation agent.  They "communicate" with each other in parallel to get tasks done faster.  