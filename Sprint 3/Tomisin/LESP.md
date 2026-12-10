# Sprint 3 – Legal, Ethical, Social and Professional (LESP) Evaluation

**Project:** Bristol Regional Food Network  
**Module:** Distributed and Enterprise Software Development (UFCFTR-30-3)  
**Group:** 31  
**Use Case:** Producer Product Listing and Inventory Management  
**Author:** Tomisin  
**Date:** 25 November 2026  
**Last reviewed:** 10 December 2026
**Status:** Refined following lecturer feedback – model responsibilities mapped; wider controls remain unverified

## 1. Introduction

In this document, I look at the legal, ethical, social and professional issues that affect our Bristol Regional Food Network marketplace. I focus on the two functionalities our group selected: Product Listing and Validation, and Inventory and Seasonal Availability Management.

I started by reviewing our models and identifying risks. I then linked those risks to the requirements and used independent testing to check some of the controls in the implementation. I also considered the evidence produced by my teammates and the limitations that still need to be addressed before wider deployment.

Following lecturer feedback, I refined the SD and SR models to make stakeholder responsibilities for allergens, organic claims, privacy and accessibility explicit. The [Refined SD and SR model folder](i%2Amodels%20update/) contains the revised diagrams. These represent intended responsibilities rather than proof of implementation.

## 2. Evaluation Objectives

My aim was to identify the main risks to producers and customers, explain how our system could reduce them, and check whether the proposed controls were supported by the implementation. I also wanted to make the findings useful for Task 2 by linking them to requirements, tests and outstanding integration work.

## 3. Legal Considerations

### 3.1 L1 – Data Protection and Privacy

Relevant legislation includes:

- UK General Data Protection Regulation (UK GDPR).
- Data Protection Act 2018, as amended.

The Information Commissioner's Office (ICO, n.d.) identifies principles governing the lawful, secure and accountable processing of personal information.

The marketplace may process personal information associated with registered producers, including names, contact details, account identifiers and farm addresses where these identify individuals.

**Potential risks:**

- Unauthorised access to personal information.
- Unauthorised modification of producer listings.
- Collection of unnecessary personal information.
- Disclosure of confidential information.

**Recommended controls:**

- Authenticate registered producers.
- Apply ownership-based authorisation.
- Collect only necessary personal information.
- Protect stored and transmitted information.
- Establish appropriate retention periods and lawful processing arrangements.
- Avoid exposing confidential information through process logs.

**Evaluation:**

Authentication establishes a user's identity but does not independently prevent unauthorised actions. Ownership-based authorisation must also be enforced by the underlying services.

The use of access controls does not demonstrate complete GDPR compliance, as additional organisational and data governance responsibilities remain necessary.

**Related requirements:** REQ-01, REQ-06.

### 3.2 L2 – Food Safety and Allergen Information

Relevant legislation includes:

- Food Safety Act 1990.
- Food Information Regulations 2014.
- Regulation (EU) No. 1169/2011 on food information to consumers, as applicable in Great Britain.

The Food Standards Agency (FSA, n.d.) explains that mandatory allergen information for food sold through distance selling must be made available before purchase and at delivery.

The marketplace should therefore support the collection and communication of accurate allergen information where applicable.

**Potential risks:**

- Publication of incomplete product information.
- Customers purchasing products containing undeclared allergens.
- Health consequences and loss of customer confidence.
- Potential regulatory non-compliance.

**Recommended controls:**

- Require applicable allergen information.
- Validate mandatory fields through Camunda Forms and underlying business logic.
- Prevent publication of incomplete listings.
- Provide correction and resubmission opportunities.
- Ensure relevant information can be communicated to downstream ordering and delivery processes.

**Evaluation:**

Mandatory fields and automated validation can reduce the likelihood of missing information. However, they cannot independently establish whether producer-supplied information is factually accurate.

Producer accountability and appropriate verification procedures remain necessary. Compliance at delivery must also be considered during wider system integration.

**Related requirements:** REQ-02, REQ-03, REQ-05.

### 3.3 L3 – Organic Certification

The Department for Environment, Food & Rural Affairs (Defra, 2025) provides guidance on the certification, labelling and advertising requirements applicable to organic food.

Producers making organic claims must satisfy the applicable certification and production requirements.

The proposed marketplace incorporates an Organic Certification Verification Service to support this responsibility.

**Potential risks:**

- Publication of false organic claims.
- Acceptance of invalid certification.
- Incorrect approval following external service failure.
- Misleading customers and damaging marketplace credibility.

**Recommended controls:**

- Verify certification when a producer makes an organic claim.
- Prevent publication of unverified organic claims.
- Distinguish invalid certification from external service failure.
- Notify producers when further information or action is required.
- Provide an appropriate mechanism for resolving unsuccessful verification.

**Evaluation:**

External certification verification can improve the reliability of organic claims. However, the marketplace depends on the accuracy and availability of the verification service.

A service failure should not automatically result in approval or permanent rejection. The affected listing should be held for resolution.

If the verification service is simulated for the assessment, successful execution demonstrates workflow behaviour rather than genuine regulatory certification.

**Related requirements:** REQ-04, REQ-05, REQ-12.

## 4. Ethical Considerations

### 4.1 E1 – Honesty and Transparency

Customers should receive accurate information about products, prices, allergens, organic claims and availability.

**Risk:** Customers make purchasing decisions based on misleading or outdated information.

**Mitigation:** Validate product information, maintain accurate inventory records and communicate availability status clearly.

**Evaluation:** Automated validation improves consistency but cannot guarantee that all information supplied by producers is truthful.

**Related requirements:** REQ-06, REQ-07, REQ-08, REQ-11.

### 4.2 E2 – Fair Treatment of Producers

All producers should be subject to consistent validation and approval criteria regardless of their business size or reputation.

**Risk:** Preferential treatment disadvantages smaller or less established producers.

**Mitigation:** Apply consistent business rules and provide equivalent correction opportunities for comparable submissions.

**Evaluation:** Identical validation rules promote fairness, but differences in technical ability may still disadvantage some producers. Accessible forms and meaningful guidance are therefore also necessary.

**Related requirements:** REQ-02, REQ-03, REQ-04, REQ-05.

### 4.3 E3 – Accountability and Responsibility

The marketplace should maintain appropriate records of important product listing and inventory decisions.

**Risk:** Incorrect modifications cannot be investigated or attributed to responsible parties.

**Mitigation:** Maintain appropriate audit records, timestamps, authorised user identifiers and process execution histories.

**Evaluation:** Audit records support accountability but may contain personal information. Access restrictions and appropriate retention policies must therefore be considered.

**Related requirements:** REQ-06, REQ-07, REQ-11.

### 4.4 E4 – Responsible Automated Decision-Making

Automated validation and certification decisions should not unnecessarily disadvantage producers.

**Risk:** Producers lose legitimate business opportunities because of unclear validation failures or technical errors.

**Mitigation:** Provide understandable error messages, correction opportunities and appropriate escalation mechanisms.

**Evaluation:** Automation improves efficiency and consistency, but exceptional cases may require human intervention. A technical failure should not be treated as evidence of producer misconduct.

**Related requirements:** REQ-03, REQ-12.

## 5. Social Considerations

### 5.1 S1 – Accessibility and Digital Inclusion

Producers may have different levels of technical knowledge and digital accessibility requirements.

**Risk:** Complicated or inaccessible forms exclude less technically experienced producers.

**Mitigation:**

- Provide clear field labels and instructions.
- Use understandable validation messages.
- Support keyboard navigation.
- Avoid unnecessary technical terminology.
- Evaluate form accessibility and usability.

**Evaluation:** Simplifying forms can improve accessibility, but necessary validation requirements must remain in place to protect customers and maintain information quality.

**Related requirements:** REQ-01, REQ-03, REQ-06.

### 5.2 S2 – Supporting the Local Economy

The marketplace can provide local producers with opportunities to promote and sell their products to a wider customer base.

**Potential benefits:**

- Increased visibility for independent producers.
- Greater opportunities for local businesses.
- Stronger relationships between producers and customers.

**Risk:** Complex listing procedures discourage smaller producers from participating.

**Mitigation:** Provide straightforward submission processes, accessible forms and consistent approval requirements.

**Evaluation:** The marketplace has the potential to support local economic activity. However, actual economic improvements cannot be established without evidence of producer participation, sales and customer engagement.

**Related requirements:** REQ-01, REQ-03, REQ-05.

### 5.3 S3 – Environmental Sustainability and Food Waste

Accurate inventory and seasonal availability management can support responsible consumption and potentially reduce unnecessary food waste.

The proposed availability rules include:

- Products with zero stock should be unavailable.
- Replenished products should become available only when eligible.
- Products outside their seasonal availability period should remain unavailable.
- Availability should reflect accurate inventory information.

**Risk:** Incorrect availability information contributes to inefficient stock management and potentially unnecessary waste.

**Mitigation:** Validate inventory updates, enforce seasonal restrictions and maintain accurate availability records.

**Evaluation:** Accurate inventory management may support sustainability, but the system does not independently guarantee a reduction in food waste. Actual environmental benefits require further measurement.

**Related requirements:** REQ-06, REQ-07, REQ-08, REQ-09, REQ-10.

### 5.4 S4 – Customer Trust and Public Wellbeing

Customers depend on reliable information when purchasing food products.

**Risk:** Incorrect allergen, origin, certification or availability information negatively affects customer wellbeing and confidence.

**Mitigation:** Validate applicable product information, verify organic claims and maintain accurate availability information.

**Evaluation:** Digital information controls support customer confidence, but physical food safety and the accuracy of producer declarations remain dependent on wider organisational responsibilities.

**Related requirements:** REQ-02, REQ-04, REQ-05, REQ-11.

## 6. Professional Considerations

The BCS Code of Conduct provides a relevant professional framework covering public interest, professional competence, responsibilities to relevant authorities and responsibilities to the profession (BCS, n.d.).

### 6.1 P1 – Software Quality and Testing

The development team should verify that the implementation satisfies functional requirements under normal and exceptional conditions.

**Risk:** Undetected defects cause incorrect product publication or availability decisions.

**Mitigation:**

- Functional testing.
- Boundary-value testing.
- Invalid-input testing.
- Exception testing.
- End-to-end process testing.
- Regression testing after corrections.

**Evaluation:** Successful tests provide evidence of expected behaviour for the scenarios examined but cannot establish that the software is completely free from defects.

**Related requirements:** REQ-01–REQ-12.

### 6.2 P2 – Security and Secure Development

The marketplace should protect producer accounts, product information and underlying services against unauthorised actions.

**Risk:** An unauthorised user accesses confidential information or modifies another producer's products.

**Mitigation:**

- Authentication and authorisation.
- Ownership-based access control.
- Server-side input validation.
- Secure credential management.
- Appropriate error handling.

**Evaluation:** Camunda Form validation alone is insufficient because requests may reach underlying services through other interfaces. Important security and validation rules should also be enforced at the service level.

**Related requirements:** REQ-01, REQ-02, REQ-06, REQ-07.

### 6.3 P3 – Documentation and Maintainability

The implementation should be understandable, maintainable and suitable for further development in Task 2.

**Risk:** Inconsistent models, unclear code and undocumented dependencies create integration difficulties.

**Mitigation:**

- Maintain requirements traceability.
- Use meaningful process and variable names.
- Document service interfaces and dependencies.
- Provide accurate README and setup instructions.
- Maintain meaningful GitHub commit histories.
- Review consistency between modelling artefacts and executable processes.

**Evaluation:** Documentation improves maintainability only when it accurately reflects the current implementation. It must therefore be updated whenever significant changes occur.

**Related requirements:** REQ-01–REQ-12.

### 6.4 P4 – Professional Integrity and Teamwork

Team members should communicate progress honestly, acknowledge individual contributions and report limitations accurately.

**Risk:** Misrepresentation of progress, poor coordination and unreliable assessment evidence.

**Mitigation:**

- Participate in sprint stand-ups.
- Communicate blockers and dependencies.
- Maintain individual contribution records.
- Conduct appropriate peer reviews.
- Report actual testing results.
- Disclose AI assistance in accordance with assessment requirements.

**Evaluation:** Version control provides evidence of individual contributions, but meaningful collaboration also requires communication, shared understanding and coordination of responsibilities.

### 6.5 P5 – Reliability and Exception Handling

The marketplace depends on automated services, including the Organic Certification Verification Service.

**Risk:** External service failures cause incorrect approvals, interrupted workflows or lost information.

**Mitigation:**

- Handle unsuccessful verification and technical errors separately.
- Apply controlled retry mechanisms where appropriate.
- Maintain clear process states.
- Provide meaningful notifications.
- Monitor process execution.

**Evaluation:** Retry mechanisms may reduce temporary service interruptions, but unlimited retries can introduce delays and resource consumption. Appropriate retry limits and resolution mechanisms should be considered.

**Related requirements:** REQ-04, REQ-05, REQ-12.

## 7. Risk Assessment Methodology

I used a qualitative risk assessment to prioritise the risks based on their likelihood and impact.

**Risk score = Likelihood × Impact**

Both factors are scored between 1 and 5.

| Score | Likelihood | Impact |
|---|---|---|
| 1 | Rare | Negligible |
| 2 | Unlikely | Minor |
| 3 | Possible | Moderate |
| 4 | Likely | Major |
| 5 | Almost certain | Severe |

Risk classification:

| Risk score | Classification |
|---|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 17–25 | Critical |

Inherent risk represents the estimated risk before protective controls are applied. Residual risk represents the risk remaining after those controls are applied.

The scores in this evaluation are preliminary qualitative estimates rather than measured incident statistics. They should be reviewed as implementation and testing evidence becomes available.

## 8. LESP Risk Register

| ID | Risk | Category | Likelihood | Impact | Score | Classification |
|---|---|---|---:|---:|---:|---|
| R01 | Missing or incorrect allergen information | L, E, S | 4 | 5 | 20 | Critical |
| R02 | Unauthorised access or product modification | L, P | 3 | 5 | 15 | High |
| R03 | False organic certification claims | L, E | 3 | 5 | 15 | High |
| R04 | Incorrect stock or seasonal availability | E, S, P | 4 | 4 | 16 | High |
| R05 | Certification service failure | L, E, P | 3 | 4 | 12 | High |
| R06 | Unfair automated decisions | E, S | 3 | 3 | 9 | Medium |
| R07 | Inaccessible or complicated forms | E, S | 4 | 3 | 12 | High |
| R08 | Insufficient testing | P | 4 | 4 | 16 | High |
| R09 | Poor documentation and integration | P | 3 | 4 | 12 | High |
| R10 | Insufficient accountability and audit records | E, P | 3 | 3 | 9 | Medium |

### 8.1 Risk Prioritisation

I prioritised the risks in the following order:

1. Missing or incorrect allergen information.
2. Incorrect inventory and seasonal availability.
3. Insufficient software testing.
4. Unauthorised access and false organic claims.
5. Remaining reliability, accessibility, documentation and accountability risks.

Allergen information receives the highest priority because incorrect information may have severe consequences for customer health.

The numerical rankings are judgement-based and should not be interpreted as confirmed probabilities of failure.

## 9. Risk Mitigation and Verification

| Risk | Proposed mitigation | Verification method |
|---|---|---|
| R01 | Mandatory allergen information where applicable | Submit incomplete product information |
| R02 | Ownership-based authorisation | Attempt to modify another producer's product |
| R03 | Certification verification | Submit invalid organic certification |
| R04 | Stock and seasonal validation | Test zero stock, replenishment and expired seasons |
| R05 | Exception handling | Simulate certification service failure |
| R06 | Consistent validation and correction opportunities | Compare equivalent submissions |
| R07 | Accessible forms and clear feedback | Conduct usability and accessibility checks |
| R08 | Comprehensive software testing | Execute normal, boundary and exception tests |
| R09 | Traceability and interface documentation | Review models, README files and service interfaces |
| R10 | Appropriate audit records | Inspect process history and modification records |

Section 12 records which controls I was able to test and which still need verification.

### 9.1 Residual Risk Example

Consider the risk of publishing incomplete allergen information.

**Inherent risk:**

- Likelihood: 4.
- Impact: 5.
- Risk score: 20 (Critical).

**Proposed controls:**

- Mandatory allergen information where applicable.
- Server-side validation.
- Correction before publication.

If these controls operate effectively, an illustrative residual risk estimate for missing allergen information could be:

- Likelihood: 1.
- Impact: 5.
- Risk score: 5 (Medium).

The impact remains severe because an allergic reaction may still have serious consequences.

Furthermore, incorrect but completed allergen declarations may pass automated validation. The broader risk of inaccurate allergen information therefore remains and requires separate evaluation.

The regression tests support the missing-field control, but they do not establish this numerical reduction in risk. I have kept the example illustrative.

## 10. Connection to System Design

### 10.0 Refined i* model mapping

The dependency IDs below refer to the same external dependums in the refined SD and SR models, as indexed in [traceability.md](traceability.md). The SR elements explain how the responsibilities are intended to be supported internally.

| Consideration | Supporting requirement | SD/SR dependencies | Internal SR elements | Evidence or remaining gap |
|---|---|---|---|---|
| L2, E1, S4 – producer allergen declarations (R01) | LESP-01 | SD-11, SD-12 | Provide Allergen Information; Product Allergen Details; Accurate Allergen Declarations; Validate Allergen Information | TC-01 passed; factual accuracy not verified |
| L2, E1, S4 – customer allergen information (R01) | LESP-02 | SD-09, SD-10 | Allergen Information Available to Customers; Display Allergen Information; Review Allergen Information; Accurate Allergen Information | Customer display before purchase and information at delivery remain unverified |
| L3, E1, S4, P5 – organic claims (R03, R05) | LESP-03 | SD-08, SD-13 | Check Organic Certification If Applicable; Reliable Organic Certification Information | TC-03, TC-08, TC-13, TC-16 support simulated decisions; recovery and genuine verification remain open |
| L1, P2 – privacy (R02) | LESP-04 | SD-14, SD-15 | Protect Personal Information; Minimise Personal Data Collection; Secure Handling of Personal Information | TC-02 not executed; security controls and retention remain unverified |
| S1, S2, E2 – producer accessibility (R07) | LESP-05 | SD-16 | Accessible Product Management | TC-10 not executed |
| S1, S4 – customer accessibility (R07) | LESP-06 | SD-17 | Accessible Product Information; Browse Available Products; Review Allergen Information | Customer interface and accessibility remain unverified |
| E1, S3 – accurate availability (R04) | REQ-06–REQ-11 | SD-04–SD-07 | Validate Inventory Update; Determine Product Availability; Update Product Availability Status; Accurate Product Availability Information | TC-04–TC-07 support calculations; propagation and automatic expiry remain open |
| E2, E4 – consistent decisions (R06) | REQ-02, REQ-03, REQ-12 | SD-01, SD-03 (indirect) | Validate Product Information | TC-09 and TC-15 support repeatability and corrected inputs; explicit fairness and escalation requirements remain gaps |
| E3, P1, P3, P4 – audit, testing, maintainability and integrity (R08–R10) | REQ-01–REQ-12 (supporting) | No dedicated dependums | Not explicitly represented as internal controls | Testing and documentation evidence exists; TC-11 not executed; review further modelling needs |

The external dependencies are connected at actor level in the SR model. The internal certification result resource is not explicitly connected to the verification task. These are modelling limitations, not evidence of a runtime defect. The privacy goal includes minimisation but does not yet specify all security controls.

For future payment integration, I recommend collecting only information necessary for the stated purpose, using an appropriate payment provider and retaining only justified transaction references and status information in the marketplace. Card security codes should not be retained after authorisation. Payment processing is outside our selected Task 1 functionality; this is a proposed Task 2 design constraint, not an implemented control (ICO, n.d.).

### 10.1 Product Listing and Validation

The listing process is designed to support:

- Collection of mandatory product information.
- Validation of submitted product details.
- Conditional organic certification verification.
- Correction and resubmission opportunities.
- Appropriate handling of verification failures.
- Publication only after applicable validation checks succeed.

Proposed form and service validation:

| Field | Proposed validation | LESP relevance |
|---|---|---|
| Product name | Required and non-empty | Transparency |
| Description | Required information | Customer trust |
| Category | Valid category | Information quality |
| Price | Valid positive monetary value | Reliability |
| Quantity | Non-negative quantity using the appropriate unit | Inventory accuracy |
| Availability period | Valid date range | Sustainability |
| Farm origin | Required origin information | Transparency |
| Allergens | Required information where applicable | Customer safety |
| Organic certification | Evidence where applicable | Legal compliance |
| Harvest date | Valid date where applicable | Accuracy |
| Best-before date | Valid date where applicable | Food quality |

These are the intended field rules. My regression tests cover name indirectly through a valid fixture, price and allergens, but do not independently verify every field in this table.

### 10.2 Inventory and Seasonal Availability Management

The proposed implementation should determine product availability using stock quantity, seasonal restrictions and existing listing eligibility.

| Scenario | Expected availability |
|---|---|
| Approved product with positive stock within season | Available |
| Product with zero stock | Unavailable |
| Eligible product replenished within season | Available |
| Product replenished outside season | Unavailable |
| Product not approved for publication | Unavailable |

These rules support accurate customer information and responsible inventory management.

The operational BPMN evaluates stock and seasonal eligibility during inventory updates. Automatic seasonal expiry without an update and existing listing eligibility are not explicitly demonstrated. These conditions require implementation verification.

## 11. LESP Implementation Traceability Matrix

The requirement identifiers match traceability.md.

| Risk | Related requirements | Implementation control | Proposed verification |
|---|---|---|---|
| R01 | REQ-02, REQ-03 | Allergen validation | TC-01 |
| R02 | REQ-01, REQ-06 | Ownership authorisation | TC-02 |
| R03 | REQ-04, REQ-05 | Certification verification | TC-03 |
| R04 | REQ-06–REQ-11 | Inventory and availability logic | TC-04–TC-07 |
| R05 | REQ-12 | Service exception handling | TC-08, TC-16 |
| R06 | REQ-02, REQ-03 | Consistent validation rules | TC-09 |
| R07 | REQ-01, REQ-03, REQ-06 | Accessible forms | TC-10 |
| R08 | REQ-01–REQ-12 | Comprehensive testing | Full test suite |
| R09 | REQ-01–REQ-12 | Documentation and interface consistency | Artefact review |
| R10 | REQ-06, REQ-11 | Appropriate audit records | TC-11 |

Supporting requirements LESP-01–LESP-06 are now indexed in traceability.md and mapped in Section 10.0. Audit and other professional controls still require further design and verification.

The test identifiers refer to test-cases.md and test-results.md. A mapped test is not necessarily an executed test.

## 12. Implementation Review and Testing Evidence

### 12.1 Independent testing

On 2 December 2026, I ran 12 unit checks against the Sprint 2 business logic at commit `c5478939927badc4636e928973dbf3d08682fd45`. Eleven passed and one failed. TC-01 showed that the service accepted product information without an allergen field. I recorded this as DEF-01 and linked it to R01 and REQ-02, REQ-03 and REQ-05.

After Hamna updated the validation logic, I ran a revised regression suite against the combined implementation. I used a valid synthetic product and changed only the allergen field for TC-01. The test rejected missing, empty, whitespace-only, null, numeric and over-length values. Valid declarations and a 500-character value were accepted.

All 14 regression checks passed in my local execution. I kept the original baseline script and log so the earlier failure remains visible. The revised suite has different inputs and additional checks, so the two pass rates are not directly comparable.

| Evidence | Result |
|---|---|
| evidence/baseline-unit-tests.txt | 11 passed, 1 failed |
| evidence/regression-unit-tests.txt | 14 passed, 0 failed |
| test_baseline.py | Original independent checks |
| test_regression.py | Revised checks, including boundary cases |

I consider DEF-01 resolved at unit level. This does not mean that incorrect but completed allergen declarations can be detected automatically or that the entire food information process is legally compliant.

### 12.2 Risk evaluation after testing

| Risk | Evidence and current assessment |
|---|---|
| R01 | TC-01 now passes. Missing or malformed allergen information is rejected by the service; factual accuracy remains unverified. |
| R02 | TC-02 was not executed. Authentication and ownership enforcement still need verification. |
| R03 | TC-03 and TC-13 passed using simulated certification. This supports the publication decision, not genuine certification. |
| R04 | TC-04–TC-07 passed, including season boundaries. These check calculations, not persistent stock updates, listing eligibility or customer-facing availability. |
| R05 | TC-08 and TC-16 passed using injected unavailable and timeout statuses. Actual message delivery and timer execution were not part of my unit tests. |
| R06 | TC-09 and TC-15 passed. Equivalent inputs produced consistent results and corrected input was accepted. This is limited evidence, not a complete fairness assessment. |
| R07 | TC-10 was not executed. Keyboard navigation, usability and accessibility still need testing. |
| R08 | The baseline and regression suites provide evidence of independent testing and defect follow-up. They do not cover every workflow or security control. |
| R09 | Traceability, interface review and Task 2 documentation support maintainability. Deployment instructions and shared data integration still need attention. |
| R10 | TC-11 was not executed. Audit records, ownership identifiers and retention controls remain unverified. |

### 12.3 Group implementation evidence

I reviewed the operational models and considered the executable BPMN, forms and service interfaces as part of the consistency review in traceability.md. The listing process includes correction, conditional certification and pending verification paths. The inventory process includes validation and stock and seasonal decisions.

Hamna's `Sprint 3/Hamna/Testing` folder contains evidence labelled for non-organic publication, invalid certification, certification correction, unavailable certification, timeout, inventory availability, invalid dates, inventory correction, out-of-season and zero-stock scenarios. It also contains screenshots labelled as 42 business logic tests and six worker tests passing. These are supporting team evidence, not tests I personally ran. Khadija's token simulation evidence supports the model review but does not replace runtime testing.

I have not independently reproduced the live Camunda workflows. I therefore distinguish the team evidence from my own unit results and do not combine their test counts into a single pass rate.

### 12.4 Remaining design concerns

The pending verification outcome prevents an immediate publication decision after a technical failure, but producer notification, retry and recovery still need confirmation. Inventory calculations are supported by my tests, but automatic expiry without an update, existing listing eligibility, persistent shared storage and customer-facing availability remain open integration concerns.

I have kept the original inherent risk scores and illustrative residual risk example. The tests provide evidence about specific controls, not measured incident probabilities.

## 13. Current Limitations and Outstanding Actions

The main outstanding work is to verify ownership-based authorisation, accessibility and audit records (TC-02, TC-10 and TC-11). Wider integration also needs to establish how product information and availability are stored and shared, how pending verification is resolved, and how seasonal expiry is handled without a producer update.

Automated validation cannot guarantee truthful producer declarations. The simulated certification service cannot establish genuine organic certification. I have not measured economic or environmental benefits, and the prototype tests cannot establish complete legal compliance.

The refined i* models now explicitly represent selected LESP responsibilities. They do not establish that all 16 considerations are fully modelled or implemented. Customer-facing information, privacy enforcement and accessibility should be prioritised during integration.

## 14. Conclusion

I identified 16 LESP considerations and grouped them into 10 risks. Allergen information was my highest priority because missing or incorrect information could have serious consequences for customers.

The most useful finding from my testing was DEF-01. The original service accepted a product without allergen information, but after the validation was updated, my revised regression test passed. This showed me why important checks need to exist in the business logic as well as in the forms.

The inventory and simulated certification tests also support the intended business rules. However, I cannot claim that every LESP control is implemented or that the system is ready for production. The remaining security, accessibility, audit and integration concerns should be considered in Task 2.


## 15. References

The external references below are retained from the original evaluation; their current publication dates and wording have not been independently rechecked for this revision.

BCS Code of Conduct. (n.d.). https://www.bcs.org/membership-and-registrations/become-a-member/bcs-code-of-conduct/

Organic food: labelling and advertising rules. (2025, August 20). GOV.UK. https://www.gov.uk/guidance/organic-food-labelling-rules

Food Standards Agency. (2026, November 23). Allergen guidance for food businesses. GOV.UK. https://www.gov.uk/government/publications/allergen-guidance-for-food-businesses

ICO. (n.d.). A guide to the data protection principles. https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/

### Legislation

- Data Protection Act 2018. Available from: https://www.legislation.gov.uk/ukpga/2018/12/contents
- Food Safety Act 1990. Available from: https://www.legislation.gov.uk/ukpga/1990/16/contents
- Food Information Regulations 2014. Available from: https://www.legislation.gov.uk/uksi/2014/1855/contents
- Regulation (EU) No. 1169/2011. Available from: https://www.legislation.gov.uk/eur/2011/1169/contents
- UK GDPR, as amended.

### Internal Project References

- Task 1 – Use Cases: Use Case 1.
- UFCFTR-30-3 – Task 1 Assessment Brief.
- Group 31 refined Sprint 3 SD and SR models: [Refined SD and SR model folder](i%2Amodels%20update/). Original Sprint 2 versions retained.
- Group 31 Strategic BPMN.
- Sprint 3 – Requirements Traceability and Model Consistency Review (traceability.md).

- Group 31 Operational BPMN – Product Listing and Validation (screenshot reviewed 2 December 2026).
- Group 31 Operational BPMN – Inventory and Seasonal Availability Management (screenshot reviewed 2 December 2026).

- Independent testing: [test-results.md](test-results.md), [test_baseline.py](test_baseline.py), [test_regression.py](test_regression.py), and the logs in [evidence](evidence/).
- Hamna’s Sprint 3 testing evidence: [Testing](../Hamna/Testing/).
- Task 2 integration review: [task2-readiness.md](task2-readiness.md).
