# Tips and Tricks for Better Conversational AI

## Getting vscode/github copilot setup

Not every company will pay for you to leverage AI tools. 
* _Remember:  vscode is free and their is a "free tier" to github copilot.  Start there.  Claude (Code and Cowork) have similar options_
* Github copilot can leverage "azure-hosted" models.  This is MUCH CHEAPER than paying for ghcp which adds a _convenience premium_ to the raw token charges.  Using this _trick_ you can save some money if you are self-funding these initiatives.  
* [this has a pretty good overview](https://vibehub.microsoft.com/app/learning-labs-github-copilot-job-aid) of how to set this up.  

The other option is the [GitHub Copilot App](https://github.com/github/app/blob/main/README.md).  This is very popular and is kinda a cross between cowork and ghcp/vscode.  I don't use it personally, but others love it and is worth investigating.  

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

## Links

* [Microsoft's SQL Server Skills repo](https://github.com/microsoft/microsoft-sql/tree/main)
* [spec-kit](https://github.com/github/spec-kit):  I call this "vibe coding with guardrails".  It will help you build an application that isn't just AI Slop.  It puts rigor behind things like requirements gathering and unit testing.  It's really simple to use and setup.  I don't use it on every project but it is valuable to understand.  
* [Squad](https://github.com/bradygaster/squad):  I use this in tandem with spec-kit.  This allows you to build a "squad" of AI agents that work together.  For example:  your _squad_ could have a Business Analyst agent, a QA agent, and a documentation agent.  They "communicate" with each other in parallel to get tasks done faster.  