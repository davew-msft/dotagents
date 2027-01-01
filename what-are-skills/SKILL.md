---
name: crm-sync
description: Reconcile the state of a local OneDrive engagement folder against the corresponding CRM Production record. Reads the engagement folder (metadata, files present), pulls the CRM record's completion flags, shows a side-by-side diff, and offers to push flag flips so CRM mirrors actual progress. Use when user says "sync engagement to CRM", "check CRM sync for [customer]", "reconcile CRM state", "is CRM up to date", "what's behind in CRM", "flip the CRM flags for [customer]", or any reconciliation between an engagement folder and CRM. Do NOT use for one-off field updates (use the CRM skill directly), for generating closeout content (use engagement-closeout), or when no engagement folder exists yet (use engagement-initiator first).
cowork:
  category: productivity
  icon: ArrowSync
---

# CRM Sync

Bidirectional reconciliation between a local engagement folder and the matching CRM Production record. Keeps CRM completion flags honest by deriving them from the actual files that exist in the OneDrive engagement folder.

## Quick Start

```
"sync FDIC engagement to crm"
"check crm sync for Northwind"
"what's behind in crm for AdventureWorks"
```

## Inputs

- **Customer / engagement folder reference** (required). Folder name like `AdventureWorks-2026-Customer-Journey` or just `AdventureWorks`.
- The folder must contain `engagement_metadata.json` with a `crm_id` set. Without `crm_id`, ask the user for it or skip with a clear error.

## Workflow

### Step 1 — Resolve the engagement

1. Locate the folder in OneDrive under `/Engagements/` (use `GetDriveChildren` with the matching path).
2. Read `engagement_metadata.json` to extract `crm_id`, `customer`, `engagement_date`.
3. Resolve the CRM record via the `crm` skill, in this priority order:
   - **If `crm_id` is present**, look up by `crm_id` directly.
   - **If `crm_id` is missing**, use the "Resolve record ID from customer + date" workflow in the `crm` skill with `customer` and `engagement_date`. On a single match, backfill `crm_id` into `engagement_metadata.json` so future syncs skip the lookup.
   - **If still unresolved** (zero or multiple candidates), surface candidates via `AskUserQuestion` and let the user pick — never guess for a sync.
4. Capture `msevtmgt_eventid` for the rest of the workflow.

### Step 2 — Read both sides

**Local folder signals** (inspect filename patterns and metadata):

| Local signal | Source |
|---|---|
| qualification context present | `qualification_context_synthesized.md` OR `qualification_context_cehub.md` exists |
| tasks generated | `tasks.csv` OR `tasks_*.csv` exists |
| agenda built | `*agenda*.docx` OR `agenda_data.json` exists |
| closeout drafted | `closeout_summary_*.md` exists |
| industry recorded | `engagement_metadata.json` has `industry` |
| solution area recorded | `engagement_metadata.json` has `solution_area` |
| customer attendees logged | `engagement_metadata.json` has non-empty `customer_attendees_confirmed` |

**CRM completion flags** (fetch from `msevtmgt_events`):

| CRM flag | Type |
|---|---|
| `cet_qualificationnotesadded` | Boolean |
| `cet_callnotesadded` | Boolean |
| `cet_microsoftinternalcallmtcandaccountteam` | Boolean |
| `cet_agendaconfirmed` | Boolean |
| `cet_loadagenda` | Boolean |
| `cet_contentadded` | Boolean |
| `cet_solutionareasadded` | Boolean |
| `cet_industryadded` | Boolean |
| `cet_attendeelistcomplete` | Boolean |
| `cet_attendeesuploaded` | Boolean |
| `cet_attendeesconfirmed` | Boolean |
| `cet_debriefnextactionscomplete` | Boolean |
| `cet_engagementsummarywhiteboardshared` | Boolean |
| `cet_surveyshareduploaded` | Boolean |

### Step 3 — Build the diff

Map local signals to CRM flags and render a table:

| Signal | Local | CRM | Verdict |
|---|---|---|---|
| Qualification notes | ✓ present | ✗ false | **Behind** — propose flip to true |
| Agenda built | ✓ present | ✓ true | In sync |
| Closeout drafted | ✓ present | ✗ false | **Behind** — propose flip to true |
| Industry recorded | ✗ missing | ✓ true | Ahead in CEHub — no action |

Use `render_ui` for the table. "Behind" = local has it, CRM doesn't. "Ahead" = CRM has it, local doesn't (no action — the AE may have ticked it manually). "In sync" = match. "Both empty" = skip the row.

### Step 4 — Propose reconciliation

For each "Behind" row, offer to flip the CRM flag. Show the summary in one go ("3 flags would flip: A, B, C — proceed?"). Don't ask per-flag.

On approval, batch the writes in one `update_record` call:

```
update_record(
  orgName="CEHub Production",
  tableName="msevtmgt_events",
  recordId="<event guid>",
  data={
    "cet_qualificationnotesadded": true,
    "cet_debriefnextactionscomplete": true,
    "cet_callnotesadded": true
  }
)
```

### Step 5 — Verify

After the write, `fetch` the same fields back and confirm. Report:
- Flags flipped (with new values)
- `modifiedon` timestamp
- Any flags that didn't take (write succeeded but value unchanged → likely option-set or locked field, escalate to user)

## Rules

- **Never flip an "Ahead in CRM" flag back to false.** The AE may have ticked it for a reason this skill can't see.
- **Never write non-boolean fields** through this sync — narrative content goes through the `CRM` skill or `engagement-closeout`.
- **Always show the diff before writing.** No silent reconciliation, ever.
- **Skip if crm_id is missing** — ask the user for it or instruct them to add it to metadata.
- **One engagement at a time.** Bulk sync across multiple folders is out of scope; the diff review needs human attention per engagement.

## When NOT to Use

- One-off field updates → use the `crm` skill directly
- Generating closeout narrative → use `engagement-closeout` (it can chain into this skill afterward)
- Setting up a new engagement → use `engagement-initiator`
- Just listing what's in CRM → use the `crm` skill
