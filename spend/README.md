# How to Control Spend?

To affect organizational transformation (_becoming Frontier_), In the model I advocate (the right side):

![](../img/progression.png)

* we give the _conversational AI tooling_ (cowork or any kind of conversational AI + self-service data) to everyone and monitor spend to find the true _pockets of innovators_.  
* the assumption is we need to **tightly** monitor budgets.  Cowork "credits" are not cheap like token costs.  They have a baked-in _convenience fee_.  Think of it as "token cost PLUS".  

[Scaling AI without Scaling Costs](https://marketingassets.microsoft.com/adobe/assets/urn:aaid:aem:5d3ad527-11a7-4c8a-a95c-0b37adcbbb4b/original/as/Analyst-Report-Scaling-AI-Without-Scaling-Costs.pdf) is a good read.  Some stats (if you believe them):
* only 17% of orgs build financial models to project how costs scale in production
* yet 78% prioritize cost efficiency when selecting an LLM model.  
* 86% expect financial impact within 6-24 months.  

To me, this means you treat the AI CoE as a _continuous business discipline_.  Said differently, we want to give folks the tools, but we need to be smart about the costs.  

## How?  

1. **Predict and track costs.**  Given the _convenience fee_, when it appears as though we've found an excellent AI use case that is meeting the financial targets above...we know we need to immediately think about removing the _convenience fee_ with cowork skills.  How?  [I outlined the process here](../foundry-hosted/README.md).  It's really easy to do in most cases.  
2. **Performance Optimization**:  This will likely become it's own discipline soon, much like we paid for SQL Server performance engineers.  What might this look like?  
    * for classification tasks, are we using Jev or a cheap non-frontier model?  
    * Token optimization...are we reprocessing the same instructions on every turn?  Think of this like a SQL Server Performance Engineer thinks about indexing...am I processing more data than I need to?  
    * Can work be batched and run off-hours?  Most vendors offer substantial discounts.  
3. **Continous Improvement**:  nobody knows just how an agent/solution will be used until it's in production and we can monitor its patterns.  Just like SQL Server Perf Engineers look at running metrics to figure out what indexes need tweaking, we should be doing this with AI solutions.  Bonus points if the AI can do _recursive self-improvement_.  And Foundry Hosted Agents do this automatically.  

![alt text](image.png)

We call this "inner loop/outer loop" optimization:  

![alt text](image-1.png)

...and Foundry agents (using the SDK) can usually figure this out and provide you with optimizations.  Just ask.  

* Use model routing in Foundry
* implement Microsoft IQ to improve relevance and reduce costs.  

4. **Implement Consistent Agent Observability**

Again, we do this in the Foundry Agent SDK

![alt text](image-2.png)

Here's a screenshot of evaluating your solution using different models, ensuring you don't lose accuracy:  

![alt text](image-3.png)

## Measure "ROI"

Every org will do this differently.  The metric I like to use is `Capacity`.  If an AI solution provides x hours of mundane labor saved, that's great.  But somehow I need to REALLY measure what the user is doing with the spare capacity.  

Said differently, in a Professional Services or Manufacturing company, the _KPI that matters_ is usually `utilization rate` (the inverse of spare capacity).  With an AI solution, if I'm gaining spare capacity, can I therefore increase my utilization rate elsewhere?  Because, this is what really matters.  

> Last Note, remember that ROI is a _lagging indicator_.  You'll likely want to measure and capture value sooner.  

## Does Microsoft provide tools to help with Spend Management and ROI?

Yes.  This is all kinda new as of this writing so I'm not exactly sure what is enabled by default.  Agent 365 Business Analytics provides much of what you'll need:  

![alt text](image-4.png)

The above screenshot if from an internal test tenant but we can see, for instance, copilotusage by group.  

![alt text](image-5.png)

The above shows you metrics by Use Case.  

I don't know too much about these screens other than _they are a thing_.  My suggestion is to get familiar with them.  