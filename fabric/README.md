# Fabric AI-assisted development notes

## Build a Fabric Teammate/Rubberduck

Treating skills as runbooks for teams reveals why this sociotechnical movement is happening: a skill is a new kind
of documentation, readable by humans and executable by agents at the same time. In the old paradigm, a tip
shared in a meeting would evaporate, a wiki page would maybe survive but rot. A skill, on the other hand,
survives, runs, and fails visibly the day it goes stale, which is more than you can say for any runbook your
company currently maintains.


## "Help me build my company's Fabric ecosystem" Agent

Companies/data teams sometimes spend MONTHS architecting a Fabric ecosystem upfront.  And lots of consultants will do this for HUGE fees.  What very few of them do is spend enough time understanding your company's strategic goals.  They build something based off of what they've built similar companies (I call this Second System Syndrome).  Why do that when you can have an AI agent help you do this conversationally?  

A good place to start is [OneLake architectural guidance: A practical blueprint for the AI Era](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/onelake-architectural-guidance-a-practical-blueprint-for-the-ai-era/5282667).  Specifically there is a [whitepaper/pdf](https://download.microsoft.com/download/fbd9c4fa-7434-4cd6-88c0-5dd540b0bc94/OneLake%20Architectural%20Guidance%20Whitepaper.pdf) that has a pretty good start.  Now with a prompt you can begin to build this out as a conversation your team has with an AI Agent.  Something like this is a good start, yet very naive.  

>I want to build a Fabric ecosystem using the architectural guidance issued from Microsoft.  Here are the organizations goals for this Fabric initiative... (be as verbose as possible).  I want you to interview me, CRIT prompt style, and let's build out what the architecture would look like together.  

## Links

* [Fabric skills](https://github.com/microsoft/skills-for-fabric)
  * Helpful hint:  don't just install these skills and use them verbatim.  Use a prompt like this...as an example:

```text
I have installed the fabric-skills collection.  There is a skill called "e2e-medallion-architecture" that I'm interested in.  What does this skill do?  I want to implement a medallion architecture at my company.  I want to customize this skill such that it doesn't give generic recommendations but rather provides a medallion architecture that works for our company, our team, our culture, our regulatory env, etc.  I want you to interview me about the goals of this, what I should be thinking about, how I can deploy this as a "gate" for all of our data engineering team's projects, etc.  I want to use this skill to make sure I am architecting our Fabric landscape correctly so there is a clear responsibility for each medallion layer, the data is secured, I can share the data when needed, etc.  I'm not entirely sure how to get started, let's figure it out together.  
```

* for Fabric:  fabric-ai-toolkit
* [Spark monitoring](https://github.com/microsoft/fabric-toolbox/tree/main/monitoring/fabric-spark-monitoring)
* [Demo Vibe Coded App](https://github.com/Azure-Samples/agentic-app-with-fabric/blob/main/README.md):  this is pre-Rayfin/Fabric Apps.  It shows how someone thought thru vibe coding a banking app using just the services in Fabric.  It has a `devcontainer` that will run locally.  What is missing:  the ENTIRE solution was vibe coded using something akin to spec-kit.  What they should've done is checked in all of the prompts that they used (to show the thought processes/progression) to build the solution.  Still, in gives you a feel for what you can build with just vibe coding if you take your time and think incrementally.  


## Fabric Apps

* [docs](https://learn.microsoft.com/en-us/fabric/apps/)
* [create an app with ghcp](https://learn.microsoft.com/en-us/fabric/apps/create-app-with-github-copilot)
* [good docs](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/from-prompt-to-production-whats-new-in-fabric-apps/5369134)
* use the Rayfin plugin and your coding agent gets guidance matched to the SDK version.  
  * the Universal App template:  agent turns a prompt into a deployable project quickly.  
* [repo](https://github.com/microsoft/rayfin)
* [Fabric Apps Gallery](https://community.fabric.microsoft.com/category/pbi_comm_galleries/discussions/pbi_fabricappsgallery)

## Project Osmos

You can describe transformation logic in natural language, and an AI coding assistant will happily generate hundreds of lines of Spark code.

The idea behind Project Osmos is simple: instead of asking AI to help you write data engineering code, you define a complete problem and the outcome you expect. It has the autonomy to use the tools and an orchestration framework to build, validate, troubleshoot, and refine its implementation, making decisions within the boundaries you set and working towards a high quality output.

Under the hood, Project Osmos uses a purpose-built orchestrator that coordinates multiple specialized agents to tackle the problem. Each agent has a well-defined role from code generation to validation to evaluation.  The goal isn't to remove humans from the process. It's to let the agents take on the investigation and implementation work, while allowing people to guide the outcome, resolve ambiguities, and review the evidence.

Steps:
* Install [Fabric Skills](https://github.com/microsoft/skills-for-fabric):  `npm install -g @github/copilot`
* ask ghcp/coding agent to "create a project osmos task"
* choose your workspace/LH, describe the outcome you want, specify how you'd like the results to be validated.  

Example:  

```text

Use Project Osmos to build a medallion architecture in the Fabric workspace Sales Analytics and the lakehouse SalesLakehouse. Read the customer, order, order-line, and product files under Files/landing, but do not modify or delete the original files.

Create Bronze Delta tables that preserve the source data and include ingestion timestamps and source-file names. In Silver, standardize data types, remove duplicate customers and products using their business keys, reject orders without a valid customer, quarantine malformed records, and join order lines to the corresponding orders and products.

Create Gold tables for daily sales, customer sales, product performance, and monthly revenue by customer segment. Save separate notebooks for loading Bronze, transforming Silver, and building Gold, and design them so they can be safely rerun without creating duplicate records.

Run the notebooks in the correct order. Validate row counts between layers, business-key uniqueness, referential integrity, null customer and product identifiers, rejected-record counts, and source-to-Gold revenue totals. Do not promote the Gold tables unless the validation checks pass, and provide a summary of the resulting tables, notebooks, rejected records, and validation results.

```

demo:  https://learn.microsoft.com/en-us/fabric/data-engineering/data-engineering-agent-get-started
video:  https://www.linkedin.com/posts/andrzejstrzala_microsoftfabric-dataengineering-aiagents-ugcPost-7518001621499453440-JAIo/
The current public Osmos quickstart uses supported command-line clients as the entry point, including GitHub Copilot CLI, Claude Code, and Codex.:  https://learn.microsoft.com/en-us/fabric/data-engineering/data-engineering-agent-get-started   The user creates a managed task associated with a Fabric lakehouse and monitors its progress in Fabric. 
video:  around 52 min:  https://www.youtube.com/watch?v=imLQIl3XiDg
capabilities:  https://learn.microsoft.com/en-us/fabric/data-engineering/data-engineering-agent-overview
capacity consumption:  https://learn.microsoft.com/en-us/fabric/data-engineering/data-engineering-agent-consumption

Links:

* [Quickstart](https://learn.microsoft.com/fabric/data-engineering/data-engineering-agent-get-started)
* [Docs](https://learn.microsoft.com/fabric/data-engineering/data-engineering-agent-overview)
* [Best Practices](https://learn.microsoft.com/fabric/data-engineering/data-engineering-agent-best-practices)