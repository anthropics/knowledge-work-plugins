# Legal Response Templates & Template Creation Guide

> Companion reference extracted verbatim from `legal/skills/legal-response/SKILL.md` to keep hot-path Layer-1 context under 400 words while retaining 100% of example templates, sub-categories, and template-authoring instructions on demand.

## Response Categories

### 1. Data Subject Requests (DSRs)

**Sub-categories**:
- Acknowledgment of receipt
- Identity verification request
- Fulfillment response (access, deletion, correction)
- Partial denial with explanation
- Full denial with explanation
- Extension notification

**Key template elements**:
- Reference to applicable regulation (GDPR, CCPA, etc.)
- Specific timeline for response
- Identity verification requirements
- Rights of the data subject (including right to complain to supervisory authority)
- Contact information for follow-up

**Example template structure**:
```
Subject: Your Data [Access/Deletion/Correction] Request - Reference {{request_id}}

Dear {{requester_name}},

We have received your request dated {{request_date}} to [access/delete/correct] your personal data under [applicable regulation].

[Acknowledgment / verification request / fulfillment details / denial basis]

We will respond substantively by {{response_deadline}}.

[Contact information]
[Rights information]
```

### 2. Discovery Holds (Litigation Holds)

**Sub-categories**:
- Initial hold notice to custodians
- Hold reminder / periodic reaffirmation
- Hold modification (scope change)
- Hold release

**Key template elements**:
- Matter name and reference number
- Clear preservation obligations
- Scope of preservation (date range, data types, systems, communication types)
- Prohibition on spoliation
- Contact for questions
- Acknowledgment requirement

**Example template structure**:
```
Subject: LEGAL HOLD NOTICE - {{matter_name}} - Action Required

PRIVILEGED AND CONFIDENTIAL
ATTORNEY-CLIENT COMMUNICATION

Dear {{custodian_name}},

You are receiving this notice because you may possess documents, communications, or data relevant to the matter referenced above.

PRESERVATION OBLIGATION:
Effective immediately, you must preserve all documents and electronically stored information (ESI) related to:
- Subject matter: {{hold_scope}}
- Date range: {{start_date}} to present
- Document types: {{document_types}}

DO NOT delete, destroy, modify, or discard any potentially relevant materials.

[Specific instructions for systems, email, chat, local files]

Please acknowledge receipt of this notice by {{acknowledgment_deadline}}.

Contact {{legal_contact}} with any questions.
```

### 3. Privacy Inquiries

**Sub-categories**:
- Cookie/tracking inquiry responses
- Privacy policy questions
- Data sharing practice inquiries
- Children's data inquiries
- Cross-border transfer questions

**Key template elements**:
- Reference to the organization's privacy notice
- Specific answers based on current practices
- Links to relevant privacy documentation
- Contact information for the privacy team

### 4. Vendor Legal Questions

**Sub-categories**:
- Contract status inquiry response
- Amendment request response
- Compliance certification requests
- Audit request responses
- Insurance certificate requests

**Key template elements**:
- Reference to the applicable agreement
- Specific response to the vendor's question
- Any required caveats or limitations
- Next steps and timeline

### 5. NDA Requests

**Sub-categories**:
- Sending the organization's standard form NDA
- Accepting a counterparty's NDA (with markup)
- Declining an NDA request with explanation
- NDA renewal or extension

**Key template elements**:
- Purpose of the NDA
- Standard terms summary
- Execution instructions
- Timeline expectations

### 6. Subpoena / Legal Process

**Sub-categories**:
- Acknowledgment of receipt
- Objection letter
- Request for extension
- Compliance cover letter

**Key template elements**:
- Case reference and jurisdiction
- Specific objections (if any)
- Preservation confirmation
- Timeline for compliance
- Privilege log reference (if applicable)

**Critical note**: Subpoena responses almost always require individualized counsel review. Templates serve as starting frameworks, not final responses.

### 7. Insurance Notifications

**Sub-categories**:
- Initial claim notification
- Supplemental information
- Reservation of rights response

**Key template elements**:
- Policy number and coverage period
- Description of the matter or incident
- Timeline of events
- Requested coverage confirmation

## Template Management Methodology

### Template Organization

Templates should be organized by category and maintained in the team's local settings. Each template should include:

1. **Category**: The type of inquiry the template addresses
2. **Template name**: A descriptive identifier
3. **Use case**: When this template is appropriate
4. **Escalation triggers**: When this template should NOT be used
5. **Required variables**: Information that must be customized for each use
6. **Template body**: The response text with variable placeholders
7. **Follow-up actions**: Standard steps after sending the response
8. **Last reviewed date**: When the template was last verified for accuracy

### Template Lifecycle

1. **Creation**: Draft template based on best practices and team input
2. **Review**: Legal team review and approval of template content
3. **Publication**: Add to template library with metadata
4. **Use**: Generate responses using the template
5. **Feedback**: Track when templates are modified during use to identify improvement opportunities
6. **Update**: Revise templates when laws, policies, or best practices change
7. **Retirement**: Archive templates that are no longer applicable

## Template Creation Guide

When helping users create new templates:

### 1. Define the Use Case
- What type of inquiry does this address?
- How frequently does this come up?
- Who is the typical audience?
- What is the typical urgency level?

### 2. Identify Required Elements
- What information must be included in every response?
- What regulatory requirements apply?
- What organizational policies govern this type of response?

### 3. Define Variables
- What changes with each use? (names, dates, specifics)
- What stays the same? (legal requirements, standard language)
- Use clear variable names: `{{requester_name}}`, `{{response_deadline}}`, `{{matter_reference}}`

### 4. Draft the Template
- Write in clear, professional language
- Avoid unnecessary legal jargon for business audiences
- Include all legally required elements
- Add placeholders for all variable content
- Include a subject line template if for email use

### 5. Define Escalation Triggers
- What situations should NOT use this template?
- What characteristics indicate the matter needs individualized attention?
- Be specific: vague triggers are not useful

### 6. Add Metadata
- Template name and category
- Version number and last reviewed date
- Author and approver
- Follow-up actions checklist

### Template Format

```markdown
## Template: {{template_name}}
**Category**: {{category}}
**Version**: {{version}} | **Last Reviewed**: {{date}}
**Approved By**: {{approver}}

### Use When
- [Condition 1]
- [Condition 2]

### Do NOT Use When (Escalation Triggers)
- [Trigger 1]
- [Trigger 2]

### Variables
| Variable | Description | Example |
|---|---|---|
| {{var1}} | [what it is] | [example value] |
| {{var2}} | [what it is] | [example value] |

### Subject Line
[Subject template with {{variables}}]

### Body
[Response body with {{variables}}]

### Follow-Up Actions
1. [Action 1]
2. [Action 2]

### Notes
[Any special instructions for users of this template]
```
