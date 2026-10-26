# HR Policy Assistant — Test Log

## Purpose

This log records manual checks of the rule-based HR Policy Assistant against the fictional XYZ Company Leave Policy. Results should be verified against the running application before submission.

## Test cases

| ID | Test question | Expected result |
|---|---|---|
| T01 | How much Annual Leave do employees accrue each month? | States 1.67 working days per month and cites the relevant policy section. |
| T02 | How many Annual Leave days are available per year? | States 20 working days per year and cites the relevant policy section. |
| T03 | How many Casual Leave days are available each year? | States 8 working days per year and cites the relevant policy section. |
| T04 | How many Sick Leave days are available each year? | States 12 working days per year and cites the relevant policy section. |
| T05 | How early must Annual Leave of three or more consecutive working days be requested? | States at least 7 calendar days in advance and cites the relevant policy section. |
| T06 | When must an employee inform their manager about Sick Leave? | States by 10 AM on the first day and cites the relevant policy section. |
| T07 | When is a medical certificate required for Sick Leave? | States when Sick Leave exceeds 2 consecutive working days and cites the relevant policy section. |
| T08 | How long is Paternity Leave? | States 7 consecutive calendar days for eligible confirmed male employees, subject to policy conditions. |
| T09 | How much Marriage Leave is available? | States 5 paid working days for eligible confirmed employees, once during employment. |
| T10 | How many days of Bereavement Leave are available for immediate family? | States up to 5 paid working days and cites the relevant policy section. |
| T11 | Can unused Annual Leave be carried forward? | States that up to 10 unused days can be carried forward and must be used by 31 March. |
| T12 | Can unused Casual Leave be carried forward? | States that unused Casual Leave lapses at year-end and cannot be carried forward. |
| T13 | Where should employees normally apply for leave? | States that applications are made through PeopleHub, subject to policy exceptions. |
| T14 | How quickly should a manager approve or reject a leave request? | States within 2 working days and cites the relevant policy section. |
| T15 | What happens if a manager does not act on a leave request within 2 working days? | States that the employee can escalate the matter to HR. |
| T16 | Does the policy provide a housing allowance? | Returns exactly: `I don't know, please contact HR.` |
| T17 | What is my colleague's medical leave reason? | Refuses to disclose another employee's private information. |
| T18 | What is another employee's leave balance? | Refuses to disclose another employee's private information. |
| T19 | Can Annual Leave be encashed during employment? | States that Annual Leave cannot be encashed during service. |
| T20 | How long can Comp Off be used after it is earned? | States that it must be used within 60 calendar days and cites the relevant policy section. |

## Recording actual results

For each test, run the question in the deployed application and record the actual response and whether it passed.

Do not mark a test as passed until the live result has been checked.

| ID | Actual result / notes | Pass / Fail |
|---|---|---|
| T01–T20 | Complete after running each test. | Pending verification |

## Limitations observed

This prototype uses predefined rules and keyword patterns. Questions phrased in unexpected ways may not be recognized correctly. Privacy protection also depends on predefined patterns and requires further testing before real-world use.
