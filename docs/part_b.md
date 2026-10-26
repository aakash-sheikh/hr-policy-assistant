# Part B — Improving HR Leave Enquiries with AI

## Problem

HR teams often spend time answering repetitive employee questions about leave entitlements, application procedures, eligibility, and approval timelines. Handling these questions manually can delay responses and reduce the time HR staff have for more complex employee matters. Incorrect or inconsistent answers can also cause confusion.

## Proposed solution

Introduce an employee-facing HR Policy Assistant that answers routine questions using only the approved leave policy. It should provide concise answers with policy-section references and use the required fallback, “I don't know, please contact HR.”, when the policy does not support an answer. Requests for another employee's private leave information must be refused.

The current assessment prototype demonstrates this approach using predefined rules and a simple web interface. A future production version could use retrieval-augmented generation (RAG) to retrieve relevant passages from approved HR documents before generating a response.

## Tools and workflow

The prototype uses Python and Streamlit. Predefined question rules produce answers, while a privacy-checking function identifies certain requests for another employee's private information. The application does not require an external AI API key.

A future version could use an approved language model with retrieval, access controls, authentication, and an auditable HR knowledge base. Only authorized and up-to-date policy documents should be included.

## Risks and mitigations

- **Incorrect answers:** Restrict responses to approved policy content, cite the relevant section, test common questions, and direct unsupported queries to HR.
- **Privacy breaches:** Do not expose employee records through a general policy assistant. Require authentication and role-based authorization before any future integration with personal HR data.
- **Missed or misclassified questions:** Test different phrasings, review failure cases, and provide a clear escalation route to HR.
- **Outdated policy information:** Assign HR responsibility for reviewing and updating the approved policy source.

## Success metrics

Measure the percentage of test questions answered correctly with valid citations, the percentage of unsupported questions receiving the exact fallback, privacy-refusal success rate, employee satisfaction, HR enquiry volume, and average response time. Establish a baseline before rollout and monitor results regularly.

## Recommendation

Pilot the assistant using fictional or approved non-sensitive policy information. Have HR validate answers before wider deployment. Do not connect it to real employee leave balances or medical records until security, privacy, access controls, and governance have been reviewed.
