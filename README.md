# Team Project Planner Tool

## Overview
This project implements a team project planner tool with APIs for managing users, teams, boards, and tasks. The APIs are implemented as concrete classes extending the provided base abstract classes. All input and output is handled via JSON strings, and all data is persisted in the local file system under the `db` directory using JSON files.

## Design Choices
- **Persistence**: Used JSON files for simplicity, human readability, and easy debugging. Each entity (users, teams, boards, tasks) has its own file in the `db` directory.
- **API Structure**: All APIs strictly follow the method docstrings and constraints from the base classes. Exceptions are raised for invalid input or constraint violations.
- **Modularity**: Each entity (user, team, board) has its own implementation module under `impl/` for clean separation and maintainability.
- **Testing**: Included a `tests.py` file with unit tests for all major functionalities and edge cases.

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Run tests: `python tests.py`

## Assumptions
- User, team, and board names must be unique as per requirements.
- All date/time fields use UTC ISO format for consistency.
- The `db` directory is created automatically if it does not exist.
- Only the API methods are exposed; direct file access is not intended for users.

## Dependencies
- Only standard Python libraries are used (json, uuid, datetime, os, unittest).

## Exclusions
- Do not include the `db` directory or its files in the final submission zip.
- Do not include any installed libraries in the zip.

## Author Notes
- The design prioritizes clarity, modularity, and adherence to the provided constraints.
- For any unspecified requirements, reasonable defaults and Python best practices were followed.
