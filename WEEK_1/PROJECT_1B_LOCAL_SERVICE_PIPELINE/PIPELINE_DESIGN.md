# Project 1B — Pipeline design and feasibility judgement

## Service selected (confirm after interview)
A university admissions/student-affairs enquiry desk. This is a proposed case study; the interview has not yet been conducted.

## Four-stage pipeline

| Stage | Proposed operation | Main local difficulty | Safeguard |
|---|---|---|---|
| 1. Collection | Receive email/web-form enquiries; staff may manually copy an enquiry into an approved queue | WhatsApp/email data is confidential; consent and access rights; duplicated threads | Use an approved institutional channel; do not scrape private groups; minimise retention |
| 2. Preprocessing | Remove signatures, email addresses, phone numbers and IDs; detect language; normalise whitespace and URLs | French/English switching, abbreviations, misspellings, attached documents | Redact identifiers at ingestion; preserve original securely outside public repo |
| 3. Representation | TF-IDF or multilingual sentence embeddings; retain language metadata | Low-resource/local expressions and short ambiguous messages | Start with transparent keyword + TF-IDF baseline; measure language-specific errors |
| 4. Modelling/routing | Assign one of eight enquiry categories and confidence; low-confidence items go to staff | Categories overlap; errors can delay applications or expose private details | Human review; no automatic admission, rejection, fee or eligibility decisions |

## Eight proposed categories
Admissions requirements; fees/payments; deadlines; required documents; portal/technical support; application status; scholarships/financial aid; international applicant/language questions. Validate or revise these with the interviewee.

## Interview requirement
Interview one person who performs the work. Ask the ten questions in `data/interview_notes_template.csv`. Record date, role (not personal name), consent to take notes and whether the interviewee approved anonymised use in coursework. Do not record confidential applicant data.

## Message sample
`data/reconstructed_messages.csv` contains 30 constructed examples based on common admissions enquiries. They are not real messages. If real messages cannot be shared, keep these as documented reconstructions informed by the interview.

## Hardest stage
For this service, collection and governance are likely the hardest stages: messages contain personal and educational information, access permission is not implied by an administrator's permission, and the system needs an agreed routing taxonomy. This judgement must be checked against the interview.

## Feasibility verdict
**Build a narrower version:** a staff-facing triage tool for the five most frequent routine enquiry types, with a human reviewing every proposed route. Keep complaints, fee disputes, eligibility decisions, admissions outcomes and unclear messages with staff. Re-label monthly during the admissions season. Do not deploy to real users without supervisor approval.

## Expected operational benefit
The system may reduce repetitive reading and forwarding, but it does not justify reducing staff until a controlled pilot measures handling time, routing accuracy, escalation rate and workload. The current evidence is insufficient to promise that three staff can become two.

## Three anticipated pipeline failure cases to test in the classroom walkthrough
1. **Ambiguous enquiry:** “I paid yesterday and still have no update.” This could concern an application fee, a missing acknowledgement or application status. Route to a human unless context resolves it.
2. **Sensitive request:** a message includes an applicant's full name, ID number or payment reference. Redact before model processing and keep the original only in the institution's approved secure system.
3. **Urgent or out-of-scope complaint:** a message alleges a serious staff problem or requests an admissions decision. Do not force it into a routine FAQ category; escalate to the responsible staff member.

These are designed test cases, not observed real messages. Replace or supplement them with anonymised cases informed by the staff interview.
