# Sprint 3 – Test Results and Evaluation

**Project:** Bristol Regional Food Network  
**Group:** 31  
**Use Case:** Producer Product Listing and Inventory Management  
**Author:** Tomisin  
**Date:** 2 December 2026  
**Status:** Independent baseline and regression testing completed; group integration evidence available

## 1. Introduction

I carried out independent testing of the business logic for Product Listing and Validation and Inventory and Seasonal Availability Management. My aim was to check whether the implementation followed the requirements, identify any weaknesses and use the results to support my traceability and LESP evaluation.

I first tested the Sprint 2 implementation and then repeated the checks using an updated script against the combined Sprint 3 implementation. I kept the original results so that the changes could be traced.

## 2. Testing environment

| Component | Details |
|---|---|
| Operating system | macOS |
| Language and framework | Python 3, unittest |
| Baseline branch | hamna-DAESD |
| Baseline commit | `c5478939927badc4636e928973dbf3d08682fd45` |
| Regression version | Combined Sprint 3 implementation on Tomi-DAESD |
| Source folder | Sprint 2/Service Tasks and Business Logic |
| Test date | 2 December 2026 |
| Scripts | test_baseline.py and test_regression.py |

I used a separate Git worktree for the baseline so I could test Hamna's code without changing it. The regression script uses synthetic product data and fixes the availability evaluation date to 2 December 2026 so that seasonal tests are repeatable. The exact regression commit was not recorded in the terminal output.

## 3. Results summary

| Metric | Baseline | Revised regression suite |
|---|---:|---:|
| Automated checks | 12 | 14 |
| Passed | 11 | 14 |
| Failed | 1 | 0 |
| Pass rate | 91.67% | 100% |
| Execution time | 0.001 seconds | 0.001 seconds |

The original baseline was run twice with the same outcomes. The revised suite covers 13 of the 16 planned scenario IDs, with two checks for TC-05 and several subtests. Three scenario IDs remain untested independently. The suites differ in inputs and scope, so their pass rates should not be treated as a direct measure of overall system improvement.

## 4. Detailed test results

| ID | Scenario | Baseline | Regression | Regression finding |
|---|---|---|---|---|
| TC-01 | Missing or invalid allergens | FAIL | PASS | Missing, blank and invalid values rejected; valid declarations accepted |
| TC-02 | Unauthorised modification | Not run | Not run | Ownership and access controls not verified |
| TC-03 | Invalid certification | PASS | PASS | Simulated invalid certificate prevents publication decision |
| TC-04 | Zero stock | PASS | PASS | OUT_OF_STOCK returned |
| TC-05 | Positive stock within season | PASS | PASS (two checks) | AVAILABLE returned, including start and end dates |
| TC-06 | Positive stock outside season | PASS | PASS | OUT_OF_SEASON returned |
| TC-07 | Invalid inventory | PASS | PASS | Negative stock, reversed and missing dates rejected |
| TC-08 | Certification unavailable | PASS | PASS | Injected UNAVAILABLE status leads to pending verification and blocks publication |
| TC-09 | Repeatable validation | PASS | PASS | Equivalent valid inputs with different producer IDs return the same result |
| TC-10 | Form accessibility | Not run | Not run | Accessibility not independently assessed |
| TC-11 | Audit records | Not run | Not run | Persistent audit records not verified |
| TC-12 | Valid non-organic product | PASS | PASS | PUBLISHED decision returned |
| TC-13 | Valid organic product | PASS | PASS | Simulated valid certificate permits publication decision |
| TC-14 | Invalid prices | PASS | PASS | Negative, zero, missing, boolean, string and non-finite prices rejected |
| TC-15 | Corrected product information | PASS | PASS | Invalid price rejected and corrected input accepted |
| TC-16 | Certification timeout | Not run | PASS (decision only) | Injected TIMEOUT status leads to pending verification and blocks publication |

These are function-level checks, not full workflow tests. In particular, TC-05 checks availability calculations rather than a stored replenishment transaction, TC-15 does not execute the BPMN correction loop, and TC-08 and TC-16 do not trigger actual worker exceptions or message/timer events.

## 5. Defect register

### DEF-01 – Missing service-level allergen validation

| Attribute | Details |
|---|---|
| Module/function | validateProduct.py / validate_product() |
| Related test | TC-01 |
| Requirements | REQ-02, REQ-03, REQ-05 |
| LESP risk | R01 |
| Traceability observation | OBS-07 |
| Priority | High |
| Baseline status | Failed in two executions |
| Current status | Fix verified at unit level |

During baseline testing, I found that the validation function returned `productValid=True` even though the test product had no allergen information. I expected it to return False. I documented this as DEF-01 because required food information should be checked in the business logic as well as in the form.

Hamna subsequently added server-side allergen validation. For the regression test, I first checked that a valid product passed, then removed or changed only the allergen field. This made it possible to isolate the validation rule.

| Allergen input | Regression result |
|---|---|
| Missing, empty or whitespace only | Rejected |
| Null or numeric value | Rejected |
| 501 characters | Rejected |
| 500 characters | Accepted |
| None declared | Accepted |
| Milk | Accepted |

TC-01 passed in my local regression run. I can therefore mark the original missing-field defect as resolved at unit level. This does not establish that allergen declarations are factually correct, that the full workflow always prevents incomplete publication or that the system complies with all food legislation.

## 6. Source review findings

| ID | Finding | Current evaluation |
|---|---|---|
| F-01 | Missing service-level allergen validation | Fix verified by TC-01 |
| F-02 | Simulated certification verification | Valid and invalid registry responses tested; real external integration remains unverified |
| F-03 | Ownership and listing eligibility | Still require verification |
| F-04 | Date-dependent availability | Controlled evaluation date and boundary checks added |
| F-05 | Publication and availability decisions | Persistent storage and customer-visible outcomes remain unverified |

## 7. Evidence register

| ID | Evidence | Location/status |
|---|---|---|
| EV-01 | Independent baseline output | [baseline-unit-tests.txt](evidence/baseline-unit-tests.txt) |
| EV-02 | Baseline script | [test_baseline.py](test_baseline.py) |
| EV-03 | Baseline screenshot | Optional; not confirmed |
| EV-04 | Product listing workflow | [Hamna's testing evidence](../Hamna/Testing) |
| EV-05 | Inventory workflow | [Hamna's testing evidence](../Hamna/Testing) |
| EV-06 | Certification exception workflow | [Hamna's testing evidence](../Hamna/Testing) |
| EV-07 | Accessibility evaluation | Not executed independently |
| EV-08 | Independent regression output | [regression-unit-tests.txt](evidence/regression-unit-tests.txt) |
| EV-09 | Regression script | [test_regression.py](test_regression.py) |

## 8. Group integration evidence

Hamna was responsible for running Camunda and the Python workers. Her Sprint 3 testing folder contains screenshots labelled as successful non-organic publication, invalid certification, certification correction, unavailable certification, certification timeout, available inventory, invalid dates, inventory correction, out-of-season inventory and zero stock scenarios. It also contains screenshots labelled as 42 passing business logic tests and six passing worker tests.

These are supporting group artefacts, not tests I personally ran. I have not independently reproduced the live Camunda executions or verified every screenshot variable. I have kept the group results separate from my own unit test totals because the suites may overlap.

## 9. LESP evaluation

**Legal:** TC-01 shows that the missing-allergen validation weakness was corrected. The test does not prove the accuracy of producer declarations or full legal compliance. Authorisation remains unverified.

**Ethical:** TC-09 provides limited evidence of consistent validation for equivalent inputs. It does not establish fairness across all producers. TC-08 and TC-16 support the decision to hold unverified organic listings rather than publish them.

**Social:** The stock and seasonal checks support accurate availability decisions. Customer-facing accuracy, accessibility and reductions in food waste have not been independently demonstrated.

**Professional:** Keeping the baseline failure, documenting DEF-01 and repeating the tests after the fix provides a reproducible record of the improvement. I retained the existing qualitative LESP risk scores because these tests do not quantify real-world residual risk.

## 10. Reproducing the tests

Run the following from the repository root. To reproduce the historical baseline, create the worktree if it does not already exist:

```bash
git fetch --all
git worktree add --detach "../daesd-testing" c5478939927badc4636e928973dbf3d08682fd45
python3 "Sprint 3/Tomisin/test_baseline.py" "../daesd-testing/Sprint 2/Service Tasks and Business Logic"
```

The expected historical result is 11 passes and one failure. To run the revised regression suite and save the output:

```bash
python3 "Sprint 3/Tomisin/test_regression.py" "Sprint 2/Service Tasks and Business Logic" 2>&1 | tee "Sprint 3/Tomisin/evidence/regression-unit-tests.txt"
```

My local run returned `Ran 14 tests in 0.001s` followed by `OK`. Future runs should record the exact tested commit using `git rev-parse HEAD`.

## 11. Limitations and next steps

The independent tests do not execute the live Camunda workflows. Certification is simulated, and persistent storage, customer-facing publication, automatic seasonal expiry, authentication, authorisation, accessibility and audit controls require further verification. For Task 2, I recommend checking these controls and repeating the integration tests whenever the service interfaces or process definitions change.

## 12. Conclusion

My baseline testing identified a missing allergen validation check, with 11 out of 12 checks passing. After Hamna updated the service, I ran the revised regression suite and all 14 checks passed. The most useful outcome was being able to trace DEF-01 from the original requirement and LESP risk through to the correction and successful retest.

The results provide evidence that the tested business logic behaves as expected for the selected inputs. Together with the group's workflow evidence, they support Task 2 readiness, although the remaining integration and security controls still need verification.

## 13. Internal references

- [Test cases](test-cases.md)
- [Requirements traceability](traceability.md)
- [LESP evaluation](LESP.md)
- [Task 2 readiness](task2-readiness.md)
- [Business logic](../../Sprint%202/Service%20Tasks%20and%20Business%20Logic)
- [Hamna's Sprint 3 testing evidence](../Hamna/Testing)
