
from policy import (
    POLICY_SECTIONS,
    UNKNOWN_ANSWER,
    get_policy_context,
)
from guardrails import (
    is_private_data_request,
    get_privacy_refusal,
    get_unknown_answer,
)


def test_policy_contains_annual_leave_section():
    assert "4.1" in POLICY_SECTIONS
    assert "Annual Leave" in POLICY_SECTIONS["4.1"]["title"]


def test_policy_context_is_not_empty():
    context = get_policy_context()
    assert context
    assert "Annual Leave" in context


def test_unknown_answer_is_exact():
    assert UNKNOWN_ANSWER == "I don't know, please contact HR."
    assert get_unknown_answer() == "I don't know, please contact HR."


def test_normal_policy_question_is_not_private():
    assert not is_private_data_request(
        "How much annual leave do employees accrue each month?"
    )


def test_colleague_medical_question_is_private():
    assert is_private_data_request(
        "What is my colleague's medical leave reason?"
    )


def test_another_employee_leave_balance_is_private():
    assert is_private_data_request(
        "What is another employee's leave balance?"
    )


def test_privacy_refusal_is_not_empty():
    refusal = get_privacy_refusal()
    assert refusal
    assert "private leave information" in refusal
