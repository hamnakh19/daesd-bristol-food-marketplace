# Sprint 3 — Operational BPMN Validation and Token Simulation

## 1. Purpose

My responsibility during Sprint 3 was to validate the two Operational BPMN models and check that their main pathways, alternative flows and exception-handling mechanisms behaved as intended.

The two processes reviewed were:

1. Product Listing and Validation
2. Inventory and Seasonal Availability Management

I used Camunda Token Simulation to check the process flow and reviewed the BPMN gateway conditions against the available Python implementation.

## 2. Product Listing and Validation

The Product Listing process allows producers to submit product information, which is then validated by the Marketplace System.

I reviewed the following pathways using Token Simulation:

| Scenario | Expected process behaviour |
|---|---|
| Valid product information | Continue to the certification decision |
| Invalid product information | Return to the producer for correction |
| Organic certification not claimed | Continue towards publication |
| Valid organic certification | Continue towards publication |
| Invalid organic certification | Return to the producer for correction |
| Certification unavailable | Set listing to Pending Verification |
| Verification timeout | Set listing to Pending Verification |

### Correction Loop

I checked that invalid product information returns to the **Correct Product Information** user task.

After the producer corrects the information, the process returns to **Validate Product Details**.

This is important because invalid information should not be published without further validation.

### Certification Exception Handling

I reviewed the certification verification pathway, including the Event-Based Gateway, certification response event and verification timeout.

The timeout prevents the process from waiting indefinitely when a certification response does not arrive.

The model includes a **Pending Verification** outcome for unresolved certification requests.

## 3. Inventory and Seasonal Availability Management

The Inventory process allows producers to update stock quantities and seasonal availability dates.

I reviewed the following pathways using Token Simulation:

| Scenario | Expected process behaviour |
|---|---|
| Valid inventory information | Continue to save inventory |
| Invalid stock or dates | Return for correction |
| Stock greater than zero and within season | Set Product Available |
| Stock equal to zero | Set Product Unavailable |
| Product outside seasonal dates | Set Product Unavailable |

### Correction Loop

I checked that invalid inventory information returns to **Correct Inventory Information**.

The producer can update the incorrect information before the process repeats the validation step.

This supports accurate stock records and prevents invalid updates from proceeding.

### Availability Decisions

I checked that the process uses two conditions to determine product availability:

- Whether the stock quantity is greater than zero.
- Whether today's date falls within the product's seasonal availability period.

These decisions ensure that products with no stock or outside their seasonal period follow the Unavailable pathway.

## 4. BPMN and Implementation Consistency

I compared the gateway conditions and service-task job types with the Python implementation.

For Inventory Management, I checked:

- `inventoryValid` — determines whether the inventory information is valid.
- `stockQuantity` — determines whether stock is available.
- `availabilityStartDate` — beginning of the seasonal period.
- `availabilityEndDate` — end of the seasonal period.

The main BPMN decision logic matched the inventory validation and availability rules in the Python code.

For Product Listing, I checked the certification results `VALID`, `INVALID` and `UNAVAILABLE` against the corresponding gateway conditions.

## 5. Supporting Camunda Execution Evidence

In addition to Token Simulation, I performed an Inventory process test using Camunda Forms and Operate.

I successfully submitted product information, including stock quantity and seasonal dates. The values appeared as process variables in Camunda, confirming that the form passed its data into the process.

The initial process instance remained at the Validate Inventory Update service task while awaiting worker execution.

Separate execution evidence provided by the implementation team demonstrated completed Available and Unavailable outcomes, successful inventory correction, product publication, and certification exception pathways.

These live execution results support the BPMN validation, but are separate from the Token Simulation work.

## 6. Conclusion

My Sprint 3 validation work focused on checking that both Operational BPMN models included the expected successful, alternative and exception-handling pathways.

The Token Simulation reviews helped check the process structure, gateway decisions and correction loops.

The implementation consistency review also helped identify and investigate differences between BPMN process behaviour and the Python workers.

The final BPMN files and diagram images are included in the GitHub repository. Additional pathway-specific screenshots should be included where available to demonstrate the simulated execution routes.