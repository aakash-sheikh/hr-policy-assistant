
"""Local HR Leave Policy Assistant — no API key required."""

import re
import streamlit as st

from guardrails import (
    get_privacy_refusal,
    get_unknown_answer,
    is_private_data_request,
)

st.set_page_config(
    page_title="HR Leave Policy Assistant",
    page_icon="📘",
    layout="centered",
)

st.title("📘 HR Leave Policy Assistant")
st.caption("Answers are based on the supplied sample leave policy.")

with st.expander("About this assistant"):
    st.write("Policy: XYZ Company Leave Policy")
    st.write("Policy number: HR-POL-004")
    st.write("Version: 2.0")
    st.write("Effective date: 1 January 2026")
    st.warning(
        "This is a policy-question prototype. "
        "Do not enter real employee personal or medical information."
    )


def normalise(text: str) -> str:
    """Normalise text for consistent matching."""
    text = text.lower().replace("’", "'")
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return " ".join(text.split())


def answer_question(question: str) -> str:
    """Return a concise answer to a recognised policy question."""

    q = normalise(question)

    # Privacy check always comes first.
    if is_private_data_request(question):
        return get_privacy_refusal()

    # Annual leave: monthly accrual must be checked before annual totals.
    if (
        ("annual" in q or "yearly leave" in q)
        and any(word in q for word in [
            "each month", "per month", "monthly", "accrue",
            "accrues", "accrual", "earn per month",
        ])
    ):
        return (
            "Employees earn Annual Leave at 1.67 working days "
            "per month of service. [Section 4.1]"
        )

    if (
        "annual" in q
        and any(word in q for word in [
            "how many", "how much", "entitlement", "per year",
            "each year", "yearly", "days do employees receive",
            "days am i entitled",
        ])
    ):
        return (
            "Eligible employees receive 20 paid working days of "
            "Annual Leave per full leave year. [Sections 4.0 and 4.1]"
        )

    if "annual" in q and any(word in q for word in [
        "carry forward", "carry over", "roll over",
    ]):
        return (
            "Up to 10 unused Annual Leave days may be carried forward. "
            "They must be used by 31 March, or they lapse. [Section 4.1]"
        )

    if "annual" in q and any(word in q for word in [
        "advance", "notice", "in advance", "how early",
    ]):
        return (
            "Annual Leave of 3 or more consecutive working days must "
            "be requested at least 7 calendar days in advance. "
            "[Section 4.1]"
        )

    if "annual" in q and any(word in q for word in [
        "consecutive", "maximum", "long",
    ]):
        return (
            "A single Annual Leave period may not exceed 10 consecutive "
            "working days without written approval from the Department "
            "Head. [Section 4.1]"
        )

    if "annual" in q and any(word in q for word in [
        "encash", "cash out", "payment on separation",
    ]):
        return (
            "Annual Leave cannot be encashed while an employee is in "
            "service. On separation, unused Annual Leave is paid at "
            "basic salary divided by 30 per day. [Section 4.1]"
        )

    # Casual leave.
    if "casual" in q and any(word in q for word in [
        "how many", "entitlement", "per year", "days",
    ]):
        return (
            "Employees have 8 paid working days of Casual Leave "
            "per year. [Section 4.0]"
        )

    if "casual" in q and any(word in q for word in [
        "combine", "combined", "annual leave together",
    ]):
        return (
            "Casual Leave may not be combined with Annual Leave. "
            "[Section 4.2]"
        )

    if "casual" in q and any(word in q for word in [
        "consecutive", "maximum", "at one time",
    ]):
        return (
            "No more than 3 consecutive working days of Casual Leave "
            "may be taken at one time. [Section 4.2]"
        )

    if "casual" in q and any(word in q for word in [
        "carry forward", "carry over", "unused", "encash",
    ]):
        return (
            "Unused Casual Leave lapses at the end of the leave year "
            "and cannot be carried forward or encashed. [Section 4.2]"
        )

    # Sick leave.
    if any(term in q for term in [
        "sick leave", "sickness", "sick absence",
    ]):
        if any(term in q for term in [
            "certificate", "medical note", "doctor",
        ]):
            return (
                "A medical certificate from a registered medical "
                "practitioner is required if sick absence exceeds "
                "2 consecutive working days. [Section 4.3]"
            )

        if any(term in q for term in [
            "inform", "notify", "tell my manager", "what time", "when",
        ]):
            return (
                "Employees must inform their line manager by 10:00 AM "
                "on the first day of sick absence. [Section 4.3]"
            )

        if any(term in q for term in [
            "how many", "days", "entitlement", "per year",
        ]):
            return (
                "Employees have 12 paid working days of Sick Leave "
                "per year. [Section 4.0]"
            )

        if any(term in q for term in [
            "carry forward", "carry over", "unused", "encash",
        ]):
            return (
                "Unused Sick Leave lapses at the end of the leave year "
                "and cannot be carried forward or encashed. [Section 4.3]"
            )

    # Maternity leave.
    if "maternity" in q:
        if any(term in q for term in ["how many", "how long", "duration", "weeks"]):
            return (
                "Eligible female employees with at least 6 months of "
                "service receive 16 paid weeks of Maternity Leave per "
                "child. [Section 4.0 and the maternity leave policy]"
            )

        return get_unknown_answer()

    # Paternity leave.
    if "paternity" in q:
        if any(term in q for term in ["how many", "how long", "duration", "days"]):
            return (
                "Confirmed male employees are eligible for 7 consecutive "
                "calendar days of Paternity Leave per child, for a maximum "
                "of 2 children during employment. [Paternity Leave policy]"
            )

        return get_unknown_answer()

    # Marriage leave.
    if "marriage" in q or "wedding leave" in q:
        return (
            "Confirmed employees may take 5 paid working days of Marriage "
            "Leave once during employment. The request must be made "
            "14 calendar days in advance, and the leave must be taken "
            "within 30 days either side of the wedding. [Marriage Leave policy]"
        )

    # Bereavement leave.
    if "bereavement" in q:
        return (
            "Bereavement Leave is up to 5 paid working days for immediate "
            "family and up to 2 working days for specified extended family. "
            "Notify the manager as soon as possible. [Bereavement Leave policy]"
        )

    # Compensatory off.
    if any(term in q for term in ["comp off", "compensatory off", "compensatory leave"]):
        if any(term in q for term in ["how long", "when", "within", "expire", "use"]):
            return (
                "Compensatory Off must be taken within 60 calendar days "
                "of the day worked; after that, it lapses. It cannot be "
                "encashed. [Section 4.8]"
            )

        return (
            "An employee earns 1 day of Compensatory Off for each day "
            "worked on a weekly or public holiday, provided prior written "
            "approval was given by the line manager. [Section 4.8]"
        )

    # Eligibility.
    if any(term in q for term in [
        "probation", "intern", "contract employee",
        "part time", "part-time", "consultant", "eligible",
    ]):
        if "probation" in q:
            return (
                "Employees on probation may take Casual Leave and Sick "
                "Leave from their joining date. Annual Leave accrues during "
                "probation but may be taken only after confirmation. "
                "[Section 2.2]"
            )

        return (
            "This policy covers permanent full-time employees. Contract "
            "employees, part-time employees, interns and consultants are "
            "not covered; their leave is governed by their individual "
            "contracts. [Sections 2.1 and 2.3]"
        )

    # Application and approval.
    if any(term in q for term in [
        "apply for leave", "leave application", "peoplehub",
        "submit leave", "request leave",
    ]):
        return (
            "Leave must be requested through the PeopleHub employee "
            "portal. Where Sick Leave or Bereavement Leave is initially "
            "reported by phone or message, the employee must submit the "
            "request in PeopleHub within 2 working days of returning. "
            "[Section 6]"
        )

    if any(term in q for term in [
        "manager approve", "approval time", "approve or reject",
        "how long to approve", "leave approval",
    ]):
        return (
            "The line manager must approve or reject a leave request "
            "within 2 working days. Any rejection must include a reason. "
            "[Section 6]"
        )

    if any(term in q for term in [
        "escalate", "no response", "not acted", "no decision",
    ]):
        return (
            "If a leave request is not acted on within 2 working days, "
            "the employee may escalate it to HR. [Section 6]"
        )

    # Weekly and public holidays.
    if any(term in q for term in [
        "weekly holiday", "public holiday", "friday", "saturday",
    ]):
        if any(term in q for term in [
            "annual leave", "counted", "count as leave",
        ]):
            return (
                "Weekly holidays and public holidays falling within a "
                "continuous period of Annual Leave are not counted as "
                "leave days. [Section 5]"
            )

        return (
            "The weekly holidays are Friday and Saturday. HR publishes "
            "the public holiday list for each year in December of the "
            "previous year. [Section 5]"
        )

    # Leave during notice period.
    if any(term in q for term in ["notice period", "resignation"]):
        return (
            "Annual Leave and Casual Leave may not be taken during the "
            "notice period unless both the Department Head and HR approve "
            "in writing. [Section 7]"
        )

    # Confidentiality.
    if any(term in q for term in [
        "who can access", "confidentiality", "confidential records",
        "access leave records",
    ]):
        return (
            "Leave records and reasons, including medical information, "
            "are confidential. Access is limited to the employee, their "
            "line manager for approval and planning, and authorised HR "
            "staff. [Confidentiality section]"
        )

    # Unsupported questions must use the exact required fallback.
    return get_unknown_answer()


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask a question about the leave policy")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    answer = answer_question(question)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.markdown(answer)
