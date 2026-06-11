# LAP Process — Complete Context Handoff
> **Purpose:** One-stop knowledge base for the end-to-end LAP (Loan Against Property) process at InCred Financial Services. Synthesised from: `lsp_sales_app_prelos_context.md`, `Lap_e2e_knowledge.md`, `lap_workflow_stages.json`, `Lap_flow_whimsical.md`, `new_los_screens.pdf`, and `lap_field_observation.md`. Use this as the starting context for any new session.

---

## PART 1 — BUSINESS CONTEXT

### What LAP Is
Loan Against Property is a secured lending product where a customer mortgages their property (residential or commercial) to receive a loan. Key truths to hold:

- **The customer is not financially sophisticated.** Small business owner, self-employed professional, or salaried property owner. They understand: "will I get money, how much, when, and what do I have to do?"
- **The process is 30–60 days end to end.** Multi-stage, multi-team, with parallel tracks running concurrently. Each handoff is a dropout risk.
- **The ops team is the product.** Most customer experience is delivered by humans — RMs, credit officers, legal teams, technical valuers. Technology augments humans; it doesn't replace them yet.
- **Trust is the core currency.** The customer is putting their house on the line. Anything that feels unpredictable, unexplained, or unfair destroys trust permanently.
- **Rejection and delay are the biggest pain points** — for customers and for the sales team that brought them in.

### Loan Types
| Type | Description |
|------|-------------|
| Fresh LAP | New loan, no existing liability transfer |
| BT (Balance Transfer) | Move outstanding loan from another lender to InCred |
| Internal Top-Up | Additional loan on top of an existing active InCred loan |
| BT + Top-Up | Combination of BT and additional disbursement |

### Product Types (Samarth Program)
Samarth LAP Floating / Fixed / Plus Fixed / Plus Floating / Hybrid

### Key Financial Concepts
- **FOIR** — Fixed Obligation to Income Ratio. Max debt capacity check.
- **LTV** — Loan to Value Ratio. Property-based lending limit (typically 60–70%).
- **Pre-EMI** — Interest for stub period between disbursement and first EMI.
- **IPF** — Initial Processing Fee. Waivable at login, deferred from disbursement if waived.
- **CAM** — Credit Appraisal Memo. Core credit analysis document prepared by BCM.
- **OTC** — Over-The-Counter documents. Collected before or around disbursement.
- **PDD/POD** — Post-Disbursement Documents. Structurally can only exist after disbursement (e.g., registered mortgage deed).
- **CERSAI** — Central Registry of Securitisation Asset Reconstruction and Security Interest. Mandatory property charge registration. 30-day regulatory deadline.

---

## PART 2 — THE COMPLETE JOURNEY

The LAP process has two distinct phases: **Pre-LOS** (mobile app, before underwriting begins) and **LOS** (Loan Origination System, the full underwriting and disbursement workflow).

---

## PART 3 — PRE-LOS FLOW (Mobile App)

**Who does this:** Sales Executive (SE) in the field, accompanied by Relationship Manager (RM) at Stage 17. Sales Branch Manager (BM) approves at the end.

**What it is:** 18 stages of lead capture and document collection on the mobile app, followed by a mandatory BM approval gate before any underwriting begins.

### Stage-by-Stage

| Stage | Name | Key actions / constraints |
|-------|------|--------------------------|
| 1 | Lead Generation & Source Details | Channel (DSA/DST), product type, loan amount (₹1L–₹1Cr), tenure (24–180 months), ROI (11–26%), loan type |
| 2 | Primary Applicant Details | PAN + Aadhaar via OCR (blurry = rejected, must re-upload). Mobile number entered here. **CRITICAL: mobile number is permanently locked after CIBIL pull at Stage 3 — no one can change it, not even backend tech. Wrong number = start fresh application.** |
| 3 | CIBIL Consent (Primary) | OTP verification → CIBIL pull → **Application Number generated here**. This is the permanent unique identifier for the loan. |
| 4 | Co-Applicant Details | Same as Stage 2 + "Is PAN Available?" toggle. Only one co-applicant supported. |
| 5 | CIBIL Pull (Co-Applicant) | Same flow as Stage 3 |
| 6 | Business Details | Business name, Udyam number (optional), nature of business, industry, designation, shareholding, address, years in business |
| 7 | Primary Applicant Additional Details | Live photo, qualification, marital status, permanent address (auto-filled), ownership type |
| 8 | Co-Applicant Additional Details | Same as Stage 7 + optional educational details |
| 9 | IPF (Initial Processing Fee) | **Waived:** ₹0 shown, remarks mandatory, deducted from disbursement. **Collected:** ₹500–₹10,000 range. CTAs: Collect Payment or Send Payment Link. |
| 10 | Bank Account Details | **HARD GATE: Primary Bank Account toggle must be activated or application cannot proceed.** Three methods: AA (most used) → Manual Upload → Manual Entry (fallback only). If AA fails and statement images unrecognised, manual entry used — images still uploaded as supporting docs. |
| 11 | Reference Details | Minimum 2 references (name, relationship, contact number) |
| 12 | Property Details | Property type/sub-type/usage/ownership. Estimated market value (min ₹1L). **On proceed: Google Maps API launched, SE must geo-pin exact property location.** |
| 13 | Property Documents Upload | No automated validation — any file accepted. Accepted types: Parent Document, Plan Approval, Revenue Record, Route Map, Property Exterior photos, Interior photos. **No automated tag-validation. This is a key garbage-entry point.** |
| 14 | Application Form & eSign | eSign link via SMS (preferred) or Download + Physical Sign fallback |
| 15 | Primary Applicant Documents | All previously captured docs shown with previews. **Declaration Form: mandatory to proceed.** |
| 16 | Co-Applicant Documents | **Financial Proof of Co-Applicant: mandatory to proceed.** |
| 17 | Property & Business Visit with RM | **Mandatory physical co-visit.** Geo-tagged photos required: front of property, living room, kitchen, RM with customer at collateral, SE with customer at business premises. RM unavailability = rescheduling required, application blocked. |
| 18 | Application Review & Submit | SE reviews all 17 stages in summary view. Submit → application moves to BM queue. |

### Post-Submission: Sales Branch Manager Approval
- **Hard gate: BM must approve within the app itself.** No external approval mechanism.
- Without BM approval, application cannot enter Login Acceptance under any circumstances.
- BM is the direct manager of the SE who submitted.
- **This wait time is invisible in LOS TAT metrics.** It never shows up as a stage duration.

### Hard System Constraints (Pre-LOS)
| Constraint | Detail |
|------------|--------|
| Mobile number lock | Permanently frozen after CIBIL pull at Stage 3. No exceptions. |
| Application Number | Only generated after successful CIBIL pull at Stage 3 |
| Primary bank account gate | Hard block at Stage 10 |
| BM approval gate | Hard block before LOS entry |
| One co-applicant | Only one co-applicant in current flow |
| Loan amount floor | Min ₹1L loan, min ₹1L property value |
| PAN/Aadhaar OCR | Blurry images rejected outright — SE must recapture |

---

## PART 4 — LOS FLOW (38 Stages, 6 Phases)

### Phase 1: Origination & Login (Stages 0 → 2B)

#### Stage 0 — Sales Login Maker
- **Role:** Sales Manager (SM)
- **What happens:** SM recreates/confirms the application data in LOS (fed from mobile app). This is the first LOS touchpoint.
- **Actions:** Send for Approval, Reject, Re-assign
- **Send back target:** None (entry point)
- **Key friction:** Bad data from the mobile app surfaces here. SM may not know what Credit will need. Speed-to-login is incentivised over completeness.

#### Stage 1 — Login Acceptance
- **Role:** CPA (Credit Processing Associate) or BCM
- **What happens:** CPA reviews the full application — all pre-LOS data visible in view mode. Can edit limited fields. Formally accepts or rejects the login.
- **UI reality:** 10+ tabs — Source Details, Primary Applicant Details, Co-Applicant Details, CIBIL Details & Reports, IPF, Bank Account Details, eNACH Details, Reference Details, Dedupe Details, Login Documents. **No consolidated summary view exists.**
- **CIBIL:** Can view and refresh CIBIL from this stage.
- **Dedupe:** Tab shows duplicate application information.
- **IPF in LOS:** Can add/update IPF manually. Amount range ₹500–₹10,000. Mode of payment, bank details, reference number, receipt upload all captured.
- **Bank Account in LOS:** Can add/remove/change primary bank account. AA or manual statement upload. Manual entry as fallback.
- **Login Documents:** Per-document status for every applicant (Primary Individual, Secondary Individual, Secondary Company): **Compiled / Waived Off / Defer / Hold / Not Applicable / Send Back**. Send Back routes application to Stage 0 LOS + Sales SM mobile app, with document-specific comments visible in both places.
- **Take Action panel:** Slide-in drawer. Shows cross-stage comment thread (audit trail of comments from all prior stages). Actions: Reject, Re-assign, Send Back, Approve (Accept Login).
- **On acceptance:** Three automated system checks trigger in parallel — Hunter Check (fraud/duplicate customer), Property Dedupe (same property in multiple loans), Screening & Risk Rating.
- **Actions:** Approve, Reject, Re-assign, Send Back (to Stage 0)
- **Send back target:** Stage 0

#### Stage 2A — Credit Maker
- **Role:** BCM (Branch Credit Manager)
- **What happens:** Primary credit assessment. BCM prepares the CAM — income analysis, FOIR, LTV, bureau analysis, business assessment. Also initiates the three parallel verification tracks.
- **BCM triggers:** Stage 3A (Pre-RCU), Stage 3B (Legal), Stage 3C (Technical) — all three run in parallel from here.
- **BCM can send file for approval to Stage 4 without waiting for 3A/3B/3C.** Parallel tracks are async — they don't block BCM's submission, but they gate downstream stages.
- **Loop-back:** If Stage 4 issues Financial Sanction, file returns here. BCM must wait for 3C before resubmitting for Final Sanction.
- **Actions:** Send for Approval, Reject, Re-assign
- **Send back target:** None

#### Stage 2B — Ops IPF Checker
- **Role:** Daily Receipts Team
- **Trigger:** From Stage 1 (Login Acceptance) — **runs in parallel with 2A, not triggered by 2A.**
- **Only triggered if IPF was fully waived** at the pre-LOS or login stage.
- **What happens:** Verifies IPF payment status per row — Waived or Cleared. Sets Verified IPF Status and Verified IPF Amount.
- **CRITICAL:** Stage 2B completion is a hard prerequisite for Final Sanction at Stage 4. If 2B is not done, Stage 4 can only issue Financial Sanction.
- **Actions:** Complete Stage, Re-assign (no Reject option)

---

### Phase 2: Parallel Verification Tracks (Stages 3A, 3B, 3C)

All three are triggered simultaneously from Stage 2A. They do not block each other. They are async. But they are hard dependencies for specific downstream gates.

#### Stage 3A — Pre-RCU
- **Role:** RCU Manager
- **What happens:** Risk Containment Unit — document authenticity, property ownership verification, customer identity verification, fraud indicators.
- **Hard gate for:** Stage 7 (First Tranche Details) AND Stage 8B (Credit Document Upload)
- **Actions:** Complete Stage, Re-assign (no Reject)

#### Stage 3B — Legal Report Upload
- **Role:** Legal Vendor
- **What happens:** Title search, encumbrance verification, litigation check, statutory clearances, marketability assessment. Vendor uploads the legal report.
- **Hard gate for:** Stage 7 AND Stage 8B
- **Actions:** Complete Stage, Re-assign (no Reject)
- **IMPORTANT:** Vendor cannot reject in the system. Adverse legal findings must be communicated out-of-band (email/call to BCM). No automatic system flag.

#### Stage 3C — Technical Report Upload
- **Role:** Technical Vendor
- **What happens:** Physical property visit. Market value, distress value, built-up area, construction quality, legal compliance of structure.
- **Hard gate for:** Final Sanction at Stage 4
- **Actions:** Complete Stage, Re-assign (no Reject)
- **IMPORTANT:** Same as 3B — adverse findings travel out-of-band. No automatic escalation.

---

### Phase 3: Credit Check & Sanction (Stage 4)

#### Stage 4 — Credit Checker
- **Role:** Senior Credit Manager (ACM/CCM hierarchy)
- **What happens:** Reviews the full CAM submitted by BCM. The most critical decision gate in the flow. Two mutually exclusive sanction outcomes based on dependency completion.

| Sanction Type | Condition | Outcome |
|--------------|-----------|---------|
| **Financial Sanction** | Stage 3C NOT yet complete | Flow loops back to Stage 2A. BCM must wait for Technical Report before resubmitting. Sales receives Financial Sanction letter — customers use this with suppliers as quasi-guarantee. |
| **Final Sanction** | BOTH Stage 2B AND Stage 3C complete | Flow proceeds to Stage 5. |

- **Actions:** Financial Sanction, Final Sanction, Reject, Re-assign, Send Back (to Stage 2A)

**Architectural tension:** Financial Sanction commits InCred commercially before property valuation is confirmed. Deliberate design (keeps sales momentum), but creates a window where credit is committed and LTV is not yet locked.

---

### Phase 4: Rate, Insurance & Reconsideration (Stages 5 → 7)

#### Stage 5 — Sales Rate & Insurance Maker
- **Role:** Sales Manager (SM)
- **Trigger:** Final Sanction from Stage 4
- **What happens:** SM sets the interest rate (using Risk Rating Grid and Risk Rating Authority as reference) and insurance details (property + life insurance).
- **Reconsideration trigger:** If insurance premium is added to loan amount AND increases the sanctioned amount by 5%+ → triggers Stage 6B (Credit Reconsideration).
- **Actions:** Send for Approval, Reject, Re-assign, Send Back (to Stage 2A)

#### Stage 6A — Sales Rate & Insurance Checker (3 sub-stages)
Three sequential human approvers for deviation cases:

| Sub-Stage | Role | Can Do |
|-----------|------|--------|
| 6A1 | Senior Sales Manager — SH (Senior Head) | Approve, Send to ZSM, Send to BH, Reject, Re-assign, Send Back to Stage 5 |
| 6A2 | Senior Sales Manager — ZSM (Zonal Sales Manager) | Approve, Send to BH, Reject, Re-assign, Send Back to Stage 5 |
| 6A3 | Senior Sales Manager — BH (Branch Head) | Approve only, Reject, Re-assign, Send Back to Stage 5 |

**Gate logic:**
- Standard rate/terms → skip 6B/6C, proceed directly to Stage 7
- Deviation or special terms → go to Stage 6B

**Key observation:** Up to 3 sequential human queues for one deviation approval. Each is a fresh wait.

#### Stage 6B — Credit Reconsideration Maker
- **Role:** BCM
- **Trigger:** From Stage 6A when reconsideration is needed
- **What happens:** BCM raises reconsideration request, recalculates LTV/FOIR with updated loan amount, justifies rate deviation.
- **Actions:** Send for Approval, Reject, Re-assign, Send Back (to Stage 2A or Stage 5)

#### Stage 6C — Credit Reconsideration Checker
- **Role:** Senior Credit Manager
- **What happens:** Reviews and approves the reconsideration. On approval → Stage 7.
- **Actions:** Approve, Reject, Re-assign, Send Back (to Stage 6A)

#### Stage 7 — First Tranche Details Addition
- **Role:** BCM
- **HARD GATE:** Only opens when BOTH Stage 3A (Pre-RCU) AND Stage 3B (Legal Report) are complete. Even if Stage 6A/6C is done, Stage 7 waits for 3A and 3B.
- **What happens:** BCM sets disbursement structure — amount, bank account, deduction breakup (IPF + insurance + Pre-EMI).
- **Architectural tension:** Disbursement structure is finalised before 3C (Technical Report) is always in hand. If Technical comes back lower than expected, terms need revisiting.
- **Triggers:** Stage 8A and Stage 8B simultaneously (parallel tracks)
- **Actions:** Complete Stage, Reject, Re-assign

---

### Phase 5: Document Upload & Branch Ops (Stages 8A → 10)

Two parallel tracks from Stage 7 — both must complete before Stage 10 opens.

#### Track A: Stage 8A — Sales Documents Upload
- **Role:** Sales Manager
- **What happens:** SM uploads all sales-side documents: KFS (Key Fact Statement), Loan Agreement, NACH/ECS mandate, Sanction Letter. OTC document marking happens here.
- **Converges at:** Stage 10
- **Actions:** Send for Approval, Reject, Re-assign

#### Track B: Stage 8B → 9A → 9B

**Stage 8B — Credit Document Upload**
- **Role:** BCM
- **Dependency:** Also requires Stage 3A AND Stage 3B complete (same as Stage 7)
- **What happens:** BCM uploads full credit file including CAM.
- **Actions:** Send for Approval, Reject, Re-assign, Send Back (to Stage 2A)

**Stage 9A — Credit Documents Checker**
- **Role:** Senior Credit Manager
- **What happens:** Independent review of all credit documents uploaded in 8B.
- **Actions:** Approve, Reject, Re-assign, Send Back (to Stage 8B)

**Stage 9B — Post-RCU**
- **Role:** RCU Manager
- **What happens:** Final RCU check — verifies documents uploaded match pre-RCU findings. Document outcome: Screened/Sampled/Waived. Application outcome: Positive/Negative/Refer to Credit.
- **Converges at:** Stage 10
- **Actions:** Complete Stage, Re-assign

#### Stage 10 — Branch Ops Checker
- **Role:** Branch Ops Manager
- **HARD GATE:** Opens only when BOTH Stage 8A AND Stage 9B are complete.
- **What happens:** Holistic review of all documents from both tracks (Sales + Credit/RCU). Final quality gate before Hub Ops. Can send back to "Multiple" unspecified stages — the informal catch-all correction authority.
- **Key observation:** The only stage with send_back_to_stage = "Multiple". This means Branch Ops escalations likely go informal (calls, WhatsApp) rather than through system actions.
- **Actions:** Approve, Re-assign, Send Back

#### Stage 11 — Hub Ops Checker
- **Role:** Hub Ops Manager / Central Ops
- **What happens:** Final pre-disbursement verification. On approval: **Push to LMS** (loan booking) and **Autobooking** triggered automatically.
- **After Stage 11:** Five parallel post-disbursement tracks fan out simultaneously.
- **Actions:** Approve, Re-assign, Send Back (to Stage 10)

---

### Phase 6: Post-Disbursement (5 Parallel Tracks from Stage 11)

All five tracks trigger simultaneously after Stage 11 approval. Each is independent.

#### Track 1: OTC Documents
Documents that should have been collected before/at disbursement but weren't.

```
OTC1A (Sales upload) ─────────────────────────────┐
                                                    ├→ OTC2 (Branch Ops) → OTC3 (Central Ops)
OTC1B (Credit upload) → OTC1C (Credit Check) → OTC1D (RCU Check) ─┘
```
- OTC2 is a convergence of two streams: OTC1A (Sales direct) and OTC1D (Credit/RCU chain)
- OTC3 is the terminal stage for the OTC track
- Roles: SM (OTC1A), BCM (OTC1B), Senior CM (OTC1C), RCU (OTC1D), Branch Ops (OTC2), Central Ops (OTC3)

#### Track 2: PDD/POD Documents
Documents that structurally can only exist after disbursement (registered mortgage deed, encumbrance certificates, etc.)

```
POD1A (Sales upload) ─────────────────────────────────┐
                                                        ├→ POD2 (Branch Ops) → POD3 (Central Ops)
POD1B (Credit upload) → POD1C (Credit Check) → POD1D (RCU Check) ─┘
```
- **LOOPS:** If all POD documents are not yet collected, POD3 loops the entire track back to POD1A.
- Each batch of documents = a full 6-stage cycle (Sales upload → Credit upload → Credit check → RCU → Branch Ops → Central Ops)
- **A case with 3 rounds of PDD collection = 18 stage-completions of ops work post-disbursement**
- Roles mirror OTC track exactly

#### Track 3: Subsequent Tranches (conditional — only if multi-tranche loan)
```
T1 (BCM adds tranche) → T2 (Branch Ops checks) → T1 (if more tranches) → ... → terminal
```
- Loops T1→T2 until the final tranche is confirmed.
- Roles: BCM (T1), Branch Ops (T2)

#### Track 4: Physical File Movement
Original title documents move through custody chain:
```
P1 (BCM prepares + dispatches) → P2 (Branch Ops receives + verifies) → P3 (Central Ops final receipt)
```
- Entirely offline. P3 has "Save" and "Save & Complete" actions.
- Roles: BCM (P1), Branch Ops (P2), Central Ops (P3)

#### Track 5: CERSAI
```
Stage C (Daily Receipts) — standalone, mandatory, 30-day regulatory deadline
```
- If missed, SARFAESI enforcement risk.
- Role: CERSAI Manager / Daily Receipts

---

## PART 5 — CRITICAL GATES AND DEPENDENCY MATRIX

| Gate | At Stage | Condition | Outcome if blocked |
|------|----------|-----------|-------------------|
| Financial Sanction Gate | Stage 4 | Stage 3C NOT complete | Loop back to Stage 2A |
| Final Sanction Gate | Stage 4 | BOTH Stage 2B AND Stage 3C complete | Proceed to Stage 5 |
| First Tranche Gate | Stage 7 | BOTH Stage 3A AND Stage 3B complete | Stage 7 opens |
| Credit Doc Gate | Stage 8B | BOTH Stage 3A AND Stage 3B complete | 8B opens |
| Branch Ops Gate | Stage 10 | BOTH Stage 8A AND Stage 9B complete | Stage 10 opens |
| BM Approval Gate | Pre-LOS | BM approves in-app | LOS entry |
| Primary Bank Account Gate | Pre-LOS Stage 10 | Toggle activated | Mobile app proceeds |

---

## PART 6 — ROLE MAP

### Complete Role Reference

| Role Code | Full Name | LOS Role Name | Stages Owned |
|-----------|-----------|---------------|-------------|
| SM | Sales Maker | SBLLAP - Sales Manager | 0, 5, 8A, OTC1A, POD1A |
| CPA | Credit Processing Associate | SBLLAP - Credit Officer | 1 |
| BCM | Branch Credit Manager | SBLLAP - Credit Manager | 2A, 6B, 7, 8B, OTC1B, T1, P1, POD1B **(8 stages — most loaded role)** |
| ACM/CCM | Senior Credit Manager | SBLLAP - Senior Credit Manager | 4, 6C, 9A, OTC1C, POD1C |
| SH/ZSM/BH | Sales Checker Hierarchy | SBLLAP - Senior Sales Manager (SH/ZSM/BH) | 6A1, 6A2, 6A3 |
| RCU | Risk Containment Unit | SBLLAP - RCU Manager | 3A, 9B, OTC1D, POD1D |
| LEGAL | Legal Vendor | SBLLAP - Legal Vendor | 3B only |
| TECHNICAL | Technical Vendor | SBLLAP - Technical Vendor | 3C only |
| BR OPS | Branch Operations | SBLLAP - Branch Ops Manager | 10, OTC2, T2, P2, POD2 |
| HUB/CR OPS | Hub / Central Ops | SBLLAP - Hub/Central Ops Manager | 11, OTC3, P3, POD3 |
| DAILY RECEIPTS | Daily Receipts Team | SBLLAP - Daily Receipts | 2B, C |
| SYSTEM | Automated Checks | — | Hunter Check, Property Dedupe, Screening & Risk Rating (all triggered at Stage 1 acceptance) |

### BCM Load — Why It Matters
BCM touches 8 distinct stages spanning pre-sanction credit work, document uploads, tranche management, physical file dispatch, and post-disbursement document collection. The workflow treats BCM as infinitely available — on the ground this is false. Any BCM capacity constraint creates multi-point drag across parallel tracks simultaneously.

### Vendor Stages — No Reject Action
Legal (3B) and Technical (3C) vendors cannot reject in the system. Their only actions are Complete Stage or Re-assign. **Adverse findings (bad title, low valuation) are communicated out-of-band — phone/email — with no automatic system flag or escalation trigger.** This is where valuation disputes and legal red flags get lost or delayed.

---

## PART 7 — THE 6 FIELD PROBLEMS

Documented from direct field observation — Delhi branch visit (Sales, CPA, Credit Manager interactions).

### Problem 1 — Query Loop Has No SLA and No Closure Signal
**What was observed:** Credit Manager raises a query on a case — it routes back to Sales via query module. Two failures compound:
- No SLA or breach mechanism on either side. Each works the query on their own schedule.
- Resolution does not close the loop. Even after Sales resolves, the CM does not act automatically. Sales has to follow up multiple times just to get an already-resolved query looked at.

**Who it affects:** Sales SM (left chasing), Credit Manager (attention has moved on), Customer (waits without knowing why).

**Current workaround:** Manual follow-up — calls, messages, walking over to credit desk. Personal pressure is the only mechanism.

**So what:** A 1-day query takes 4–6 elapsed days. Across 2–3 query cycles a typical case sees, this is one of the largest silent TAT contributors. Erodes Sales morale systematically.

**What solved looks like:** Every query has a visible SLA with breach status. Resolved queries auto-surface to the receiving party. The case moves on resolution, not on chasing.

---

### Problem 2 — Garbage Enters at the Sales Stage
**What was observed:** Credit Manager's direct assessment: most bad input originates at the sales stage. SEs don't understand downstream process needs and aren't equipped to judge what Credit will need. Combined with pressure to close leads fast, cases enter structurally underprepared.

**Who it affects:** Credit Manager (receives bad input, raises iterative queries), Sales (blamed downstream without knowing what "good" looks like), Customer (repeated rounds of document/information asks).

**Current workaround:** Credit absorbs downstream via iterative queries. Experienced CMs learn to anticipate gaps. Sales learns by trial and error across many cases.

**So what:** The downstream query loops in Problem 1 are **manufactured here**. Sales isn't withholding effort — they genuinely don't know what Credit needs. The incentive structure rewards speed-to-login over completeness. Nearly every avoidable query traces to this gap. The biggest source of rework sits at the very front of the funnel.

**Causal relationship:** P2 → P1 → P3. Fixing P1 and P3 without fixing P2 improves plumbing on a leaking pipe. Query volume doesn't drop — it just moves faster.

**What solved looks like:** Sales has in-context guidance on what a complete, acceptable submission looks like from Credit's lens — at the point of collection. Incentive structure does not reward speed-to-login at the expense of completeness.

---

### Problem 3 — No Query Ownership or SLA Visibility
**What was observed:** No display of who a query is assigned to or what its SLA is. Query exists in the system but is unaccountable — no name attached, no clock attached.

**Who it affects:** Both Sales and Credit (can't tell whose action is pending), Managers (can't escalate or prioritise what they can't see).

**Current workaround:** Chasing. Asking around to find who is holding the query is the only substitute.

**So what:** You cannot escalate, prioritise, or chase effectively when you don't know who holds the ball. This is the structural reason behind the "follow up multiple times" behaviour in Problem 1.

**Relationship to P1:** P3 is the visibility dimension of P1. Adding SLAs without ownership visibility = a clock no one watches. Adding ownership without auto-surface = ball still sits still after being returned. Both dimensions needed together.

**What solved looks like:** Every query visibly shows current owner, SLA, and status. Escalation becomes possible. Chasing becomes unnecessary.

---

### Problem 4 — No Unified Case Summary at the Decision Moment
**What was observed:** During the PD (Personal Discussion with customer), the Credit Manager had to open multiple files sequentially — Excel sheet, then several documents — before asking each relevant question. No single view brings technical analysis, legal analysis, and banking analysis together.

**Who it affects:** Credit Manager at the most important moment of the case — the customer-facing PD. Credit quality overall, because question quality depends on how well the CM holds scattered information.

**Current workaround:** Live document-archaeology — opening files one by one, holding fragmented information in their head, formulating questions on the fly in front of the customer.

**So what:** Fragments CM attention at the exact moment judgment matters most. A newer or less experienced CM asks weaker questions — feeds directly into weaker underwriting and, ultimately, default rate.

**Confirmed in LOS screens:** Stage 1 (Login Acceptance) has 10+ tabs with no consolidated summary view. The new LOS has digitised the information but not consolidated it. **Problem 4 is not solved in the current build.**

**What solved looks like:** A single consolidated case view — technical, legal, and banking analysis together. CM walks into PD with the full picture and can ask sharp, targeted questions without switching files.

---

### Problem 5 — Valuation Disputes Trigger an Avoidable Multi-Day Detour
**What was observed:** During PD, property value stated by customer didn't match the Technical Report. To resolve: SE and CM physically visited a nearby property dealer to gather local comparables. That also mismatched the Technical Report. Conclusion: raise a query to challenge the Technical Report — adding another full day. InCred already holds valuation data across a large number of properties.

**Who it affects:** Credit Manager and Sales (physical detour), Customer (waits), overall timeline.

**Current workaround:** Physical dealer visit + multi-day query to challenge Technical Report. Manual legwork of inconsistent quality. Dependent on a dealer being available and willing.

**So what:** The CM's instinct to triangulate was correct credit practice. But execution required a physical detour + multi-day query loop when the answer was likely already in InCred's own valuation data. Every valuation dispute is resolved through ad-hoc fieldwork.

**Nature of problem:** Data product gap, not a process gap. InCred's historical valuation data is not surfaced at the point of need. This is a "surface the right data at the right moment" problem.

**Manifests at:** Stage 3C (Technical Report upload), Stage 4 (when Credit Checker reviews), and Stage 2A (when BCM challenges the report).

**What solved looks like:** At the moment a valuation discrepancy surfaces, the CM sees InCred's area-average property rate triangulated from historical valuation data. Decision to challenge stays with CM; supporting evidence is instant, not via a physical detour.

---

### Problem 6 — Document Checker Stages Are Manual and Repetitive
**What was observed:** Checker stages involve assessing per-document whether it is relevant and good enough to proceed. For each document: is it the correct type? Is it complete? Is it acceptable? Strong candidate for Intelligent Document Processing (IDP).

**Who it affects:** Every checker role — CPA (Stage 1), Credit Doc Checker (Stage 9A), RCU (Stages 3A, 9B, OTC1D, POD1D), Branch Ops (Stage 10), Hub Ops (Stage 11), and all OTC/PDD checker stages. Approximately 8–10 checker touchpoints across the full flow.

**Current workaround:** Manual, document-by-document review at each checker stage.

**So what:** Reviewer time consumed on mechanical judgment. The routine pass-throughs — the bulk of documents, which are fine — occupy attention that should be reserved for genuine exceptions.

**Solution direction identified in field observation:** IDP — automated per-document extraction, classification, completeness check, legibility check. Detailed solutioning noted as pending.

**What solved looks like:** Routine document validity assessed automatically. Reviewers focus only on flagged exceptions.

---

## PART 8 — CAUSAL CHAIN MAP OF PROBLEMS

```
P2 (Garbage at Sales Stage)
    ↓ manufactures
P1 (Query Loop No SLA) + P3 (No Ownership Visibility)
    ↓ compounds into
    Multi-day TAT drag across cases
    Sales morale erosion
    Customer trust destruction

P4 (No Unified Case Summary) ← confirmed unsolved in new LOS
    → Weaker PD questioning → weaker underwriting → higher default risk

P5 (Valuation Disputes) ← data product gap
    → Manual legwork + multi-day query loops → avoidable TAT

P6 (Manual Document Checking) ← automation opportunity
    → Reviewer time on mechanical tasks → slower checker velocity
```

**Fixing P1+P3 without P2:** Better plumbing, same leak volume.  
**Fixing P4+P5+P6 in isolation:** Useful, but doesn't touch the root volume problem (P2 → P1 → P3).

---

## PART 9 — NEW LOS INTERFACE (Visual Reality)

From screen review of `new_los_screens.pdf` (21 pages):

### What the Interface Looks Like

**Left sidebar (always visible):** Persistent stage progress tracker showing all ~22 LOS stages with status indicators — Not Yet Triggered / Triggered / Completed. Green = done, blue = in progress, grey = pending. This gives credit managers a process-level view at all times.

**Application header:** Application ID, quick links to Collateral Module, Documents, Application Overview, Event Log.

**Tab navigation per stage:** Extensive horizontal tab bar at the top of each stage. Login Acceptance alone has 10+ tabs.

**Take Action panel:** Slide-in drawer from the right. Contains:
- Full cross-stage comment thread (audit trail — comments from ALL prior stages visible with timestamps and stage labels)
- "Add Your Comment" textarea
- File attachment upload
- Action buttons (context-sensitive per stage)

**Document review table:** Per-document rows with columns: Document Name, Applicant Type, Upload Date/Time, Status. Status is editable per document.

**IPF table:** Rows per IPF line item. Columns: Amount, Mode of Payment, Bank Details, Payment Status (Waived/Cleared), Verified IPF Amount.

**Bank Account section:** Lists accounts with account holder, bank, account type, IFSC, account opening date. AA vs. manual upload choice is presented as two options with "Most Used" label on AA.

### What the Interface Does NOT Have (Confirmed Gaps)

- No consolidated single-view of the case bringing together credit, legal, technical, and banking analysis
- No front-and-centre signal on the stage card showing which documents are PENDING without entering the Documents tab
- No dedicated case timeline view — audit trail only accessible inside the Take Action drawer
- No query ownership or SLA display visible in the screenshots

---

## PART 10 — ARCHITECTURAL TENSIONS (Things to Hold in Mind)

1. **Financial Sanction → commercial commitment before LTV confirmed.** Deliberate (keeps sales momentum, customer uses letter with suppliers), but credit is committed before valuation is locked. If Technical comes back lower, the sanctioned amount changes after the customer has made commitments.

2. **Stage 7 sets disbursement structure before 3C is guaranteed.** Tranche amount decided before property valuation is always confirmed. Rare but possible: Technical comes back after Stage 7, terms need revisiting.

3. **Vendor stages (3B, 3C) cannot reject in system.** Adverse findings travel out-of-band. No automatic system flag or escalation trigger. This is where red flags on legal title or low valuations can go silent.

4. **BCM is load-bearing across 8 stages.** The workflow assumes infinite BCM availability. A BCM bottleneck creates drag across parallel tracks simultaneously — a single-point-of-failure masquerading as a multi-step process.

5. **Post-disbursement POD loop restarts the entire 6-stage track per batch.** If PDDs trickle in (which is common for registered docs), each batch = a full 6-stage review cycle. 3 batches = 18 stage-completions of ops work.

6. **OTC and POD both have a "Sales direct upload" stream that is the weaker convergence dependency.** Sales' single upload step (no checker, no sub-chain) must complete before Branch Ops convergence — even when the full Credit/RCU chain is already done. Sales being slow on a single upload blocks everything.

7. **BM approval queue is invisible to LOS TAT.** The wait between mobile app Stage 18 submission and BM approval never shows in LOS-side metrics. A slow BM creates delay that looks like no-delay in the data.

8. **The new LOS has not solved Problem 4.** It has digitised data completeness but not decision readiness. The Credit Manager still navigates 10+ tabs to hold a case in their head.

---

## PART 11 — QUICK REFERENCE CHEAT SHEET

### Flow in One Line
```
Mobile App (18 stages + BM approval) → Stage 0 (Sales) → Stage 1 (CPA Login) → Stage 2A (BCM Credit) + Stage 2B (Ops IPF) → [3A RCU + 3B Legal + 3C Technical parallel] → Stage 4 (Sanction) → Stage 5 (Rate/Insurance) → Stage 6A (Sales Checker) → [Stage 7 (BCM Tranche)] → [Stage 8A + Stage 8B→9A→9B parallel] → Stage 10 (Branch Ops) → Stage 11 (Hub Ops + LMS Push) → [OTC + PDD + Tranches + Physical File + CERSAI parallel]
```

### Parallel Track Summary
| Track | Triggered from | Converges at | Has loop? |
|-------|---------------|-------------|-----------|
| Verification (3A+3B+3C) | Stage 2A | None (gates, not convergence) | No |
| Doc Upload (8A + 8B→9A→9B) | Stage 7 | Stage 10 | No |
| OTC Docs | Stage 11 | OTC2 (Branch Ops) | No |
| POD Docs | Stage 11 | POD2 (Branch Ops) | Yes — full track loops |
| Subsequent Tranches | Stage 11 | None (terminal at T2) | Yes — T1→T2 loops |
| Physical File | Stage 11 | None (terminal at P3) | No |
| CERSAI | Stage 11 | None (standalone) | No |

### The 4 Hard LOS Gates
1. **Final Sanction (Stage 4):** 2B + 3C both done
2. **First Tranche (Stage 7):** 3A + 3B both done
3. **Branch Ops (Stage 10):** 8A + 9B both done
4. **Hub Ops (Stage 11):** Stage 10 done → LMS Push + Autobooking

### Key Numbers
- Loan amount range: ₹1L – ₹1Cr
- Tenure: 24 – 180 months
- ROI: 11% – 26%
- IPF range in LOS: ₹500 – ₹10,000
- Min property value: ₹1L
- CERSAI deadline: 30 days from disbursement
- Typical case TAT: 30–60 days
- Query loop elapsed time: 4–6 days for 1 day of actual work
- Total LOS stages: 38

---

*Synthesised from all six source documents. Last updated: June 2026 session.*
