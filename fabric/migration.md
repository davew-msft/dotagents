# Migrate Legacy Tools to Fabric Conversationally

>What to think about when using an AI Agent to migrate existing tooling to Fabric.  This works whether you are migrating stored procedures to Spark Notebooks, legacy ETL programs to Fabric, Synapse to Fabric, etc.  This is not exhaustive, but will help you think through how to structure these projects

AI skills can turn code migration into a repeatable workflow, helping data teams migrate platforms and languages faster while keeping engineers in control.

Traditionally engineers have treated _migrations_ as a collection of discrete tasks:
* translating code
* adapting db access
* replacing APIs
* updating configs
* building new infra

This creates _dependency hell_ and IMO is the reason migrations always take far longer than originally scoped.  AI can shrink the timelines, but only when teams _think a metalayer higher_ and treat the migration as a controlled engineering process.  
* define AI skills for repeatable tasks
* ground them in the source and target platform rules.  
  * usually the source target rules are poorly documented or no one remains from when the system was built decades ago.  AI can be used to _discover_ the rules
* use the AI to help with validation, testing, and review



## Think in Stages

The naive approach is to ask the AI to _migrate this application_.  A better approach is to have a team of agents/skills that handle very specific tasks like converting ETL code, mapping API endpoints, generating IaC scripts.  

For example, a database migration skill might take a source repository, a target database standard, and a set of schema definitions. It could produce converted repository code, a list of unsupported query patterns, and tests for behavior that needs confirmation.  If the source system's documentation doesn't exist, a skill can be created to infer what the documentation _might_ be based on the observed patterns.  

Think of each of the above as _stages_ in the migration and each stage will have artifacts that the next stage can interrogate.  When failures occur we can go back to the previous stage and generate better outputs that will help the migration go smooth the next time.  

>Resist the urge to hand-modify the AI outputs/artifacts of a previous stage to get the next stage to run better.  While this will work, it is re-injecting manual processes into a process that will function better if fully-automated.  

## Befor you begin...

having the AI generate code, have the AI generate an Inventory and Dependency Map.  

Identify services, entry points, database connections, API dependencies, configuration files, deployment resources, and tests. The inventory gives the AI a bounded view of what must change.  If any of these don't exist, ask the AI to infer them.  

## Build a Migration Map

...which should include the steps in the migration (so engineers can verify it), ownership, criticality, and high-risk items.  Have the AI put together a project plan

## Behavior Checking

Different databases can vary in transaction semantics, data types, indexing behavior, generated identifiers, locking, and query planning. An AI skill can translate known patterns, but the team must preserve application behavior.  Even simple things like `MERGE` statement behavior can vary widely between DBMSs.  Even declared DRI in modern MPPs are usually assumed to be `WITH NOCHECK` (meaning they are not enforced).  This matters a lot.  There are sooo many different behaviors and we can't document all of them.  Asking the AI to think through behavior changes is a good first step.  A better approach is to perform many migration cycle and learn the behavior patterns that will need to be modified and ensure the AI knows these things by modifying the skills.  Minimally, **document all assumptions**.  

## Work is only DONE when it's documented

### Measure Progress by Verified Work
An AI-assisted migration reduction from months to weeks is valuable only if the migrated system preserves required behavior. Track progress using evidence such as:

* Components inventoried and mapped
* Contract and regression tests passing
* Data comparisons completed
* Infrastructure plans reviewed
* Unmapped source behavior resolved
* Deployment and rollback procedures rehearsed

The number of files generated or lines converted is not a reliable measure of migration completion. _A component is migrated when its behavior, security controls, data handling, and operational needs have been verified in the target environment._

## Final Thoughts:  _Continuous Improvement_

### Keep the engineer _in the loop_

AI skills can reduce repetitive work and apply migration rules consistently. They can translate common patterns, create first drafts of Terraform, surface compatibility gaps, and generate tests. Engineers still need to decide how ambiguous behavior should map, review security-sensitive changes, and approve deployment plans.

### Incremental Improvement

The most effective migration workflow is incremental. Move one bounded service or capability, validate it, learn from the gaps, then refine the skills before applying them to the next component. That creates a feedback loop: each reviewed migration improves the instructions, examples, and checks used by later migrations.

AI does not remove the complexity of platform migration. It helps organize that complexity into smaller, repeatable steps. With narrow skills, reliable context, automated verification, and human review, teams can move faster while keeping the resulting system understandable and supportable.

