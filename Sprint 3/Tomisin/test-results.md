# Sprint 3 – Test Results and Evaluation

**Project:** Bristol Regional Food Network  
**Group:** 31  
**Use Case:** Producer Product Listing and Inventory Management  
**Author:** Tomisin  
**Date:** 2 December 2026  
**Status:** Baseline testing completed – Sprint 3 regression testing pending

## 1. Introduction

This document records independent testing outcomes, implementation findings and integration issues associated with the two selected functionalities:

- Product Listing and Validation.
- Inventory and Seasonal Availability Management.

The results correspond to the test cases defined in test-cases.md and support the requirements traceability, LESP evaluation and Task 2 integration readiness assessment.

## 2. Testing Environment and Implementation Version

| Component | Details |
|---|---|
| Operating system | macOS |
| Programming language | Python 3 |
| Testing framework | unittest |
| Source branch | hamna-DAESD |
| Source commit | c5478939927badc4636e928973dbf3d08682fd45 |
| Implementation version | Sprint 2 |
| Testing script | test_baseline.py |
| Testing date | 2 December 2026 |
| Testing approach | Independent unit-level testing |
| Evidence | evidence/baseline-unit-tests.txt |

A separate Git worktree was created to access the business logic implementation without modifying the original source files or interfering with individual development branches.

The baseline tests were executed twice, producing consistent pass and fail outcomes.

## 3. Baseline Test Execution Summary

| Metric | Result |
|---|---:|
| Planned test scenarios | 16 |
| Automated unit-level checks executed | 12 |
| Passed | 11 |
| Failed | 1 |
| Planned scenarios not yet tested | 4 |
| Unit-level pass rate | 91.67% |
| Recorded execution time | 0.001 seconds |

The pass rate applies only to the 12 executed unit-level checks. It does not represent overall system correctness or end-to-end process completion.

## 4. Detailed Test Results

| Test ID | Scenario | Expected outcome | Actual outcome | Unit-level result |
|---|---|---|---|---|
| TC-01 | Missing allergen information | Product rejected | Validation returned True | FAIL |
| TC-02 | Unauthorised modification | Access denied | Not evaluated | Not executed |
| TC-03 | Invalid organic certification | Invalid certification result | Expected result returned | PASS |
| TC-04 | Zero stock | Product unavailable | Expected availability result returned | PASS |
| TC-05 | Positive stock within season | Product available | Expected availability result returned | PASS |
| TC-06 | Positive stock outside season | Product unavailable | Expected availability result returned | PASS |
| TC-07 | Invalid inventory information | Invalid input rejected | Expected validation result returned | PASS |
| TC-08 | Certification unavailable | Pending verification decision | Expected result returned | PASS |
| TC-09 | Repeatable validation | Consistent decisions | Consistent results returned | PASS |
| TC-10 | Form accessibility | Accessible form interaction | Not evaluated | Not executed |
| TC-11 | Inventory audit records | Appropriate records available | Not evaluated | Not executed |
| TC-12 | Valid non-organic product | Publication permitted | Expected publication decision returned | PASS |
| TC-13 | Valid organic product | Publication permitted after verification | Expected publication decision returned | PASS |
| TC-14 | Invalid product prices | Invalid prices rejected | Expected validation results returned | PASS |
| TC-15 | Corrected product information | Corrected input accepted | Expected validation result returned | PASS |
| TC-16 | Certification timeout | Pending verification path | Not evaluated | Not executed |

These results represent selected business logic assertions associated with the planned test scenarios. Full process execution, persistent storage, user interaction and integration behaviour require separate verification.

## 5. Defect Register

### DEF-01 – Missing Service-Level Allergen Validation

| Attribute | Details |
|---|---|
| Defect ID | DEF-01 |
| Associated test | TC-01 |
| Affected module | validateProduct.py |
| Affected function | validate_product() |
| Related requirements | REQ-02, REQ-03, REQ-05 |
| Related LESP risk | R01 |
| Related traceability observation | OBS-07 |
| Priority | High |
| Status | Open in tested baseline |
| Reproducibility | Reproduced in two executions |
| Sprint 3 status | Awaiting verification |

**Description**

The product validation service accepts the test product despite missing allergen information.

**Expected result**

The service should reject incomplete product information where an allergen declaration is required.

**Actual result**

The validation function returned:

`productValid: True`

The automated test produced:

`AssertionError: True is not false`

**Potential impact**

Incomplete product information could pass service-level validation. If equivalent validation is not enforced elsewhere, this could allow incomplete information to progress towards publication.

This represents a potential food information, consumer safety and professional software quality concern.

**Recommended corrective action**

- Verify the allergen field identifier used by the Camunda Form.
- Implement appropriate service-level validation for required allergen declarations.
- Distinguish missing information from an explicit declaration that no allergens are present.
- Provide meaningful validation feedback.
- Repeat TC-01 following implementation changes.
- Verify that the complete BPMN correction path prevents incomplete publication.

**Limitation**

The failed test confirms a service-level validation gap in the tested baseline. It does not establish that an incomplete product can successfully pass the complete Camunda workflow or that a legal violation has occurred.

## 6. Baseline Source Review Findings

| ID | Finding | Potential impact | Recommended action |
|---|---|---|---|
| F-01 | Missing service-level allergen validation, supported by TC-01 | Incomplete product information may pass validation | Strengthen validation and repeat testing |
| F-02 | Simulated certification verification | Simulated results do not establish genuine certification | Document external integration requirements |
| F-03 | Product ownership and listing eligibility require additional verification | Unauthorised or ineligible products may receive incorrect updates | Verify authorisation and eligibility controls |
| F-04 | Date-dependent availability calculations | Tests may behave differently on different dates | Use controlled evaluation dates |
| F-05 | Publication decisions do not independently demonstrate persistent publication | Function-level success may not represent customer-visible publication | Verify storage and customer-facing integration |

F-01 is supported by executed automated testing. The remaining findings require further implementation and integration verification.

## 7. Evidence Register

| Evidence ID | Description | File | Status |
|---|---|---|---|
| EV-01 | Independent automated baseline testing | evidence/baseline-unit-tests.txt | Available |
| EV-02 | Automated testing source code | test_baseline.py | Available |
| EV-03 | Terminal screenshot | evidence/baseline-test-execution.png | Planned |
| EV-04 | Product listing workflow execution | To be recorded | Pending |
| EV-05 | Inventory management workflow execution | To be recorded | Pending |
| EV-06 | Certification exception workflow | To be recorded | Pending |
| EV-07 | Form accessibility and validation | To be recorded | Pending |
| EV-08 | Sprint 3 regression testing | To be recorded | Pending |

## 8. LESP Evaluation

### Legal considerations

The failed allergen validation test provides evidence of a potential weakness associated with R01. Appropriate validation is necessary to support the provision of required food information.

However, the unit-level result does not independently establish regulatory non-compliance.

### Ethical considerations

The repeatable validation check produced consistent outcomes. This provides limited evidence of deterministic behaviour but does not establish fairness across all producer circumstances.

### Social considerations

Successful stock and seasonal availability checks support the intended provision of accurate availability information.

Customer-facing accuracy and actual reductions in food waste have not been independently demonstrated.

### Professional considerations

Independent automated testing, reproducible evidence, version identification and defect documentation support professional software development practices.

The identified validation defect demonstrates the importance of critical evaluation and regression testing.

### Residual risk assessment

Existing LESP risk scores are retained until sufficient evidence demonstrates that relevant controls have been implemented and are effective across the complete system.

## 9. Sprint 3 Regression Testing Plan

| Test ID | Baseline unit result | Sprint 3 result |
|---|---|---|
| TC-01 | FAIL | Pending |
| TC-02 | Not executed | Pending |
| TC-03 | PASS | Pending |
| TC-04 | PASS | Pending |
| TC-05 | PASS | Pending |
| TC-06 | PASS | Pending |
| TC-07 | PASS | Pending |
| TC-08 | PASS | Pending |
| TC-09 | PASS | Pending |
| TC-10 | Not executed | Pending |
| TC-11 | Not executed | Pending |
| TC-12 | PASS | Pending |
| TC-13 | PASS | Pending |
| TC-14 | PASS | Pending |
| TC-15 | PASS | Pending |
| TC-16 | Not executed | Pending |

Regression testing will establish whether the updated implementation resolves identified defects without introducing failures in previously successful business logic.

## 10. Reproducing the Baseline Tests

From the repository root, retrieve the relevant branch information:

```bash
git fetch --all
```

Create a separate worktree using the exact tested commit:

```bash
git worktree add --detach "../daesd-testing" c5478939927badc4636e928973dbf3d08682fd45
```

This step is only necessary if the testing worktree does not already exist.

Execute the automated tests:

```bash
python3 "Sprint 3/Tomisin/test_baseline.py" "../daesd-testing/Sprint 2/Service Tasks and Business Logic"
```

To save execution evidence:

```bash
python3 "Sprint 3/Tomisin/test_baseline.py" "../daesd-testing/Sprint 2/Service Tasks and Business Logic" 2>&1 | tee "Sprint 3/Tomisin/evidence/baseline-unit-tests.txt"
```

The baseline execution produced 12 test results with one failure.

## 11. Limitations

- The tested implementation originates from Sprint 2.
- The automated checks evaluate individual business logic functions.
- Full Camunda process execution has not yet been independently verified.
- Persistent data storage and customer-facing publication require additional verification.
- Authentication, authorisation, accessibility and audit controls have not been fully evaluated.
- Certification results are simulated.
- The final Sprint 3 implementation requires regression and integration testing.
- Passing unit-level checks does not demonstrate complete requirements satisfaction.

## 12. AI Assistance Declaration

Generative AI was used to assist with drafting the automated testing script, structuring the test documentation and interpreting testing outcomes.

The testing script was executed independently by the author against the identified repository commit. The recorded outcomes were obtained from actual local terminal execution.

The original business logic implementation was not modified during independent testing.

## 13. Conclusion

Independent baseline testing was completed against the Sprint 2 business logic implementation.

Of the 12 executed automated checks, 11 passed and one failed, producing a unit-level pass rate of 91.67%.

The failed test identified a service-level allergen validation gap, directly supporting the requirements traceability and LESP risk evaluation.

The successful checks provide preliminary evidence of correct business logic for selected product validation, certification, publication and inventory availability decisions.

Final Task 2 integration readiness remains dependent on verification of the updated Sprint 3 implementation, regression testing and end-to-end process execution.

## 14. Internal References

- test-cases.md
- traceability.md
- LESP.md
- test_baseline.py
- evidence/baseline-unit-tests.txt
- Group 31 Sprint 2 Service Tasks and Business Logic
- Group 31 Sprint 3 Operational BPMN diagrams