## When to Scale from a Cowork Skill to a Foundry Hosted Agent

I mentioned this elsewhere in this repo...**at some point a cowork skill becomes expensive to run repeatedly**.  When that happens there is a nifty trick using msfoundry that will allow you to RIP OUT the _cowork convenience fee_ and allow you to run the agent with cheaper LLM token charges.  

The below is not a step-by-step method to do this, rather an overview that you can use to do this yourself.  It should only take a few hours to convert a cowork skill to a foundry hosted agent.  

## What is Foundry?  

Foundry is where a software developer works with models and agents within the Azure ecosystem.  For the purposes of this use case, one of the key components of Foundry is the Foundry Agent Service...it hosts Foundry-based agents...which is what we will convert our _cowork skills-based agent_ to.  

![alt text](image.png)

The other problems with a skills-based cowork agent is they aren't meant to be _enterprise_ by nature.  They are personal/team-based productivity.  

Enterprise agents are moving from “chat in a box” to long‑running, tool-using systems that execute real workflows across models, APIs, and enterprise systems. That shift breaks the assumptions of deterministic software and forces us to treat agents like production services: _they need isolation boundaries, identity, governed tool access, audit trails, and continuous quality measurement._  

This walks through the practical engineering problems teams hit when they try to ship an agent built in a local harness: the `harness-to-production wall.`

## The Foundry Agent Framework SDK

[The Microsoft Agent Framework](https://github.com/microsoft/agent-framework) is what we'll use to convert our skill to an enterprise agent.  

* [SDK Tutorial/Workshop](https://github.com/microsoft/aitour-concept-to-creation-ai-studio)
* [General Foundry Tutorials/Workshops](https://github.com/microsoft-foundry/ai-tutorials):  higher-level Foundry concepts

Once you have the SDK installed it's a simple one-liner to start a little _wizard_:  

![alt text](image-1.png)

Note:  I'm going to choose a `Skills Agent` since I already have a working skill that I want to convert.  

It asks you some questions about what you want to build...just make something up...it doesn't matter...

![alt text](image-2.png)

...because all we really want from the above is the scaffolding.  I told it I wanted a `code-review` skills-based agent.  

![alt text](image-3.png)

In the above screenshot I removed the template skills and replace them with my skills folder from cowork.  

![alt text](image-4.png)

The above screenshot shows that the "magic" to doing this is the cowork skill becomes a  `GitHubCopilotAgent`.  Remember:  ghcp agents _can be_ simple collections of skills, just like cowork.  That is the magic.  

The ancillary benefit is a ghcp agent will also give us a lot of "extras" that enterprises need, such as "agent loops".  More on that below.  

I need to spend some time as a software developer getting the agent to work.  This is the hardest part.  Every skills-based agent will need some tweaking especially if it has _human-in-the-loop_ features.  But this CAN BE DONE.  Once it's done, I do this:  

![alt text](image-5.png)

That command deploys your local agent to Foundry.  At that point Foundry does some checking to make sure it is wired up to WorkIQ, etc correctly.  

![alt text](image-6.png)

At this point the new agent is "searchable" in the Foundry Agent Catalog, which also provides a modicum of governance, versionability, and observability options.  

But it is not yet Published.  Let's do that.  

![alt text](image-7.png)

At that point, you are done.  The new agent is discoverable and I can use it from anywhere within the Microsoft ecosystem, which could be a teams agent, agent builder, or copilot studio.  

We can even take this a step further and "govern" it with the rest of our enterpriese agents using the M365 admin center.  

![alt text](image-8.png)

## Benefits of Foundry Hosted Agents

I mentioned a few above already.  But there's other cool stuff that you should know.  

In the old days a dev had to code a lot of stuff to get an agent to function correctly.  Especially `structured memory`…I need the memory to be smart, not just an ever-expanding context window.  I want that memory for lots of things (analytics).  That’s `Foundry Memory`.  This feature of Foundry Agents ALONE should save tons of money in token costs and developer cycles spent “figuring out memory”.  Get Frontier quality model behavior (without retraining) with a dirt cheap model. (Model Router)

Other goodness:  

![alt text](image-9.png)

In the old days, if you couldn’t get your GenAI solution to work for your domain/problem you MIGHT do fine-tuning (model loop).  This is obviated by instead doing Agent Loop.  The model still can’t learn, but now the Agent can!  Now there is a feedback loop between the agent and model VS just the human and model

![alt text](image-10.png)

This brings huge efficiency improvements and mindset shifts.  When you read WSJ articles that say “50% of google’s code is now written by AI”…that’s missing the point.  Lines of code only matter if you are a software engineer.  We are now Outcome Engineers!