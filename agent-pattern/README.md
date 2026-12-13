## The Agent Design Pattern

_Initially, it may be easier to just build a set of skills and rules and forget about the hooks, which add complications when first starting out with agents._  

_As of this writing mscowork/copilot does NOT have "hooks" implemented and it appears to only work in vscode when using the "Copilot" harness._ 

_I keep the hooks here anyway, just so you can see the pattern_.  

### Overview 

Let's assume you want to build a `BA Analyst Agent` that assists with requirements gathering for your project.  

A BA spends lots of time analyzing all of the inputs to a project:  
* meeting transcripts
* emails
* teams chats
* other documentation
* internet research

A BA plugin will assist with this process.  
* identify inconsistencies in the inputs
* ask all the right questions about ambiguities

A BA plugin isn't meant to replace the BA, rather assist the BA function to _think a metalayer higher_ about the requirements.  

When you build an agent like this, think about what **YOUR organization** does:  
* what are the individual tasks that the BA performs?
* what is the full workflow 
* what are the decision-making patterns a good BA does
* what determines a good set of requirements today.  Is there a template you use today?  
* Are there quality gates, review processes, etc?  
* How do you measure all of this?  

When the agent detects discrepancies, gaps, or has questions -- it should ask the user what to do (don't make assumptions).  

The goals of an agent should be to:
* automate the mundane tasks
* capture decisions across conversations
* assist the BA with better decisioning
* enforce discipline (which should ease the need for later rework)

### Agent Architecture

* should be modular
  * separate the agent definition from the agent execution runtime

When building the agent, remember that an AI agent does its work via:
* skills:  these correlate to the deliverables (in this case, _extract the requirements_) and can be thought of _discrete capabilities_.  
* hooks:  enforces the workflow constraints/validations/guardrails
* rules:  inject behaviorial guardrails

What we are doing is separating the WHATs from the HOWs.  This will result in an agent that is portable (I can run it ondemand or as part of a bigger automation), version-controlled, and unit testable.  

The BA agent architecture follows a modular design pattern that separates agent definition from agent execution
runtime. The Agent Module packages all domain expertise into four distinct components: hooks that enforce
constraints and guardrails, automation rules that inject behavioral guardrails, inputs that define the data context,
and skills that encapsulate discrete capabilities. This separation is critical, and the agent module is portable,
version-controlled, and testable independently of the runtime environment.

### The "Assistant" Agent Pattern

```mermaid
---
config:
  flowchart:
    curve: step
---
flowchart LR
    subgraph module["Agent Module"]
        direction TB
        tools["tools/<br/>• Python scripts<br/>• SQL connections<br/>• External API calls"]
        hooks["hooks/<br/><i>Event-driven automation<br/>(pre/post actions)</i>"]
        inputs["inputs/<br/>• Transcripts<br/>• SharePoint docs<br/>• PDFs, etc."]
        skills["skills/<br/><i>Discrete capabilities</i><br/>• Create<br/>• Read<br/>• Update<br/>• Delete"]
    end

    command["Command<br/><i>User or orchestrator<br/>triggers agent</i>"]

    subgraph runtime["Coding Agent Runtime"]
        invoke["Invoke Skill"]
        execute["Execute"]
        output["Output"]
        review{"Human Review"}

        invoke --> execute
        execute --> output
        output --> review
        review -->|Feedback| execute
    end

    tools --> execute
    hooks --> execute
    inputs --> invoke
    skills --> invoke
    command --> invoke
    review -->|Approved| next["Next Agent"]

    classDef toolsStyle fill:#ffdf40,stroke:#555,color:#111
    classDef hooksStyle fill:#ff6666,stroke:#555,color:#111
    classDef inputsStyle fill:#4ecac3,stroke:#555,color:#111
    classDef skillsStyle fill:#69c773,stroke:#555,color:#111
    classDef commandStyle fill:#b8d5e1,stroke:#555,color:#111
    classDef actionStyle fill:#e8e8e8,stroke:#555,color:#111
    classDef outputStyle fill:#dcedc8,stroke:#555,color:#111
    classDef reviewStyle fill:#ffdb00,stroke:#555,color:#111
    classDef nextStyle fill:#a6d2fa,stroke:#555,color:#111

    class tools toolsStyle
    class hooks hooksStyle
    class inputs inputsStyle
    class skills skillsStyle
    class command commandStyle
    class invoke,execute actionStyle
    class output outputStyle
    class review reviewStyle
    class next nextStyle
    style module fill:#e8f4f8,stroke:#2196ff
    style runtime fill:#fff9e3,stroke:#ff9800
```

This design pattern keeps the various concerns separated and modular.  Meaning...we can build lots of these little agents by just changing aspects of the design.  


https://github.com/RDEWAI/Redefining-DataEngineering-With-AI/tree/main/chapter-3

* first describe what the folder structure is for the rest of this repo.  this can be mermaid
* page 77