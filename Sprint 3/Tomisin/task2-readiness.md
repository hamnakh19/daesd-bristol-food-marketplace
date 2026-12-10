# Sprint 3 – Task 2 Integration Readiness

**Project:** Bristol Regional Food Network  
**Group:** 31  
**Use Case:** Producer Product Listing and Inventory Management  
**Author:** Tomisin  
**Date:** 2 December 2026  
**Last updated:** 10 December 2026
**Status:** Refined integration assessment; outstanding controls documented

## 1. Introduction

During Sprint 3, part of my responsibility was to review our existing models, business processes and implementation to assess how they could be carried forward into Task 2.

Our group focused on two functionalities:

- Product Listing and Validation.
- Inventory and Seasonal Availability Management.

The purpose of this assessment is to identify which components can be reused, how they connect to the wider marketplace and what improvements are needed before further integration.

I also used my requirements traceability matrix, LESP evaluation and independent testing results to support this assessment.

## 2. Model Consistency and Traceability

One of my main responsibilities was checking that our models remained consistent throughout the development process.

I reviewed the relationship between the i* SD and SR models, strategic BPMN and operational BPMN diagrams. This helped me understand how the original stakeholder requirements were represented at different stages of development.

For example, the producer's goal of successfully listing products is supported by tasks such as providing product information, validating the information and publishing approved listings. These tasks are represented in our Product Listing and Validation operational BPMN.

Similarly, the requirement to maintain accurate product availability is represented through inventory validation, stock checks and seasonal availability decisions.

Although most requirements are represented in our models, I identified some areas that need further attention:

- How updated product availability is communicated to customers.
- How pending certification cases are recovered or retried.
- How seasonal availability is updated when a producer does not submit an inventory update.
- Whether the remaining required product fields are checked by the validation service. Allergen validation has now been retested.

These observations are recorded in [traceability.md](traceability.md). Following lecturer feedback, I refined the SD and SR models to retain the same 17 external dependencies and explicitly represent allergen information, reliable organic claims, privacy and accessibility. See the [Refined SD and SR model folder](i%2Amodels%20update/). OBS-02 and OBS-03 are addressed at model level; the remaining operational and integration gaps are not closed by these changes.

Maintaining this traceability will be useful during Task 2 because changes to the implementation can be checked against the original requirements.

## 3. Reusable Components

Our existing work provides several components that could be reused during Task 2 rather than developed again from scratch.

| Component | Potential use in Task 2 |
|---|---|
| i* SD and SR models | Maintain an understanding of stakeholder goals and dependencies |
| Strategic BPMN | Guide integration with wider marketplace processes |
| Operational BPMN | Support further process automation |
| Camunda Forms | Collect product and inventory information |
| Product validation service | Validate new product submissions |
| Certification verification service | Support organic certification checks |
| Publication service | Determine whether products can be published |
| Inventory management service | Validate stock and calculate availability |
| Automated tests | Detect defects and regression failures |

Separating the Python business logic from the BPMN process makes the components easier to maintain and test independently.

For example, I was able to test the inventory availability logic without deploying the entire Camunda process. This is useful because individual components can be checked before they are integrated into the wider system.

However, successful unit testing alone does not guarantee that the components will work together correctly.

## 4. Data and Service Integration

### 4.1 Integration between our two functionalities

Product listing and inventory management are closely related. Once a producer successfully publishes a product, they should be able to update its stock and seasonal availability.

Both processes therefore need access to consistent product information.

The following data should be shared or referenced where appropriate:

| Data | Purpose |
|---|---|
| Product ID | Identify the correct product |
| Producer ID | Identify the product owner |
| Product name and description | Provide catalogue information |
| Price | Support customer purchasing |
| Allergen declaration | Support accurate customer information before purchase and at delivery |
| Farm origin and relevant product dates | Support food information and traceability |
| Stock quantity | Determine current inventory |
| Availability dates | Determine seasonal availability |
| Listing status | Identify whether a product is published or pending |
| Certification status | Identify whether organic claims have been verified |
| Availability status | Determine whether customers can purchase the product |
| Last updated timestamp | Support accountability and data consistency |

This is a proposed data structure for future integration, rather than a confirmed database schema.

An important distinction is that having stock does not necessarily mean a product should be available to customers.

For example, a product may have 50 units in stock but still be awaiting organic certification verification. In this situation, the inventory quantity should not automatically make the product available for purchase.

| Listing status | Stock | Seasonal status | Expected customer availability |
|---|---|---|---|
| Published | Positive | Within season | Available |
| Published | Zero | Within season | Unavailable |
| Published | Positive | Outside season | Unavailable |
| Pending verification | Positive | Within season | Unavailable |
| Unpublished | Positive | Within season | Unavailable |

These rules should be considered when connecting the two processes during Task 2.

### 4.2 Form, process and service consistency

For the automated processes to work correctly, the Camunda Forms, BPMN processes and Python workers need to use consistent interfaces.

The main areas that need checking are:

- Form field identifiers and process variable names.
- Data types passed between components.
- BPMN service task types and registered worker job types.
- Service output variables and gateway conditions.
- Certification results and error handling.
- Stock quantities and seasonal date formats.

A mismatch between any of these components could prevent the process from completing, even if the individual Python functions work correctly.

In my final static review, the eight service task types matched the worker registrations, the stock variable was consistent and the correction tasks referenced the existing forms. This supports interface consistency, but does not replace live execution testing. The Sprint 3 BPMN versions should be used for deployment rather than the older versions with the same process IDs.

### 4.3 Integration with the wider marketplace

Our functionalities also provide information needed by other business processes.

| Business process | Integration dependency |
|---|---|
| Customer Browsing and Ordering | Published products, prices, availability, allergen declarations and reliable organic information |
| Order Management and Fulfilment | Product identifiers, stock quantities and producer information |
| Payment Processing and Producer Settlements | Product prices, order and producer references; only necessary payment status/reference data |
| Food Quality Assurance and Traceability | Farm origin, allergens and certification information |
| Sustainability and Community Engagement | Seasonal availability and relevant inventory information |

For example, if a producer updates their stock quantity to zero, the customer ordering process should receive the updated availability information to prevent customers from ordering unavailable products.

Reliable shared data storage and agreed interfaces will be important when these processes are integrated.

### 4.4 Proposed integration acceptance checks

| Requirement | Proposed integration work | Acceptance evidence needed |
|---|---|---|
| LESP-01, LESP-02 | Carry producer allergen declarations from validation into the shared catalogue and ordering/delivery processes | Incomplete declarations blocked; accurate stored declarations displayed before purchase and available at delivery |
| LESP-03 | Carry certification and listing status into customer browsing | Pending or invalid claims cannot be published as verified; recovery and notification tested |
| LESP-04 | Enforce ownership and minimise personal data | TC-02 and security/retention checks; payment provider handles card data where appropriate, no retained security codes after authorisation |
| LESP-05, LESP-06 | Accessible producer forms and customer catalogue | TC-10 extended to customer views; keyboard and understandable feedback checks |
| REQ-06–REQ-11 | Shared product records and consistent availability decisions | Listing eligibility, zero stock, replenishment, expiry without update and customer propagation tested |
| REQ-12 | Handle request failure, timeout and pending recovery | Live exception, notification and controlled recovery tests |
| E3 / R10 | Appropriate audit history | TC-11, authorised identifiers, timestamps and retention checks |

These are proposed acceptance criteria, not completed tests. The shared product record is a proposed interface, not a confirmed database schema. The wider strategic BPMN should be reviewed with the team to agree how both selected operational processes connect to browsing, ordering and other subprocesses; no combined executable process is claimed here.

## 5. Independent Testing and Identified Issues

To evaluate our existing business logic, I developed an independent automated testing script with AI assistance using Python's unittest framework.

I tested the Sprint 2 implementation from Hamna's branch using a separate Git worktree. This allowed me to access and test the implementation without modifying my teammates' source code or affecting my own development branch.

**Testing date:** 2 December 2026

**Source branch:** hamna-DAESD

**Source commit:** c5478939927badc4636e928973dbf3d08682fd45

| Test outcome | Number |
|---|---:|
| Tests executed | 12 |
| Passed | 11 |
| Failed | 1 |
| Pass rate | 91.67% |

The successful checks covered selected product validation, certification decisions, publication decisions and inventory availability rules.

However, TC-01 failed because the product validation function accepted a product with missing allergen information.

The expected result was:

`productValid: False`

The actual result was:

`productValid: True`

This finding is important because allergen information relates to consumer safety and the legal considerations identified in my LESP evaluation.

Although the Camunda Form may prevent incomplete submissions, the underlying validation service should also check required information where applicable.

I recorded this issue as DEF-01 in `test-results.md`.

The tests were executed twice and produced the same pass and fail outcomes. The execution evidence is available in `evidence/baseline-unit-tests.txt`.

These results show that most of the tested baseline business logic behaved as expected. However, they do not confirm that the complete Camunda workflows are functioning correctly.

After Hamna updated the validation service, I ran my revised regression script locally against the combined implementation. All 14 checks passed, including TC-01. I therefore consider DEF-01 resolved at unit level. The revised suite uses improved test data and includes seasonal boundary checks, so its pass rate is not directly comparable with the original suite.

The regression output is saved in `evidence/regression-unit-tests.txt`. The exact tested commit was not recorded in that output.

Hamna also supplied group testing evidence for the Camunda workflows, including correction paths, certification exceptions and inventory availability. I did not personally execute those live workflows, so I have kept her evidence separate from my independent results. Certification timeout and unavailable-service checks in my suite cover downstream decisions only.

## 6. Integration Risks and LESP Considerations

Based on my model review and testing, I identified the following risks that should be considered before further integration.

| Risk | Priority | Recommended improvement |
|---|---|---|
| Inconsistent process variables | High | Retain the aligned interfaces and check them after changes |
| Incorrect service task and worker connections | High | Verify service interfaces |
| Incomplete product validation | High | Retain the verified allergen check and review remaining fields |
| Inconsistent listing and availability states | High | Check product eligibility before making it available |
| Certification service failure | High | Provide suitable recovery and retry mechanisms |
| Unverified persistent data storage | High | Establish reliable shared product records |
| Unauthorised inventory updates | High | Verify producer ownership and access controls |
| Outdated seasonal availability | Medium | Consider automatic availability updates |
| Insufficient technical documentation | Medium | Maintain setup and interface documentation |
| Regression failures | High | Retain and extend automated tests |

These priorities are based on my assessment of their potential impact. Not all of these risks have been confirmed as implementation defects.

### Legal

Product information, particularly allergens and organic certification claims, must be handled appropriately. Producer information should also be protected through suitable data protection and access controls.

### Ethical

Automated decisions should be consistent and transparent. Producers should receive understandable feedback when their product information is rejected.

### Social

Accessible forms can help producers with different levels of technical experience use the marketplace. Accurate stock and seasonal information may also help reduce unnecessary orders and food waste.

### Professional

Maintaining clear documentation, testing evidence and version-controlled source code supports responsible software development.

The original failed allergen validation test and successful retest demonstrate how LESP considerations can be connected to practical software testing rather than being treated only as theoretical concerns.

Further details are available in `LESP.md`.

## 7. Task 2 Readiness and Recommendations

Based on the work reviewed so far, I believe our existing models and business logic provide a useful foundation for Task 2.

However, several areas still require verification before the implementation can be considered fully integration-ready.

| Readiness area | Current status |
|---|---|
| Stakeholder and process models | Refined SD/SR available; wider BPMN integration review outstanding |
| Requirements traceability | Completed with documented observations |
| LESP evaluation | Completed with outstanding control verification |
| Independent baseline testing | Completed: 11 of 12 passed |
| Independent regression testing | Completed: 14 of 14 passed |
| Identified validation defect | Resolved at unit level |
| Final form and process consistency | Static review completed |
| Final service integration | Static interface review and supporting group evidence available |
| Shared product data storage | Unverified |
| End-to-end Camunda execution | Group evidence available; not independently reproduced |
| Security and ownership controls | Unverified |
| Task 2 integration dependencies | Identified; proposed acceptance checks in Section 4.4 |
| Customer allergen display and accessibility | Modelled; implementation unverified |

### Recommended next steps

Before the Task 1 live demonstration (post-submission):

- Confirm that the final Sprint 3 BPMN versions are used in the group demonstration.
- Keep the original baseline and revised regression evidence alongside the group workflow evidence.
- Record the tested commit for future reproducibility and document any remaining limitations.

During Task 2:

- Establish consistent product and producer identifiers.
- Agree a shared data structure for product and inventory information.
- Implement or verify reliable persistent storage.
- Connect product availability information to customer-facing processes.
- Verify authentication, authorisation and ownership controls.
- Improve certification recovery and seasonal availability handling.
- Continue automated regression testing as new functionality is introduced.

My assessment is that the existing components are suitable as a foundation for Task 2. The regression results and group evidence support this assessment, but shared storage, customer-facing availability, access controls, accessibility and audit records still need verification.

## 8. Conclusion

This assessment helped me understand how the different stages of our project connect, from stakeholder requirements and process modelling to business logic and testing.

One of the main lessons from my independent testing was that a process can appear correct at the modelling stage while still containing weaknesses in its implementation.

The allergen validation issue and its successful retest are an example of this. It shows why requirements traceability, LESP evaluation and practical testing need to be considered together.

Our existing models, processes and services provide a starting point for Task 2. However, consistent interfaces, shared product information, reliable exception handling and further testing will be necessary to support successful integration with the wider marketplace.

## Supporting Documents

- Task 1 Assessment Brief – UFCFTR-30-3.
- Task 1 Use Cases – Use Case 1.
- Group 31 refined Sprint 3 i* SD and SR models: [Refined SD and SR model folder](i%2Amodels%20update/).
- Group 31 Strategic and Operational BPMN diagrams.
- `traceability.md`
- `LESP.md`
- `test-cases.md`
- `test-results.md`
- `test_baseline.py`
- `evidence/baseline-unit-tests.txt`


- `test_regression.py`
- `evidence/regression-unit-tests.txt`
- [Hamna’s group testing evidence](../Hamna/Testing)
