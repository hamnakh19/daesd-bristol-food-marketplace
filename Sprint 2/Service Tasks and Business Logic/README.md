# Sprint 3 – Final Implementation and Setup Instructions

## BRFN Group 31 – Producer Product Listing and Inventory Management

## 1. Overview

This Python implementation supports two operational business processes:

- Product Listing and Validation
- Inventory and Seasonal Availability Management

The implementation integrates Python business logic with Camunda 8, executable BPMN models, Camunda Forms, service tasks, process variables and asynchronous message communication.

The existing Sprint 2 implementation has been extended and refined during Sprint 3.

## 2. Prerequisites

- Python 3.11 or a compatible version
- Git
- Access to the Group 31 GitHub repository
- Access to the university Camunda workspace
- Valid Camunda API client credentials

## 3. Repository Setup

Clone the repository if not already available locally:

```bash
git clone https://github.com/hamnakh19/daesd-bristol-food-marketplace.git
cd daesd-bristol-food-marketplace
```

Switch to the Sprint 3 implementation branch:

```bash
git fetch origin
git switch hamna-Sprint3
git pull
```

Navigate to the Python implementation directory:

```bash
cd "Sprint 2/Service Tasks and Business Logic"
```

## 4. Install Dependencies

```bash
python3 -m pip install -r requirements.txt
```

The implementation uses Camunda Orchestration SDK version 9.0.6.

## 5. Configure the Camunda Connection

Create a local `.env` file inside the Service Tasks and Business Logic directory.

Obtain authorised Camunda API client credentials and connection settings from the implementation team.

The `.env` file is excluded from GitHub through `.gitignore`.

**Never commit or publicly share API client secrets.**

## 6. Test the Connection

```bash
python3 test_connection.py
```

Ensure the connection test succeeds before starting the workers.

## 7. Start the Python Workers

```bash
python3 workers.py
```

Keep the terminal running while executing either Camunda workflow.

To stop the workers, press `Ctrl + C`.

## 8. Python Implementation Files

| File | Responsibility |
| --- | --- |
| `validateProduct.py` | Product information validation |
| `publishProduct.py` | Product publication business rules |
| `verify_certification.py` | Organic certification verification |
| `pending_verification.py` | Pending verification handling |
| `inventory_management.py` | Inventory validation and seasonal availability |
| `workers.py` | Camunda service task integration and message communication |
| `test_connection.py` | Camunda connection testing |
| `requirements.txt` | Python dependencies |
| `database.py` | Database schema, product persistence and inventory updates |
| `test_database.py` | Database functionality and persistence testing |

## 9. Camunda Service Task Job Types

| Job type | Responsibility |
| --- | --- |
| `brfn31-validate-product` | Validate product information |
| `brfn31-verify-organic-certification` | Request certification verification |
| `brfn31-set-listing-pending` | Set listing to pending verification |
| `brfn31-publish-product` | Apply publication logic |
| `brfn31-validate-inventory-update` | Validate inventory information |
| `brfn31-save-inventory-update` | Process inventory updates |
| `brfn31-set-product-available` | Set product availability |
| `brfn31-set-product-unavailable` | Set product unavailability |

The `brfn31-` prefix isolates Group 31 service tasks from other groups using the shared university Camunda runtime.

These identifiers must match the executable BPMN service task definitions.

## 10. Running the Camunda Workflows

1. Open the Group 31 project in Camunda Web Modeler.
2. Ensure the Python workers are running.
3. Open the required executable BPMN model.
4. Start an instance of the deployed process.
5. Open Camunda Tasklist.
6. Complete the corresponding producer form.
7. Monitor execution in Camunda Operate.
8. Check the execution path, process variables and final outcome.

### Tested Process Versions

- Product Listing and Validation – Version 5 (original integration testing)
- Product Listing and Validation – Version 6 (database publication testing)
- Inventory and Seasonal Availability Management – Version 6 (original integration testing)

Additional live database integration testing confirmed successful product publication and inventory updates using the same persistent product record.

## 11. Product Listing Test Scenarios

| Certification number | Expected outcome |
| --- | --- |
| `ORG-001` | Valid certification and publication if product validation succeeds |
| `ORG-002` | Invalid certification and correction required |
| `ORG-UNAVAILABLE` | Listing pending verification |
| `ORG-TIMEOUT` | Five-minute timeout and pending verification |

For non-organic products, leave the organic certification checkbox unticked.

Each verification request generates a unique `verificationRequestId`.

Certification responses are correlated using the Camunda message:

`organic-certification-result`

An event-based gateway handles certification responses and verification timeouts.

## 12. Inventory Management Test Scenarios

| Scenario | Expected outcome |
| --- | --- |
| Positive stock within availability period | `AVAILABLE` |
| Zero stock | `OUT_OF_STOCK` |
| Positive stock outside availability period | `OUT_OF_SEASON` |
| End date before start date | `INVALID_DATES` |
| Corrected inventory information | Successful revalidation |

Availability dates must be selected relative to the current date.

## 13. Sprint 3 Testing Results

- 42 Python business logic tests passed.
- 6 Python worker tests passed.
- 10 planned Camunda integration scenarios passed.
- 6 database unit tests passed.
- 2 additional live Camunda database integration tests passed.

Testing covered:

- Product validation and publication
- Organic certification verification
- Asynchronous message correlation
- Certification failure and timeout handling
- Inventory validation
- Seasonal availability
- Alternative paths and correction loops

Testing evidence is available in the
[Sprint 3 Testing folder](../../Sprint%203/Hamna/Testing).

## 14. Security and Professional Considerations

The implementation incorporates:

- Protection of sensitive Camunda credentials
- Group-specific service task identifiers
- Product information validation
- Controlled publication of organic products
- Certification exception handling
- Inventory quantity and availability date validation

These controls support reliable process execution, consumer protection and responsible marketplace operation.

## 15. Current Limitations and Task 2 Integration

Organic certification responses are simulated rather than obtained from a live certification authority.

Product publication and inventory updates are now persisted using a local SQLite database, enabling shared product data between both operational business processes.

The current database supports prototype development. Future multi-user deployment may require a centralised database.

The modular Python implementation provides a foundation for integration with the Task 2 marketplace application and external verification services.

## 16. Database Implementation and Data Persistence

During Sprint 3, SQLite database persistence was implemented to support integration between the Product Listing and Validation process and the Inventory and Seasonal Availability Management process.

### Database Implementation

- `database.py` – Defines the database schema and handles product storage, retrieval and inventory updates.
- `marketplace.db` – Local SQLite database containing persistent product records.
- `test_database.py` – Tests database functionality and validation.
- `workers.py` – Updated to integrate database operations with Camunda service tasks.

The database is automatically initialised when the Python workers start. SQLite is included in Python's standard library, so no additional database dependencies are required.

### Database Setup

To initialise the database manually, run:

```bash
python3 database.py
```

To execute the database tests, run:

```bash
python3 test_database.py
```

To start the integrated Camunda workers, run:

```bash
python3 workers.py
```

### Testing Results

| Test | Result |
|---|---|
| Product storage | Passed |
| Product retrieval | Passed |
| Inventory update | Passed |
| Data persistence | Passed |
| Invalid inventory rejection | Passed |
| Unknown product rejection | Passed |
| Live Camunda product publication | Passed |
| Live Camunda inventory update | Passed |

All six database unit tests and both live database integration tests passed.

During live integration testing, Fresh Carrots was published with a stock quantity of 50. The inventory management process subsequently updated the stock quantity to 25 while retaining the same product ID and database record.

Testing screenshots are available in `Sprint 3/Hamna/Testing`.

### Task 2 Integration Readiness

The database provides a foundation for persistent product and inventory management in Task 2. Separating database operations from business logic and Camunda worker implementation improves maintainability and supports future extension.

The current implementation uses a local SQLite database for prototype development. A shared database may be required for future multi-user deployment.