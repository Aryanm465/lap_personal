# LAP — TAT Reduction: Field Observations & Problem Analysis
**Prepared by:** Aryan Mahure, Product Manager — LAP  
**Date:** June 2026  
**For:** CPO + Director of Product  
**Purpose:** Problem-first analysis of what is causing TAT inflation across the LAP funnel, grounded in field observation. Tentative AI intervention directions included.

---

## The Headline

LAP loan processing takes 30–60 days end to end. The largest single contributor to that TAT is not the underwriting itself — it is the **query loop**: 2–3 rounds of back-and-forth between Credit and Sales, each consuming 4–6 elapsed days on what is at most 1 day of actual work. That loop alone accounts for an estimated **10–20 days** of avoidable delay in a typical case.

The root cause of that loop is upstream: **bad data enters at the sales stage** because Sales Executives don't know what Credit needs and are incentivised to move fast, not accurately. Fix the data quality at login, and the query volume drops. Fix the query mechanics, and the cases that do generate queries resolve faster. These two moves together are the highest-leverage TAT reduction available — everything else is secondary.

Vendor TAT (Legal and Technical reports, each taking 7–14 days) is the second major contributor, and it is the hardest to compress because it involves external parties and physical site visits. The document upload and checker chain (Stages 8–11) adds another 5–10 days and is a strong candidate for automation.

---

## What I Observed on the Ground
*Delhi branch visit — interactions with Sales SM, CPA, Branch Credit Manager*

**1. The Credit Manager was doing live document archaeology during the PD.**
During the Personal Discussion with a customer, the CM had to open an Excel sheet, then multiple documents in sequence, before asking each question. There is no single view that brings together the technical analysis, legal findings, and banking summary. The sharpness of the PD — which directly determines underwriting quality — depends entirely on the CM's ability to hold scattered information in their head in real time.

**2. Resolved queries were sitting idle because no one picked them up.**
A Sales Executive described having to call the CM multiple times after already submitting the response to a raised query. The query was resolved. The CM's attention had moved on. The case didn't move until someone chased — personally. This is the mechanics of how a 1-day resolution becomes a 4–6 day elapsed wait.

**3. A valuation dispute triggered a physical dealer visit — when InCred likely already had the answer.**
The customer-stated property value didn't match the Technical Report. The SE and CM physically visited a nearby property dealer to get local comparables. That number also mismatched. They raised a query to challenge the Technical Report, adding a full day to the case. InCred holds historical valuation data across a large number of properties. That data was not available to the CM at that moment.

**4. No one could see who owned a query or when it was due.**
Neither Sales nor Credit had a display of query ownership or deadline. The only way to know who was holding the ball was to ask around. The only way to move a stuck query was to chase personally. Escalation — by a manager who might have moved it faster — was not possible because there was nothing to escalate to.

**5. The Credit Manager's own assessment: most bad input comes from Sales.**
Unprompted, the CM said that the majority of query-causing problems originate at the sales stage — not because Sales withholds effort, but because they don't know what Credit needs and their incentive is speed to login, not accuracy of submission.

---

## Full Problem Inventory

*Covers the full funnel: pre-LOS (mobile app) through post-disbursement. Prioritised by TAT impact.*

---

### CRITICAL — Direct, multi-day TAT impact. Affects most cases.

| # | Problem | Stage / Role | TAT Consequence |
|---|---------|-------------|-----------------|
| C1 | Sales Executives don't know what Credit needs at the point of data capture. No in-context guidance, no completeness standard visible at login. Incentive rewards speed-to-login, not accuracy. | Pre-LOS + Stage 0 / SE, SM | Manufactures 2–3 query cycles downstream. Root cause of 10–20 days avoidable TAT. |
| C2 | Query loops have no SLA. Neither party has a defined response window. Each side works the query on their own schedule. | Stage 2A ↔ Sales query module | 4–6 days per query cycle vs. 1 day of actual work. |
| C3 | Resolved queries don't auto-surface to the Credit Manager. CM has to be chased manually to act on a query the other side has already closed. | Query module / Credit Manager | Even after resolution, cases sit idle until someone follows up. Extends each query cycle. |
| C4 | No query ownership visibility. No name attached, no deadline displayed. Neither Sales nor managers can see who holds the ball. Escalation is not possible. | Query module / All roles | Chasing is the only available substitute for accountability. Compounds C2 and C3. |
| C5 | Legal Report (Stage 3B) is vendor-managed with no internal visibility into progress. Delays are discovered when the BCM checks — not when they happen. | Stage 3B / Legal Vendor | 7–14 days, external vendor. No early warning system. |
| C6 | Technical Report (Stage 3C) requires a physical site visit by an external vendor. Delays are opaque to the internal team. | Stage 3C / Technical Vendor | 7–14 days, external vendor. Blocks Final Sanction at Stage 4. |

---

### HIGH — Meaningful TAT contribution. Affects a significant share of cases.

| # | Problem | Stage / Role | TAT Consequence |
|---|---------|-------------|-----------------|
| H1 | Property documents at pre-LOS Stage 13 have no automated validation. Any file can be uploaded. Wrong or irrelevant documents pass through 18 mobile stages and BM approval before surfacing as a problem at Legal or Technical review. | Pre-LOS Stage 13 / SE | Feeds document-level queries weeks into the process. |
| H2 | Legal and Technical vendors have no in-system mechanism to flag adverse findings. Their only action is "Complete Stage." Adverse findings (bad title, low valuation) travel via phone/email with no automatic system alert. | Stages 3B, 3C / Vendors | Critical information — title encumbrances, valuation mismatches — arrives via the least reliable channel. BCM may miss it. |
| H3 | Valuation disputes require a physical property dealer visit to triangulate area rates. InCred's own historical valuation data is not surfaced to the CM at the point of discrepancy. | Stage 3C review, Stage 2A / BCM, SM | Physical detour + query to challenge report = 1–2 additional days per dispute. Avoidable. |
| H4 | No unified case summary for the Credit Manager at the moment of Personal Discussion. CM navigates 10+ tabs across the LOS to hold the case in their head. Confirmed as unsolved in the new LOS build. | Stage 2A / BCM | Weaker PD questioning → weaker underwriting. Also slows PD duration per case. |
| H5 | The Sales Rate & Insurance Checker (Stage 6A) has up to 3 sequential human queues for deviation cases: SH → ZSM → BH. Each escalation is a fresh, unpredictable wait. | Stage 6A / Sales Checker Hierarchy | Deviation cases wait in 3 sequential queues. Duration of each is invisible in stage-level TAT data. |
| H6 | Stage 7 (First Tranche Details) is hard-gated on both Pre-RCU (3A) AND Legal Report (3B) being complete. Even if Final Sanction is issued, tranche details cannot be set until both parallel tracks close. | Stage 7 / BCM | If Legal or RCU is delayed, the entire downstream document upload chain waits — regardless of credit readiness. |
| H7 | Manual document checking is repeated across 8–10 checker stages (Stage 1, 3A, 9A, 9B, 10, 11, OTC and PDD checker stages). Every checker independently re-verifies: is this the right document? Is it complete? Is it legible? | Stages 1, 9A, 9B, 10, 11 + post-disbursal / All checker roles | Reviewer time consumed on mechanical judgment at every stage. Cumulative velocity drag across the full flow. |
| H8 | BCM (Branch Credit Manager) is the responsible role across 8 distinct stages: underwriting, document uploads, tranche management, physical file dispatch, and post-disbursement documents. Workflow assumes infinite BCM availability. | Stages 2A, 6B, 7, 8B, OTC1B, T1, P1, POD1B / BCM | A BCM capacity constraint doesn't delay one stage — it delays multiple parallel tracks simultaneously. |
| H9 | The customer has no visibility into the status of their application at any point in the 30–60 day journey. They only know what the SE tells them, who may themselves not know. | End-to-end / Customer | Silence is indistinguishable from "something went wrong." Drives customer anxiety, repeat calls to SE, and dropout consideration in a product where trust is the core currency. |
| H10 | CERSAI registration (mandatory property charge) is a manual process with a 30-day regulatory deadline post-disbursement. Delays create SARFAESI enforcement risk. | Stage C / Daily Receipts | Compliance risk. No automated trigger or progress tracking. |

---

### MEDIUM — Real friction. Lower frequency or lower individual TAT impact.

| # | Problem | Stage / Role | TAT Consequence |
|---|---------|-------------|-----------------|
| M1 | The Sales Branch Manager's pre-LOS approval queue is invisible to LOS TAT metrics. Wait between mobile app submission and LOS Stage 0 appearance is unmeasured. | Pre-LOS → Stage 0 / BM | TAT improvement initiatives based on LOS data are working on an incomplete picture. |
| M2 | Mobile number entered at pre-LOS Stage 2 is permanently locked after CIBIL pull. A data entry error forces a completely fresh application, wasting the CIBIL pull and creating a ghost application in the pipeline. | Pre-LOS Stage 2–3 / SE | Low frequency, high cost per occurrence. No recovery path. |
| M3 | Bank statement collection at pre-LOS Stage 10 degrades progressively: Account Aggregator → Manual Upload → Manual Entry. Each fallback produces lower-quality financial data, increasing the likelihood of credit queries downstream. | Pre-LOS Stage 10 / SE | Data quality degradation that surfaces as queries at Stage 2A. |
| M4 | RM availability is mandatory for the co-visit at pre-LOS Stage 17. RM unavailability blocks the entire application until rescheduled. | Pre-LOS Stage 17 / SE + RM | Scheduling-dependent bottleneck. Delays entire pre-LOS submission. |
| M5 | The Financial Sanction loop (Stage 4 → 2A) creates a situation where InCred has commercially committed via the Sanction Letter before the Technical Report confirms the property valuation. If Technical comes back lower, the sanctioned amount needs revision — after the customer has already used the letter with suppliers. | Stage 4 → 2A / Credit Checker, BCM | Rework risk and customer expectation management cost when valuation doesn't support sanctioned amount. |
| M6 | Stage 10 (Branch Ops) can send back to "Multiple" unspecified stages. The send-back path is informal — no defined target in the system. Escalations at Branch Ops level likely go off-system (calls, WhatsApp). | Stage 10 / Branch Ops Manager | Informal escalations are slower and untracked. Adds variable delay when Branch Ops finds issues. |
| M7 | Post-disbursement POD documents restart the entire 6-stage review track per batch (Sales upload → Credit upload → Credit check → RCU → Branch Ops → Central Ops). Documents that structurally arrive in batches (registered deeds, court clearances) trigger this repeatedly. | POD Track / All post-disbursal roles | 3 rounds of PDD collection = 18 stage-completions of ops work after disbursement. Invisible in pre-disbursement TAT metrics but real ops burden. |
| M8 | Physical file movement (P1 Credit → P2 Branch Ops → P3 Central Ops) is entirely offline. Chain of custody is untracked digitally. | Stages P1–P3 / BCM, Branch Ops, Central Ops | No digital record of where the physical file is at any point. Loss risk, delay risk, no visibility. |

---

## AI Interventions Worth Exploring

*Specific, realistic applications tied directly to the problems above. Not generic — each has a defined trigger, input, and TAT benefit.*

---

**AI 1 — Submission Completeness Scoring (addresses C1)**
At Stage 0 or pre-LOS Stage 18 (before BM approval), an AI model scores the incoming application on likelihood of generating a credit query — based on patterns from historical submissions. Surfaces specific flags: "FOIR appears high based on stated income," "property document type not matching property type selected," "bank statement coverage insufficient." SE and SM can address before submission rather than having Credit raise it as a query 2 weeks later.

*TAT benefit: Reduces query volume at source. Even a 30–40% reduction in C-type queries eliminates 3–8 days of TAT per case.*

---

**AI 2 — Automated Document Classification and Validation at Login (addresses C1, H1, H7)**
IDP (Intelligent Document Processing) at Stage 1 (Login Acceptance). For every uploaded document: classify the document type automatically, check if it matches what was requested, assess completeness and legibility. Flag exceptions for human review. Routine documents — the majority — pass without reviewer time. Reviewers see only what actually needs attention.

Applied at Stage 1, this prevents incorrect or incomplete documents from entering the 38-stage LOS workflow and being re-checked at Stages 9A, 9B, 10, 11, and all post-disbursement checker stages.

*TAT benefit: Catches document issues at entry rather than at Stage 9A or Stage 10. Reduces checker time across 8–10 downstream stages.*

---

**AI 3 — AI-Assisted Property Valuation Triangulation (addresses H3, C6 partially)**
At the point of valuation discrepancy — when the customer-stated value or the Technical Report doesn't match expectations — surface InCred's internal historical valuation data for comparable properties in that area. Gives the CM an evidence-based reference rate without a physical dealer visit. The decision to challenge the Technical Report stays with the CM; the evidence is instant.

Separately: when the Technical Report is uploaded at Stage 3C, AI extracts the reported valuation and compares it to historical area data, flagging significant discrepancies to the BCM automatically.

*TAT benefit: Eliminates the physical dealer visit and reduces the valuation dispute query cycle. Saves 1–2 days per dispute. Also gives CM an internal triangulation reference before the Technical Report even arrives, reducing the window of uncertainty.*

---

**AI 4 — Legal Report Adverse Finding Extraction (addresses H2)**
When the Legal Vendor uploads the report at Stage 3B, AI parses the report and extracts adverse signals: encumbrances, pending litigation, disputed ownership, missing links in the title chain. Surfaces these as in-system flags on the case — giving the vendor an AI-mediated way to signal issues without needing a "Reject" button that doesn't exist in the current system.

*TAT benefit: Adverse legal findings surface immediately as system events, not as email attachments that may sit unread. Reduces the risk of a case proceeding past Stage 4 with an unactioned legal problem.*

---

**AI 5 — Query Prediction and Pre-emption (addresses C1, C2)**
Before a Credit Manager raises a query, an AI layer predicts — based on the current application data — which elements are likely to trigger queries, ranked by probability. This can be surfaced in two ways: (a) to the SM at Stage 0 before submission, so they can fix it proactively; (b) to the CPA at Stage 1 during Login Acceptance, so they can flag it before passing to Stage 2A. Reduces the number of queries Credit has to raise in the first place.

*TAT benefit: Fewer queries raised = fewer query cycles = direct TAT reduction at the largest single lever.*

---

**AI 6 — Consolidated Case Summary for PD (addresses H4)**
Before the Credit Manager conducts the Personal Discussion, an AI-generated brief consolidates: property details and valuation, legal report status and key findings, CIBIL summary, banking analysis (income, FOIR, LTV), and any open queries or flags. One view. No tab-switching. CM walks into the PD with the full picture.

*TAT benefit: Faster PD, sharper questioning, fewer follow-up queries post-PD. Also a credit quality intervention — stronger underwriting at the most important decision moment.*

---

**AI 7 — Intelligent Query Routing and SLA Engine (addresses C2, C3, C4)**
When a query is raised, AI: (a) classifies the query type, (b) auto-assigns ownership to the right person based on query type and role, (c) sets a context-appropriate SLA, (d) monitors for breach and auto-escalates to the manager, (e) auto-surfaces resolved queries to the CM's queue as a priority action. Not a notification system — an active routing and accountability engine.

*TAT benefit: Transforms query resolution from 4–6 days to a managed, SLA-bound process. Addresses the largest single TAT driver.*

---

## What I Think We Should Focus On First

The query loop is the highest-leverage TAT intervention available — but solving it sustainably requires going one step upstream. **The correct sequence:**

1. **Fix what enters at login** (C1) — reduce the garbage that generates queries in the first place. AI-assisted completeness scoring and document validation at Stage 0/Stage 1 are the tools here. This is where the volume problem lives.

2. **Make remaining queries accountable** (C2, C3, C4) — SLA, ownership visibility, and auto-surface on resolution. Once query volume drops, the mechanics of the remaining queries need to be tight.

These two moves together address 10–20 days of the most avoidable TAT in the funnel. Everything else — vendor TAT, checker automation, case summary — is high value but secondary to this core loop.

The first session should be: what does "good" look like from Credit's lens at login, and how do we surface that to Sales at the point of data capture?

---

*Problem-first document. Solutioning to follow once problems are agreed.*
