# Sprint 3 – Process Testing and Validation

**Project:** Bristol Regional Food Network  
**Group:** 31  
**Use Case:** Producer Product Listing and Inventory Management  
**Author:** Tomisin  
**Date:** 2 December 2026  
**Status:** Test plan prepared – execution pending

## 1. Introduction

This document defines the test cases used to evaluate the functionality, reliability and consistency of the Bristol Regional Food Network marketplace.

Testing focuses on two selected functionalities:

- Product Listing and Validation.
- Inventory and Seasonal Availability Management.

The test cases are linked to the requirements traceability matrix and LESP risk register to ensure that functional requirements and relevant risk mitigation measures are evaluated.

## 2. Testing Objectives

- Verify correct execution of both business processes.
- Evaluate product and inventory validation.
- Verify organic certification decisions.
- Evaluate alternative and exception flows.
- Identify inconsistencies between forms, BPMN processes and service workers.
- Evaluate relevant LESP controls.
- Establish evidence supporting Task 2 integration readiness.

## 3. Testing Approach

The following testing methods will be applied:

| Testing method | Purpose |
|---|---|
| Unit testing | Verify individual business logic functions |
| Functional testing | Verify expected business requirements |
| Negative testing | Evaluate invalid and incomplete inputs |
| Boundary-value testing | Evaluate minimum values and date boundaries |
| Integration testing | Verify communication between forms, processes and services |
| Exception testing | Evaluate external service failures |
| Security testing | Evaluate access and ownership controls |
| Accessibility testing | Evaluate form usability and keyboard navigation |
| Regression testing | Verify behaviour following corrections |

## 4. Test Environment

| Component | Environment |
|---|---|
| Process engine | Camunda |
| User interface | Camunda Forms |
| Business logic | Python service workers |
| Process modelling | BPMN 2.0 |
| Version control | GitHub |
| Certification service | Simulated external verification service |
| Test data | Synthetic producer and product information |

The exact implementation version, runtime configuration and Git commit identifier will be recorded during execution.

## 5. Baseline Test Data

The following synthetic product information will be used unless otherwise specified.

| Field | Test value |
|---|---|
| Product name | Bristol Apple Juice |
| Description | Locally produced pressed apple juice |
| Category | Beverages |
| Price | £3.50 |
| Stock quantity | 50 |
| Farm origin | Example Bristol Farm |
| Availability start | 2026-11-01 |
| Availability end | 2026-12-31 |
| Harvest date | 2026-10-25 |
| Best-before date | 2027-01-31 |
| Allergen information | None declared |
| Organic claim | No |

Category values, certification identifiers and process variable names must be adapted to the actual implementation.

All test data is fictional. The allergen declaration is a test input rather than a verified food safety statement.

## 6. Detailed Test Cases

### TC-01 – Missing Mandatory Allergen Information

**Related requirements:** REQ-02, REQ-03, REQ-05  
**LESP risk:** R01  
**Testing type:** Negative, functional  
**Priority:** Critical

**Precondition:** Product listing process is available.

**Test input:** Baseline product information with the applicable allergen field left empty.

**Execution steps:**

1. Start the product listing process.
2. Enter the product information.
3. Leave the allergen information field empty.
4. Attempt to submit the form.
5. Where supported, test the underlying validation service independently.

**Expected outcome:** The incomplete listing is prevented from being published. Appropriate validation feedback is provided.

**Status:** Not executed.

### TC-02 – Unauthorised Product Modification

**Related requirements:** REQ-01, REQ-06  
**LESP risk:** R02  
**Testing type:** Security  
**Priority:** High

**Precondition:** Two test producer accounts and an existing product belonging to Producer A.

**Test input:** Producer B attempts to modify Producer A's product.

**Execution steps:**

1. Authenticate as Producer B.
2. Attempt to access or modify Producer A's listing through a supported interface.
3. Inspect the response and stored product information.

**Expected outcome:** The unauthorised modification is prevented and the original product information remains unchanged.

**Status:** Not executed.

**Note:** If authentication and ownership controls are outside the implemented prototype scope, record the test as blocked or unsupported rather than passed.

### TC-03 – Invalid Organic Certification

**Related requirements:** REQ-04, REQ-05  
**LESP risk:** R03  
**Testing type:** Negative, integration  
**Priority:** High

**Test input:** Valid product information with an organic claim and a certification identifier configured to produce an invalid verification result.

**Execution steps:**

1. Submit the product information.
2. Enable the organic claim.
3. Enter the invalid certification identifier.
4. Observe the certification verification result.
5. Inspect the subsequent process path.

**Expected outcome:** The listing is not published. The producer is directed towards correction.

**Status:** Not executed.

### TC-04 – Zero Stock Availability

**Related requirements:** REQ-06, REQ-07, REQ-08  
**LESP risk:** R04  
**Testing type:** Boundary-value, functional  
**Priority:** High

**Precondition:** An approved and available product with 50 units of stock.

**Test input:** Updated stock quantity = 0.

**Execution steps:**

1. Start the inventory update process.
2. Select the existing product.
3. Set stock quantity to zero.
4. Submit the inventory update.
5. Inspect the resulting availability status.

**Expected outcome:** The inventory update succeeds and the product becomes unavailable.

**Status:** Not executed.

### TC-05 – Replenishment Within Season

**Related requirements:** REQ-06, REQ-09, REQ-10  
**LESP risk:** R04  
**Testing type:** Positive, functional  
**Priority:** High

**Precondition:** An approved product with zero stock within its seasonal availability period.

**Test input:** Updated stock quantity = 50.

**Execution steps:**

1. Start the inventory update process.
2. Enter the replenished stock quantity.
3. Confirm that the current date falls within the availability period.
4. Submit the update.
5. Inspect the availability status.

**Expected outcome:** The stock quantity is updated and the eligible product becomes available.

**Status:** Not executed.

### TC-06 – Replenishment Outside Season

**Related requirements:** REQ-06, REQ-09, REQ-10  
**LESP risk:** R04  
**Testing type:** Negative, functional  
**Priority:** High

**Precondition:** An approved product with zero stock.

**Test input:**

- Updated stock quantity: 50.
- Availability start: 2026-09-01.
- Availability end: 2026-11-30.
- Evaluation date: 2026-12-02.

**Execution steps:**

1. Start the inventory update process.
2. Enter the replenished quantity and seasonal dates.
3. Submit the update.
4. Inspect the stock quantity and availability status.

**Expected outcome:** The stock quantity is updated, but the product remains unavailable because the evaluation date is outside the seasonal period.

**Status:** Not executed.

### TC-07 – Invalid Inventory Information

**Related requirements:** REQ-06, REQ-07  
**LESP risk:** R04  
**Testing type:** Negative, boundary-value  
**Priority:** High

**Test inputs:**

| Variant | Input |
|---|---|
| A | Stock quantity = -1 |
| B | Availability start date later than end date |
| C | Missing required inventory information |

**Execution steps:**

1. Start the inventory update process.
2. Submit each invalid input independently.
3. Observe the validation result.
4. Inspect whether invalid information has been saved.

**Expected outcome:** Invalid inventory information is rejected or returned for correction. Existing valid inventory information is not overwritten.

**Status:** Not executed.

### TC-08 – Certification Service Unavailability

**Related requirements:** REQ-04, REQ-05, REQ-12  
**LESP risk:** R05  
**Testing type:** Exception, integration  
**Priority:** High

**Test input:** Valid organic product information with the verification service configured to return an unavailable result.

**Execution steps:**

1. Submit an organic product listing.
2. Simulate certification service unavailability.
3. Observe the verification result.
4. Inspect the resulting listing status.

**Expected outcome:** The listing is placed in a pending verification state and is not published.

**Status:** Not executed.

### TC-09 – Consistent Validation Decisions

**Related requirements:** REQ-02, REQ-03, REQ-05  
**LESP risk:** R06  
**Testing type:** Functional, ethical evaluation  
**Priority:** Medium

**Test input:** Equivalent product submissions from two test producers under the same validation conditions.

**Execution steps:**

1. Submit the first product.
2. Submit equivalent product information using the second producer.
3. Compare the validation results and correction opportunities.

**Expected outcome:** Equivalent submissions receive consistent validation decisions when all relevant eligibility conditions are identical.

**Status:** Not executed.

### TC-10 – Form Accessibility

**Related requirements:** REQ-01, REQ-03, REQ-06  
**LESP risk:** R07  
**Testing type:** Accessibility, usability  
**Priority:** High

**Execution steps:**

1. Open the product listing form.
2. Navigate through the form using the keyboard.
3. Inspect field labels and instructions.
4. Trigger a validation error.
5. Evaluate whether the error can be understood and corrected.
6. Repeat for the inventory update form.

**Expected outcome:** Form controls are reachable through keyboard navigation, labels are understandable and validation feedback supports correction.

**Status:** Not executed.

**Limitation:** This test provides preliminary accessibility evidence rather than full accessibility compliance certification.

### TC-11 – Inventory Modification Audit

**Related requirements:** REQ-06, REQ-11  
**LESP risk:** R10  
**Testing type:** Accountability, integration  
**Priority:** Medium

**Precondition:** An existing product and an available process history or audit mechanism.

**Execution steps:**

1. Submit a valid inventory update.
2. Inspect the available process history.
3. Check whether the modification can be associated with the relevant product, timestamp and authorised producer.
4. Inspect whether unnecessary confidential information is exposed.

**Expected outcome:** Appropriate modification records are available and support accountability without unnecessary disclosure of personal information.

**Status:** Not executed.

### TC-12 – Successful Non-Organic Product Listing

**Related requirements:** REQ-01, REQ-02, REQ-05  
**LESP risks:** R06, R08  
**Testing type:** Positive, end-to-end  
**Priority:** High

**Test input:** Complete baseline product information with organic claim set to No.

**Execution steps:**

1. Start the product listing process.
2. Submit valid product information.
3. Observe the validation result.
4. Verify that organic certification is not unnecessarily requested.
5. Inspect the final process and listing status.

**Expected outcome:** The product passes validation and is published without organic certification verification.

**Status:** Not executed.

### TC-13 – Successful Organic Product Listing

**Related requirements:** REQ-01, REQ-02, REQ-04, REQ-05  
**LESP risks:** R03, R08  
**Testing type:** Positive, integration  
**Priority:** High

**Test input:** Complete product information with an organic claim and a certification identifier configured to produce a valid result.

**Execution steps:**

1. Start the product listing process.
2. Submit valid product information and certification details.
3. Observe the verification request and result.
4. Inspect the publication decision.

**Expected outcome:** The listing is published only after successful product validation and certification verification.

**Status:** Not executed.

### TC-14 – Invalid Product Price

**Related requirements:** REQ-02, REQ-03, REQ-05  
**LESP risk:** R08  
**Testing type:** Negative, boundary-value  
**Priority:** High

**Test inputs:**

- Variant A: Price = -3.50.
- Variant B: Price = 0.
- Variant C: Missing price.

**Execution steps:**

1. Start the product listing process.
2. Submit each invalid price independently.
3. Observe the validation result.
4. Inspect the resulting process path.

**Expected outcome:** Invalid prices are rejected according to the agreed positive-price validation rule. The product is not published until corrected.

**Status:** Not executed.

### TC-15 – Correction and Resubmission

**Related requirements:** REQ-02, REQ-03, REQ-05  
**LESP risks:** R06, R08  
**Testing type:** Functional, integration  
**Priority:** High

**Test input:** Initially invalid product information followed by a corrected submission.

**Execution steps:**

1. Submit a product with invalid information.
2. Observe the validation failure.
3. Access the correction task.
4. Replace the invalid information with valid information.
5. Resubmit the product.
6. Observe the repeated validation and final outcome.

**Expected outcome:** The corrected information is revalidated. Publication occurs only after all applicable checks succeed.

**Status:** Not executed.

### TC-16 – Certification Verification Timeout

**Related requirements:** REQ-04, REQ-05, REQ-12  
**LESP risks:** R05, R08  
**Testing type:** Exception, integration  
**Priority:** High

**Precondition:** The executable process includes a certification response timeout mechanism.

**Test input:** Valid organic product information with no certification response returned within the configured timeout period.

**Execution steps:**

1. Submit an organic product listing.
2. Initiate certification verification.
3. Prevent the simulated service from returning a response.
4. Wait for the configured timeout.
5. Inspect the subsequent process path and listing status.

**Expected outcome:** The timeout path is activated and the listing is placed in pending verification without publication.

**Status:** Not executed.

## 7. Requirements Coverage

| Requirement | Associated test cases |
|---|---|
| REQ-01 | TC-02, TC-10, TC-12, TC-13 |
| REQ-02 | TC-01, TC-09, TC-12, TC-13, TC-14, TC-15 |
| REQ-03 | TC-01, TC-09, TC-10, TC-14, TC-15 |
| REQ-04 | TC-03, TC-08, TC-13, TC-16 |
| REQ-05 | TC-01, TC-03, TC-08, TC-09, TC-12–TC-16 |
| REQ-06 | TC-02, TC-04–TC-07, TC-10, TC-11 |
| REQ-07 | TC-04, TC-07 |
| REQ-08 | TC-04 |
| REQ-09 | TC-05, TC-06 |
| REQ-10 | TC-05, TC-06 |
| REQ-11 | TC-11; additional customer-facing integration verification required |
| REQ-12 | TC-08, TC-16 |

All 12 requirement identifiers have been mapped to planned tests. However, customer-facing availability, automatic seasonal expiry and some exception recovery behaviours require additional verification.

## 8. Test Result Classification

| Status | Meaning |
|---|---|
| Pass | Actual outcome satisfies the expected outcome |
| Fail | Actual outcome differs from the expected outcome |
| Blocked | Execution cannot proceed because of a missing dependency |
| Not executed | Test has not yet been performed |
| Unsupported | Required functionality is not available within the implemented prototype |

## 9. Evidence Collection

Each executed test should record:

- Test identifier.
- Execution date.
- Implementation version.
- Test inputs.
- Expected and actual outcomes.
- Result classification.
- Screenshot, log or other evidence reference.
- Identified defects and recommended corrective actions.

Suggested evidence naming convention:

- TC-01-allergen-validation.png
- TC-04-zero-stock.png
- TC-08-certification-unavailable.png
- TC-12-successful-publication.png
- TC-16-certification-timeout.png

Actual evidence files will be stored in the evidence directory.

## 10. Acceptance Criteria

The selected functionalities should demonstrate:

- Successful publication of valid product listings.
- Prevention of invalid or unverified product publication.
- Correct inventory and seasonal availability decisions.
- Appropriate correction and exception handling.
- Consistent communication between forms, BPMN processes and service workers.

Critical and high-priority failures must be documented and assessed before declaring the implementation ready for integration.

## 11. Limitations

- Test execution depends on the available implementation version and runtime environment.
- The certification service is simulated.
- Security, accessibility and audit controls may exceed the current prototype scope.
- Passing individual business logic tests does not establish successful end-to-end integration.
- Planned test coverage does not constitute evidence of successful execution.
- Actual outcomes will be recorded separately in test-results.md.

## 12. Internal References

- Task 1 – Use Cases: Use Case 1.
- UFCFTR-30-3 – Task 1 Assessment Brief.
- Group 31 Product Listing and Validation Operational BPMN.
- Group 31 Inventory and Seasonal Availability Management Operational BPMN.
- Sprint 3 Requirements Traceability (traceability.md).
- Sprint 3 LESP Evaluation (LESP.md).