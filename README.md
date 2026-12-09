
# Bristol Regional Food Network – Digital Marketplace

**Module:** Distributed and Enterprise Software Development (UFCFTR-30-3)  
**Assessment:** Task 1 | **Group:** 31  
**Use Case 1:** Producer Product Listing and Inventory Management

### Project Management and Collaboration Platforms

The group used Notion, Jira and GitHub to support sprint planning,
task allocation, progress monitoring, team collaboration and
version control throughout Task 1.

| Platform | Purpose | Link |
| --- | --- | --- |
| Notion – Sprint 1 | Initial project planning, backlog and task management | [View Sprint 1 Notion Board] https://app.notion.com/p/dDAESD-Group-31-406bc5ff102a80e6a96aca46c8bd5554?source=copy_link |
| Jira – Sprint 2 | Sprint planning, task allocation and progress tracking | [View Sprint 2 Jira Board] https://daesd.atlassian.net/jira/software/projects/KAN/list?jql=project%20%3D%20KAN%20ORDER%20BY%20cf%5B10019%5D%20ASC |
| Jira – Sprint 3 | Implementation planning, task tracking and sprint completion | [View Sprint 3 Jira Board] https://daesd.atlassian.net/jira/software/projects/G3S3/list?jql=project%20%3D%20G3S3%20ORDER%20BY%20cf%5B10019%5D%20ASC |
| GitHub | Version control, collaboration and technical documentation | [View Group 31 Repository](https://github.com/hamnakh19/daesd-bristol-food-marketplace) |


## 1. Project overview

Our project focuses on helping local food producers list their products and maintain accurate stock and seasonal availability information on the Bristol Regional Food Network marketplace. Across three sprints, we developed business and requirements models, executable business processes, Camunda Forms and Python service workers, and evaluated the implementation through testing and legal, ethical, social and professional (LESP) considerations.

### Selected functionalities

- **Product Listing and Validation:** Producers enter product details, including price, stock, farm origin and relevant food information. The system validates the information, requests corrections when necessary and checks simulated organic certification before approving publication. Unavailable certification responses and timeouts lead to pending verification rather than publication.
- **Inventory and Seasonal Availability Management:** Producers update stock quantities and availability dates. The system validates the update and determines whether a product is available, out of stock or out of season.

The current implementation automates these workflows in Camunda 8. Publication and inventory outcomes are represented by process variables; persistent marketplace database integration is planned and is not part of the current implementation.

## 2. Group members and contributions

| Member | Main responsibilities across Task 1 |
| --- | --- |
| Tomisin Layode | Business and stakeholder analysis, risk identification, i* SD and SR modelling, traceability, LESP evaluation, independent testing and Task 2 readiness |
| Hamna Khan | Project management, sprint planning, risk mitigation, GitHub setup, Python business logic, external job workers, integration and defect correction |
| Khadija Nisar | Strategic BPMN, operational BPMN modelling and refinement, token simulation testing |
| Tahiyah Belgum | Functionality selection and scope, Camunda Forms and executable process implementation |

See the [Contribution Matrix](Contributions%20Matrix%20Template.docx) for the detailed allocation of contributions.

## 3. Repository guide

### Sprint 1 – Business analysis and strategic modelling

- [Business analysis](Sprint%201/Docs/business-analysis.md)
- [Selected functionalities and justification](Sprint%201/Docs/functionalities.md)
- [Strategic BPMN model and design documentation](Sprint%201/BPMN/)
- [Risk register](Sprint%201/project-management/risk-register.md)
- [Project management, backlog, Kanban and sprint planning evidence](Sprint%201/project-management/)

### Sprint 2 – Detailed modelling and initial implementation

- [i* Strategic Dependency and Strategic Rationale models](Sprint%202/I%2AModels/)
- [Initial operational BPMN models](Sprint%202/Operational%20BPMNs/)
- [Camunda Forms](Sprint%202/Forms/)
- [Python services and external workers](Sprint%202/Service%20Tasks%20and%20Business%20Logic/)
- [Traceability explanation](Sprint%202/Explanation/Traceability.md)
- [Form testing evidence](Sprint%202/Testing/)

### Sprint 3 – Refinement, integration and evaluation

- [Final executable BPMN models](Sprint%203/Khadija/BPMN/)
- [Token simulation results and evidence](Sprint%203/Khadija/Testing%20Evidence/)
- [Final Python implementation and technical setup guide](Sprint%202/Service%20Tasks%20and%20Business%20Logic/README.md)
- [Live integration and developer testing evidence](Sprint%203/Hamna/Testing/)
- [Model consistency and requirements traceability](Sprint%203/Tomisin/traceability.md)
- [LESP evaluation](Sprint%203/Tomisin/LESP.md)
- [Independent test cases](Sprint%203/Tomisin/test-cases.md) and [results](Sprint%203/Tomisin/test-results.md)
- [Task 2 readiness evaluation](Sprint%203/Tomisin/task2-readiness.md)
- [Independent testing scripts and supporting documentation](Sprint%203/Tomisin/)

The Forms and updated Python services remain in Sprint 2. The Sprint 3 BPMN files are the final deployment models; the Sprint 2 BPMN files are retained as development evidence.

## 4. Implementation overview

The producer interacts with Camunda Forms in Tasklist. Camunda executes the BPMN workflow, dispatches service jobs to Python workers and uses the returned process variables to determine the next path. Organic certification uses simulated asynchronous responses correlated through the `organic-certification-result` message, with a five-minute timeout path. Operate provides workflow monitoring.

The eight service job types use the `brfn31-` prefix to distinguish our workers in the shared university runtime. The Python implementation uses the Camunda Orchestration SDK 9.0.6.

## 5. Setup and execution

### Prerequisites

- Git and Python 3.11 or compatible version
- Access to the group repository and university Camunda 8 workspace
- Authorised Camunda API credentials and connection settings

### Clone and install

Run the following from a terminal (macOS/Linux):

```bash
git clone https://github.com/hamnakh19/daesd-bristol-food-marketplace.git
cd daesd-bristol-food-marketplace
git switch main
git pull origin main
python3 -m venv .venv
source .venv/bin/activate
cd "Sprint 2/Service Tasks and Business Logic"
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate the virtual environment using `.venv\Scripts\Activate.ps1` from the repository root instead.

### Configure and start workers

Create a local `.env` file in `Sprint 2/Service Tasks and Business Logic` using the authorised connection settings supplied by the implementation team. Do not commit credentials or client secrets.

From that directory, with the virtual environment active:

```bash
python test_connection.py
python workers.py
```

Check that the connection succeeds before starting the workers. Keep the worker terminal running throughout process execution.

### Deploy and run the workflows

1. Open the Group 31 project in Camunda Web Modeler.
2. Import or open the two Forms in [Sprint 2/Forms](Sprint%202/Forms/).
3. Import or open the final BPMN files in [Sprint 3/Khadija/BPMN](Sprint%203/Khadija/BPMN/).
4. Ensure the user tasks reference the correct Forms and deploy the Forms and executable processes to the authorised runtime.
5. Start an instance of the required process, with the Python workers running.
6. Complete the producer task in Tasklist and monitor the execution path and variables in Operate.
7. If a correction task is created, correct the information and resubmit it.

For detailed worker identifiers and test scenarios, see the [technical implementation guide](Sprint%202/Service%20Tasks%20and%20Business%20Logic/README.md). Use `main` rather than the historical implementation branch mentioned in that guide.

## 6. Example demonstration scenarios

| Scenario | Expected outcome |
| --- | --- |
| Valid non-organic listing | Publication decision approved |
| Organic listing with `ORG-001` | Valid simulated certification; publication if other validation passes |
| Organic listing with `ORG-002` | Correction required |
| Organic listing with `ORG-UNAVAILABLE` | Pending verification |
| Organic listing with `ORG-TIMEOUT` | Pending verification after five-minute timeout |
| Positive stock within seasonal dates | `AVAILABLE` |
| Zero stock | `OUT_OF_STOCK` |
| Positive stock outside seasonal dates | `OUT_OF_SEASON` |
| Reversed availability dates | Validation failure and correction |

Choose inventory dates relative to the current date when demonstrating the live workflows.

## 7. Testing and evaluation

Testing was carried out through BPMN token simulation, form testing, Python business logic checks, worker testing, live Camunda integration scenarios and independent baseline and regression testing.

| Testing activity | Recorded result |
| --- | --- |
| Independent Sprint 2 baseline | 11 of 12 checks passed |
| Independent Sprint 3 regression | 14 of 14 checks passed |
| Developer business logic tests | 42 passed, as reported in the technical guide |
| Developer worker tests | 6 passed, as reported in the technical guide |
| Camunda integration scenarios | 10 passed, as reported in the technical guide |

Independent testing identified missing service-level allergen validation. The business logic was corrected and the fix verified at unit level. The regression suite covers 13 of 16 planned scenario IDs; it does not establish full workflow or code coverage.

To reproduce the independent regression tests, run from the repository root:

```bash
python3 "Sprint 3/Tomisin/test_regression.py" "Sprint 2/Service Tasks and Business Logic"
```

See the [recorded regression output](Sprint%203/Tomisin/evidence/regression-unit-tests.txt), [test results and limitations](Sprint%203/Tomisin/test-results.md) and [integration evidence](Sprint%203/Hamna/Testing/). The historical baseline requires the original source revision documented in the test results.

## 8. Legal, ethical, social and professional considerations

Our evaluation considers data protection, food information and allergen requirements, organic certification, fair and consistent validation, accessibility, accurate availability information and professional software development practices. Implemented controls include service-level validation, controlled organic publication, exception handling and credential protection.

The [LESP evaluation](Sprint%203/Tomisin/LESP.md) documents the risks, proposed mitigations, supporting evidence and remaining limitations. These controls support responsible development but do not establish full legal compliance.

## 9. Current limitations and Task 2 readiness

The current workflows provide a foundation for integration with the wider marketplace application. Remaining work includes:

- Persistent database storage for product and inventory records (planned enhancement).
- Integration with a real organic certification service instead of simulated responses.
- Producer authentication, ownership and authorisation controls.
- Customer-facing availability integration and automatic seasonal expiry without a producer update.
- Persistent audit records and further accessibility verification.
- Recovery and retry arrangements for pending certification cases.

These are outstanding or proposed improvements, not claims of completed implementation. Further details are provided in the [Task 2 readiness evaluation](Sprint%203/Tomisin/task2-readiness.md).

## 10. Project status

This repository contains the group's Task 1 artefacts across all three sprints. The `main` branch is the submission branch. Earlier versions are retained to show development progress, while the final Sprint 3 BPMN models and updated Python services should be used for execution.
