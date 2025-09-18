# Software Requirements Specification (SRS)

## System: S & A Auto Clinic

Version: 1.0  
Date: 2025-09-18

---

## 1. Introduction

### 1.1 Purpose
This document defines the functional and non-functional requirements, data models, user roles, workflows, and wireframes for the S & A Auto Clinic system. It will be used by stakeholders, product owners, designers, and developers to implement and validate the solution.

### 1.2 Scope
The system provides a dashboard-driven interface for managing vehicle servicing operations, including vehicle intake, current servicing, invoicing (cash and credit), checklists, stock and categories, expenses, employer management and attendance, daily summaries, vehicle records, and credit history.

### 1.3 Definitions and Abbreviations
- O/F: Oil Filter
- F/F: Fuel Filter
- A/F: Air Filter
- AC/F: Air Conditioner Filter (Cabin Filter)
- F/D/O: Front Differential Oil
- R/D/O: Rear Differential Oil
- G/O: Gear Oil
- 4WD: Four-Wheel Drive related service flag

### 1.4 References
N/A

### 1.5 Overview
The remainder of this document details system features, data models, roles and permissions, workflows, and wireframes.

---

## 2. Overall Description

### 2.1 User Roles and Permissions
- Admin
  - Full access to all modules
  - Can add/edit/view stock and categories
  - Can add/edit/view/delete employers; view salary summaries
  - Can configure system settings
- Staff
  - Can add vehicles, manage current service, create invoices and checklists
  - Can record expenses (if permitted)
  - Can view stock; cannot add/edit stock
  - Can mark attendance (self) and view attendance
- Accountant (optional)
  - Can view daily summary, credit history, and mark credit as received
  - Can record expenses

Permissions Matrix (summary):
- Dashboard: Admin, Staff, Accountant (view)
- Add Vehicle: Admin, Staff (create)
- Current Servicing: Admin, Staff (view/manage)
- Vehicle Records: Admin, Staff, Accountant (view)
- Credit History: Admin, Accountant (manage); Staff (view)
- Stock: Admin (add/edit/view); Staff/Accountant (view)
- Expenses: Admin, Accountant (add); Staff (optional add if enabled)
- Employers: Admin (manage), Staff (view self attendance only)
- Daily Summary: Admin, Accountant (view)

### 2.2 Assumptions and Dependencies
- Single-branch operation for now; multi-branch can be an extension.
- Connectivity to persist data in a relational database.
- File storage available for images (vehicle, employer IDs, invoices).

### 2.3 Constraints
- Mandatory fields must be validated and enforced.
- Privacy of employer documents and customer details must be maintained.

---

## 3. Functional Requirements

### 3.1 Dashboard
Displays tiles/links for: Add Vehicle, Current Servicing Vehicles, Vehicle Records, Credit History, Stock, Expenses, Employers, Daily Summary, Attendance.

Wireframe:
```
-----------------------------------------------
| S & A Auto Clinic - Dashboard               |
|---------------------------------------------|
| [Add Vehicle]  [Current Servicing]  [Records]|
| [Credit Hist]  [Stock]             [Expenses]|
| [Employers]    [Daily Summary]     [Attendance]
-----------------------------------------------
```

### 3.2 Add Vehicle
Form Fields:
- Vehicle Number (required)
- Owner Name (optional)
- Company (optional)
- Contact Number (required)
- Make
- Model
- Job Card (text/number)
- Vehicle Image Upload

Actions:
- Add Service button to create a new service job for the vehicle.

Validations:
- Vehicle Number format and uniqueness per active day (configurable)
- Contact Number format
- Image types and max size

Wireframe:
```
-----------------------------------------------
| Add Vehicle                                  |
|-----------------------------------------------
| Vehicle Number: [___________]*               |
| Owner Name:    [___________]                 |
| Company:       [___________]                 |
| Contact No:    [___________]*                |
| Make:          [___________]                 |
| Model:         [___________]                 |
| Job Card:      [___________]                 |
| Image: [Choose File] (Preview)               |
|                                               |
| [Save Vehicle] [Add Service] [Cancel]        |
-----------------------------------------------
```

### 3.3 Current Servicing Vehicles
Purpose: Show vehicles currently in service; provide access to job card, invoice (cash/credit), and checklist.

List:
- Tile or table of active service vehicles by Vehicle Number.
- Clicking a Vehicle Number opens service details with tabs: Job Card, Invoice, Checklist.

Completion Rule:
- After issuing both Invoice and Checklist, remove the vehicle from Current Servicing.

Wireframe (list):
```
-----------------------------------------------
| Current Servicing Vehicles                    |
|-----------------------------------------------
| [ABC-1234]  [KJ-4567]  [WP-9988]  ...        |
-----------------------------------------------
```

Wireframe (details):
```
-----------------------------------------------
| Service Details - ABC-1234                   |
| Tabs: [Job Card] [Invoice] [Checklist]       |
|-----------------------------------------------
| Job Card: ...                                |
| Invoice: Cash / Credit selection, items...   |
| Checklist: service checks, remarks...        |
|-----------------------------------------------
| [Issue Invoice] [Save Checklist]             |
-----------------------------------------------
```

### 3.4 Daily Summary
Features:
- Add and Search buttons
- Table columns: Vehicle Id, Invoice Number, Customer Name, Amount, Cash/Credit flag
- Totals: Total Expenses, Total Cash Collected, Total Credit, Balance in Cash

Wireframe:
```
---------------------------------------------------------------
| Daily Summary                                                |
|-------------------------------------------------------------|
| [Add] [Search]                                              |
|                                                             |
| Veh ID | Invoice # | Customer | Amount | Mode (Cash/Credit) |
|-------------------------------------------------------------|
| 123    | INV-001   | John     | 25,000 | Cash               |
| ...                                                         |
|-------------------------------------------------------------|
| Total Expenses:  X   Total Cash: Y   Total Credit: Z        |
| Balance in Cash: Y - X                                      |
---------------------------------------------------------------
```

Business Rules:
- Balance in Cash = Total Cash Collected - Total Expenses (for the day).

### 3.5 Stock
Features:
- Buttons: Add Stock, Add Category
- Categories include: Oil, Filter, Wiper Blade, Accessories (editable list)
- Add Stock fields: Category, Brand, Quantity, Rate, Max Discount Rate, Expenditure Value
- Permissions: Only Admin can Add/Edit/View stock (per requirement); others view-only if enabled

Wireframes:
```
-----------------------------------------------
| Stock                                        |
|-----------------------------------------------
| [Add Category] [Add Stock]                   |
| Category List: Oil, Filter, Wiper Blade, Accessories |
| Stock Table...                               |
-----------------------------------------------
```

Add Category Dialog:
```
-----------------------------------------------
| Add Category                                 |
|-----------------------------------------------
| Category Name: [____________]                |
| [Save] [Cancel]                              |
-----------------------------------------------
```

Add Stock Dialog:
```
-----------------------------------------------
| Add Stock                                    |
|-----------------------------------------------
| Category: [v]  Brand: [________]             |
| Quantity: [__] Rate: [____]                  |
| Max Discount %: [__]                         |
| Expenditure Value: [____]                    |
| [Save] [Cancel]                              |
-----------------------------------------------
```

### 3.6 Employers
Features:
- Add Employer: form with Employer Name, ID Number, Image Upload, Address, ID Front Image, ID Rear Image, Salary Rate, Number of Leaves per Month, Nick Name
- View Employer: provide From Date, To Date; show table of work days, leave days, earnings
- Totals: total number of work days, total cash received

Wireframes:
```
-----------------------------------------------
| Employers                                    |
|-----------------------------------------------
| [Add Employer] [View Employer]               |
-----------------------------------------------
```

Add Employer Form:
```
-----------------------------------------------
| Add Employer                                 |
|-----------------------------------------------
| Name: [___________]   Nick Name: [_______]   |
| ID No: [__________]   Address: [_________]   |
| Salary Rate: [____]   Leaves/Month: [__]     |
| Photo: [Choose File]                         |
| ID Front: [Choose File]  ID Rear: [Choose File] |
| [Save] [Cancel]                              |
-----------------------------------------------
```

View Employer (Salary Summary):
```
-------------------------------------------------------
| Employer Summary                                     |
|-----------------------------------------------------|
| Employer: [v]  From: [____]  To: [____] [Search]    |
|-----------------------------------------------------|
| Date | Status(Work/Leave) | Earnings                |
| ...                                                   |
|-----------------------------------------------------|
| Total Work Days: N  Total Cash Received: Rs. M       |
-------------------------------------------------------
```

### 3.7 Attendance
Features:
- Mark Attendance button
- Attendance table with Search

Wireframe:
```
-----------------------------------------------
| Attendance                                   |
|-----------------------------------------------
| [Mark Attendance] [Search]                   |
| Date | Employer | Status (Present/Leave)     |
| ...                                         |
-----------------------------------------------
```

### 3.8 Vehicle Records
Features:
- Search by Vehicle Number
- Show table for the selected vehicle including: Date, Mileage, O/F, F/F, A/F, AC/F, Oil, F/D/O, R/D/O, G/O, 4WD, Coolant, Brake Oil, Power Oil

Wireframe:
```
-------------------------------------------------------------
| Vehicle Records                                            |
|-----------------------------------------------------------|
| Vehicle Number: [________] [Search]                       |
|-----------------------------------------------------------|
| Date | Mileage | O/F | F/F | A/F | AC/F | Oil | F/D/O ... |
| ...                                                       |
-------------------------------------------------------------
```

### 3.9 Credit History
Features:
- Search form: Name, Contact Number, Vehicle Number, Invoice Number
- Show table: Date, Vehicle Id, Invoice Id, Amount, Received (Yes/No). The Received field is toggleable; when changed to Yes, the record is removed from the active credit list.

Wireframe:
```
-------------------------------------------------------------
| Credit History                                             |
|-----------------------------------------------------------|
| Name: [____] Contact: [____] Vehicle #: [____] Invoice #: [____] [Search]
|-----------------------------------------------------------|
| Date | Vehicle Id | Invoice Id | Amount | Received [ ]     |
| ...                                                       |
-------------------------------------------------------------
```

### 3.10 Expenses
Features:
- Add Expense button; form fields: Amount, Chemical Comment (description), Invoice Upload

Wireframe:
```
-----------------------------------------------
| Expenses                                     |
|-----------------------------------------------
| [Add Expense]                                |
|-----------------------------------------------
| Amount: [____]                               |
| Comment: [_____________]                     |
| Invoice: [Choose File]                       |
| [Save] [Cancel]                              |
-----------------------------------------------
```

---

## 4. Data Model (Entity Overview)

- Vehicle
  - id, vehicleNumber, ownerName, company, contactNumber, make, model, jobCard, imageUrl
- ServiceJob
  - id, vehicleId, status (Active/Completed), checklistId, invoiceId, openedAt, closedAt
- Checklist
  - id, serviceJobId, items[], notes, completedAt
- Invoice
  - id, serviceJobId, invoiceNumber, date, amount, mode (Cash/Credit), isPaid (for credit)
- StockCategory
  - id, name (e.g., Oil, Filter, Wiper Blade, Accessories)
- StockItem
  - id, categoryId, brand, quantity, rate, maxDiscountPercent, expenditureValue
- Expense
  - id, date, amount, comment, invoiceFileUrl
- Employer
  - id, name, nickName, idNumber, address, photoUrl, idFrontUrl, idRearUrl, salaryRate, leavesPerMonth
- Attendance
  - id, employerId, date, status (Present/Leave)
- VehicleRecord
  - id, vehicleId, date, mileage, of, ff, af, acf, oil, fdo, rdo, goil, fourWd, coolant, brakeOil, powerOil

---

## 5. Workflows

### 5.1 Service Flow
1) Add Vehicle
2) Add Service to create ServiceJob (status=Active)
3) During service: fill Job Card, fill Checklist, prepare Invoice (Cash or Credit)
4) When Invoice issued AND Checklist saved, set ServiceJob.status=Completed and remove from Current Servicing list

### 5.2 Daily Summary Calculation
- Compute totals from Invoices and Expenses for selected day
- Balance in Cash = Total Cash - Total Expenses

### 5.3 Credit Receipt
- Search credit invoices; toggle Received to true; remove from credit list; record receipt date

### 5.4 Stock Management
- Admin adds categories; adds stock items; can edit and view. Others view-only.

### 5.5 Employer Salary Summary
- Select employer and date range; aggregate attendance to compute earnings; list work days and leave days; total cash received

---

## 6. Non-Functional Requirements

- Usability: Simple tile-based dashboard; consistent forms and tables
- Performance: Pages should load within 2 seconds under normal load
- Security: Role-based access control; secure file uploads; protect PII
- Reliability: Daily summary calculations must be accurate and auditable
- Audit: Changes to credit received status and stock edits are logged

---

## 7. Acceptance Criteria (Samples)

- Current Servicing vehicle disappears after both Invoice and Checklist are completed
- Daily Summary shows correct totals and balance for a given date
- Credit item is removed from list when Received toggled to Yes
- Only Admin can add/edit stock and categories
- Employers page supports file uploads for ID docs and photo

---

## 8. Appendices

- File Upload Constraints: max 10MB per file; allowed types: jpg, png, pdf
- Phone format: local format (configurable validation)

