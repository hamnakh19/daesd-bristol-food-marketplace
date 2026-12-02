# Sprint 3 – Individual Contribution

**Project:** Bristol Regional Food Network  
**Group:** 31  
**Student:** Tomisin  
**Use case:** Producer Product Listing and Inventory Management

## 1. Overview

During Sprint 3, I focused on model consistency, requirements traceability, LESP evaluation, independent testing and preparation for Task 2. My aim was to check whether our implementation met the original requirements and identify areas that needed improvement.

Our group worked on two functionalities: Product Listing and Validation, and Inventory and Seasonal Availability Management.

## 2. My contributions

I reviewed our i* SD and SR models, strategic BPMN and operational BPMN diagrams. I created a traceability matrix with 12 requirement identifiers and linked them to the implementation and testing evidence.

For the LESP evaluation, I considered issues such as allergen information, organic certification, data protection, accessibility and accountability. I documented 10 risks and linked them to relevant requirements and tests.

I prepared 16 test scenarios and used Python's built-in `unittest` framework to test the business logic independently. I also reviewed the interfaces between the forms, BPMN processes and services, and considered how these components could be reused in Task 2.

## 3. Testing results

| Test suite | Checks | Passed | Failed |
|---|---:|---:|---:|
| Sprint 2 baseline | 12 | 11 | 1 |
| Sprint 3 regression | 14 | 14 | 0 |

My baseline testing identified a missing allergen validation check (DEF-01). The service accepted a product without allergen information. After Hamna updated the validation logic, I ran a revised regression suite and all 14 checks passed on my Mac on 2 December 2026.

I kept the original failed test and its output to show how the issue was identified and corrected. DEF-01 is resolved at unit level. The revised suite covers 13 of the 16 planned scenario IDs, including two checks for TC-05. The suites have different inputs and coverage, so their pass rates are not directly comparable measures of overall system quality.

Hamna's workflow and worker testing provides separate supporting group evidence in [her testing folder](../Hamna/Testing). I did not independently run the live Camunda workflows.

## 4. Documentation and evidence

| File | Description |
|---|---|
| [traceability.md](traceability.md) | Requirement mappings and model consistency review |
| [LESP.md](LESP.md) | Legal, ethical, social and professional evaluation and risks |
| [test-cases.md](test-cases.md) | Planned scenarios and expected outcomes |
| [test-results.md](test-results.md) | Actual results, defect, retesting and limitations |
| [test_baseline.py](test_baseline.py) | Original independent testing script |
| [test_regression.py](test_regression.py) | Revised regression testing script |
| [task2-readiness.md](task2-readiness.md) | Integration readiness and recommendations |
| [baseline-unit-tests.txt](evidence/baseline-unit-tests.txt) | Original terminal output |
| [regression-unit-tests.txt](evidence/regression-unit-tests.txt) | Final regression terminal output |

## 5. Reproducing the tests

Run these commands from the repository root using Python 3.

### Original baseline

The baseline was tested against commit `c5478939927badc4636e928973dbf3d08682fd45` from Hamna's branch. I used a separate Git worktree so I could test the code without changing her branch.

```bash
git fetch --all
git worktree add --detach "../daesd-testing" c5478939927badc4636e928973dbf3d08682fd45
python3 "Sprint 3/Tomisin/test_baseline.py" "../daesd-testing/Sprint 2/Service Tasks and Business Logic"
```

If the worktree already exists at that commit, skip the creation command. The expected historical result is 11 passes and one failure.

### Sprint 3 regression

```bash
python3 "Sprint 3/Tomisin/test_regression.py" "Sprint 2/Service Tasks and Business Logic"
```

The recorded result was 14 passes. To capture a new run without replacing the original evidence:

```bash
python3 "Sprint 3/Tomisin/test_regression.py" "Sprint 2/Service Tasks and Business Logic" 2>&1 | tee "Sprint 3/Tomisin/evidence/regression-rerun.txt"
```

The exact commit for the recorded regression run was not captured in the terminal output.

## 6. Reflection and Task 2 readiness

One of the main things I learned was that having a correct process model does not necessarily mean the implementation behaves correctly. The allergen issue helped me understand why important validation checks need to exist in the business logic as well as in the forms.

I also learned how Git worktrees can be used to test another team member's code without interfering with their development branch. For Task 2, our existing models, processes and services provide a useful foundation, but we still need to consider how product information will be shared across the marketplace.

## 7. Limitations

My automated tests check individual business rules and decisions, not complete live workflows. The certification service is simulated, and the timeout test checks the resulting decision rather than the actual Camunda timer. Authorisation, accessibility, audit records, shared persistent storage, automatic seasonal expiry and customer-facing availability still need further verification.

## 8. AI assistance

I used ChatGPT to help develop the independent testing scripts,  explain the testing approach. I executed the tests locally and recorded the actual results. The documentation distinguishes my testing from the work completed by other group members.
