\# LAP (Loan Against Property) — End-to-End Workflow Knowledge File  
\> \*\*Purpose:\*\* This file is designed for AI agent consumption. It encodes the complete LAP origination-to-disbursement workflow at InCred Financial Services. It contains: (1) role/color legend, (2) natural language phase-by-phase context, (3) a structured JSON graph of all stages, edges, conditions, dependencies, and loops.

\---

\#\# HOW TO USE THIS FILE (Agent Instructions)

\- Each \*\*stage\*\* is a discrete unit of work assigned to a specific \*\*role\*\*.  
\- Stages connect via \*\*edges\*\* — sequential, conditional, or parallel.  
\- Some stages are \*\*gates\*\*: the flow cannot proceed until gate conditions are satisfied.  
\- Some stages run in \*\*parallel\*\* (triggered simultaneously, not blocking each other).  
\- Some stages \*\*loop\*\* until a completion criterion is met.  
\- \*\*Dependencies\*\* are cross-stage blockers — a stage in one track can block a stage in another track.  
\- When reasoning about "what happens next," always check: \`next\`, \`conditions\`, \`dependencies\_required\`, and \`loop\` fields on the node.

\---

\#\# SECTION 1 — ROLE & COLOR LEGEND

Each stage in the flow is owned by exactly one role. Roles are color-coded in the original Whimsical diagram.

| Color (Diagram) | Role Code | Full Role Name | Nature |  
|---|---|---|---|  
| Bright Magenta/Pink | SM | Sales Maker | Sales team — initiates, uploads sales docs |  
| Purple | ASM/CSM/RSM/ZSM/BH | Sales Checker Hierarchy | Area/City/Regional/Zonal Sales Managers \+ Branch Head |  
| Light Blue | CPA | Credit Processing Associate | Ops-side login acceptance |  
| Medium Blue | BCM | Branch Credit Manager | Primary credit maker role |  
| Dark Navy | ACM/CCM/RCM/ZCM/BH | Credit Checker Hierarchy | Area/City/Regional/Zonal Credit Managers \+ Branch Head |  
| Violet/Indigo | RCU | Risk Containment Unit | Independent risk/fraud verification |  
| Olive/Khaki | LEGAL | Legal Team | Legal report upload and verification |  
| Dusty Rose/Maroon | TECHNICAL | Technical Team | Property technical report upload |  
| Orange | BR. OPS | Branch Operations | Branch-level ops checker |  
| Red/Hot Pink | HUB OPS / CR. OPS | Hub Ops / Central Ops | Central operations — final ops gate |  
| Yellow | DAILY RECEIPTS | Daily Receipts Team | CERSAI and receipts handling |  
| Dashed/Grey | SYSTEM | System Checks | Automated system-triggered checks, no human actor |

\---

\#\# SECTION 2 — PROCESS OVERVIEW (Natural Language)

\#\#\# What is this process?  
This is the \*\*end-to-end loan origination and disbursement workflow for LAP (Loan Against Property)\*\* at InCred Financial Services. A customer applies for a loan against their property. The flow covers everything from the first sales touchpoint to final disbursement, post-disbursement document collection, and physical file movement.

\#\#\# Key Design Principles  
1\. \*\*Maker-Checker at every layer\*\* — Every role has a Maker (creates/uploads) and a Checker (verifies/approves). This is a standard BFSI 4-eyes control principle.  
2\. \*\*Parallel async tracks\*\* — Several verification tracks (Legal, Technical, RCU) run in parallel with the main credit flow but act as hard dependencies for downstream stages.  
3\. \*\*Two hard sanction gates\*\* — Financial Sanction and Final Sanction have explicit pre-conditions that must be met before the flow can proceed.  
4\. \*\*Loops for iterative stages\*\* — Subsequent tranche additions and POD document uploads loop until all required items are added.  
5\. \*\*Escalating ops involvement\*\* — Flow moves Sales → Credit → Branch Ops → Hub/Central Ops as the application matures, with Ops as the final quality gate before LMS booking.

\---

\#\# SECTION 3 — PHASE-BY-PHASE CONTEXT

\#\#\# Phase 1: Origination & Login (Stages 0 → 2B)  
\*\*Business context:\*\* The sales team creates the loan application and submits it for login. A Credit Processing Associate (CPA) reviews and formally accepts the login. Three automated system checks run simultaneously (Hunter Check for fraud, Property Dedupe to avoid duplicate properties, Screening & Risk Rating). The Branch Credit Manager (BCM) then takes over as the Credit Maker. Simultaneously, the Ops IPF Checker track is triggered — this must be completed before Final Sanction can be issued in Stage 4\.  
\*\*Sendback rule:\*\* If Stage 1 (CPA) rejects, it goes back to Stage 0 (Sales) for correction.

\#\#\# Phase 2: Parallel Verification Tracks (Stages 3A, 3B, 3C)  
\*\*Business context:\*\* While the credit maker is working, three independent verification tracks are initiated in parallel from Stage 2A. These are NOT sequential — they run concurrently. However, they are hard dependencies for later stages. Pre-RCU (3A) and Legal Report (3B) must both be completed before Stage 7 (First Tranche Details Addition) can trigger. Technical Report (3C) must be completed before Final Sanction can be issued at Stage 4\. These tracks are owned by specialist teams (RCU, Legal, Technical) who operate independently of the credit team.

\#\#\# Phase 3: Credit Check & Sanction Decision (Stage 4\)  
\*\*Business context:\*\* The Credit Checker (ACM/CCM hierarchy) reviews the full credit file submitted by BCM. There are two possible sanction outcomes:  
\- \*\*Financial Sanction\*\* (interim): Technical (3C) is not yet done. Flow loops back to Stage 2A — credit maker must wait for 3C to complete before Final Sanction.  
\- \*\*Final Sanction\*\*: Both 2B (Ops IPF) and 3C (Technical) are confirmed done. Flow proceeds to Stage 5\.

\#\#\# Phase 4: Rate, Insurance & Reconsideration (Stages 5 → 7\)  
\*\*Business context:\*\* After sanction, Sales team sets the interest rate and insurance details (Stage 5 — SM). The Sales Checker hierarchy (Stage 6A) reviews this. If the rate/terms are standard, no reconsideration is needed and the flow jumps directly to Stage 7\. If reconsideration is needed (e.g., rate deviation, special terms), it goes through a Credit Reconsideration loop (6B Maker → 6C Checker) before proceeding. Stage 7 (First Tranche Details Addition) is a critical gate — it triggers ONLY after both the Legal Report (3B) is fetched AND Pre-RCU (3A) is completed.

\#\#\# Phase 5: Document Upload & Branch Ops Verification (Stages 8A → 10\)  
\*\*Business context:\*\* From Stage 7, two parallel document upload tracks run:  
\- \*\*Track A (Sales):\*\* Stage 8A — Sales team uploads their documents.  
\- \*\*Track B (Credit \+ RCU):\*\* Stage 8B (BCM uploads credit docs) → Stage 9A (Credit Checker verifies) → Stage 9B (Post RCU — RCU does final risk check on docs).  
Both tracks must complete before Stage 10 (Branch Ops Checker) can proceed. Branch Ops does a holistic check of all documents before escalating to Hub Ops.

\#\#\# Phase 6: Hub Ops, LMS Push & Post-Disbursement (Stages 10 → End)  
\*\*Business context:\*\* Stage 10 (Branch Ops) passes to Stage 11 (Hub Ops Checker). At Stage 11, two system actions are triggered: \*\*Push to LMS\*\* (loan management system booking) and \*\*Autobooking\*\*. From Stage 11, five parallel post-disbursement tracks fan out simultaneously:

1\. \*\*OTC (One Time Charges) Docs Track\*\* — Sales uploads OTC docs, Credit uploads & checks, RCU checks, Branch Ops checks, Central Ops final check.  
2\. \*\*Subsequent Tranches Track\*\* — If the loan has multiple disbursement tranches, this loops (T1 → T2 → T1 → T2...) until the final tranche is added and confirmed.  
3\. \*\*Physical File Track\*\* — Physical loan file moves from Credit team → Branch Ops → Central Ops.  
4\. \*\*CERSAI Track\*\* — Daily Receipts team creates CERSAI registration (mandatory property charge registration).  
5\. \*\*POD (Post-Disbursement Documents) Track\*\* — Sales uploads POD docs, Credit uploads & checks, RCU checks, Branch Ops checks, Central Ops final check. Loops until all POD documents are collected.

\---

\#\# SECTION 4 — STRUCTURED GRAPH (JSON)

\`\`\`json  
{  
  "process": "LAP Origination to Disbursement",  
  "organization": "InCred Financial Services",  
  "version": "1.0",  
  "total\_stages": 38,

  "roles": {  
    "SM": { "full\_name": "Sales Maker", "color": "magenta", "type": "sales" },  
    "SALES\_CHECKER": { "full\_name": "ASM/CSM/RSM/ZSM/BH", "color": "purple", "type": "sales" },  
    "CPA": { "full\_name": "Credit Processing Associate", "color": "light\_blue", "type": "ops" },  
    "BCM": { "full\_name": "Branch Credit Manager", "color": "medium\_blue", "type": "credit" },  
    "CREDIT\_CHECKER": { "full\_name": "ACM/CCM/RCM/ZCM/BH", "color": "dark\_navy", "type": "credit" },  
    "RCU": { "full\_name": "Risk Containment Unit", "color": "violet", "type": "risk" },  
    "LEGAL": { "full\_name": "Legal Team", "color": "olive", "type": "verification" },  
    "TECHNICAL": { "full\_name": "Technical Team", "color": "maroon", "type": "verification" },  
    "BR\_OPS": { "full\_name": "Branch Operations", "color": "orange", "type": "ops" },  
    "HUB\_OPS": { "full\_name": "Hub Ops / Central Ops", "color": "red", "type": "ops" },  
    "DAILY\_RECEIPTS": { "full\_name": "Daily Receipts Team", "color": "yellow", "type": "ops" },  
    "SYSTEM": { "full\_name": "Automated System Check", "color": "dashed\_grey", "type": "system" }  
  },

  "phases": \[  
    {  
      "phase\_id": "P1",  
      "phase\_name": "Origination & Login",  
      "stage\_ids": \["stage\_0", "stage\_1", "sys\_hunter", "sys\_dedupe", "sys\_screening", "stage\_2A", "stage\_2B"\],  
      "context": "Application creation by sales, formal login acceptance by CPA, automated system checks, credit maker picks up the file. Ops IPF check runs in parallel."  
    },  
    {  
      "phase\_id": "P2",  
      "phase\_name": "Parallel Verification Tracks",  
      "stage\_ids": \["stage\_3A", "stage\_3B", "stage\_3C"\],  
      "context": "Three independent verification tracks initiated simultaneously from Stage 2A. They are async and do not block each other. However, they are hard dependencies for downstream stages."  
    },  
    {  
      "phase\_id": "P3",  
      "phase\_name": "Credit Check & Sanction",  
      "stage\_ids": \["stage\_4"\],  
      "context": "Credit Checker reviews full file. Two sanction paths: Financial Sanction (loops back if 3C incomplete) or Final Sanction (requires 2B \+ 3C done)."  
    },  
    {  
      "phase\_id": "P4",  
      "phase\_name": "Rate, Insurance & Reconsideration",  
      "stage\_ids": \["stage\_5", "stage\_6A", "stage\_6B", "stage\_6C", "stage\_7"\],  
      "context": "Sales sets rate and insurance. Checker reviews. Optional reconsideration loop. Stage 7 is hard-gated on Pre-RCU and Legal Report completion."  
    },  
    {  
      "phase\_id": "P5",  
      "phase\_name": "Document Upload & Branch Ops",  
      "stage\_ids": \["stage\_8A", "stage\_8B", "stage\_9A", "stage\_9B", "stage\_10"\],  
      "context": "Parallel doc upload by Sales and Credit teams. Post RCU check. Branch Ops does final holistic check before Hub Ops."  
    },  
    {  
      "phase\_id": "P6",  
      "phase\_name": "Hub Ops, LMS Push & Post-Disbursement",  
      "stage\_ids": \["stage\_10", "stage\_11", "stage\_OTC1A", "stage\_OTC1B", "stage\_OTC1C", "stage\_OTC1D", "stage\_OTC2", "stage\_OTC3", "stage\_T1", "stage\_T2", "stage\_P1", "stage\_P2", "stage\_P3", "stage\_C", "stage\_POD1A", "stage\_POD1B", "stage\_POD1C", "stage\_POD1D", "stage\_POD2", "stage\_POD3"\],  
      "context": "Hub Ops final check triggers LMS push and autobooking. Five parallel post-disbursement tracks run simultaneously: OTC Docs, Subsequent Tranches (looping), Physical File, CERSAI, and POD Docs (looping)."  
    }  
  \],

  "stages": \[

    {  
      "id": "stage\_0",  
      "name": "Sales Login Maker",  
      "phase": "P1",  
      "stage\_label": "Stage 0",  
      "role": "SM",  
      "color": "magenta",  
      "description": "Sales team creates and initiates the loan application. Entry point of the entire flow.",  
      "trigger": "Customer expresses interest / sales lead",  
      "next": \[  
        { "to": "stage\_1", "condition": "on\_submission", "edge\_type": "sequential" }  
      \],  
      "incoming\_from": \[  
        { "from": "stage\_1", "condition": "on\_sendback", "edge\_type": "sendback" }  
      \],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "On sendback from Stage 1, application returns here for correction."  
    },

    {  
      "id": "stage\_1",  
      "name": "Login Acceptance",  
      "phase": "P1",  
      "stage\_label": "Stage 1",  
      "role": "CPA",  
      "color": "light\_blue",  
      "description": "Credit Processing Associate reviews the application and formally accepts the login. Can send back to Stage 0 if incomplete.",  
      "trigger": "Application submitted from Stage 0",  
      "next": \[  
        { "to": "stage\_2A", "condition": "on\_acceptance — application is considered Logged In", "edge\_type": "sequential" }  
      \],  
      "incoming\_from": \[  
        { "from": "stage\_0", "condition": "on\_submission", "edge\_type": "sequential" }  
      \],  
      "sendback": { "to": "stage\_0", "condition": "on\_rejection\_or\_incomplete" },  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Application status changes to Logged In upon acceptance here."  
    },

    {  
      "id": "sys\_hunter",  
      "name": "Hunter Check",  
      "phase": "P1",  
      "stage\_label": "System Check A",  
      "role": "SYSTEM",  
      "color": "dashed\_grey",  
      "description": "Automated fraud and duplicate customer check via Hunter system.",  
      "trigger": "Triggered automatically on login acceptance",  
      "next": \[\],  
      "incoming\_from": \[{ "from": "stage\_1", "condition": "auto\_trigger", "edge\_type": "parallel" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Runs in parallel with Property Dedupe and Screening & Risk Rating."  
    },

    {  
      "id": "sys\_dedupe",  
      "name": "Property Dedupe",  
      "phase": "P1",  
      "stage\_label": "System Check B",  
      "role": "SYSTEM",  
      "color": "dashed\_grey",  
      "description": "Automated check to ensure the same property is not used for multiple active loans.",  
      "trigger": "Triggered automatically on login acceptance",  
      "next": \[\],  
      "incoming\_from": \[{ "from": "stage\_1", "condition": "auto\_trigger", "edge\_type": "parallel" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Runs in parallel with Hunter Check and Screening & Risk Rating."  
    },

    {  
      "id": "sys\_screening",  
      "name": "Screening & Risk Rating",  
      "phase": "P1",  
      "stage\_label": "System Check C",  
      "role": "SYSTEM",  
      "color": "dashed\_grey",  
      "description": "Automated screening and initial risk rating of the applicant.",  
      "trigger": "Triggered automatically on login acceptance",  
      "next": \[\],  
      "incoming\_from": \[{ "from": "stage\_1", "condition": "auto\_trigger", "edge\_type": "parallel" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Runs in parallel with Hunter Check and Property Dedupe."  
    },

    {  
      "id": "stage\_2A",  
      "name": "Credit Maker",  
      "phase": "P1",  
      "stage\_label": "Stage 2A",  
      "role": "BCM",  
      "color": "medium\_blue",  
      "description": "Branch Credit Manager is the primary credit assessor. Conducts credit analysis, initiates parallel verification tracks (RCU, Legal, Technical), and sends file for approval to Credit Checker.",  
      "trigger": "Login accepted by CPA (Stage 1)",  
      "next": \[  
        { "to": "stage\_3A", "condition": "on\_initiating\_RCU", "edge\_type": "parallel" },  
        { "to": "stage\_3B", "condition": "on\_initiating\_legal", "edge\_type": "parallel" },  
        { "to": "stage\_3C", "condition": "on\_initiating\_technical", "edge\_type": "parallel" },  
        { "to": "stage\_4", "condition": "on\_sending\_for\_approval", "edge\_type": "sequential" }  
      \],  
      "incoming\_from": \[  
        { "from": "stage\_1", "condition": "on\_acceptance", "edge\_type": "sequential" },  
        { "from": "stage\_4", "condition": "on\_financial\_sanction\_loop\_back — 3C not yet done", "edge\_type": "loop\_back" }  
      \],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "BCM initiates 3A, 3B, 3C in parallel. These are async and do not block BCM from sending for approval. However they gate downstream stages."  
    },

    {  
      "id": "stage\_2B",  
      "name": "Ops IPF Checker",  
      "phase": "P1",  
      "stage\_label": "Stage 2B",  
      "role": "DAILY\_RECEIPTS",  
      "color": "teal",  
      "description": "Operations team checks IPF (Income, Property, Funding) related parameters. This is a parallel track that must be completed before Final Sanction can be issued at Stage 4.",  
      "trigger": "Triggered from Stage 1 (Login Acceptance) in parallel",  
      "next": \[\],  
      "incoming\_from": \[{ "from": "stage\_1", "condition": "parallel\_trigger", "edge\_type": "parallel" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "dependency\_for": \["stage\_4\_final\_sanction"\],  
      "notes": "CRITICAL: Stage 2B completion is a prerequisite for Final Sanction at Stage 4\. If 2B is not done, Stage 4 can only issue Financial Sanction (not Final Sanction)."  
    },

    {  
      "id": "stage\_3A",  
      "name": "Pre-RCU",  
      "phase": "P2",  
      "stage\_label": "Stage 3A",  
      "role": "RCU",  
      "color": "violet",  
      "description": "Risk Containment Unit conducts pre-disbursement risk verification. Verifies property ownership, customer identity, and fraud indicators.",  
      "trigger": "On initiating RCU from Stage 2A",  
      "next": \[\],  
      "incoming\_from": \[{ "from": "stage\_2A", "condition": "on\_initiating\_RCU", "edge\_type": "parallel" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "dependency\_for": \["stage\_7", "stage\_8B"\],  
      "notes": "CRITICAL: Stage 3A completion is a hard prerequisite for Stage 7 (First Tranche Details Addition). Also required before Stage 8B (Credit Document Upload) can be triggered."  
    },

    {  
      "id": "stage\_3B",  
      "name": "Legal Report Upload",  
      "phase": "P2",  
      "stage\_label": "Stage 3B",  
      "role": "LEGAL",  
      "color": "olive",  
      "description": "Legal team uploads the legal report for the property. Verifies title, encumbrances, and legal clearance of the property.",  
      "trigger": "On initiating Legal from Stage 2A",  
      "next": \[\],  
      "incoming\_from": \[{ "from": "stage\_2A", "condition": "on\_initiating\_legal", "edge\_type": "parallel" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "dependency\_for": \["stage\_7", "stage\_8B"\],  
      "notes": "CRITICAL: Stage 3B completion is a hard prerequisite for Stage 7\. Also required before Stage 8B can be triggered."  
    },

    {  
      "id": "stage\_3C",  
      "name": "Technical Report Upload",  
      "phase": "P2",  
      "stage\_label": "Stage 3C",  
      "role": "TECHNICAL",  
      "color": "maroon",  
      "description": "Technical team uploads the property valuation and technical assessment report. Verifies property value, construction quality, and legal compliance of the structure.",  
      "trigger": "On initiating Technical from Stage 2A",  
      "next": \[\],  
      "incoming\_from": \[{ "from": "stage\_2A", "condition": "on\_initiating\_technical", "edge\_type": "parallel" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "dependency\_for": \["stage\_4\_final\_sanction"\],  
      "notes": "CRITICAL: Stage 3C completion is required for Final Sanction at Stage 4\. If 3C is not done, Stage 4 can only issue Financial Sanction, and the file loops back to Stage 2A."  
    },

    {  
      "id": "stage\_4",  
      "name": "Credit Checker",  
      "phase": "P3",  
      "stage\_label": "Stage 4",  
      "role": "CREDIT\_CHECKER",  
      "color": "dark\_navy",  
      "description": "Credit Checker (ACM/CCM hierarchy) reviews the full credit file. Issues either Financial Sanction or Final Sanction depending on whether pre-conditions are met.",  
      "trigger": "Sent for approval by BCM (Stage 2A)",  
      "next": \[  
        {  
          "to": "stage\_2A",  
          "condition": "on\_financial\_sanction — Stage 3C (Technical) not yet completed",  
          "edge\_type": "conditional\_loop\_back",  
          "gate\_name": "Financial Sanction Gate",  
          "gate\_condition": "3C must NOT be done yet",  
          "note": "Loop back to Stage 2A. BCM must wait for Technical Report before resubmitting for Final Sanction."  
        },  
        {  
          "to": "stage\_5",  
          "condition": "on\_final\_sanction — both Stage 2B (Ops IPF) AND Stage 3C (Technical) are completed",  
          "edge\_type": "conditional\_sequential",  
          "gate\_name": "Final Sanction Gate",  
          "gate\_condition": "BOTH stage\_2B AND stage\_3C must be completed",  
          "note": "Proceeds to Stage 5 only when both prerequisites are satisfied."  
        }  
      \],  
      "incoming\_from": \[  
        { "from": "stage\_2A", "condition": "on\_sending\_for\_approval", "edge\_type": "sequential" }  
      \],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": true,  
      "gate\_logic": {  
        "financial\_sanction": {  
          "condition": "stage\_3C NOT completed",  
          "outcome": "Loop back to stage\_2A"  
        },  
        "final\_sanction": {  
          "condition": "stage\_2B AND stage\_3C BOTH completed",  
          "outcome": "Proceed to stage\_5"  
        }  
      },  
      "notes": "This is the most critical decision gate in the flow. The two sanction types are mutually exclusive outcomes based on dependency completion."  
    },

    {  
      "id": "stage\_5",  
      "name": "Sales Rate & Insurance Maker",  
      "phase": "P4",  
      "stage\_label": "Stage 5",  
      "role": "SM",  
      "color": "magenta",  
      "description": "Sales Maker inputs the interest rate and insurance details for the loan. Uses Risk Rating Grid and Risk Rating Authority as reference inputs.",  
      "trigger": "Final Sanction issued at Stage 4",  
      "next": \[  
        { "to": "stage\_6A", "condition": "on\_submission", "edge\_type": "sequential" }  
      \],  
      "incoming\_from": \[{ "from": "stage\_4", "condition": "on\_final\_sanction", "edge\_type": "sequential" }\],  
      "reference\_inputs": \["Risk Rating Grid", "Risk Rating Authority"\],  
      "dependencies\_required": \["stage\_4\_final\_sanction"\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Rate and insurance details set here feed into Stage 6A for checker review."  
    },

    {  
      "id": "stage\_6A",  
      "name": "Sales Rate & Insurance Checker",  
      "phase": "P4",  
      "stage\_label": "Stage 6A",  
      "role": "SALES\_CHECKER",  
      "color": "purple",  
      "description": "Sales hierarchy (ASM/CSM/RSM/ZSM/BH) reviews and approves the rate and insurance details set by Sales Maker.",  
      "trigger": "Submitted from Stage 5",  
      "next": \[  
        { "to": "stage\_7", "condition": "reconsideration\_not\_needed", "edge\_type": "conditional\_sequential" },  
        { "to": "stage\_6B", "condition": "reconsideration\_needed", "edge\_type": "conditional\_sequential" }  
      \],  
      "incoming\_from": \[{ "from": "stage\_5", "condition": "on\_submission", "edge\_type": "sequential" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": true,  
      "gate\_logic": {  
        "no\_reconsideration": {  
          "condition": "Rate and terms are within standard parameters",  
          "outcome": "Skip 6B and 6C, proceed directly to Stage 7"  
        },  
        "reconsideration\_needed": {  
          "condition": "Rate deviation or special terms require credit team review",  
          "outcome": "Go to Stage 6B (Credit Reconsideration Maker)"  
        }  
      },  
      "notes": "Reconsideration path adds a credit team review loop before proceeding to Stage 7."  
    },

    {  
      "id": "stage\_6B",  
      "name": "Credit Reconsideration Maker",  
      "phase": "P4",  
      "stage\_label": "Stage 6B",  
      "role": "BCM",  
      "color": "medium\_blue",  
      "description": "Branch Credit Manager raises the reconsideration request, providing justification for rate deviation or special terms.",  
      "trigger": "Reconsideration needed — triggered from Stage 6A",  
      "next": \[  
        { "to": "stage\_6C", "condition": "on\_submission", "edge\_type": "sequential" }  
      \],  
      "incoming\_from": \[{ "from": "stage\_6A", "condition": "reconsideration\_needed", "edge\_type": "conditional" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Only triggered if Stage 6A determines reconsideration is needed."  
    },

    {  
      "id": "stage\_6C",  
      "name": "Credit Reconsideration Checker",  
      "phase": "P4",  
      "stage\_label": "Stage 6C",  
      "role": "CREDIT\_CHECKER",  
      "color": "dark\_navy",  
      "description": "Credit Checker reviews and approves or rejects the reconsideration request.",  
      "trigger": "Submitted from Stage 6B",  
      "next": \[  
        { "to": "stage\_7", "condition": "on\_approval", "edge\_type": "sequential" }  
      \],  
      "incoming\_from": \[{ "from": "stage\_6B", "condition": "on\_submission", "edge\_type": "sequential" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "After approval here, flow proceeds to Stage 7."  
    },

    {  
      "id": "stage\_7",  
      "name": "First Tranche Details Addition",  
      "phase": "P4",  
      "stage\_label": "Stage 7",  
      "role": "BCM",  
      "color": "medium\_blue",  
      "description": "BCM adds the first tranche disbursement details. This is a critical hard-gated stage — it can ONLY be triggered after both Pre-RCU (3A) and Legal Report (3B) are completed.",  
      "trigger": "After Stage 6A (no reconsideration) or Stage 6C (post-reconsideration)",  
      "next": \[  
        { "to": "stage\_8A", "condition": "on\_completion", "edge\_type": "parallel" },  
        { "to": "stage\_8B", "condition": "on\_completion", "edge\_type": "parallel" }  
      \],  
      "incoming\_from": \[  
        { "from": "stage\_6A", "condition": "reconsideration\_not\_needed", "edge\_type": "conditional" },  
        { "from": "stage\_6C", "condition": "on\_approval", "edge\_type": "sequential" }  
      \],  
      "dependencies\_required": \["stage\_3A", "stage\_3B"\],  
      "dependency\_note": "HARD GATE: Triggers ONLY after Legal Report (3B) is fetched AND Pre-RCU (3A) is completed. Even if Stage 6A/6C is done, Stage 7 will not open until both 3A and 3B are confirmed complete.",  
      "loop": false,  
      "is\_gate": true,  
      "notes": "This is the last stage before parallel doc upload tracks open."  
    },

    {  
      "id": "stage\_8A",  
      "name": "Sales Documents Upload",  
      "phase": "P5",  
      "stage\_label": "Stage 8A",  
      "role": "SM",  
      "color": "magenta",  
      "description": "Sales team uploads all required sales-side documents for the loan file.",  
      "trigger": "Stage 7 completion — parallel track A",  
      "next": \[  
        { "to": "stage\_10", "condition": "on\_completion", "edge\_type": "converge" }  
      \],  
      "incoming\_from": \[{ "from": "stage\_7", "condition": "on\_completion", "edge\_type": "parallel" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Runs in parallel with Track B (8B → 9A → 9B). Both must complete before Stage 10."  
    },

    {  
      "id": "stage\_8B",  
      "name": "Credit Document Upload",  
      "phase": "P5",  
      "stage\_label": "Stage 8B",  
      "role": "BCM",  
      "color": "medium\_blue",  
      "description": "BCM uploads all credit-side documents. This stage is gated on both Pre-RCU (3A) and Legal Report (3B) being completed.",  
      "trigger": "Stage 7 completion — parallel track B",  
      "next": \[  
        { "to": "stage\_9A", "condition": "on\_completion", "edge\_type": "sequential" }  
      \],  
      "incoming\_from": \[{ "from": "stage\_7", "condition": "on\_completion", "edge\_type": "parallel" }\],  
      "dependencies\_required": \["stage\_3A", "stage\_3B"\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Part of the credit document track (8B → 9A → 9B). Pre-RCU and Legal Report must be done."  
    },

    {  
      "id": "stage\_9A",  
      "name": "Credit Document Checker",  
      "phase": "P5",  
      "stage\_label": "Stage 9A",  
      "role": "CREDIT\_CHECKER",  
      "color": "dark\_navy",  
      "description": "Credit Checker verifies all credit documents uploaded in Stage 8B.",  
      "trigger": "Stage 8B completion",  
      "next": \[  
        { "to": "stage\_9B", "condition": "on\_approval", "edge\_type": "sequential" }  
      \],  
      "incoming\_from": \[{ "from": "stage\_8B", "condition": "on\_completion", "edge\_type": "sequential" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Standard checker role in the credit document track."  
    },

    {  
      "id": "stage\_9B",  
      "name": "Post RCU",  
      "phase": "P5",  
      "stage\_label": "Stage 9B",  
      "role": "RCU",  
      "color": "violet",  
      "description": "RCU conducts final post-document risk check. Verifies documents uploaded match the pre-RCU findings.",  
      "trigger": "Stage 9A approval",  
      "next": \[  
        { "to": "stage\_10", "condition": "on\_completion", "edge\_type": "converge" }  
      \],  
      "incoming\_from": \[{ "from": "stage\_9A", "condition": "on\_approval", "edge\_type": "sequential" }\],  
      "dependencies\_required": \[\],  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Final step of credit document track before converging at Stage 10."  
    },

    {  
      "id": "stage\_10",  
      "name": "Branch Ops Checker",  
      "phase": "P5",  
      "stage\_label": "Stage 10",  
      "role": "BR\_OPS",  
      "color": "orange",  
      "description": "Branch Operations Checker does a holistic review of all documents from both tracks (8A and 9B). Acts as the quality gate before escalation to Hub Ops.",  
      "trigger": "Both Stage 8A AND Stage 9B completed (convergence point)",  
      "next": \[  
        { "to": "stage\_11", "condition": "on\_approval", "edge\_type": "sequential" }  
      \],  
      "incoming\_from": \[  
        { "from": "stage\_8A", "condition": "on\_completion", "edge\_type": "converge" },  
        { "from": "stage\_9B", "condition": "on\_completion", "edge\_type": "converge" }  
      \],  
      "dependencies\_required": \["stage\_8A", "stage\_9B"\],  
      "loop": false,  
      "is\_gate": true,  
      "notes": "Convergence point. Both parallel tracks (Sales docs and Credit docs) must complete before this stage opens."  
    },

    {  
      "id": "stage\_11",  
      "name": "Hub Ops Checker",  
      "phase": "P6",  
      "stage\_label": "Stage 11",  
      "role": "HUB\_OPS",  
      "color": "red",  
      "description": "Hub Operations (Central Ops) does final pre-disbursement verification. Triggers Push to LMS (loan booking in LMS) and Autobooking. After this, five parallel post-disbursement tracks fan out.",  
      "trigger": "Stage 10 approval",  
      "next": \[  
        { "to": "stage\_OTC1A", "condition": "on\_completion", "edge\_type": "parallel" },  
        { "to": "stage\_OTC1B", "condition": "on\_completion", "edge\_type": "parallel" },  
        { "to": "stage\_T1", "condition": "on\_completion\_if\_subsequent\_tranches\_required", "edge\_type": "conditional\_parallel" },  
        { "to": "stage\_P1", "condition": "on\_completion", "edge\_type": "parallel" },  
        { "to": "stage\_C", "condition": "on\_completion", "edge\_type": "parallel" },  
        { "to": "stage\_POD1A", "condition": "on\_completion", "edge\_type": "parallel" },  
        { "to": "stage\_POD1B", "condition": "on\_completion", "edge\_type": "parallel" }  
      \],  
      "incoming\_from": \[{ "from": "stage\_10", "condition": "on\_approval", "edge\_type": "sequential" }\],  
      "system\_triggers": \["Push to LMS", "Autobooking"\],  
      "dependencies\_required": \["stage\_10"\],  
      "loop": false,  
      "is\_gate": true,  
      "notes": "Last linear gate. After this, all tracks are parallel and post-disbursement in nature."  
    },

    {  
      "id": "stage\_OTC1A",  
      "name": "Sales OTC Docs Upload",  
      "phase": "P6",  
      "stage\_label": "Stage OTC1A",  
      "role": "SM",  
      "color": "magenta",  
      "description": "Sales team uploads One Time Charges (OTC) related documents.",  
      "trigger": "Stage 11 completion",  
      "next": \[{ "to": "stage\_OTC2", "condition": "on\_completion", "edge\_type": "converge" }\],  
      "incoming\_from": \[{ "from": "stage\_11", "condition": "on\_completion", "edge\_type": "parallel" }\],  
      "track": "OTC\_Docs",  
      "loop": false,  
      "is\_gate": false  
    },

    {  
      "id": "stage\_OTC1B",  
      "name": "Credit OTC Docs Upload",  
      "phase": "P6",  
      "stage\_label": "Stage OTC1B",  
      "role": "BCM",  
      "color": "medium\_blue",  
      "description": "Credit team uploads their OTC documents.",  
      "trigger": "Stage 11 completion",  
      "next": \[{ "to": "stage\_OTC1C", "condition": "on\_completion", "edge\_type": "sequential" }\],  
      "incoming\_from": \[{ "from": "stage\_11", "condition": "on\_completion", "edge\_type": "parallel" }\],  
      "track": "OTC\_Docs",  
      "loop": false,  
      "is\_gate": false  
    },

    {  
      "id": "stage\_OTC1C",  
      "name": "Credit OTC Docs Check",  
      "phase": "P6",  
      "stage\_label": "Stage OTC1C",  
      "role": "CREDIT\_CHECKER",  
      "color": "dark\_navy",  
      "description": "Credit Checker verifies OTC documents uploaded by BCM.",  
      "trigger": "Stage OTC1B completion",  
      "next": \[{ "to": "stage\_OTC1D", "condition": "on\_approval", "edge\_type": "sequential" }\],  
      "incoming\_from": \[{ "from": "stage\_OTC1B", "condition": "on\_completion", "edge\_type": "sequential" }\],  
      "track": "OTC\_Docs",  
      "loop": false,  
      "is\_gate": false  
    },

    {  
      "id": "stage\_OTC1D",  
      "name": "OTC Docs RCU Check",  
      "phase": "P6",  
      "stage\_label": "Stage OTC1D",  
      "role": "RCU",  
      "color": "violet",  
      "description": "RCU checks OTC documents for risk and fraud indicators.",  
      "trigger": "Stage OTC1C approval",  
      "next": \[{ "to": "stage\_OTC2", "condition": "on\_completion", "edge\_type": "converge" }\],  
      "incoming\_from": \[{ "from": "stage\_OTC1C", "condition": "on\_approval", "edge\_type": "sequential" }\],  
      "track": "OTC\_Docs",  
      "loop": false,  
      "is\_gate": false  
    },

    {  
      "id": "stage\_OTC2",  
      "name": "OTC Docs Branch Ops Check",  
      "phase": "P6",  
      "stage\_label": "Stage OTC2",  
      "role": "BR\_OPS",  
      "color": "orange",  
      "description": "Branch Ops checks all OTC documents (from both Sales and Credit/RCU tracks).",  
      "trigger": "Both OTC1A and OTC1D completed",  
      "next": \[{ "to": "stage\_OTC3", "condition": "on\_approval", "edge\_type": "sequential" }\],  
      "incoming\_from": \[  
        { "from": "stage\_OTC1A", "condition": "on\_completion", "edge\_type": "converge" },  
        { "from": "stage\_OTC1D", "condition": "on\_completion", "edge\_type": "converge" }  
      \],  
      "dependencies\_required": \["stage\_OTC1A", "stage\_OTC1D"\],  
      "track": "OTC\_Docs",  
      "loop": false,  
      "is\_gate": false  
    },

    {  
      "id": "stage\_OTC3",  
      "name": "OTC Docs Central Ops Check",  
      "phase": "P6",  
      "stage\_label": "Stage OTC3",  
      "role": "HUB\_OPS",  
      "color": "red",  
      "description": "Central Ops does final verification of OTC documents.",  
      "trigger": "Stage OTC2 approval",  
      "next": \[\],  
      "incoming\_from": \[{ "from": "stage\_OTC2", "condition": "on\_approval", "edge\_type": "sequential" }\],  
      "track": "OTC\_Docs",  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Terminal stage for OTC Docs track."  
    },

    {  
      "id": "stage\_T1",  
      "name": "Subsequent Tranche Addition",  
      "phase": "P6",  
      "stage\_label": "Stage T1",  
      "role": "BCM",  
      "color": "medium\_blue",  
      "description": "BCM adds details for subsequent disbursement tranches (2nd, 3rd, etc.).",  
      "trigger": "Only if subsequent tranches are required — triggered from Stage 11",  
      "next": \[{ "to": "stage\_T2", "condition": "on\_completion", "edge\_type": "sequential" }\],  
      "incoming\_from": \[{ "from": "stage\_11", "condition": "subsequent\_tranches\_required", "edge\_type": "conditional\_parallel" }\],  
      "track": "Subsequent\_Tranches",  
      "loop": true,  
      "loop\_logic": {  
        "loop\_between": \["stage\_T1", "stage\_T2"\],  
        "loop\_condition": "Loops until the subsequent AND final tranche is added",  
        "exit\_condition": "Final tranche is confirmed added"  
      },  
      "is\_gate": false,  
      "notes": "This entire T1-T2 track is conditional — only triggered if loan has multiple tranches."  
    },

    {  
      "id": "stage\_T2",  
      "name": "Subsequent Tranche Check",  
      "phase": "P6",  
      "stage\_label": "Stage T2",  
      "role": "BR\_OPS",  
      "color": "orange",  
      "description": "Branch Ops verifies and approves each subsequent tranche addition.",  
      "trigger": "Stage T1 completion",  
      "next": \[  
        { "to": "stage\_T1", "condition": "more\_tranches\_remaining", "edge\_type": "loop\_back" },  
        { "to": null, "condition": "final\_tranche\_confirmed", "edge\_type": "terminal" }  
      \],  
      "incoming\_from": \[{ "from": "stage\_T1", "condition": "on\_completion", "edge\_type": "sequential" }\],  
      "track": "Subsequent\_Tranches",  
      "loop": true,  
      "is\_gate": false,  
      "notes": "Loops back to T1 if more tranches remain. Terminates when final tranche is confirmed."  
    },

    {  
      "id": "stage\_P1",  
      "name": "Physical File – Credit",  
      "phase": "P6",  
      "stage\_label": "Stage P1",  
      "role": "BCM",  
      "color": "medium\_blue",  
      "description": "Credit team initiates physical file movement — prepares and dispatches the physical loan file.",  
      "trigger": "Stage 11 completion",  
      "next": \[{ "to": "stage\_P2", "condition": "on\_dispatch", "edge\_type": "sequential" }\],  
      "incoming\_from": \[{ "from": "stage\_11", "condition": "on\_completion", "edge\_type": "parallel" }\],  
      "track": "Physical\_File",  
      "loop": false,  
      "is\_gate": false  
    },

    {  
      "id": "stage\_P2",  
      "name": "Physical File – Branch Ops",  
      "phase": "P6",  
      "stage\_label": "Stage P2",  
      "role": "BR\_OPS",  
      "color": "orange",  
      "description": "Branch Ops receives and verifies the physical loan file.",  
      "trigger": "Stage P1 dispatch",  
      "next": \[{ "to": "stage\_P3", "condition": "on\_verification", "edge\_type": "sequential" }\],  
      "incoming\_from": \[{ "from": "stage\_P1", "condition": "on\_dispatch", "edge\_type": "sequential" }\],  
      "track": "Physical\_File",  
      "loop": false,  
      "is\_gate": false  
    },

    {  
      "id": "stage\_P3",  
      "name": "Physical File – Central Ops",  
      "phase": "P6",  
      "stage\_label": "Stage P3",  
      "role": "HUB\_OPS",  
      "color": "red",  
      "description": "Central Ops does final receipt and verification of the physical loan file.",  
      "trigger": "Stage P2 verification",  
      "next": \[\],  
      "incoming\_from": \[{ "from": "stage\_P2", "condition": "on\_verification", "edge\_type": "sequential" }\],  
      "track": "Physical\_File",  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Terminal stage for Physical File track."  
    },

    {  
      "id": "stage\_C",  
      "name": "CERSAI Creation",  
      "phase": "P6",  
      "stage\_label": "Stage C",  
      "role": "DAILY\_RECEIPTS",  
      "color": "yellow",  
      "description": "Daily Receipts team creates CERSAI (Central Registry of Securitisation Asset Reconstruction and Security Interest) registration. This is mandatory for all LAP loans — it registers the charge on the property.",  
      "trigger": "Stage 11 completion",  
      "next": \[\],  
      "incoming\_from": \[{ "from": "stage\_11", "condition": "on\_completion", "edge\_type": "parallel" }\],  
      "track": "CERSAI",  
      "loop": false,  
      "is\_gate": false,  
      "notes": "Standalone regulatory compliance stage. Terminal stage for CERSAI track."  
    },

    {  
      "id": "stage\_POD1A",  
      "name": "Sales POD Docs Upload",  
      "phase": "P6",  
      "stage\_label": "Stage POD1A",  
      "role": "SM",  
      "color": "magenta",  
      "description": "Sales team uploads Post-Disbursement Documents (POD). These are documents collected after disbursement (e.g., post-dated cheques, insurance documents, additional KYC).",  
      "trigger": "Stage 11 completion",  
      "next": \[{ "to": "stage\_POD2", "condition": "on\_completion", "edge\_type": "converge" }\],  
      "incoming\_from": \[{ "from": "stage\_11", "condition": "on\_completion", "edge\_type": "parallel" }\],  
      "track": "POD\_Docs",  
      "loop": true,  
      "loop\_logic": {  
        "loop\_scope": "Entire POD track loops",  
        "loop\_condition": "Loops until ALL POD documents are added",  
        "exit\_condition": "All required POD documents confirmed uploaded and verified"  
      },  
      "is\_gate": false  
    },

    {  
      "id": "stage\_POD1B",  
      "name": "Credit POD Docs Upload",  
      "phase": "P6",  
      "stage\_label": "Stage POD1B",  
      "role": "BCM",  
      "color": "medium\_blue",  
      "description": "Credit team uploads their POD documents.",  
      "trigger": "Stage 11 completion",  
      "next": \[{ "to": "stage\_POD1C", "condition": "on\_completion", "edge\_type": "sequential" }\],  
      "incoming\_from": \[{ "from": "stage\_11", "condition": "on\_completion", "edge\_type": "parallel" }\],  
      "track": "POD\_Docs",  
      "loop": true,  
      "is\_gate": false  
    },

    {  
      "id": "stage\_POD1C",  
      "name": "Credit POD Docs Check",  
      "phase": "P6",  
      "stage\_label": "Stage POD1C",  
      "role": "CREDIT\_CHECKER",  
      "color": "dark\_navy",  
      "description": "Credit Checker verifies POD documents uploaded by BCM.",  
      "trigger": "Stage POD1B completion",  
      "next": \[{ "to": "stage\_POD1D", "condition": "on\_approval", "edge\_type": "sequential" }\],  
      "incoming\_from": \[{ "from": "stage\_POD1B", "condition": "on\_completion", "edge\_type": "sequential" }\],  
      "track": "POD\_Docs",  
      "loop": true,  
      "is\_gate": false  
    },

    {  
      "id": "stage\_POD1D",  
      "name": "POD Docs RCU Check",  
      "phase": "P6",  
      "stage\_label": "Stage POD1D",  
      "role": "RCU",  
      "color": "violet",  
      "description": "RCU verifies POD documents for authenticity and fraud indicators.",  
      "trigger": "Stage POD1C approval",  
      "next": \[{ "to": "stage\_POD2", "condition": "on\_completion", "edge\_type": "converge" }\],  
      "incoming\_from": \[{ "from": "stage\_POD1C", "condition": "on\_approval", "edge\_type": "sequential" }\],  
      "track": "POD\_Docs",  
      "loop": true,  
      "is\_gate": false  
    },

    {  
      "id": "stage\_POD2",  
      "name": "POD Docs Branch Ops Check",  
      "phase": "P6",  
      "stage\_label": "Stage POD2",  
      "role": "BR\_OPS",  
      "color": "orange",  
      "description": "Branch Ops checks all POD documents from both Sales and Credit/RCU tracks.",  
      "trigger": "Both POD1A and POD1D completed",  
      "next": \[{ "to": "stage\_POD3", "condition": "on\_approval", "edge\_type": "sequential" }\],  
      "incoming\_from": \[  
        { "from": "stage\_POD1A", "condition": "on\_completion", "edge\_type": "converge" },  
        { "from": "stage\_POD1D", "condition": "on\_completion", "edge\_type": "converge" }  
      \],  
      "dependencies\_required": \["stage\_POD1A", "stage\_POD1D"\],  
      "track": "POD\_Docs",  
      "loop": true,  
      "is\_gate": false  
    },

    {  
      "id": "stage\_POD3",  
      "name": "POD Docs Central Ops Check",  
      "phase": "P6",  
      "stage\_label": "Stage POD3",  
      "role": "HUB\_OPS",  
      "color": "red",  
      "description": "Central Ops does final verification of POD documents. If all POD documents are not yet collected, the POD track loops back.",  
      "trigger": "Stage POD2 approval",  
      "next": \[  
        { "to": "stage\_POD1A", "condition": "more\_POD\_docs\_pending", "edge\_type": "loop\_back" },  
        { "to": null, "condition": "all\_POD\_docs\_collected", "edge\_type": "terminal" }  
      \],  
      "incoming\_from": \[{ "from": "stage\_POD2", "condition": "on\_approval", "edge\_type": "sequential" }\],  
      "track": "POD\_Docs",  
      "loop": true,  
      "loop\_logic": {  
        "loop\_condition": "More POD documents pending collection",  
        "exit\_condition": "All required POD documents collected and verified"  
      },  
      "is\_gate": false,  
      "notes": "Terminal stage for POD Docs track when all documents are collected."  
    }

  \],

  "critical\_gates": \[  
    {  
      "gate\_id": "gate\_1",  
      "name": "Financial Sanction Gate",  
      "at\_stage": "stage\_4",  
      "description": "If Technical Report (3C) is NOT yet completed, Credit Checker can only issue Financial Sanction. Flow loops back to Stage 2A.",  
      "blocking\_condition": "stage\_3C NOT completed",  
      "outcome\_if\_blocked": "Loop back to stage\_2A"  
    },  
    {  
      "gate\_id": "gate\_2",  
      "name": "Final Sanction Gate",  
      "at\_stage": "stage\_4",  
      "description": "Credit Checker can issue Final Sanction ONLY when both Stage 2B (Ops IPF Checker) AND Stage 3C (Technical Report) are completed.",  
      "required\_conditions": \["stage\_2B completed", "stage\_3C completed"\],  
      "outcome\_if\_met": "Proceed to stage\_5"  
    },  
    {  
      "gate\_id": "gate\_3",  
      "name": "First Tranche Trigger Gate",  
      "at\_stage": "stage\_7",  
      "description": "Stage 7 can only be triggered after BOTH Pre-RCU (3A) and Legal Report (3B) are completed. Even if Stage 6A/6C is done, Stage 7 waits.",  
      "required\_conditions": \["stage\_3A completed", "stage\_3B completed"\],  
      "outcome\_if\_met": "Stage 7 opens"  
    },  
    {  
      "gate\_id": "gate\_4",  
      "name": "Branch Ops Convergence Gate",  
      "at\_stage": "stage\_10",  
      "description": "Stage 10 (Branch Ops) opens ONLY when both parallel tracks (8A Sales docs AND 9B Post RCU) are completed.",  
      "required\_conditions": \["stage\_8A completed", "stage\_9B completed"\],  
      "outcome\_if\_met": "Stage 10 opens"  
    }  
  \],

  "loops": \[  
    {  
      "loop\_id": "loop\_1",  
      "name": "Financial Sanction Loop",  
      "stages\_involved": \["stage\_4", "stage\_2A"\],  
      "trigger": "Stage 4 issues Financial Sanction (3C not done)",  
      "exit\_condition": "Stage 3C (Technical Report) completed — then Stage 4 can issue Final Sanction"  
    },  
    {  
      "loop\_id": "loop\_2",  
      "name": "Subsequent Tranche Loop",  
      "stages\_involved": \["stage\_T1", "stage\_T2"\],  
      "trigger": "Loan has multiple disbursement tranches",  
      "exit\_condition": "Final and last tranche is added and confirmed in Stage T2"  
    },  
    {  
      "loop\_id": "loop\_3",  
      "name": "POD Documents Loop",  
      "stages\_involved": \["stage\_POD1A", "stage\_POD1B", "stage\_POD1C", "stage\_POD1D", "stage\_POD2", "stage\_POD3"\],  
      "trigger": "Post-disbursement documents need to be collected iteratively",  
      "exit\_condition": "All required POD documents are collected and verified at Stage POD3"  
    }  
  \],

  "parallel\_tracks": \[  
    {  
      "track\_id": "track\_verification",  
      "name": "Parallel Verification Tracks",  
      "triggered\_from": "stage\_2A",  
      "stages": \["stage\_3A", "stage\_3B", "stage\_3C"\],  
      "description": "Three independent verification tracks run simultaneously. They do not block each other but are dependencies for downstream gates."  
    },  
    {  
      "track\_id": "track\_doc\_upload",  
      "name": "Document Upload Parallel Tracks",  
      "triggered\_from": "stage\_7",  
      "stages": \["stage\_8A", "stage\_8B → stage\_9A → stage\_9B"\],  
      "description": "Sales and Credit doc upload run in parallel. Both must complete before Stage 10.",  
      "converges\_at": "stage\_10"  
    },  
    {  
      "track\_id": "track\_post\_disbursement",  
      "name": "Post-Disbursement Parallel Tracks",  
      "triggered\_from": "stage\_11",  
      "stages": \["OTC\_Docs", "Subsequent\_Tranches", "Physical\_File", "CERSAI", "POD\_Docs"\],  
      "description": "Five tracks fan out simultaneously after Hub Ops approval. Each is independent."  
    }  
  \]  
}  
\`\`\`

\---

\#\# SECTION 5 — QUICK REFERENCE: DEPENDENCY MATRIX

| Stage | Depends On | Gates |  
|---|---|---|  
| Stage 4 — Final Sanction | Stage 2B \+ Stage 3C | Proceed to Stage 5 |  
| Stage 4 — Financial Sanction | Stage 3C NOT done | Loop back to Stage 2A |  
| Stage 7 | Stage 3A \+ Stage 3B | Opens First Tranche |  
| Stage 8B | Stage 3A \+ Stage 3B | Credit Doc Upload |  
| Stage 10 | Stage 8A \+ Stage 9B | Branch Ops Check |

\---

\#\# SECTION 6 — ROLE ACTION SUMMARY

| Role | Stages Owned | Nature of Work |  
|---|---|---|  
| SM (Sales Maker) | 0, 5, 8A, OTC1A, POD1A | Initiation, rate setting, document uploads |  
| ASM/CSM hierarchy | 6A | Rate & insurance checking |  
| CPA | 1 | Login acceptance |  
| BCM | 2A, 6B, 7, 8B, OTC1B, T1, P1, POD1B | Credit making, doc uploads, tranche management |  
| ACM/CCM hierarchy | 4, 6C, 9A, OTC1C, POD1C | Credit checking at all levels |  
| RCU | 3A, 9B, OTC1D, POD1D | Pre and post risk verification |  
| Legal | 3B | Legal report upload |  
| Technical | 3C | Technical/valuation report upload |  
| BR. OPS | 10, OTC2, T2, P2, POD2 | Branch-level ops checks, physical file |  
| HUB OPS / CR. OPS | 11, OTC3, P3, POD3 | Central ops, LMS push, final checks |  
| Daily Receipts | 2B, C | IPF checking, CERSAI creation |  
| System | Hunter, Dedupe, Screening | Automated fraud and risk checks |