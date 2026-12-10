# Sprint 3 – Model Consistency and Requirements Traceability

## 1. Introduction

In this document, I look at how the original use case requirements are reflected in our i* models, strategic and operational BPMN diagrams, and Camunda implementation. I wanted to check whether the two functionalities we developed meet the original requirements and identify any gaps between the models and the implementation.

The two functionalities are:

- Product Listing and Validation.
- Inventory and Seasonal Availability Management.

Following lecturer feedback, I refined the SD and SR models to explicitly represent allergen information, reliable organic certification information, personal data protection and accessibility. I distinguish modelled responsibilities from implemented and tested controls. The additional LESP requirements below are supporting design requirements, not new original use case requirements.

## 2. Reviewed Artefacts

I reviewed the following artefacts:

- Use Case 1 requirements.
- Strategic Dependency (SD) model.
- Strategic Rationale (SR) model.
- Refined Sprint 3 SD and SR models (10 December 2026); original Sprint 2 models retained.
- Strategic BPMN model.

- Revised Product Listing and Validation operational BPMN (screenshot).
- Revised Inventory and Seasonal Availability Management operational BPMN (screenshot).

I also reviewed Khadija’s revised executable BPMN files in `Sprint 3/Khadija/BPMN`, the existing Camunda Forms and Hamna’s updated Python services in Sprint 2. I used my regression test results alongside Hamna’s testing evidence to check the implementation.

## 3. Requirements Traceability Matrix

| ID | Requirement | SD dependency IDs | i* SR Element | Strategic BPMN | Operational BPMN |Implementation |
|---|---|---|---|---|---|---|
| REQ-01 | Submit product information | SD-02, SD-03 | Provide Product Information | Submit Product Information | Enter Product Information | Form and validation fixture reviewed; TC-12 supports submission data handling, not live form execution. |
| REQ-02 | Validate product information | SD-01, SD-03, SD-11, SD-12 | Validate Product Information |Product Management and Inventory Control | Validate Product details; Details Valid? | validateProduct.py; TC-01, TC-09 and TC-14 passed. DEF-01 corrected at unit level. |
| REQ-03 | Request correction of invalid information | SD-01 (indirect) | Partial coverage through validation | Product Management and Inventory Control | Correct Product Information; return to validation | Correction path modelled; TC-15 passed for corrected input. Live loop not independently reproduced. |
| REQ-04 | Verify organic certification where applicable | SD-08, SD-13 | Check Organic Certification If Applicable | Verify Organic Certification | Organic Certification Claimed; Request Organic Certification Verification; Certification Result? | verify_certification.py; TC-03 and TC-13 passed using simulated registry. |
| REQ-05 | Publish successfully validated products | SD-01 | Publish Approved Listing | Product Management and Inventory Control | Merge Publishing Paths; Publish Product | publishProduct.py; TC-03, TC-12 and TC-13 passed for publication decisions, not persistence. |
| REQ-06 | Update stock and seasonal availability | SD-04, SD-05 | Update Inventory and Seasonal Availability | Update Stock and Seasonal Availability | Update Stock and Seasonal Information; Save Inventory Update | Inventory form and inventory_management.py; TC-04–TC-07 passed for availability logic. |
| REQ-07 | Validate inventory updates | SD-04, SD-05 (indirect) | Validate Inventory Update | Product Management and Inventory Control | Validate Inventory Update; Update valid?; Correct Inventory Information | inventory_management.py; TC-07 passed for invalid stock and dates. |
| REQ-08 | Mark zero-stock products as unavailable | SD-05, SD-07 | Determine Product Availability | Product Management and Inventory Control | Stock Greater Than Zero? (No); Set Product Unavailable | TC-04 passed; zero stock returns OUT_OF_STOCK. |
| REQ-09 | Restore availability when eligible stock is replenished | SD-05, SD-07 | Determine Product Availability | Product Management and Inventory Control | Stock Greater Than Zero? (Yes); Within Seasonal Period? (Yes); Set Product Available (eligibility assumed) | TC-05 passed for positive stock in season; restoration of an existing eligible listing not independently tested. |
| REQ-10 | Respect seasonal availability restrictions | SD-04, SD-05, SD-07 | Determine Product Availability | Product Management and Inventory Control | Within Seasonal Period? (No); Set Product Unavailable (partial: expiry without update not shown) | TC-05 boundary and TC-06 outside-season checks passed; automatic expiry remains unverified. |
| REQ-11 | Provide accurate product availability information | SD-06, SD-07 | Accurate Product Availability Information | Customer Browsing and Ordering – partial coverage | Set Product Available / Set Product Unavailable (partial: customer-facing exchange not shown) | Availability status calculated; customer-facing propagation remains unverified. |
| REQ-12 | Handle verification service unavailability | SD-08, SD-13 (indirect) | Not explicitly represented | Not explicitly represented | Verification Timeout or Unavailable result; Set Listing Pending Verification (partial: recovery and notification not shown) | TC-08 and TC-16 passed for simulated downstream decisions; team evidence reports unavailable and timeout paths. Recovery and notification remain unverified. |

I assigned the requirement IDs to make it easier to link the models, implementation and tests. REQ-07 is a supporting design requirement I identified in the SR model.

From reviewing the diagrams, I found that nine requirements have a corresponding process path, although REQ-09 assumes the listing is eligible. Three requirements (REQ-10–REQ-12) are only partly covered. This is based on the diagrams, not on running the system. The implementation column shows what the later testing and code review support.

### 3.1 SD and SR dependency register

The following IDs are traceability labels assigned in this document, not identifiers displayed in piStar. The refined SD and SR each contain the same 17 external dependums. The SR export retains actor-level endpoints; internal SR elements are mapped by meaning rather than by direct dependency links.

| ID | Depender → Dependee | Dependum | Type |
|---|---|---|---|
| SD-01 | Producer → Marketplace System | Valid Product Listing Published | Goal |
| SD-02 | Marketplace System → Producer | Product information | Resource |
| SD-03 | Marketplace System → Producer | Accurate and Up-to-Date Product Information | Quality |
| SD-04 | Marketplace System → Producer | Updated Inventory and Seasonal Information | Resource |
| SD-05 | Producer → Marketplace System | Product Availability Correctly Updated | Goal |
| SD-06 | Customer → Marketplace System | Product Availability Information | Resource |
| SD-07 | Customer → Marketplace System | Accurate Product Availability Information | Quality |
| SD-08 | Marketplace System → Organic Certification Verification Service | Organic Certification Verification Result | Resource |
| SD-09 | Customer → Marketplace System | Allergen Information | Resource |
| SD-10 | Customer → Marketplace System | Accurate Allergen Information | Quality |
| SD-11 | Marketplace System → Producer | Product Allergen Information | Resource |
| SD-12 | Marketplace System → Producer | Accurate Product Allergen Information | Quality |
| SD-13 | Customer → Marketplace System | Reliable Organic Certification Information | Quality |
| SD-14 | Producer → Marketplace System | Secure Handling of Personal Information | Quality |
| SD-15 | Customer → Marketplace System | Secure Handling of Personal Information | Quality |
| SD-16 | Producer → Marketplace System | Accessible Product Management | Quality |
| SD-17 | Customer → Marketplace System | Accessible Product Information | Quality |

### 3.2 Supporting LESP requirements

| ID | Responsibility | SD | Internal SR elements | BPMN / implementation and evidence | Remaining gap / Task 2 |
|---|---|---|---|---|---|
| LESP-01 | Obtain and validate allergen declarations | SD-11, SD-12 | Provide Allergen Information; Product Allergen Details; Accurate Allergen Declarations; Validate Allergen Information | General product validation and correction path; TC-01 passed at unit level; DEF-01 resolved at unit level | Factual accuracy of declarations and end-to-end validation remain unverified |
| LESP-02 | Provide accurate allergen information before purchase | SD-09, SD-10 | Allergen Information Available to Customers; Display Allergen Information; Allergen Information; Accurate Allergen Information; Review Allergen Information; Informed Purchasing Decisions | Customer Browsing and Ordering is relevant, but explicit allergen display is not shown in the selected operational processes | Implement and verify customer-facing display before purchase |
| LESP-03 | Prevent misleading organic claims | SD-08, SD-13 | Organic Claim Requirements Satisfied; Check Organic Certification If Applicable; Reliable Organic Certification Information | Verification, correction and pending paths; TC-03, TC-08, TC-13, TC-16 support simulated decisions | Verify actual certification integration, request failures, notification and recovery |
| LESP-04 | Minimise and protect personal information | SD-14, SD-15 | Protect Personal Information; Minimise Personal Data Collection; Secure Handling of Personal Information | No explicit privacy control in selected BPMN; TC-02 authorisation not executed | Verify access controls, retention, secure storage and justified payment data collection; payment processing is outside selected Task 1 scope |
| LESP-05 | Support accessible producer interfaces | SD-16 | Accessible Product Management | Producer user tasks and forms exist; TC-10 not executed | Test accessibility and understandable validation feedback |
| LESP-06 | Support accessible customer information | SD-17 | Accessible Product Information; Browse Available Products; Review Allergen Information | Customer browsing is represented strategically; no verified customer interface | Implement and test accessible product, availability and allergen presentation |

These mappings support the [LESP review](LESP.md). They do not establish legal compliance. Other professional and ethical concerns, including auditability, accountability and reliable recovery, remain documented in the LESP review and are not all explicitly represented in the refined i* models. Relevant legal and professional sources for checking these responsibilities are listed in Section 8.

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
| OBS-02 | Two external quality dependencies in the SD model are not explicitly retained in the SR model. | Both missing quality dependencies are now retained in the refined SR model. | Resolved at model level |
| OBS-03 | The direction of the Valid Product Listing Published dependency requires verification. | Refined SR export confirms Producer → Marketplace; refined SD screenshot shows the same direction. | Resolved at model level |
| OBS-04 | Certification service failure handling is not explicitly represented in the high-level models. | Timeout and unavailable-result paths are now shown in operational BPMN; team evidence reports timeout and unavailable paths; initial request failure remains unverified. | Partially addressed |
| OBS-05 | Interactions between marketplace subprocesses are not explicitly represented. | Review how product management supports customer browsing and other relevant processes. | Open |
| OBS-06 | Pending verification ends the current process instance; recovery and producer notification are not shown. | Confirm how pending listings are resumed and producers informed. | Open |
| OBS-07 | Product validation is represented by a general service task. | Allergen validation corrected and TC-01 passed; review remaining field-level rules. | Partially addressed |
| OBS-08 | Failure during the initial certification request is not explicitly shown. | Verify technical error handling separately from response timeout. | Open |
| OBS-09 | Seasonal availability is evaluated on inventory update. | Confirm how expiry is handled without a new update. | Open |
| OBS-10 | Listing approval and ownership are not explicitly checked in the inventory diagram. | Confirm eligibility and authorisation preconditions or service checks. | Open |
| OBS-11 | Saving inventory and setting availability are separate tasks.| Confirm how failures between tasks are handled to avoid inconsistent state. | Open |

The refined SR also includes internal allergen, privacy and accessibility elements. The external dependencies remain at actor level, and the certification service’s internal result resource remains isolated. The privacy goal does not yet specify all security controls. These are areas I think need further checking. They are not all confirmed defects.

### 4.4 Operational BPMN Review

**Product Listing and Validation:** Valid non-organic submissions bypass certification and proceed to publication. Organic submissions require a verification result; valid results proceed to publication, invalid results return to correction, and unavailable results or timeout lead to pending verification. Invalid product details also return to correction and revalidation. The external service is represented by request and response message flows. This addresses the earlier exception-handling observation at design level, subject to OBS-06–OBS-08.

**Inventory and Seasonal Availability Management:** Invalid updates return to correction and revalidation. Valid updates are saved before checking stock and season. Zero stock or an out-of-season result leads to Set Product Unavailable; positive stock within season leads to Set Product Available. Replenishment follows the same decision path, assuming an eligible listing. Customer-facing propagation and expiry without an update remain to be confirmed (OBS-01, OBS-05, OBS-09–OBS-11).

Both diagrams separate the producer’s actions from the automated marketplace tasks. Neither directly shows how customers receive availability information, so this still needs checking during integration. My review here was a walkthrough of the diagrams rather than a live test.

## 5. Implementation and Testing Evidence

I kept my original baseline test and created a separate regression script because the validation and certification logic had changed. The Sprint 2 baseline returned 11 passes and one failure. On 2 December 2026, my local Sprint 3 regression run returned 14 passes with no failures. I added checks and changed the test inputs in the second suite, so the two pass rates are not a direct comparison of overall software quality.

One of the main issues I found during baseline testing was that the service accepted a product without allergen information (TC-01). After Hamna updated the validation logic, I tested a valid product and then removed or changed only its allergen field. The revised test passed, so I can mark DEF-01 as resolved at unit level. This checks the validation rule, but it cannot confirm that producers provide accurate allergen information or that the whole system complies with food law.

Hamna’s testing folder contains screenshots labelled as successful business logic (42 tests), worker (6 tests), and Camunda scenarios covering non-organic publication, invalid certification, certification correction, unavailable certification, timeout, available inventory, invalid dates, inventory correction, out-of-season inventory and zero stock. Hamna carried out these tests, not me. I used her screenshots as supporting evidence, but the filenames alone cannot confirm every input, variable or expected result.

Evidence: [baseline output](evidence/baseline-unit-tests.txt), [regression output](evidence/regression-unit-tests.txt), [regression script](test_regression.py), [test cases](test-cases.md), [test results](test-results.md), and [Hamna’s testing evidence](../Hamna/Testing/).

The existing regression evidence supports LESP-01 and aspects of LESP-03 only. TC-02 (authorisation), TC-10 (accessibility) and TC-11 (audit) were not executed. No independent live Camunda tests were added in this revision.

## 6. Remaining Limitations and Task 2 Readiness

There are still some areas I could not fully verify. These include how customers receive availability updates, whether product information is stored persistently, and how listing ownership and eligibility are checked. I would also like to check automatic seasonal expiry, how pending verification is resumed, how producers are notified, and what happens if saving inventory succeeds but updating availability fails. I have not independently tested authorisation, accessibility or audit controls. OBS-02 and OBS-03 are addressed at model level. Customer allergen display, data minimisation and protection, and accessibility are now explicit stakeholder responsibilities, but their implementation and end-to-end verification remain outstanding. For future payment integration, collect only justified data and avoid unnecessary storage of card details; confirm the payment provider interface and applicable controls before implementation.

For deployment, I recommend using the revised Sprint 3 BPMN files rather than the older Sprint 2 copies. The next integration checks should confirm that the correct processes are deployed, the workers connect successfully and the processes use consistent shared data. See [Task 2 readiness](task2-readiness.md) for the proposed integration considerations.

## 7. Conclusion

Overall, I found that our two functionalities generally align with the stakeholder goals, strategic processes, operational workflows and business logic I reviewed. I mapped all 12 requirements and six supporting LESP requirements, although REQ-10–REQ-12 have partial model coverage and REQ-09 assumes listing eligibility. My regression tests helped confirm that the allergen validation issue had been corrected and that the tested business decisions worked as expected. Hamna’s testing adds evidence of workflow execution, although I did not run those live Camunda scenarios myself.

The refined models now retain all 17 external dependencies consistently and make selected LESP responsibilities explicit. This improves traceability without establishing that those responsibilities have been implemented.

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
- Refined Sprint 3 SD and SR models
- [LESP review](LESP.md) and [Task 2 readiness](task2-readiness.md).
- Further reference sources for verification: [Food Standards Agency – allergen guidance](https://www.food.gov.uk/business-guidance/allergen-guidance-for-food-businesses); [ICO – data minimisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/); [GOV.UK – organic food labelling rules](https://www.gov.uk/guidance/organic-food-labelling-rules); [BCS Code of Conduct](https://www.bcs.org/membership-and-registrations/become-a-member/bcs-code-of-conduct/). These external pages have not been rechecked in this revision.
