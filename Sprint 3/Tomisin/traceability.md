# Sprint 3 – Model Consistency and Requirements Traceability

**Project:** Bristol Regional Food Network  
**Group:** 31  
**Use Case:** Producer Product Listing and Inventory Management  
**Author:** Tomisin  
**Date:** 25 November 2026  
**Last updated:** 2 December 2026  
**Status:** Final review completed; limitations documented

## 1. Introduction

In this document, I look at how the original use case requirements are reflected in our i* models, strategic and operational BPMN diagrams, and Camunda implementation. I wanted to check whether the two functionalities we developed meet the original requirements and identify any gaps between the models and the implementation.

The two functionalities are:

- Product Listing and Validation.
- Inventory and Seasonal Availability Management.

## 2. Reviewed Artefacts

I reviewed the following artefacts:

- Use Case 1 requirements.
- Strategic Dependency (SD) model.
- Strategic Rationale (SR) model.
- Strategic BPMN model.

- Revised Product Listing and Validation operational BPMN (screenshot).
- Revised Inventory and Seasonal Availability Management operational BPMN (screenshot).

I also reviewed Khadija’s revised executable BPMN files in `Sprint 3/Khadija/BPMN`, the existing Camunda Forms and Hamna’s updated Python services in Sprint 2. I used my regression test results alongside Hamna’s testing evidence to check the implementation.

## 3. Requirements Traceability Matrix

| ID | Requirement | i* SR Element | Strategic BPMN | Operational BPMN | Implementation |
|---|---|---|---|---|---|
| REQ-01 | Submit product information | Provide Product Information | Submit Product Information | Enter Product Information | Form and validation fixture reviewed; TC-12 supports submission data handling, not live form execution. |
| REQ-02 | Validate product information | Validate Product Information | Product Management and Inventory Control | Validate Product details; Details Valid? | validateProduct.py; TC-01, TC-09 and TC-14 passed. DEF-01 corrected at unit level. |
| REQ-03 | Request correction of invalid information | Partial coverage through validation | Product Management and Inventory Control | Correct Product Information; return to validation | Correction path modelled; TC-15 passed for corrected input. Live loop not independently reproduced. |
| REQ-04 | Verify organic certification where applicable | Check Organic Certification If Applicable | Verify Organic Certification | Organic Certification Claimed; Request Organic Certification Verification; Certification Result? | verify_certification.py; TC-03 and TC-13 passed using simulated registry. |
| REQ-05 | Publish successfully validated products | Publish Approved Listing | Product Management and Inventory Control | Merge Publishing Paths; Publish Product | publishProduct.py; TC-03, TC-12 and TC-13 passed for publication decisions, not persistence. |
| REQ-06 | Update stock and seasonal availability | Update Inventory and Seasonal Availability | Update Stock and Seasonal Availability | Update Stock and Seasonal Information; Save Inventory Update | Inventory form and inventory_management.py; TC-04–TC-07 passed for availability logic. |
| REQ-07 | Validate inventory updates | Validate Inventory Update | Product Management and Inventory Control | Validate Inventory Update; Update valid?; Correct Inventory Information | inventory_management.py; TC-07 passed for invalid stock and dates. |
| REQ-08 | Mark zero-stock products as unavailable | Determine Product Availability | Product Management and Inventory Control | Stock Greater Than Zero? (No); Set Product Unavailable | TC-04 passed; zero stock returns OUT_OF_STOCK. |
| REQ-09 | Restore availability when eligible stock is replenished | Determine Product Availability | Product Management and Inventory Control | Stock Greater Than Zero? (Yes); Within Seasonal Period? (Yes); Set Product Available (eligibility assumed) | TC-05 passed for positive stock in season; restoration of an existing eligible listing not independently tested. |
| REQ-10 | Respect seasonal availability restrictions | Determine Product Availability | Product Management and Inventory Control | Within Seasonal Period? (No); Set Product Unavailable (partial: expiry without update not shown) | TC-05 boundary and TC-06 outside-season checks passed; automatic expiry remains unverified. |
| REQ-11 | Provide accurate product availability information | Accurate Product Availability Information | Customer Browsing and Ordering – partial coverage | Set Product Available / Set Product Unavailable (partial: customer-facing exchange not shown) | Availability status calculated; customer-facing propagation remains unverified. |
| REQ-12 | Handle verification service unavailability | Not explicitly represented | Not explicitly represented | Verification Timeout or Unavailable result; Set Listing Pending Verification (partial: recovery and notification not shown) | TC-08 and TC-16 passed for simulated downstream decisions; team evidence reports unavailable and timeout paths. Recovery and notification remain unverified. |

I assigned the requirement IDs to make it easier to link the models, implementation and tests. REQ-07 is a supporting design requirement I identified in the SR model.

From reviewing the diagrams, I found that nine requirements have a corresponding process path, although REQ-09 assumes the listing is eligible. Three requirements (REQ-10–REQ-12) are only partly covered. This is based on the diagrams, not on running the system. The implementation column shows what the later testing and code review support.

## 4. Model Consistency Review

### 4.1 Actor Consistency

I found the same four main actors in both the i* models and strategic BPMN: the Producer, Marketplace System, Customer and Organic Certification Verification Service.

The strategic BPMN also includes the External Payment Service. This makes sense because it covers the wider marketplace, while our use case focuses on product listings and inventory.

### 4.2 Functionality Consistency

Both selected functionalities align with the Product Management and Inventory Control subprocess identified in the strategic BPMN.

The interaction with the Organic Certification Verification Service is also represented through verification request and response message flows.

### 4.3 Identified Areas for Review

| ID | Observation | Recommended Action | Status |
|---|---|---|---|
| OBS-01 | Customer availability information is not explicitly exchanged in the strategic BPMN. | Review how product availability information is communicated to customers. | Open |
| OBS-02 | Two external quality dependencies in the SD model are not explicitly retained in the SR model. | Review consistency between the SD and SR representations. | Open |
| OBS-03 | The direction of the Valid Product Listing Published dependency requires verification. | Check dependency direction in the editable piStar model. | Open |
| OBS-04 | Certification service failure handling is not explicitly represented in the high-level models. | Timeout and unavailable-result paths are now shown in operational BPMN; team evidence reports timeout and unavailable paths; initial request failure remains unverified. | Partially addressed |
| OBS-05 | Interactions between marketplace subprocesses are not explicitly represented. | Review how product management supports customer browsing and other relevant processes. | Open |
| OBS-06 | Pending verification ends the current process instance; recovery and producer notification are not shown. | Confirm how pending listings are resumed and producers informed. | Open |
| OBS-07 | Product validation is represented by a general service task. | Allergen validation corrected and TC-01 passed; review remaining field-level rules. | Partially addressed |
| OBS-08 | Failure during the initial certification request is not explicitly shown. | Verify technical error handling separately from response timeout. | Open |
| OBS-09 | Seasonal availability is evaluated on inventory update. | Confirm how expiry is handled without a new update. | Open |
| OBS-10 | Listing approval and ownership are not explicitly checked in the inventory diagram. | Confirm eligibility and authorisation preconditions or service checks. | Open |
| OBS-11 | Saving inventory and setting availability are separate tasks. | Confirm how failures between tasks are handled to avoid inconsistent state. | Open |

These are areas I think need further checking. They are not all confirmed defects.

### 4.4 Operational BPMN Review

**Product Listing and Validation:** Valid non-organic submissions bypass certification and proceed to publication. Organic submissions require a verification result; valid results proceed to publication, invalid results return to correction, and unavailable results or timeout lead to pending verification. Invalid product details also return to correction and revalidation. The external service is represented by request and response message flows. This addresses the earlier exception-handling observation at design level, subject to OBS-06–OBS-08.

**Inventory and Seasonal Availability Management:** Invalid updates return to correction and revalidation. Valid updates are saved before checking stock and season. Zero stock or an out-of-season result leads to Set Product Unavailable; positive stock within season leads to Set Product Available. Replenishment follows the same decision path, assuming an eligible listing. Customer-facing propagation and expiry without an update remain to be confirmed (OBS-01, OBS-05, OBS-09–OBS-11).

Both diagrams separate the producer’s actions from the automated marketplace tasks. Neither directly shows how customers receive availability information, so this still needs checking during integration. My review here was a walkthrough of the diagrams rather than a live test.

## 5. Implementation and Testing Evidence

I kept my original baseline test and created a separate regression script because the validation and certification logic had changed. The Sprint 2 baseline returned 11 passes and one failure. On 2 December 2026, my local Sprint 3 regression run returned 14 passes with no failures. I added checks and changed the test inputs in the second suite, so the two pass rates are not a direct comparison of overall software quality.

One of the main issues I found during baseline testing was that the service accepted a product without allergen information (TC-01). After Hamna updated the validation logic, I tested a valid product and then removed or changed only its allergen field. The revised test passed, so I can mark DEF-01 as resolved at unit level. This checks the validation rule, but it cannot confirm that producers provide accurate allergen information or that the whole system complies with food law.

Hamna’s testing folder contains screenshots labelled as successful business logic (42 tests), worker (6 tests), and Camunda scenarios covering non-organic publication, invalid certification, certification correction, unavailable certification, timeout, available inventory, invalid dates, inventory correction, out-of-season inventory and zero stock. Hamna carried out these tests, not me. I used her screenshots as supporting evidence, but the filenames alone cannot confirm every input, variable or expected result.

Evidence: [baseline output](evidence/baseline-unit-tests.txt), [regression output](evidence/regression-unit-tests.txt), [regression script](test_regression.py), [test cases](test-cases.md), [test results](test-results.md), and [Hamna’s testing evidence](../Hamna/Testing/).

## 6. Remaining Limitations and Task 2 Readiness

There are still some areas I could not fully verify. These include how customers receive availability updates, whether product information is stored persistently, and how listing ownership and eligibility are checked. I would also like to check automatic seasonal expiry, how pending verification is resumed, how producers are notified, and what happens if saving inventory succeeds but updating availability fails. I have not independently tested authorisation, accessibility or audit controls. The earlier SD/SR observations also remain open until the models or design choices are checked.

For deployment, I recommend using the revised Sprint 3 BPMN files rather than the older Sprint 2 copies. The next integration checks should confirm that the correct processes are deployed, the workers connect successfully and the processes use consistent shared data. See [Task 2 readiness](task2-readiness.md) for the proposed integration considerations.

## 7. Conclusion

Overall, I found that our two functionalities generally align with the stakeholder goals, strategic processes, operational workflows and business logic I reviewed. I mapped all 12 requirements, although REQ-10–REQ-12 have partial model coverage and REQ-09 assumes listing eligibility. My regression tests helped confirm that the allergen validation issue had been corrected and that the tested business decisions worked as expected. Hamna’s testing adds evidence of workflow execution, although I did not run those live Camunda scenarios myself.

Based on the evidence available, I think the tested paths are ready to demonstrate, with the limitations above in mind. I cannot yet claim that every integration path or LESP control has been independently verified.

## 8. References

- Task 1 – Use Cases, Use Case 1.
- UFCFTR-30-3 – Task 1 Assessment Brief.
- DAESD Sprint 2 SD Model.
- DAESD Sprint 2 SR Model.
- Strategic BPMN – Sprint 1.
- Operational BPMN – Product Listing and Validation (revised screenshot).
- Operational BPMN – Inventory and Seasonal Availability Management (revised screenshot).

- Sprint 3 revised executable BPMN files and Sprint 2 Camunda Forms and updated Python services.
- Independent baseline and regression test outputs; Hamna’s Sprint 3 testing evidence.

