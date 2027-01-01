# dotagents

A collection of useful scripts/tips/tricks for AI-assisted coding using the _cowork skills_ model.  Roughly, I call this _conversational AI_.  

**Start here:**  skip to [How this repo is broken down](#how-this-repo-is-broken-down) and begin with _Foundational Concepts_ -- see a demo first, then work your way right.  Everything below is the _why_.  

> This is merely a collection useful things I've discovered.  Listen, all this stuff is relatively new and everyone is learning.  I have no idea if things in this repo will even work in a year -- or are even the BEST way to solve these things.  

> Don't get frustrated if you can't follow along when you build this stuff yourself.  **It's highly likely that my ideas are wrong anyway.**  We are all on a journey.  _Crawl, walk, run_.  Build some of these things yourself and figure out what works for YOU and your team.  Don't let perfection be the enemy of _good enuff_.  

## What is _conversational AI_?  

Tools like mscowork, Claude (Cowork/Code), and github copilot/vscode are really _conversational AI_.  What does that mean?  

1. These tools and the thought processes work REGARDLESS of the business problem/use case and the _persona_ (developer, business user, data scientist, analyst).  If everyone uses the same thought processes and conversational AI, then a solution can scale from personal productivity all the way to enterprise agent.
2. _Conversational AI_ tools are not cheap.  I call this _The Tax_ or _The Convenience Premium_.  Raw LLM calls consume tokens, but _cowork-style_ calls generally incur _credits_ which are more expensive than raw tokens.  You are paying for the convenience of a business user (or anyone) being able to build a solution QUICKLY without getting the AI CoE team or a developer involved.  This encourages experimentation and _Lean Management-style_ principles such as continuous learning, continuous improvement, and fail-fast.  However, this now means governance is more important than ever.    

> Given 1 and 2 \, this means that a business user can build as much as they can in the tool of their choice and then scale it later.  This is the fundamental change with _conversational AI_ vs previous attempts at Enterprise Adoption of AI.  Forward-thinking companies can deploy these (ahem) expensive tools and, with a modicum of training and direction (which is this point of this repo) and some governance, can really transform their organization quickly.  [I wrote a LI article](https://www.linkedin.com/pulse/better-ways-scale-ai-your-company-dave-wentzel-gpvbc/) on this "progression".  Think of it roughly this way:  

![alt text](./img/progression.png)
>...or maybe this way...
![alt text](./img/progression2.png)

## How this repo is broken down

I have this repo broken down into sections that roughly map to a journey that an organization/persona can use to learn about conversational AI.  

```mermaid
flowchart TB
    subgraph journey["<b>The Journey</b>"]
        direction TB
        subgraph journeyStages[" "]
            direction LR
            subgraph foundational["<b>Personal Productivity /<br/>Foundational Concepts</b>"]
                direction TB
                whatSkills["What are &quot;Skills&quot;"]
                demo["Cowork Conversational AI Demo"]
                prompts["Helpful Prompt Tips/Tricks"]
                skills["Useful Skills"]
                cda["Conversational Data Analytics<br/>(Vibe Analytics)"]
                whatSkills ~~~ demo ~~~ prompts ~~~ skills ~~~ cda
            end
            subgraph team["<b>Scaling Personal Productivity<br/>to the Team</b>"]
                direction TB
                teammate["Build a 'Teammate' Agent"]
            end
            subgraph enterprise["<b>Scaling to the<br/>Enterprise</b>"]
                direction TB
                foundry["Migrating a Cowork Skill to<br/>a Foundry Hosted Agent"]
            end
            foundational --> team --> enterprise
        end

        subgraph governanceLane["<b>Governance</b>"]
            direction LR
            %% Invisible columns preserve the full-width lane and horizontal layout.
            subgraph govLeftColumn[" "]
                usagePolicy["How to Build an AI Usage Policy<br/>for Your Company"]
            end
            subgraph govCenterColumn[" "]
                spend["Monitoring and Controlling Spend"]
            end
            subgraph govRightColumn[" "]
                governanceAgent["Build a CoE 'Governance' Agent<br/>"]
            end
            govLeftColumn ~~~ govCenterColumn ~~~ govRightColumn
        end
        journeyStages ~~~ governanceLane
    end

    %% TODO: replace each "#" with the real link to that section/doc
    click whatSkills href "https://github.com/davew-msft/dotagents/blob/main/what-are-skills/README.md" "What are Skills"
    click demo href "https://github.com/davew-msft/dotagents/blob/main/cowork-demo/README.md" "Cowork Conversational AI Demo"
    click prompts href "https://github.com/davew-msft/dotagents/blob/main/tips-tricks/README.md" "Prompts"
    click skills href "https://github.com/davew-msft/dotagents/blob/main/skills-list/README.md" "Skills"
    click cda href "https://github.com/davew-msft/vibe-analytics" "Conversational Data Analytics" _blank
    click teammate href "#" "Build a Teammate Agent"
    click foundry href "https://github.com/davew-msft/dotagents/blob/main/foundry-hosted/README.md" "Migrating a Cowork skill to a Foundry Hosted Agent"
    click usagePolicy href "https://github.com/davew-msft/dotagents/blob/main/skills-list/ai-policy.md" "How to Build an AI Usage Policy for Your Company"
    click spend href "https://github.com/davew-msft/dotagents/blob/main/spend/README.md" "Monitoring and Controlling Spend"
    click governanceAgent href "https://github.com/davew-msft/dotagents/blob/main/governance-agent/README.md" "Build a CoE Governance Agent"

    classDef stage fill:#fff8e1,stroke:#e65100,stroke-width:2px,color:#111
    classDef enterpriseItem fill:#f5f0fb,stroke:#5e35b1,stroke-width:2px,color:#111
    classDef item fill:#e8f4f8,stroke:#2196ff,stroke-width:2px,color:#111
    class teammate stage
    class foundry enterpriseItem
    class whatSkills,demo,prompts,skills,cda,usagePolicy,spend,governanceAgent item
    style governanceLane fill:#ffdb00,stroke:#555,stroke-width:2px,color:#111
    style govLeftColumn fill:transparent,stroke:transparent
    style govCenterColumn fill:transparent,stroke:transparent
    style govRightColumn fill:transparent,stroke:transparent
    style journey fill:#fafafa,stroke:#999,color:#111
    style journeyStages fill:transparent,stroke:transparent
    style foundational fill:#e8f4f8,stroke:#2196ff,color:#111
    style team fill:#ffe0b2,stroke:#e65100,stroke-width:2px,color:#111
    style enterprise fill:#e1d5f0,stroke:#5e35b1,stroke-width:2px,color:#111
    linkStyle 3,4 stroke:#333,stroke-width:2px
```

_Just in case the links in the mermaid chart don't render..._  

* Personal Productivity & Foundational Concepts
  * [What are "Skills"](./what-are-skills/README.md)
  * [Cowork Conversational AI Demo](./cowork-demo/README.md)
  * [Getting vscode/ghcp setup for you](./tips-tricks/ghcp-setup.md)
  * [Helpful Prompt Tips & Tricks](./tips-tricks/README.md) 
  * [Useful Skills](./skills-list/README.md):  skills, etc that I find really interesting
  * [Conversational Data Analytics (Vibe Analytics)](https://github.com/davew-msft/vibe-analytics)
* Scaling Personal Productivity to the Team
  * [Build a "Teammate" Agent]()
* Scaling to the Enterprise
  * [Migrating a cowork skill to a Foundry Hosted Agent](./foundry-hosted/README.md)
* Governance
  * [How to Build an AI Usage Policy for Your Company](./skills-list/ai-policy.md) that follows the best practices of this repo
  * [How Do We Control Spend using this CoE model you advocate?](./spend/README.md)
  * [Build a CoE "Governance" Agent](./governance-agent/README.md) that follows the best practices of this repo.  

## Other Topics


* [Fabric:  Skills, tips/tricks, etc](./fabric/README.md)
  * things that are useful for folks using Fabric
  * [Fabric Apps (Rayfin) Information](./fabric-apps/README.md)
  * "[Can I migrate x to Fabric with Conversational AI?](./fabric/migration.md)"
* [Building Claudia](./claudia/README.md)
  * my overall AI assistant
  * this gives the general framework to build any _AI assistant_.  

-------------
