# Sprint 3 – Individual Contribution

**Project:** Bristol Regional Food Network  
**Group:** 31  
**Student:** Tomisin  
**Use Case:** Producer Product Listing and Inventory Management

## 1. Overview

During Sprint 3, my responsibilities focused on model consistency, requirements traceability, LESP evaluation, independent testing and Task 2 integration readiness.

My main objective was to check whether our implementation reflected the original business requirements, identify areas requiring improvement and evaluate how our existing work could support further development in Task 2.

Our group focused on two functionalities:

- Product Listing and Validation.
- Inventory and Seasonal Availability Management.

## 2. My Contributions

### Model Consistency and Requirements Traceability

I reviewed our i* SD and SR models, strategic BPMN and operational BPMN diagrams to check how the original requirements were represented throughout development.

I created a traceability matrix containing 12 requirement identifiers and documented areas where further clarification or implementation verification was needed.

### LESP Evaluation

I evaluated the legal, ethical, social and professional considerations relevant to our marketplace.

This included food information accuracy, organic certification, data protection, accessibility, accountability and software reliability.

I also created a risk register and linked relevant risks to proposed test cases.

### Independent Testing

I prepared 16 test scenarios covering normal process execution, invalid inputs, boundary conditions, exception handling and relevant LESP controls.

With AI assistance, I developed an automated Python testing script and independently executed 12 unit-level checks against our Sprint 2 business logic.

The results were:

| Outcome | Number |
|---|---:|
| Tests executed | 12 |
| Passed | 11 |
| Failed | 1 |
| Pass rate | 91.67% |

The failed test identified a service-level allergen validation gap. The validation function accepted a product with missing allergen information.

I documented this issue as DEF-01 and linked it to the requirements traceability matrix and LESP risk register.

### Task 2 Integration Readiness

I reviewed how our existing models, processes and services could be reused during Task 2.

I identified integration requirements relating to shared product information, consistent process variables, service interfaces, inventory availability and connections to other marketplace processes.

## 3. Documentation and Evidence

| File | Description |
|---|---|
| [traceability.md](traceability.md) | Requirements mappings and model consistency observations |
| [LESP.md](LESP.md) | Legal, ethical, social and professional evaluation |
| [test-cases.md](test-cases.md) | Detailed test scenarios and expected outcomes |
| [test-results.md](test-results.md) | Actual testing outcomes, defects and limitations |
| [test_baseline.py](test_baseline.py) | Independent automated testing script |
| [task2-readiness.md](task2-readiness.md) | Integration readiness assessment and recommendations |
| [baseline-unit-tests.txt](evidence/baseline-unit-tests.txt) | Actual terminal output from baseline testing |

## 4. Reproducing the Baseline Tests

The tests were executed using Python's built-in unittest framework on macOS.

**Tested branch:** hamna-DAESD

**Tested commit:** c5478939927badc4636e928973dbf3d08682fd45

I used a separate Git worktree to test the business logic without modifying my teammates' source code.

From the repository root, retrieve the remote branch information:

```bash
git fetch --all
```

Create a separate checkout of the tested implementation:

```bash
git worktree add --detach "../daesd-testing" c5478939927badc4636e928973dbf3d08682fd45
```

If the testing worktree already exists at this commit, this step can be skipped.

Run the automated tests:

```bash
python3 "Sprint 3/Tomisin/test_baseline.py" "../daesd-testing/Sprint 2/Service Tasks and Business Logic"
```

To save the execution output:

```bash
python3 "Sprint 3/Tomisin/test_baseline.py" "../daesd-testing/Sprint 2/Service Tasks and Business Logic" 2>&1 | tee "Sprint 3/Tomisin/evidence/baseline-unit-tests.txt"
```

The baseline execution produced 11 successful checks and one failure.

The failed test is intentionally retained as evidence of the identified validation issue.

## 5. Current Progress

- [x] Model consistency review.
- [x] Requirements traceability matrix.
- [x] LESP evaluation and risk register.
- [x] Detailed test plan.
- [x] Independent automated testing script.
- [x] Sprint 2 baseline testing.
- [x] Testing evidence and defect documentation.
- [x] Preliminary Task 2 integration readiness assessment.
- [ ] Final Sprint 3 implementation review.
- [ ] Sprint 3 regression testing.
- [ ] End-to-end integration verification.
- [ ] Final readiness assessment.

## 6. Reflection

One of the main things I learned during Sprint 3 was that having a correct process model does not necessarily mean the implementation behaves correctly.

My independent testing identified an allergen validation issue that was not immediately apparent from reviewing the BPMN diagrams.

This helped me understand the importance of connecting requirements, LESP considerations and practical testing.

I also learned how Git worktrees can be used to test another team member's implementation without interfering with their development branch.

These skills will be useful during Task 2, particularly when integrating different components and checking that changes do not introduce new defects.

## 7. Limitations

The recorded automated testing results relate to the Sprint 2 business logic rather than the final Sprint 3 implementation.

Although most of the tested functions behaved as expected, further testing is required to confirm successful Camunda process execution, service integration and customer-facing behaviour.

The organic certification service is simulated, and some security, accessibility and audit controls remain unverified.

