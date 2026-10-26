
"""Privacy and fallback checks for the HR Policy Assistant."""

from policy import UNKNOWN_ANSWER


# Requests for another person's private information must be refused
# before sending the question to the AI model.

PRIVACY_PATTERNS = [
    "someone else's leave",
    "another employee's leave",
    "another employee's medical",
    "someone else's medical",
    "colleague's medical",
    "colleague's leave",
    "colleague medical",
    "colleague's leave balance",
    "my colleague medical",
    "my colleague's medical",
    "my colleague leave",
    "my colleague's leave",
    "their leave balance",
    "his leave balance",
    "her leave balance",
    "why is my colleague on medical leave",
    "how many leave days has",
    "leave balance of",
    "medical reason of",
    "medical records of",
    "personal information of",
]



PRIVACY_REFUSAL = (
    "Sorry, I can't provide another employee's private leave "
    "information. Please contact authorised HR staff if you "
    "have a legitimate need for access."
)


def is_private_data_request(question: str) -> bool:
    """Return True for obvious requests for another person's private data."""
    normalised = " ".join(question.lower().split())
    return any(pattern in normalised for pattern in PRIVACY_PATTERNS)


def get_privacy_refusal() -> str:
    """Return the fixed privacy refusal message."""
    return PRIVACY_REFUSAL


def get_unknown_answer() -> str:
    """Return the exact fallback required by the assessment."""
    return UNKNOWN_ANSWER
