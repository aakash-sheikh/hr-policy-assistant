# HR Policy Assistant

Live Demo:(https://hr-policy-assistant-ehhv9bsnjklof9kshhcw3u.streamlit.app/)

A rule-based prototype that answers employee questions using the fictional XYZ Company Leave Policy

## Overview

The HR Policy Assistant is a small rule-based prototype that answers employee questions about the fictional XYZ Company Leave Policy.

It provides policy-based answers, cites the relevant policy section where supported, uses a standard fallback for questions it cannot answer, and refuses requests for another employee's private leave information.

## Features

- Answers common questions about leave entitlements and procedures.
- Includes policy section references in supported answers.
- Returns the required fallback when the policy does not provide an answer: `I don't know, please contact HR.`
- Refuses requests for another employee's private leave information.
- Provides a simple Streamlit web interface.
- Does not require an external AI API key.

## Technology

- Python
- Streamlit
- Rule-based question matching

## Run locally

1. Install Python.
2. Open a terminal in the project directory.
3. Create and activate a virtual environment if desired.
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   python -m streamlit run app.py
   ```

6. Open the local URL shown in the terminal.

## Project structure

- `app.py` — Streamlit interface and question-answering rules.
- `policy.py` — Structured fictional leave-policy content.
- `guardrails.py` — Privacy checks and standard fallback.
- `tests/test_policy.py` — Policy-related tests.
- `docs/part_b.md` — Part B process-improvement note.
- `docs/test_log.md` — Assessment test log.
- `requirements.txt` — Python dependencies.

## Limitations

This is a rule-based prototype. It does not understand every possible phrasing, and questions outside its implemented rules may receive the fallback response. Privacy detection also relies on predefined patterns and should be tested carefully before any real-world use.

## Privacy and data handling

The application uses fictional policy information for this assessment. Do not enter real employee personal information or confidential company data.

## Assessment note

This prototype was developed for the AI Solutions Specialist – HR assessment. Its answers should be checked against the fictional policy before relying on them.
