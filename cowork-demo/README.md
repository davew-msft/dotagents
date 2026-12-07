
## Cowork Demo

This should work in Claude (code/cowork) as well as [Microsoft Cowork](https://copilot.cloud.microsoft/), which is what I used for this page.  It's not meant to be a complete solution, it's not meant to solve a complete business problem either ... it is meant to show the value of _conversational AI_.  The complete solution is left as an exercise to the reader.  

## Business Person Persona

Assume you are a business person that needs to process POs that arrive from your customer.  PO processing is a cumbersome process at any company and AI can assist.  Instead of a business user creating a verbose _Requirements Document_ which gets handed off to a software developer, a business user can merely "do as much as they can" to automate this with AI.  They can then either share this solution with their team or they have a really good start and can get a software developer to help them build the remaining procedure.  The CoE governance team would be able to see this user is spending money on cowork credits and can assist them to make the process better.  

That is the progression...

![](../img/progression2.png)

I'll give you screenshots of what this looks like on my machine so you can get a feel for what a typical user will experience.  

Prompt:
```text
A PO just came in, see attached. I gotta parse this thing and extract the fields so I can connect to our SAP system and either create a new PO or update it, if it exists. I gotta do this a lot. I'm hoping you can help, but I really don't know how to get started.  Some dude at Microsoft told me cowork is the way to do this.  
```
Here is the output, with some really cool stuff highlighted.  Remember, the output is _probabilistic_, YMMV:

![alt text](image.png)



![alt text](image-1.png)

Clearly cowork can read and understand a PO.  

This is interesting.  It says that it can't access SAP...well come back to that in a bit:  

![alt text](image-2.png)

![alt text](image-3.png)

![alt text](image-4.png)

![alt text](image-5.png)

This has given the user a lot to think about.  

One of the tricks to tell users is "take things one step at a time and don't try to boil the ocean".  Let's do that next.  

Prompt:  

```text
You've given me a lot to think about.  Right now I have a spreadsheet that I fill out that I then use with the SAP import tool which handles most of the SAP input.  Could you help me merge this information into that spreadsheet?  

This would be a really good start.  

```
[Here is the template to attach](SAP-PO-Upload-Template.xlsx)

Output:

![alt text](image-6.png)

![](image-7.png)

![alt text](image-8.png)

The above is a key insight.  Cowork is telling you basically that it can create a "skill" that can be called in the future.  That's exactly what we want.  

But here's another helpful tip first...

Prompt:

```text
it sounds like you want to make a skill for me.  

Before we do that, these POs come in through my email.  And they are mixed in with my other emails.  They are usually labeled "PO", "Purchase Order", or something similar and they will always be from email domains outside of my domain.  The POs may come in ANY format, including scan files, Excel POs, sometimes just text in the email.  Can you hendle this kind of ambiguity?  Can you also connect to my email and automatically generate the excel template?  I'm not really sure what is the best way to do this.  Give me 5 different ideas on how to accomplish this?

```

Another important tip/trick:  _think a metalayer higher_.  Always ask the AI for 5 ways to make this process better.  It knows it's capabilities far better than you do.  Furthermore, it knows how _to think_ and may uncover other ways to accomplish the task you haven't thought of.  

![alt text](image-9.png)

![alt text](image-10.png)

![alt text](image-11.png)

This is mind-blowing.  

Prompt:  

```text
Let's do your recommendation and build a manual skill I can call for now.  Can you build the skill file for me?  

```

You'll generally see something like this:  

![alt text](image-12.png)

In mscowork the skills are saved to OneDrive/Documents/Skills:

![alt text](image-13.png)

Here you can see I have a few different skills that I call, each with a different syntax depending on how they were written.  

I uploaded the generated skill folder so you can see what a skill looks like.  See [SKILL/po-intake](./SKILLS/po-intake/SKILL.md).  That is a skill file.  If you want to modify it or continue to build out the skill later simply prompt it like this:  

```text
I want to modify the po-intake skill...can you help me?
```

You can also share this skill with your teammates.  Simply zip up the folder and send it to them.  Then they simple attach the folder to a cowork prompt and say something like this:  

```text
A cowork sent me this skill.  Can you describe it to me?  Can we customize my copy of this for my workstyle?  And then, can you install it?  Also, give me some ideas how me and my coworker can collaborate on this skill together while respecting each other's workstyle but without having to zip and email the skill files to each other.  
```