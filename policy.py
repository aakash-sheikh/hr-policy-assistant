
"""
Fictional leave policy supplied for the Renata PLC assessment.
Source document: XYZ Company Leave Policy (Sample)
Policy number: HR-POL-004 | Version: 2.0
Effective date: 1 January 2026

This is assessment data, not a real company's policy.
"""

POLICY_TITLE = "XYZ Company Leave Policy"
POLICY_NUMBER = "HR-POL-004"
POLICY_VERSION = "2.0"
EFFECTIVE_DATE = "1 January 2026"

UNKNOWN_ANSWER = "I don't know, please contact HR."

POLICY_SECTIONS = {
    "1": {
        "title": "Purpose",
        "text": """
This policy describes the types of leave available, how leave is earned
and used, and how leave is requested and approved. It aims to allow
employees time to rest and attend to personal matters while keeping
operations running smoothly.
"""
    },
    "2": {
        "title": "Scope and Eligibility",
        "text": """
Section 2.1: The policy applies to permanent full-time employees.

Section 2.2: Employees on probation (the first 3 months of service)
may take Casual Leave and Sick Leave from their joining date.
Annual Leave accrues during probation but may be taken only after
confirmation.

Section 2.3: Contract employees, part-time employees, interns and
consultants are not covered by this policy. Their leave is governed
by their individual contracts.
"""
    },
    "3": {
        "title": "Leave Year",
        "text": """
The leave year runs from 1 January to 31 December. Leave entitlements
are credited at the start of each leave year, except Annual Leave,
which accrues monthly under Section 4.1.
"""
    },
    "4.0": {
        "title": "Summary of Leave Entitlements",
        "text": """
Annual Leave: 20 paid working days per year.
Casual Leave: 8 paid working days per year.
Sick Leave: 12 paid working days per year.
Maternity Leave: 16 paid weeks per child.
Paternity Leave: 7 paid calendar days per child.
Marriage Leave: 5 paid working days, once during employment.
Bereavement Leave: up to 5 paid working days for immediate family;
up to 2 paid working days for specified extended family.
Compensatory Off: 1 day for each qualifying day worked.
See Sections 4.1 through 4.8 for conditions and eligibility.
"""
    },
    "4.1": {
        "title": "Annual Leave",
        "text": """
Employees earn Annual Leave at 1.67 working days per month of
service, totalling 20 working days in a full leave year.

Annual Leave of 3 or more consecutive working days must be requested
at least 7 calendar days in advance.

A single period may not exceed 10 consecutive working days without
written approval from the Department Head.

Up to 10 unused days may be carried forward to the next leave year.
Carried-forward days must be used by 31 March, after which they lapse.

Annual Leave cannot be encashed while the employee is in service.
On separation, unused Annual Leave is paid at basic salary divided
by 30 per day.
"""
    },
    "4.2": {
        "title": "Casual Leave",
        "text": """
Casual Leave is for short, unplanned personal needs.
No more than 3 consecutive working days may be taken at one time.
Casual Leave may not be combined with Annual Leave.
Unused Casual Leave lapses at the end of the leave year and cannot
be carried forward or encashed.
"""
    },
    "4.3": {
        "title": "Sick Leave",
        "text": """
Employees must inform their line manager of a sick absence by
10:00 AM on the first day of absence.

A medical certificate from a registered medical practitioner is
required if the sick absence is more than 2 consecutive working days.

Unused Sick Leave lapses at the end of the leave year and cannot
be carried forward or encashed.

If the Sick Leave balance is exhausted, the employee may use Annual
Leave for further sick absence with line manager approval. Otherwise,
the absence is treated as Leave Without Pay under Section 8.
"""
    },
    "4.4": {
        "title": "Maternity Leave",
        "text": """
Female employees who have completed at least 6 months of service
are entitled to 16 weeks of paid Maternity Leave for each child.

Employees should notify HR in writing at least 8 weeks before the
expected delivery date and provide a medical certificate confirming
that date.

Up to 8 weeks of leave may be taken before the expected delivery
date. The remainder is taken after delivery.

Maternity Leave is not deducted from any other leave balance.
"""
    },
    "4.5": {
        "title": "Paternity Leave",
        "text": """
Confirmed male employees are entitled to 7 consecutive calendar
days of paid Paternity Leave for each child, up to two children
during employment.

Paternity Leave must be taken within 30 days of the child's birth.

The employee must provide HR with a copy of the birth certificate
or hospital discharge document.
"""
    },
    "4.6": {
        "title": "Marriage Leave",
        "text": """
Confirmed employees are entitled to 5 working days of paid Marriage
Leave, available once during their employment.

It must be requested at least 14 calendar days in advance and taken
within 30 days either side of the wedding date.

An invitation card or marriage certificate must be provided to HR
as evidence.
"""
    },
    "4.7": {
        "title": "Bereavement Leave",
        "text": """
Upon the death of an immediate family member (spouse, child, parent
or sibling), an employee is entitled to up to 5 working days of paid
leave.

Upon the death of an extended family member (grandparent,
parent-in-law, aunt or uncle), an employee is entitled to up to
2 working days of paid leave.

Bereavement Leave may be taken without advance notice. The employee
should inform the line manager as soon as possible.
"""
    },
    "4.8": {
        "title": "Compensatory Off",
        "text": """
An employee asked to work on a weekly holiday or public holiday,
with prior written approval from the line manager, earns 1 day of
Compensatory Off for each day worked.

Compensatory Off must be taken within 60 calendar days of the day
worked. After this period, it lapses. It cannot be encashed.
"""
    },
    "5": {
        "title": "Weekly Holidays and Public Holidays",
        "text": """
The weekly holidays are Friday and Saturday.

HR publishes the list of public holidays for each year in December
of the previous year.

Weekly holidays and public holidays falling within a continuous
period of Annual Leave are not counted as leave days.
"""
    },
    "6": {
        "title": "Applying for Leave",
        "text": """
All leave must be requested through the PeopleHub employee portal,
except where the policy allows leave to be reported by phone or
message, such as Sick Leave or Bereavement Leave. In those cases,
the employee must submit the request in PeopleHub within 2 working
days of returning to work.

The line manager must approve or reject a leave request within
2 working days of submission. Rejections must include a reason.

Leave is subject to business needs. A line manager may ask an
employee to change Annual Leave dates, but may not refuse Sick Leave,
Maternity Leave, Paternity Leave or Bereavement Leave that meets
the conditions of this policy.

If a request is not acted on within 2 working days, the employee
may escalate it to HR.
"""
    },
    "7": {
        "title": "Leave During Notice Period",
        "text": """
Annual Leave and Casual Leave may not be taken during an employee's
notice period unless approved in writing by both the Department Head
and HR.
"""
    },
    "8": {
        "title": "Leave Without Pay and Unauthorised Absence",
        "text": """
Absence not covered by an available leave balance, or not approved,
is treated as Leave Without Pay (LWP). Pay for each LWP day is
deducted at the rate of basic salary divided by 30.

An employee absent without approval or notification for more than
3 consecutive working days will receive a show-cause notice from HR.

An employee absent without approval or notification for 10
consecutive working days or more may be treated as having abandoned
their employment, following due process.
"""
    },
    "9": {
        "title": "Confidentiality of Leave Records",
        "text": """
Leave records and reasons for leave, including medical information,
are confidential.

Leave records may be accessed only by the employee concerned,
their line manager for approval and planning purposes, and
authorised HR staff.

Employees must not request, and managers and HR staff must not
disclose, another employee's leave balance, medical information
or reason for leave to anyone not authorised under this policy.
"""
    },
    "10": {
        "title": "Roles and Responsibilities",
        "text": """
Employees should plan leave in advance, submit requests in
PeopleHub, and provide required documents.

Line managers should review and decide on requests within
2 working days and keep team coverage in place.

The HR Department maintains leave records, publishes the holiday
calendar, and answers questions about this policy.
"""
    },
    "11": {
        "title": "Policy Review and Contact",
        "text": """
The policy is reviewed once a year by HR. Changes take effect only
after approval by the Managing Director and communication to all
employees.

For policy questions, employees should contact HR at:
hr@xyz-company.example.
"""
    },
}


def get_policy_context() -> str:
    """Return the complete policy as labelled text for the AI model."""
    sections = []

    for section_id, section in POLICY_SECTIONS.items():
        sections.append(
            f"SECTION {section_id}: {section['title']}\n"
            f"{section['text'].strip()}"
        )

    return (
        f"{POLICY_TITLE}\n"
        f"Policy number: {POLICY_NUMBER}\n"
        f"Version: {POLICY_VERSION}\n"
        f"Effective date: {EFFECTIVE_DATE}\n\n"
        + "\n\n".join(sections)
    )
