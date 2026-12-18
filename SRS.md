# Software Requirements Specification (SRS)
## Personal Expense Tracker

**Course:** CSEN 4317 – Software Engineering II  
**Project:** AI-Assisted Software Engineering Badge Mini-Project  
**Document Version:** 1.0  
**Document Status:** Proposed / Amended SRS  
**Application Type:** Single-User Browser-Based Web Application
**AI reviewed and amended SRS from initial Human Generated SRS, and Human reviewed SRS**

---

# 1. Introduction

## 1.1 Purpose

This Software Requirements Specification (SRS) defines the functional and non-functional requirements for the Personal Expense Tracker application.

The purpose of the application is to provide a locally operated expense-management system that allows a user to record, modify, delete, search, categorize, and calculate personal expenses. The application will also provide monthly spending calculations and configurable spending limits to help users monitor their expenditures.

This document establishes the expected behavior, system constraints, input-validation rules, data-storage requirements, and acceptance criteria for the application. It is intended to serve as the primary reference for software design, implementation, and testing.

## 1.2 Scope

The Personal Expense Tracker shall be a single-user web application accessible through a standard web browser.

The application shall provide the following primary capabilities:

- Record expenses with monetary amounts, dates, categories, and descriptions.
- Edit and delete previously recorded expenses.
- Search and filter recorded expenses.
- Calculate expense totals over specified date ranges.
- Calculate monthly and categorical spending totals.
- Establish and monitor monthly spending limits.
- Support Mindful and Strict spending-limit enforcement modes.
- Store application data locally using an SQLite database.
- Validate user inputs and financial calculations before processing or displaying results.

The application is intended for demonstration and educational purposes. Only fictitious expense data shall be used during development, testing, and demonstration.

The application does not require user registration, authentication, bank-account integration, financial institution connections, or public cloud hosting.

## 1.3 Intended Users

The intended user is an individual operating the application through a web browser.

The application does not require multiple user accounts, administrator accounts, or role-based permissions.

## 1.4 Definitions and Abbreviations

- **SRS:** Software Requirements Specification.
- **Expense:** A recorded expenditure consisting of an amount, date, category, and description. This will be deducted from the category it is assigned by the user, and from the total of the monthly allowance.
- **Category:** A classification assigned to an expense, such as Food, Transportation, or Entertainment.
- **Monthly Allowance:** The maximum intended spending amount for a calendar month.
- **Mindful Mode:** An allowance-enforcement mode that permits spending-limit violations but notifies the user.
- **Strict Mode:** An allowance-enforcement mode that rejects expenses that would exceed the monthly allowance.
- **Categorical Total:** The sum of expenses assigned to a particular category.
- **Date Range:** A user-selected beginning and ending date used to retrieve and calculate expenses.
- **Integer Cents:** A monetary representation using whole-number cents rather than floating-point values.
- **SQLite:** A locally stored relational database used for persistent application data.

---

# 2. Overall System Description

## 2.1 Product Perspective

The application shall operate as a locally hosted web application using a Python-based backend and a browser-based frontend.

The proposed technology stack shall consist of:

- Python 3 – Primary programming language.
- Flask – Backend web framework.
- SQLite – Local relational database.
- HTML – Webpage structure.
- CSS – User-interface styling.
- JavaScript – Frontend interaction and client-side functionality as needed.

The backend shall handle application logic, database operations, monetary calculations, and server-side validation.

The frontend shall provide the user interface through which expenses, search parameters, and spending-limit settings are entered and displayed.

SQLite shall provide persistent storage so that recorded information remains available after the application is closed or restarted.

## 2.2 Operating Environment

The application shall:

1. Run locally on a supported desktop operating system.
2. Be accessible through a standard modern web browser.
3. Use a locally accessible Flask server.
4. Store application information in an SQLite database on the user's device.
5. Operate without requiring an internet connection after installation, provided all application dependencies are available locally.

## 2.3 Design and Implementation Constraints

1. Python shall be used as the primary backend programming language.
2. Flask shall provide the web application framework.
3. SQLite shall be used for persistent data storage.
4. Monetary values shall be represented using integer cents.
5. Floating-point arithmetic shall not be used for monetary calculations.
6. All critical input validation shall occur on the server.
7. User-entered information shall be validated before database insertion or modification.
8. Application data shall persist across application restarts.
9. The application shall use fictitious expense data exclusively for the project.
10. The application shall not require an external financial service or cloud database.

## 2.4 Assumptions and Dependencies

- The user has a supported Python 3 installation.
- Required Python packages are installed through the project's requirements.txt file.
- The user has access to a supported web browser.
- The local application has permission to create and modify its SQLite database.
- The application operates as a single-user system.
- All expense dates are interpreted as calendar dates rather than timestamps.
- Spending limits are evaluated independently for each calendar month.

---

# 3. Functional Requirements

Functional requirements describe the operations the application must perform.

## FR-01: Expense Creation

The application shall allow the user to create and save a new expense.

Each expense shall contain the following required information:

1. Monetary amount.
2. Expense date.
3. Expense category.
4. Brief expense description.

The application shall:

- Require all four fields to be provided.
- Accept only positive monetary amounts.
- Reject zero or negative monetary amounts.
- Validate the entered date.
- Require a non-empty category.
- Require a non-empty description.
- Convert monetary input into integer cents before performing financial calculations or database storage.
- Save valid expenses to the SQLite database.

An expense shall not be saved if any required field is invalid or missing.

## FR-02: Expense Modification

The application shall allow the user to modify an existing expense.

The user shall be able to modify:

- Monetary amount.
- Expense date.
- Expense category.
- Expense description.

After modification, the application shall:

1. Validate the updated information.
2. Apply the applicable spending-limit rules.
3. Update the existing database record.
4. Recalculate affected monthly and categorical totals.
5. Refresh displayed expense information.

The application shall not create a duplicate expense when an existing expense is edited.

If an updated expense violates Strict Mode requirements, the modification shall be rejected and the original expense shall remain unchanged.

## FR-03: Expense Deletion

The application shall allow the user to delete an existing expense.

Upon deletion, the application shall:

1. Remove the selected expense from the database.
2. Recalculate affected monthly totals.
3. Recalculate affected categorical totals.
4. Update the remaining allowance calculations.
5. Refresh the displayed expense records.

The application should request confirmation before permanently deleting an expense.

Deleting an expense shall not affect unrelated expense records.

## FR-04: Expense Viewing and Searching

The application shall provide a means of viewing previously recorded expenses.

The user shall be able to search for expenses using available expense information.

The application shall support filtering by:

- Expense category.
- Expense date or date range.
- Both category and date range simultaneously.

The application shall:

1. Validate the supplied search parameters.
2. Return expenses matching all selected filters.
3. Display relevant expense information.
4. Allow the user to clear filters and return to the unfiltered expense list.

If a user enters a category that does not exist in the application's recorded categories, the application shall return an invalid-category error.

If the supplied date is invalid or the beginning date occurs after the ending date, the application shall return an invalid-date or invalid-range error.

A valid search that produces no matching expenses shall display an appropriate no-results message rather than treating the absence of results as a system error.

## FR-05: Date-Range Expense Calculations

The application shall allow the user to select a beginning date and an ending date to calculate expenses occurring within that period.

The calculation shall include all expenses occurring on or between the selected dates.

The application shall:

1. Retrieve all qualifying expenses.
2. Calculate the combined monetary total for the selected period.
3. Identify the calendar months included in the selected period.
4. Calculate the total for each included calendar month.
5. Display the combined date-range total.
6. Display the individual monthly totals.

All calculations shall use integer cents.

The application shall reject invalid date ranges and shall not include expenses outside the selected period.

## FR-06: Categorical Expense Calculations

The application shall calculate spending totals for individual expense categories.

The user shall be able to select one or more categories when requesting categorical calculations.

The application shall:

1. Accept a valid date range.
2. Accept one or more existing expense categories.
3. Retrieve expenses matching the selected categories and date range.
4. Calculate the total expenditure for each selected category.
5. Display categorical totals separately from monthly totals.
6. Display a combined total for the selected categories when applicable.

Categorical calculations shall be based on actual recorded expenses rather than independently entered totals.

The sum of all category totals within a given date range shall equal the overall expense total for that range, provided every expense has exactly one valid category.

No categorical total shall exceed the overall expense total for the same date range.

## FR-07: Monthly Spending Allowance

The application shall allow the user to establish a monthly spending limit of their choice.

The monthly allowance shall represent the maximum intended expenditure for an individual calendar month.

The application shall:

1. Allow the user to enter a positive monetary allowance.
2. Validate the allowance before saving it.
3. Store the allowance persistently.
4. Calculate the total expenses for each calendar month.
5. Compare monthly expenditure against the established allowance.
6. Display the remaining allowance or the amount exceeded.

The remaining allowance shall be calculated as:

Remaining Allowance = Monthly Allowance - Monthly Expenditure

If the expenditure exceeds the allowance, the application shall identify the exceeded amount.

The monthly allowance shall apply to the combined expenses across all categories, not separately to each category.

## FR-08: Mindful Allowance Mode

The application shall provide a Mindful Mode option.

When Mindful Mode is selected:

1. The user shall be permitted to record expenses that cause monthly spending to exceed the established allowance.
2. The application shall calculate the updated monthly expenditure.
3. The application shall identify when the monthly allowance has been exceeded.
4. The application shall display a warning or notification.
5. The application shall display the amount by which the allowance has been exceeded.
6. The expense shall remain saved unless another validation rule prevents its creation.

Mindful Mode shall not prevent an otherwise valid expense from being recorded solely because it exceeds the monthly allowance.

## FR-09: Strict Allowance Mode

The application shall provide a Strict Mode option.

When Strict Mode is selected:

1. The application shall evaluate the proposed expense against the applicable monthly allowance before saving it.
2. The application shall consider all existing expenses within the same calendar month.
3. The application shall reject an expense if adding it would cause the monthly expenditure to exceed the allowance.
4. The application shall return the error message "Exceeding Input" when the proposed expense violates the monthly spending limit.
5. The rejected expense shall not be saved.
6. The existing database records and calculations shall remain unchanged.

The application shall permit an expense when the resulting monthly total is exactly equal to the allowance.

When editing an existing expense, the application shall exclude the original expense from the calculation before evaluating the replacement amount.

An expense that is rejected in Strict Mode shall not affect monthly or categorical totals.

## FR-10: Allowance Mode Configuration

The application shall allow the user to select either Mindful Mode or Strict Mode.

The selected mode shall be stored persistently in the SQLite database.

The application shall apply the selected mode to subsequent expense additions and modifications.

Changing the allowance mode shall not delete or modify previously recorded expenses.

If an existing month's expenditure already exceeds the allowance when Strict Mode is activated, the application shall preserve the existing records and indicate that the allowance has already been exceeded. New expenses or modifications that further exceed the allowance shall be rejected.

## FR-11: Persistent Data Storage

The application shall use SQLite as its local database.

The database shall persistently store:

- Expense records.
- Expense amounts in integer cents.
- Expense dates.
- Expense categories.
- Expense descriptions.
- Monthly allowance settings.
- Allowance enforcement mode.

The application shall:

1. Save valid changes to the database.
2. Retrieve saved information when requested.
3. Preserve records when the application is closed.
4. Restore saved information when the application is restarted.
5. Prevent invalid operations from partially modifying database records.

Database operations that involve multiple related changes shall use appropriate transactions to preserve data consistency.

## FR-12: Input and Output Validation

The application shall validate all user inputs before processing them.

Validation shall include:

- Required fields.
- Monetary amount format.
- Positive monetary amounts.
- Valid expense dates.
- Valid date ranges.
- Existing expense categories when filtering.
- Valid allowance values.
- Valid allowance mode selections.
- Existing expense identifiers when editing or deleting.

The application shall also validate calculated results before displaying them.

Invalid inputs shall produce clear and understandable error messages.

The application shall not silently accept invalid information, substitute unintended default values, or perform calculations using invalid data.

---

# 4. Non-Functional Requirements

Non-functional requirements establish measurable quality expectations for the application.

## NFR-01: Accuracy

The application shall use integer cents for all monetary storage and calculations.

All displayed monetary values shall be converted from integer cents into a standard currency representation.

The application shall not use floating-point arithmetic for financial calculations.

**Verification:** Test expense additions, modifications, deletions, monthly totals, categorical totals, and allowance calculations using independently calculated expected results.

## NFR-02: Data Integrity

The application shall maintain consistent expense records and financial calculations.

A rejected operation shall not leave partially modified records.

Monthly totals and categorical totals shall remain consistent with the underlying database records.

**Verification:** Perform database inspection and test operations that are accepted, rejected, modified, and deleted.

## NFR-03: Persistence and Reliability

The application shall preserve valid saved information across application restarts.

**Verification:** Add expense records, close the application, restart it, and confirm that the records and allowance settings remain available.

## NFR-04: Usability

The application shall provide an understandable browser-based interface.

Expense entry, editing, deletion, searching, filtering, and allowance configuration shall be accessible through clearly identified controls.

The application shall display appropriate success, warning, and error messages.

**Verification:** Perform a complete manual browser-based walkthrough of all required operations.

## NFR-05: Performance

Under normal local operating conditions and with up to 1,000 stored expense records:

- Common expense queries and calculations should complete within two seconds.
- Expense creation, modification, and deletion should complete within two seconds, excluding user confirmation time.
- The application should display validation feedback without requiring unnecessary page navigation.

**Verification:** Measure operation response times using a representative test database.

## NFR-06: Security and Data Protection

The application shall:

- Use parameterized SQL queries to prevent SQL injection.
- Validate inputs on the server.
- Avoid exposing database implementation errors directly to the user.
- Store application information locally.
- Avoid collecting or transmitting real financial information.
- Exclude passwords, credentials, and sensitive information from project submissions.

**Verification:** Inspect database access methods and perform input-validation and error-handling tests.

## NFR-07: Maintainability

The application shall use a structured and understandable source-code organization.

Frontend functionality, backend business logic, and database operations should be separated into appropriate modules or components.

Functions responsible for monetary calculations and allowance enforcement should be independently testable.

**Verification:** Inspect the source-code organization and execute automated tests for the business logic.

## NFR-08: Compatibility

The application shall operate through a supported modern web browser and the installed Python/Flask environment.

Required dependencies shall be documented in requirements.txt.

Installation and execution instructions shall be documented in README.md.

**Verification:** Follow the documented installation instructions in a clean environment and launch the application through a browser.

---

# 5. Use Cases

## UC-01: Add an Expense

**Primary Actor:** User

**Preconditions:**
- The application is running.
- The database is accessible.
- An allowance mode has been selected.

**Main Flow:**
1. The user opens the expense-entry interface.
2. The user enters an amount, date, category, and description.
3. The user submits the expense.
4. The application validates the information.
5. The application evaluates the applicable allowance rules.
6. The application saves the expense.
7. The application refreshes the displayed expense list and calculations.

**Alternative Flows:**
- Missing or invalid information: The application rejects the submission and displays an appropriate error.
- Strict Mode violation: The application returns "Exceeding Input" and does not save the expense.
- Mindful Mode violation: The application saves the expense and displays an allowance warning.

**Postconditions:** A successfully submitted expense is stored in SQLite and reflected in the relevant calculations.

## UC-02: Edit an Expense

**Primary Actor:** User

**Main Flow:**
1. The user locates an existing expense.
2. The user selects the edit operation.
3. The user modifies one or more fields.
4. The application validates the changes.
5. The application recalculates the affected monthly allowance.
6. The application saves valid modifications.
7. The application refreshes the displayed information.

**Alternative Flow:** If the modification violates Strict Mode or another validation rule, the application rejects the change and preserves the original record.

## UC-03: Delete an Expense

**Primary Actor:** User

**Main Flow:**
1. The user locates an expense.
2. The user selects the delete operation.
3. The application requests confirmation.
4. The user confirms deletion.
5. The application removes the record.
6. The application recalculates affected totals.

**Postconditions:** The deleted expense is no longer included in database queries or financial calculations.

## UC-04: Search and Filter Expenses

**Primary Actor:** User

**Main Flow:**
1. The user opens the expense-search interface.
2. The user enters a category, date range, or both.
3. The application validates the search parameters.
4. The application retrieves matching records.
5. The application displays the results.

**Alternative Flows:**
- Invalid category: Display an invalid-category error.
- Invalid date or date range: Display an appropriate date-validation error.
- No matching expenses: Display a no-results message.
- No filters selected: Display all recorded expenses.

## UC-05: Calculate Expense Totals

**Primary Actor:** User

**Main Flow:**
1. The user selects a beginning date and ending date.
2. The application validates the range.
3. The application retrieves all matching expenses.
4. The application calculates the combined total.
5. The application calculates individual calendar-month totals.
6. The application calculates categorical totals.
7. The application displays the results separately.

**Postconditions:** The displayed calculations accurately represent the qualifying database records.

## UC-06: Configure and Monitor Monthly Allowance

**Primary Actor:** User

**Main Flow:**
1. The user opens the allowance settings.
2. The user enters a monthly spending limit.
3. The user selects Mindful Mode or Strict Mode.
4. The application validates and saves the settings.
5. The application evaluates monthly spending against the allowance.
6. The application displays the remaining allowance or exceeded amount.

**Alternative Flow:** Invalid allowance values or invalid mode selections are rejected with an appropriate error.

---

# 6. Business Rules and Financial Constraints

The following rules shall govern all financial calculations and allowance-related operations.

**BR-01: Monetary Representation**

All monetary values shall be stored as integer cents.

For example:

$25.75 shall be represented internally as 2575 cents.

**BR-02: Positive Expenses**

An expense must have an amount greater than zero.

**BR-03: Monthly Calculation**

Monthly spending shall be calculated using calendar months.

An expense shall belong to the month corresponding to its recorded expense date.

**BR-04: Date-Range Calculation**

Beginning and ending dates shall both be included in date-range calculations.

**BR-05: Categorical Calculation**

Every expense shall belong to exactly one category.

The sum of all categorical spending totals shall equal the overall spending total for the same period.

**BR-06: Monthly Allowance**

The monthly allowance applies to the combined expenditure across all categories within an individual calendar month.

**BR-07: Mindful Mode**

Mindful Mode permits valid expenses that exceed the monthly allowance but requires a warning.

**BR-08: Strict Mode**

Strict Mode rejects an expense if the resulting monthly total would exceed the allowance.

**BR-09: Allowance Boundary**

An expense that causes the monthly total to equal the allowance shall be accepted in Strict Mode.

**BR-10: Modification Consistency**

When modifying an expense, the application must calculate the proposed monthly total without double-counting the original expense.

**BR-11: Deletion Consistency**

Deleting an expense must reduce the corresponding monthly and categorical totals by the deleted amount.

**BR-12: No Floating-Point Monetary Calculations**

All monetary operations must use exact integer arithmetic.

---

# 7. Error Handling and Exceptional Conditions

The application shall handle the following conditions:

| Condition | Expected Application Response |
|---|---|
| Missing required field | Reject submission and identify missing field |
| Non-numeric monetary input | Display invalid amount error |
| Zero or negative expense | Reject expense |
| Invalid date | Display invalid date error |
| Beginning date after ending date | Reject date range |
| Non-existent category filter | Display invalid-category error |
| Valid search with no matches | Display no-results message |
| Invalid allowance | Reject allowance setting |
| Strict Mode allowance violation | Return "Exceeding Input" |
| Non-existent expense identifier | Display expense-not-found error |
| Database unavailable | Display database-access error |
| Unexpected application error | Display a general error without exposing internal details |

The application shall preserve existing valid records when an operation fails.

---

# 8. Data Requirements

## 8.1 Expense Records

Each expense record shall contain:

- Unique expense identifier.
- Amount in integer cents.
- Expense date.
- Expense category.
- Expense description.

## 8.2 Allowance Settings

The application shall persist:

- Monthly allowance amount in integer cents.
- Selected allowance mode.

The implementation shall maintain sufficient information to retrieve and apply the applicable monthly allowance.

## 8.3 Database Integrity

The database shall enforce appropriate data constraints, including:

- Unique expense identifiers.
- Non-null required expense fields.
- Positive expense amounts.
- Valid monetary representations.
- Valid allowance configuration values.

Database operations shall preserve record consistency.

---

# 9. Acceptance Criteria

The application shall be considered functionally acceptable when the following conditions have been demonstrated:

1. A user can successfully create an expense containing all required fields.
2. A user can modify an existing expense without creating a duplicate record.
3. A user can delete an expense and observe the corresponding totals decrease.
4. A user can search and filter by category, date range, or both.
5. Invalid search inputs produce appropriate errors.
6. A valid search without matching results produces a no-results message.
7. The application calculates correct combined date-range totals.
8. The application calculates correct individual monthly totals.
9. The application calculates correct categorical totals.
10. Categorical totals reconcile with overall spending totals.
11. A user can establish and persist a monthly spending allowance.
12. Mindful Mode allows an otherwise valid expense to exceed the allowance and generates a warning.
13. Strict Mode rejects expenses that would exceed the allowance.
14. Strict Mode accepts expenses that bring spending exactly to the allowance.
15. Editing and deleting expenses correctly update allowance calculations.
16. All monetary calculations use integer cents.
17. Invalid inputs are rejected before database modification.
18. All valid expense and allowance data persists after restarting the application.
19. The application can be launched and operated through a web browser using the documented installation instructions.

---

# 10. Verification and Testing Requirements

The application shall be independently tested using automated and manual verification.

Testing shall include:

- Unit tests for monetary calculations.
- Unit tests for monthly and categorical totals.
- Unit tests for allowance enforcement.
- Input-validation tests.
- Boundary-value tests for spending limits.
- Expense creation, editing, and deletion tests.
- Date-range and category-filtering tests.
- Database persistence tests.
- Flask integration tests.
- At least one browser-based verification.

The testing process shall use independently established expected results rather than relying exclusively on AI-generated test cases.

The final test documentation shall identify test cases, expected results, actual results, and pass/fail status.

---

# 11. Out-of-Scope Features

The following features are not required by the current project specification:

- Multiple user accounts.
- User registration and authentication.
- Bank-account integration.
- Automatic bank transaction imports.
- Public cloud hosting.
- Online database synchronization.
- Real financial information.
- Financial advice or investment recommendations.
- Independent category-specific spending budgets.

These features may be considered for future development but shall not be treated as mandatory project requirements.

---

# 12. Conclusion

The Personal Expense Tracker shall provide a locally operated, browser-accessible expense-management system with persistent SQLite storage, exact monetary calculations, expense categorization, date-range reporting, and monthly allowance enforcement.

The application shall support both Mindful and Strict spending modes, maintain consistent financial calculations, and provide clear responses to invalid operations.

The requirements established in this document shall serve as the foundation for the application's architecture, detailed design, implementation, and independent verification.

**End of Software Requirements Specification.**
