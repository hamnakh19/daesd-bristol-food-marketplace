# Sprint 3 – Test Results and Evaluation

**Project:** Bristol Regional Food Network  
**Group:** 31  
**Use Case:** Producer Product Listing and Inventory Management  
**Author:** Tomisin  
**Date:** 2 December 2026  
**Status:** Baseline source review completed – test execution pending

## 1. Introduction

This document records the testing outcomes, implementation findings and integration issues associated with the two selected functionalities:

- Product Listing and Validation.
- Inventory and Seasonal Availability Management.

The results correspond to the test cases defined in test-cases.md and support the requirements traceability and LESP evaluations.

## 2. Implementation Versions

| Version | Purpose | Status |
|---|---|---|
| Sprint 2 repository snapshot | Establish baseline behaviour and identify existing limitations | Source review completed |
| Sprint 3 implementation | Verify updated functionality and perform regression testing | Latest version awaiting review |

Results obtained from the Sprint 2 snapshot must not be interpreted as confirmation of the final Sprint 3 implementation.

## 3. Test Execution Summary

| Test ID | Scenario | Baseline result | Sprint 3 result |
|---|---|---|---|
| TC-01 | Missing allergen information | Not executed | Not executed |
| TC-02 | Unauthorised modification | Not executed | Not executed |
| TC-03 | Invalid organic certification | Not executed | Not executed |
| TC-04 | Zero stock | Not executed | Not executed |
| TC-05 | Replenishment within season | Not executed | Not executed |
| TC-06 | Replenishment outside season | Not executed | Not executed |
| TC-07 | Invalid inventory information | Not executed | Not executed |
| TC-08 | Certification service unavailable | Not executed | Not executed |
| TC-09 | Consistent validation | Not executed | Not executed |
| TC-10 | Form accessibility | Not executed | Not executed |
| TC-11 | Inventory audit records | Not executed | Not executed |
| TC-12 | Valid non-organic listing | Not executed | Not executed |
| TC-13 | Valid organic listing | Not executed | Not executed |
| TC-14 | Invalid product price | Not executed | Not executed |
| TC-15 | Correction and resubmission | Not executed | Not executed |
| TC-16 | Certification timeout | Not executed | Not executed |

## 4. Baseline Source Review Findings

| ID | Finding | Potential impact | Recommended action |
|---|---|---|---|
| F-01 | Product validation checks name, price and stock but does not independently check allergen information. | Incomplete product information may pass service-level validation. | Verify and strengthen server-side validation. |
| F-02 | Certification verification uses simulated results. | Successful verification does not establish genuine organic certification. | Document simulation limitations and future integration requirements. |
| F-03 | Inventory availability is calculated using stock and seasonal dates. Existing listing approval and ownership are not checked by this function. | Ineligible products may receive an available status unless protected elsewhere. | Verify eligibility and ownership controls across the implementation. |
| F-04 | Availability calculations depend on the current system date. | Date-dependent tests may produce different outcomes when repeated. | Use controlled evaluation dates for repeatable tests. |
| F-05 | Publication logic returns a listing status. Persistent publication is not demonstrated by this function alone. | A successful function result may not represent an actual published product. | Verify storage and customer-facing integration. |

These findings are based on static inspection of the Sprint 2 Python modules. They require further verification against the updated Sprint 3 implementation.

## 5. Detailed Test Execution Records

Each executed test will record:

- Test identifier.
- Implementation version.
- Execution date.
- Test input.
- Expected outcome.
- Actual outcome.
- Result classification.
- Evidence reference.
- Related findings or defects.

## 6. Evidence Register

| Evidence ID | Description | File | Status |
|---|---|---|---|
| EV-01 | Independent Python business logic testing | evidence/baseline-unit-tests.txt | Planned |
| EV-02 | Product listing process execution | To be recorded | Planned |
| EV-03 | Inventory management process execution | To be recorded | Planned |
| EV-04 | Certification exception handling | To be recorded | Planned |
| EV-05 | Form validation and accessibility | To be recorded | Planned |
| EV-06 | Sprint 3 regression testing | To be recorded | Planned |

## 7. LESP Evaluation

The baseline source review identifies potential limitations concerning:

- R01: Missing or incorrect allergen information.
- R02: Unauthorised product modification.
- R03: False organic certification claims.
- R04: Incorrect stock or seasonal availability.
- R08: Insufficient software testing.
- R09: Documentation and integration consistency.

These findings will inform the final LESP evaluation. Residual risk scores will not be reduced without supporting evidence.

## 8. Regression Testing

Following implementation updates, relevant tests will be repeated to verify that:

- Identified defects have been addressed.
- Existing functionality remains operational.
- Form variables and service interfaces remain consistent.
- Normal and exceptional process paths execute correctly.

## 9. Current Limitations

- Independent tests have not yet been executed.
- The reviewed source files originate from Sprint 2.
- Live Camunda execution has not yet been independently verified.
- Static source inspection does not establish successful end-to-end execution.
- Security, accessibility and audit controls require additional verification.

## 10. Conclusion

The initial source review has established a baseline for evaluating the business logic and identified areas requiring further investigation.

Independent testing and Sprint 3 regression testing will provide evidence for the final requirements traceability, LESP evaluation and Task 2 integration readiness assessment.

## 11. Internal References

- test-cases.md
- traceability.md
- LESP.md
- Group 31 Sprint 2 Service Tasks and Business Logic
- Group 31 Sprint 3 Operational BPMN diagrams