# Sprint 3 – Model Consistency and Requirements Traceability

**Project:** Bristol Regional Food Network  
**Group:** 31  
**Use Case:** Producer Product Listing and Inventory Management  
**Author:** Tomisin  
**Date:** 25 November 2026  
**Last updated:** 2 December 2026  
**Status:** Operational diagram review completed; implementation verification pending

## 1. Introduction

The purpose of this document is to establish traceability between the stakeholder requirements, socio-technical models, strategic BPMN, operational BPMN and Camunda implementation.

This review aims to ensure that the two selected functionalities satisfy the original business requirements and remain consistent throughout the development process.

The two functionalities are:

- Product Listing and Validation.
- Inventory and Seasonal Availability Management.

## 2. Reviewed Artefacts

The following artefacts have been reviewed:

- Use Case 1 requirements.
- Strategic Dependency (SD) model.
- Strategic Rationale (SR) model.
- Strategic BPMN model.

- Revised Product Listing and Validation operational BPMN (screenshot).
- Revised Inventory and Seasonal Availability Management operational BPMN (screenshot).

Editable BPMN files, executable Camunda processes, forms and business logic are awaiting review.

## 3. Requirements Traceability Matrix

| ID | Requirement | i* SR Element | Strategic BPMN | Operational BPMN | Implementation |
|---|---|---|---|---|---|
| REQ-01 | Submit product information | Provide Product Information | Submit Product Information | Enter Product Information | Pending |
| REQ-02 | Validate product information | Validate Product Information | Product Management and Inventory Control | Validate Product details; Details Valid? | Pending |
| REQ-03 | Request correction of invalid information | Partial coverage through validation | Product Management and Inventory Control | Correct Product Information; return to validation | Pending |
| REQ-04 | Verify organic certification where applicable | Check Organic Certification If Applicable | Verify Organic Certification | Organic Certification Claimed; Request Organic Certification Verification; Certification Result? | Pending |
| REQ-05 | Publish successfully validated products | Publish Approved Listing | Product Management and Inventory Control | Merge Publishing Paths; Publish Product | Pending |
| REQ-06 | Update stock and seasonal availability | Update Inventory and Seasonal Availability | Update Stock and Seasonal Availability | Update Stock and Seasonal Information; Save Inventory Update | Pending |
| REQ-07 | Validate inventory updates | Validate Inventory Update | Product Management and Inventory Control | Validate Inventory Update; Update valid?; Correct Inventory Information | Pending |
| REQ-08 | Mark zero-stock products as unavailable | Determine Product Availability | Product Management and Inventory Control | Stock Greater Than Zero? (No); Set Product Unavailable | Pending |
| REQ-09 | Restore availability when eligible stock is replenished | Determine Product Availability | Product Management and Inventory Control | Stock Greater Than Zero? (Yes); Within Seasonal Period? (Yes); Set Product Available (eligibility assumed) | Pending |
| REQ-10 | Respect seasonal availability restrictions | Determine Product Availability | Product Management and Inventory Control | Within Seasonal Period? (No); Set Product Unavailable (partial: expiry without update not shown) | Pending |
| REQ-11 | Provide accurate product availability information | Accurate Product Availability Information | Customer Browsing and Ordering – partial coverage | Set Product Available / Set Product Unavailable (partial: customer-facing exchange not shown) | Pending |
| REQ-12 | Handle verification service unavailability | Not explicitly represented | Not explicitly represented | Verification Timeout or Unavailable result; Set Listing Pending Verification (partial: recovery and notification not shown) | Pending |

Requirement identifiers have been assigned for internal traceability purposes. REQ-07 is a supporting design requirement identified in the SR model.

Model-level coverage: 9 requirements have a represented path (including REQ-09 subject to listing eligibility), and 3 have partial coverage (REQ-10–REQ-12). This is a preliminary diagram assessment, not an implementation result. Individual validation rules and gateway expressions remain unverified.

## 4. Model Consistency Review

### 4.1 Actor Consistency

The Producer, Marketplace System, Customer and Organic Certification Verification Service are represented in both the i* models and strategic BPMN.

The strategic BPMN additionally includes the External Payment Service, which supports the wider marketplace but is outside the primary scope of Use Case 1.

### 4.2 Functionality Consistency

Both selected functionalities align with the Product Management and Inventory Control subprocess identified in the strategic BPMN.

The interaction with the Organic Certification Verification Service is also represented through verification request and response message flows.

### 4.3 Identified Areas for Review

| ID | Observation | Recommended Action | Status |
|---|---|---|---|
| OBS-01 | Customer availability information is not explicitly exchanged in the strategic BPMN. | Review how product availability information is communicated to customers. | Open |
| OBS-02 | Two external quality dependencies in the SD model are not explicitly retained in the SR model. | Review consistency between the SD and SR representations. | Open |
| OBS-03 | The direction of the Valid Product Listing Published dependency requires verification. | Check dependency direction in the editable piStar model. | Open |
| OBS-04 | Certification service failure handling is not explicitly represented in the high-level models. | Timeout and unavailable-result paths are now shown in operational BPMN; verify request failures and executable handling. | Partially addressed |
| OBS-05 | Interactions between marketplace subprocesses are not explicitly represented. | Review how product management supports customer browsing and other relevant processes. | Open |
| OBS-06 | Pending verification ends the current process instance; recovery and producer notification are not shown. | Confirm how pending listings are resumed and producers informed. | Open |
| OBS-07 | Product validation is represented by a general service task. | Inspect field-level rules, including applicable allergens, in forms and services. | Open |
| OBS-08 | Failure during the initial certification request is not explicitly shown. | Verify technical error handling separately from response timeout. | Open |
| OBS-09 | Seasonal availability is evaluated on inventory update. | Confirm how expiry is handled without a new update. | Open |
| OBS-10 | Listing approval and ownership are not explicitly checked in the inventory diagram. | Confirm eligibility and authorisation preconditions or service checks. | Open |
| OBS-11 | Saving inventory and setting availability are separate tasks. | Confirm how failures between tasks are handled to avoid inconsistent state. | Open |

These observations require further review and do not necessarily indicate implementation defects.

### 4.4 Operational BPMN Review

**Product Listing and Validation:** Valid non-organic submissions bypass certification and proceed to publication. Organic submissions require a verification result; valid results proceed to publication, invalid results return to correction, and unavailable results or timeout lead to pending verification. Invalid product details also return to correction and revalidation. The external service is represented by request and response message flows. This addresses the earlier exception-handling observation at design level, subject to OBS-06–OBS-08.

**Inventory and Seasonal Availability Management:** Invalid updates return to correction and revalidation. Valid updates are saved before checking stock and season. Zero stock or an out-of-season result leads to Set Product Unavailable; positive stock within season leads to Set Product Available. Replenishment follows the same decision path, assuming an eligible listing. Customer-facing propagation and expiry without an update remain to be confirmed (OBS-01, OBS-05, OBS-09–OBS-11).

Both diagrams distinguish producer interaction from marketplace automation. The customer is not directly represented in these operational workflows; its availability dependency must be checked at integration level. These are visual walkthroughs, not executed tests.

## 5. Outstanding Work

- [x] Review Strategic Dependency model.
- [x] Review Strategic Rationale model.
- [x] Identify requirements for traceability.
- [x] Review strategic BPMN.
- [x] Review revised Product Listing and Validation operational BPMN.
- [x] Review revised Inventory and Seasonal Availability operational BPMN.
- [ ] Review Camunda Forms and process variables.
- [ ] Review service tasks and automated business logic.
- [x] Review modelled alternative and exception flows.
- [ ] Verify executable alternative and exception flows.
- [ ] Map requirements to test cases and actual results.
- [ ] Complete end-to-end traceability.
- [ ] Evaluate readiness for Task 2 integration.

## 6. Current Dependencies

Khadija has supplied both revised operational BPMN screenshots. Editable BPMN files and confirmation of outstanding observations are still required.

The next review depends on the Camunda Forms, executable BPMN files, process variables and deployment instructions, as well as business logic, service interfaces, dependencies and any existing test evidence from the group. These will be used to verify the mappings and prepare end-to-end tests.

## 7. Preliminary Conclusion

The initial review demonstrates conceptual alignment between the stakeholder requirements identified in the i* models and the major business processes represented in the strategic BPMN.

The operational diagrams now represent paths for all 12 internally identified requirements, with partial coverage for REQ-10–REQ-12 and an eligibility assumption for REQ-09. Full end-to-end consistency cannot yet be confirmed until the editable models, Camunda implementation and testing evidence have been reviewed and outstanding observations resolved or documented.

This document will be updated iteratively throughout Sprint 3.

## 8. References

- Task 1 – Use Cases, Use Case 1.
- UFCFTR-30-3 – Task 1 Assessment Brief.
- DAESD Sprint 2 SD Model.
- DAESD Sprint 2 SR Model.
- Strategic BPMN – Sprint 1.
- Operational BPMN – Product Listing and Validation (revised screenshot).
- Operational BPMN – Inventory and Seasonal Availability Management (revised screenshot).
