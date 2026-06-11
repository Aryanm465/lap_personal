\# Knowledge Transfer Document: LAP Mobile App — Lead Creation & Pre-Login Flow  
   
\> \*\*Document Purpose:\*\* Comprehensive reference for the Loan Against Property (LAP) mobile application workflow covering all stages from lead generation through Sales Branch Manager approval. Intended for onboarding, agent training, and AI agent context ingestion.  
\>  
\> \*\*Scope:\*\* Pre-login acceptance stages only. This document covers Stage 1 through the final Branch Manager approval step.  
\>  
\> \*\*Audience:\*\* Sales Executives (SE), Relationship Managers (RM), Branch Managers (BM), onboarding teams, and AI agents processing LAP workflow context.  
   
\---  
   
\#\# Table of Contents  
   
1\. \[Process Overview\](\#process-overview)  
2\. \[Key Terminology & Definitions\](\#key-terminology--definitions)  
3\. \[Lead Sources & Conversion Benchmarks\](\#lead-sources--conversion-benchmarks)  
4\. \[Stage-by-Stage Workflow\](\#stage-by-stage-workflow)  
   \- \[Stage 1 — Lead Generation & Source Details\](\#stage-1--lead-generation--source-details)  
   \- \[Stage 2 — Primary Applicant Details\](\#stage-2--primary-applicant-details)  
   \- \[Stage 3 — CIBIL Consent (Primary Applicant)\](\#stage-3--cibil-consent-primary-applicant)  
   \- \[Stage 4 — Co-Applicant Details\](\#stage-4--co-applicant-details)  
   \- \[Stage 5 — CIBIL Pull (Co-Applicant)\](\#stage-5--cibil-pull-co-applicant)  
   \- \[Stage 6 — Primary Applicant Business Details\](\#stage-6--primary-applicant-business-details)  
   \- \[Stage 7 — Primary Applicant Additional Details\](\#stage-7--primary-applicant-additional-details)  
   \- \[Stage 8 — Co-Applicant Additional Details\](\#stage-8--co-applicant-additional-details)  
   \- \[Stage 9 — Initial Processing Fee (IPF)\](\#stage-9--initial-processing-fee-ipf)  
   \- \[Stage 10 — Bank Account Details\](\#stage-10--bank-account-details)  
   \- \[Stage 11 — Reference Details\](\#stage-11--reference-details)  
   \- \[Stage 12 — Property Details\](\#stage-12--property-details)  
   \- \[Stage 13 — Property Documents Upload\](\#stage-13--property-documents-upload)  
   \- \[Stage 14 — Application Form & eSign\](\#stage-14--application-form--esign)  
   \- \[Stage 15 — Primary Applicant Documents\](\#stage-15--primary-applicant-documents)  
   \- \[Stage 16 — Co-Applicant Documents\](\#stage-16--co-applicant-documents)  
   \- \[Stage 17 — Property & Business Visit with RM\](\#stage-17--property--business-visit-with-rm)  
   \- \[Stage 18 — Application Review & Submit\](\#stage-18--application-review--submit)  
5\. \[Post-Submission: Sales Branch Manager Approval\](\#post-submission-sales-branch-manager-approval)  
6\. \[Critical Rules & System Constraints\](\#critical-rules--system-constraints)  
7\. \[Known Friction Points & Edge Cases\](\#known-friction-points--edge-cases)  
8\. \[Field Validation Reference\](\#field-validation-reference)  
\---  
   
\#\# Process Overview  
   
The LAP mobile app facilitates the end-to-end pre-login acceptance journey for a Loan Against Property application. A Sales Executive (SE) uses this app in the field to capture all required information from the applicant, co-applicant, and property.  
   
\`\`\`  
Lead Generation  
      ↓  
Primary Applicant Capture (KYC \+ CIBIL)  
      ↓  
Co-Applicant Capture (KYC \+ CIBIL)  
      ↓  
Business \+ Additional Details  
      ↓  
Fee, Bank, References, Property  
      ↓  
Documents \+ eSign \+ Field Visit  
      ↓  
Application Submit (Stage 18\)  
      ↓  
Sales Branch Manager Approval (In-App)  
      ↓  
\[Eligible for Login Acceptance Stage\]  
\`\`\`  
   
\> \*\*Important:\*\* The application does NOT proceed to login acceptance unless the Sales Branch Manager explicitly approves it within the app. This is the final gate before underwriting begins.  
   
\---  
   
\#\# Key Terminology & Definitions  
   
| Term | Definition |  
|------|------------|  
| \*\*LAP\*\* | Loan Against Property — a secured loan where the borrower pledges immovable property as collateral |  
| \*\*SE\*\* | Sales Executive — field agent who uses the mobile app to capture leads |  
| \*\*RM\*\* | Relationship Manager — accompanies SE during property/business visit (Stage 17\) |  
| \*\*BM\*\* | Branch Manager (Sales) — approves the submitted application before login acceptance |  
| \*\*DSA\*\* | Direct Selling Agent — external channel partner generating leads |  
| \*\*DST\*\* | Direct Sales Team — in-house sales team generating leads |  
| \*\*CIBIL\*\* | Credit bureau score pulled to assess creditworthiness of applicant/co-applicant |  
| \*\*IPF\*\* | Initial Processing Fee — fee collected or waived at Stage 9 |  
| \*\*AA\*\* | Account Aggregator — digital framework to fetch bank statements with customer consent |  
| \*\*BT\*\* | Balance Transfer — moving outstanding loan balance to InCred for better terms |  
| \*\*eSign\*\* | Electronic signature on the application form sent via SMS link |  
| \*\*OCR\*\* | Optical Character Recognition — used to auto-fill PAN and Aadhaar data from scanned documents |  
| \*\*Application Number\*\* | Unique identifier generated after CIBIL is pulled at Stage 3 |  
| \*\*Login Acceptance\*\* | Post-approval underwriting stage; not covered in this document |  
   
\#\#\# Loan Type Definitions  
   
| Loan Type | Description |  
|-----------|-------------|  
| \*\*Fresh LAP\*\* | New loan against property with no existing liability transfer |  
| \*\*BT (Balance Transfer)\*\* | Transfer of outstanding loan from another lender to InCred for better terms |  
| \*\*Internal Top-Up\*\* | Additional loan amount from the current lender on top of an existing active loan |  
| \*\*BT \+ Top-Up\*\* | Combination of balance transfer and additional disbursement |  
   
\#\#\# Product Type Definitions  
   
| Product Type | Description |  
|--------------|-------------|  
| Samarth LAP Floating | Floating rate product under Samarth program |  
| Samarth LAP Fixed | Fixed rate product under Samarth program |  
| Samarth LAP Plus Fixed | Enhanced fixed rate product |  
| Samarth LAP Plus Floating | Enhanced floating rate product |  
| Samarth LAP Hybrid | Combined fixed \+ floating rate structure |  
   
\---  
   
\#\# Lead Sources & Conversion Benchmarks  
   
\- A typical SE canvasses \*\*10–15 establishments per day\*\*  
\- Of those, \*\*3–5 show interest\*\* (soft lead)  
\- \*\*1–2 convert to qualified leads\*\* (enter the app flow)  
\*\*Lead Channels:\*\*  
\- \*\*DSA\*\* (Direct Selling Agent) — external sourcing partners  
\- \*\*DST\*\* (Direct Sales Team) — internal field sales  
\---  
   
\#\# Stage-by-Stage Workflow  
   
\---  
   
\#\#\# Stage 1 — Lead Generation & Source Details  
   
\*\*What happens:\*\* The SE opens the app and begins capturing the loan application. This stage captures the source and product context of the lead.  
   
\#\#\#\# Fields Captured  
   
\*\*Source Details\*\*  
| Field | Type | Notes |  
|-------|------|-------|  
| Channel | Multi-select dropdown | DSA or DST |  
| Product Type | Dropdown | Samarth LAP variants (Floating, Fixed, Plus Fixed, Plus Floating, Hybrid) |  
| Program/Scheme | Dropdown | ABB, CM Assessment, etc. |  
   
\*\*Loan Details\*\*  
| Field | Type | Constraints |  
|-------|------|-------------|  
| Applied Loan Amount | Numeric | Min: ₹1 Lakh \\| Max: ₹1 Crore |  
| Applied Tenure | Numeric (months) | Min: 24 months \\| Max: 180 months |  
| Required ROI | Percentage | Min: 11% \\| Max: 26% |  
| Loan Rate Type | Dropdown | Fixed / Floating / Hybrid |  
| Loan Type | Dropdown | Fresh LAP / BT / Internal Top-Up / BT \+ Top-Up |  
| Applied Purpose of Loan | Dropdown | — |  
   
\---  
   
\#\#\# Stage 2 — Primary Applicant Details  
   
\*\*What happens:\*\* The SE captures full KYC details of the primary applicant. PAN and Aadhaar are captured via OCR scan. An OTP is sent to the applicant's mobile to proceed to CIBIL consent.  
   
\#\#\#\# Fields Captured  
   
| Field | Type | Notes |  
|-------|------|-------|  
| Applicant Type | Radio | Individual or Entity |  
| PAN Card | OCR Scan | Auto-fills PAN number, name, DOB. Photo with capture timestamp is auto-uploaded. Poor quality or blurry images are rejected — SE must re-upload |  
| PAN Number | Auto-filled | From PAN OCR |  
| Applicant Name | Auto-filled | From PAN OCR |  
| Date of Birth | Auto-filled | From PAN OCR |  
| Aadhaar Card | OCR Scan | Same OCR flow as PAN |  
| Father's Name | Text | Manual entry |  
| Permanent Address | Text | Manual entry |  
| Pincode | Numeric | — |  
| Locality | Text | — |  
| Mobile Number | Numeric | OTP sent to this number for CIBIL consent. \*\*Cannot be changed after OTP verification, even by backend tech\*\* |  
| Email ID | Text | — |  
| Employment Type | Dropdown | — |  
   
\> \*\*Critical Constraint:\*\* Once the mobile number is entered and CIBIL is pulled in Stage 3, the number is permanently locked in the system and cannot be changed by anyone, including backend tech.  
   
\---  
   
\#\#\# Stage 3 — CIBIL Consent (Primary Applicant)  
   
\*\*What happens:\*\* The OTP entered by the applicant triggers CIBIL consent. Upon successful CIBIL pull, the \*\*Application Number is generated\*\* and displayed on the LAP dashboard.  
   
| Event | Outcome |  
|-------|---------|  
| OTP verified | Proceeds to CIBIL pull |  
| CIBIL pulled successfully | Application Number created and shown on LAP |  
| Application Number | Permanent unique identifier for this loan application |  
   
\> \*\*Agent Note:\*\* The application number is the primary reference for all downstream tracking. Confirm it is visible on the LAP dashboard before proceeding.  
   
\---  
   
\#\#\# Stage 4 — Co-Applicant Details  
   
\*\*What happens:\*\* Co-applicant KYC is captured. Flow mirrors Stage 2 with one additional field.  
   
\#\#\#\# Fields Captured  
   
Same as Stage 2 (Primary Applicant), with the addition of:  
   
| Field | Type | Notes |  
|-------|------|-------|  
| Is PAN Available? | Toggle (Y/N) | Additional field specific to co-applicant |  
   
\> Only \*\*one co-applicant\*\* is added at this stage.  
   
\---  
   
\#\#\# Stage 5 — CIBIL Pull (Co-Applicant)  
   
\*\*What happens:\*\* CIBIL consent and pull for the co-applicant. Same process as Stage 3\.  
   
\---  
   
\#\#\# Stage 6 — Primary Applicant Business Details  
   
\*\*What happens:\*\* Business profile of the primary applicant is captured.  
   
\#\#\#\# Fields Captured  
   
| Field | Type | Notes |  
|-------|------|-------|  
| Business Name | Text | — |  
| Udyam Number | Text | Optional |  
| Nature of Business | Dropdown | — |  
| Industry | Dropdown | — |  
| Sub-Industry | Dropdown | Dependent on Industry selection |  
| Designation | Dropdown | — |  
| Years of Experience | Numeric | — |  
| Shareholding | Percentage/Text | — |  
| Business Address | Text | — |  
| Pincode | Numeric | — |  
| Landmark | Text | — |  
| No. of Years at Business Address | Numeric | — |  
| No. of Years in Business City | Numeric | — |  
| Ownership Type | Dropdown | Self Owned / Family Owned / Rented |  
   
\---  
   
\#\#\# Stage 7 — Primary Applicant Additional Details  
   
\*\*What happens:\*\* Supplementary personal details of the primary applicant.  
   
\#\#\#\# Fields Captured  
   
| Field | Type | Notes |  
|-------|------|-------|  
| Photo | Camera capture | Live photo of applicant |  
| Qualification | Dropdown | — |  
| Mother's Name | Text | — |  
| Marital Status | Dropdown | — |  
| Main Income Contributor | Toggle (Y/N) | — |  
| Differently Abled | Toggle (Y/N) | — |  
| Relationship with Key Promoter | Dropdown | — |  
| Permanent Address | Auto-filled | Pre-populated from Stage 2 |  
| No. of Years at Permanent Address | Numeric | — |  
| No. of Years in Permanent City | Numeric | — |  
| Ownership Type | Dropdown | Self Owned / Family Owned / Rented |  
   
\---  
   
\#\#\# Stage 8 — Co-Applicant Additional Details  
   
\*\*What happens:\*\* Same as Stage 7 for co-applicant. One additional optional step for educational details.  
   
\#\#\#\# Fields Captured  
   
Same as Stage 7 (Primary Applicant Additional Details), with the addition of:  
   
| Field | Type | Notes |  
|-------|------|-------|  
| Educational Details | Optional sub-form | Not mandatory |  
   
\---  
   
\#\#\# Stage 9 — Initial Processing Fee (IPF)  
   
\*\*What happens:\*\* Processing fee is either waived or collected from the customer.  
   
\#\#\#\# Two Modes  
   
| Mode | Description |  
|------|-------------|  
| \*\*Waived\*\* | Payable amount shown as ₹0. Adjusted via deduction from loan amount. Remarks field is mandatory when waived |  
| \*\*Collected Upfront\*\* | Customer pays the processing fee at this stage |  
   
\#\#\#\# CTAs Available (Upfront Collection Mode)  
   
| CTA | Action |  
|-----|--------|  
| Collect Payment | SE collects directly |  
| Send Payment Link | Payment link sent to customer for self-payment |  
   
\---  
   
\#\#\# Stage 10 — Bank Account Details  
   
\*\*What happens:\*\* Bank account and bank statements are captured. This stage supports both digital (Account Aggregator) and manual upload flows.  
   
\#\#\#\# Step-by-Step  
   
1\. \*\*Select applicant\*\* whose bank account is being added (Primary or Co-Applicant)  
2\. \*\*Select bank\*\* from the list  
3\. \*\*Choose statement fetch method:\*\*  
| Method | Description |  
|--------|-------------|  
| \*\*Account Aggregator (AA)\*\* \*(most used)\* | A link is shared with the customer. Customer logs in and consents to statement fetch. SE waits for confirmation |  
| \*\*Manual Upload\*\* | SE or customer uploads PDF or image of bank statement. System runs OCR to validate it is a genuine bank statement |  
| \*\*Manual Entry\*\* \*(fallback)\* | Used when AA fetch fails AND uploaded images/PDFs cannot be recognised as bank statements. SE enters bank account details manually (not statements). Images are still uploaded as supporting documents |  
   
\> \*\*Blocking Rule:\*\* The application \*\*cannot proceed past Stage 10\*\* unless the \*\*Primary Bank Account toggle is activated\*\*. This is a hard gate.  
   
\---  
   
\#\#\# Stage 11 — Reference Details  
   
\*\*What happens:\*\* Two personal/professional references for the primary applicant are captured.  
   
\- \*\*Minimum required:\*\* 2 references  
\- Fields typically include: Name, Relationship, Contact Number  
\---  
   
\#\#\# Stage 12 — Property Details  
   
\*\*What happens:\*\* Details of the property being pledged as collateral are captured. Map-based geolocation is triggered on proceeding.  
   
\#\#\#\# Fields Captured  
   
| Field | Type | Notes |  
|-------|------|-------|  
| Property Type | Dropdown | — |  
| Sub-Type of Property | Dropdown | Dependent on Property Type |  
| Usage of Property | Dropdown | — |  
| Property Ownership Type | Dropdown | — |  
| Name of Property Owner | Auto-populated | Populated from Primary or Co-Applicant name |  
| Name of Contact Person | Text | — |  
| Relationship with Main Applicant | Dropdown | — |  
| Phone Number to Contact | Numeric | — |  
| Plan Approval Available | Toggle (Y/N) | — |  
| Municipal Limits | Toggle (Y/N) | — |  
| Construction Stage | Dropdown | Under Construction (UC) / Ready to Use |  
| Land Area | Numeric | — |  
| Built-Up Area | Numeric | — |  
| Estimated Market Value | Numeric | Minimum: ₹1 Lakh |  
   
\> \*\*On Proceed:\*\* Google Maps API is launched. SE must pin the \*\*exact property location\*\* (lat/long) and confirm the property address.  
   
\---  
   
\#\#\# Stage 13 — Property Documents Upload  
   
\*\*What happens:\*\* Supporting documents for the property are uploaded. There is no fixed mandatory document count — even one document allows progression. However, there is no automated validation (unlike PAN/Aadhaar) to verify relevance of uploaded documents.  
   
\#\#\#\# Accepted Document Types  
   
| \# | Document Type |  
|---|---------------|  
| 1 | Parent Document |  
| 2 | Plan Approval |  
| 3 | Other Valuation-Related Docs |  
| 4 | Revenue Record / Tax Receipt |  
| 5 | Route Map / Sketch |  
| 6 | Images of Property (Exterior) |  
| 7 | Photos of Drawing/Living Rooms |  
| 8 | Photo of Kitchen |  
   
\> \*\*Agent Note:\*\* Multiple documents can be added. While the system allows single-document upload to proceed, field SOPs may require a minimum set. No automated tag-validation is performed on uploaded files.  
   
\---  
   
\#\#\# Stage 14 — Application Form & eSign  
   
\*\*What happens:\*\* A compiled application form is shared with the customer for signature.  
   
\#\#\#\# Two Options  
   
| Option | Flow |  
|--------|------|  
| \*\*eSign (preferred)\*\* | Link sent to customer's mobile via SMS. Customer opens link and signs digitally |  
| \*\*Download \+ Physical Sign\*\* | SE downloads the application form, customer signs physically, SE uploads the signed copy |  
   
\> If eSign link fails or customer is unable to sign digitally, the physical sign \+ upload fallback is used.  
   
\---  
   
\#\#\# Stage 15 — Primary Applicant Documents  
   
\*\*What happens:\*\* All primary applicant documents are displayed with previews for review. A declaration form must also be submitted.  
   
\#\#\#\# Key Requirement  
   
| Field | Mandatory |  
|-------|-----------|  
| Declaration Form | Yes — must be uploaded to proceed |  
   
All previously captured documents (PAN, Aadhaar, photos, etc.) are shown here with preview thumbnails.  
   
\---  
   
\#\#\# Stage 16 — Co-Applicant Documents  
   
\*\*What happens:\*\* All co-applicant documents are shown with previews. Financial proof is mandatory at this stage.  
   
\#\#\#\# Key Requirement  
   
| Field | Mandatory |  
|-------|-----------|  
| Financial Proof of Co-Applicant | Yes — mandatory to proceed |  
   
\---  
   
\#\#\# Stage 17 — Property & Business Visit with RM  
   
\*\*What happens:\*\* The SE physically visits the property and business premises with the RM. Geo-tagged photos are captured on-site.  
   
\#\#\#\# Photos Required  
   
| \# | Photo Description |  
|---|-------------------|  
| 1 | Front of the Property / House |  
| 2 | Living Room |  
| 3 | Kitchen |  
| 4 | RM with customer at collateral (property) premises |  
| 5 | SE with customer at business premises |  
   
\> \*\*Note:\*\* This visit is distinct from the Property Valuation (PD) visit. It is specifically the co-visit of SE \+ RM and is mandatory for application completeness.  
   
\---  
   
\#\#\# Stage 18 — Application Review & Submit  
   
\*\*What happens:\*\* The SE reviews the entire application — all 17 stages — in summary view. Upon confirmation, the application is submitted.  
   
\- \*\*CTA:\*\* Submit Application  
\- Submission triggers the application to move to the \*\*Sales Branch Manager's queue for approval\*\*  
\---  
   
\#\# Post-Submission: Sales Branch Manager Approval  
   
After Stage 18 submission, the application enters a \*\*mandatory approval step\*\* with the Sales Branch Manager (BM) before it becomes eligible for the login acceptance stage.  
   
\#\#\# How It Works  
   
| Step | Actor | Action |  
|------|-------|--------|  
| Application submitted | SE | Completes Stage 18 and taps Submit |  
| Application appears in BM queue | Sales Branch Manager | Reviews submitted application in the app |  
| BM approves in-app | Sales Branch Manager | Explicitly approves via the app |  
| Application eligible | System | Moves to Login Acceptance stage |  
   
\#\#\# Key Rules  
   
\- \*\*The BM must approve from within the app itself\*\* — no external approval mechanism  
\- \*\*Without BM approval, the application cannot proceed\*\* to login acceptance under any circumstances  
\- The BM is the direct manager of the SE who submitted the application  
\- This is the final gate in the pre-login workflow  
\---  
   
\#\# Critical Rules & System Constraints  
   
These are hard system constraints that cannot be overridden by any user, manager, or backend team:  
   
| Constraint | Details |  
|------------|---------|  
| \*\*Mobile number lock\*\* | Once mobile number is entered and CIBIL is pulled (Stage 3), the number cannot be changed — not by the SE, not by tech backend |  
| \*\*Application Number creation\*\* | Application Number is only generated after successful CIBIL pull in Stage 3 |  
| \*\*Primary bank account gate\*\* | Application cannot proceed past Stage 10 without activating the primary bank account toggle |  
| \*\*BM approval gate\*\* | Application cannot enter login acceptance without Sales Branch Manager approval post Stage 18 |  
| \*\*PAN/Aadhaar OCR rejection\*\* | Blurry or improperly framed PAN/Aadhaar images are rejected by OCR — SE must re-upload |  
| \*\*Co-applicant count\*\* | Only one co-applicant can be added in the current flow |  
| \*\*Loan amount floor\*\* | Minimum loan amount is Rs. 1 Lakh; minimum estimated property value is also Rs. 1 Lakh |  
   
\---  
   
\#\# Known Friction Points & Edge Cases  
   
| Stage | Friction Point | Workaround |  
|-------|---------------|------------|  
| Stage 2 | PAN/Aadhaar OCR fails on blurry photos | SE must recapture the document photo in better lighting |  
| Stage 3 | Mobile number cannot be corrected post-CIBIL | None — application must be started fresh if wrong number is entered |  
| Stage 10 | AA fetch fails | Fall back to manual upload; if that fails too, use manual account detail entry |  
| Stage 10 | Bank statement images not recognised as valid statements | Manual entry fallback; images still get uploaded as supporting docs |  
| Stage 13 | No automated document relevance check | SE must ensure correct documents are uploaded manually |  
| Stage 14 | eSign link fails for customer | Download application, get physical signature, upload scanned copy |  
| Stage 17 | RM unavailability | Field visit with RM is mandatory — rescheduling required |  
   
\---  
   
\#\# Field Validation Reference  
   
\#\#\# Numeric Field Limits  
   
| Field | Minimum | Maximum |  
|-------|---------|---------|  
| Applied Loan Amount | Rs. 1,00,000 (1 Lakh) | Rs. 1,00,00,000 (1 Crore) |  
| Applied Tenure | 24 months | 180 months |  
| Required ROI | 11% | 26% |  
| Estimated Property Market Value | Rs. 1,00,000 (1 Lakh) | — |  
   
\#\#\# Dropdown Fields Summary (for AI agents)  
   
The following fields are driven by dropdowns and do not accept free text:  
\- Channel, Product Type, Program/Scheme  
\- Loan Rate Type, Loan Type, Applied Purpose of Loan  
\- Applicant Type, Employment Type  
\- Nature of Business, Industry, Sub-Industry, Designation  
\- Qualification, Marital Status, Relationship with Key Promoter, Ownership Type  
\- Property Type, Sub-Type, Usage, Ownership Type, Construction Stage  
\---  
   
\*Document Version: 1.0 | Prepared for internal use | InCred Financial Services — LAP Mobile App\*  
   
