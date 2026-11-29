# 2. Architecture Constraints

## 2.1 Technical Constraints

| ID   | Constraint                                                                                     |
|------|------------------------------------------------------------------------------------------------|
| TC-1 | The system must be implemented in Python 3.12.                                                 |
| TC-2 | The user interface must be a command-line interface (CLI).                                     |
| TC-3 | Only the Python standard library may be used; no third-party runtime frameworks are permitted. |
| TC-4 | All state is held in memory; no persistent storage or database is used.                        |
| TC-5 | The architecture follows a modular monolithic structure.                                       |
| TC-6 | Architecture documentation is written in Markdown.                                             |
| TC-7 | Architecture diagrams are expressed in PlantUML using the C4 model.                           |

## 2.2 Organizational Constraints

| ID   | Constraint                                                                                     |
|------|------------------------------------------------------------------------------------------------|
| OC-1 | The system implements the Mars Rover coding kata; scope is limited to kata requirements.       |
| OC-2 | The architecture must be documented chapter by chapter following the arc42 template.           |

## 2.3 Conventions

| ID   | Constraint                                                                                     |
|------|------------------------------------------------------------------------------------------------|
| CV-1 | Code must follow PEP 8 style conventions.                                                      |
| CV-2 | Each component must expose an explicit interface and carry a single, well-defined responsibility. |
| CV-3 | Components must be independently testable.                                                     |
