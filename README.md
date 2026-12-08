# IT Helpdesk & Ticket Management System

An enterprise-grade **IT Helpdesk & Ticket Management System** engineered with **Python**, **Streamlit**, and **SQLite**. Designed around real-world ITSM (IT Service Management) workflows, this application enables organizations to raise, track, categorize, prioritize, and resolve IT support tickets through a relational database backend and role-based dashboards.

## Core Capabilities

- **End-to-End Ticket Lifecycle Management**: Create, assign, track, update, and resolve IT support incidents from submission (`Open`) through investigation (`In Progress`) to completion (`Resolved` / `Closed`).
- **Structured Classification & Prioritization**: Organizes every ticket by **Category** (`Network & Connectivity`, `Access & Identity`, `Hardware & Peripherals`, `Software & Applications`, `Security & Compliance`, `General IT`), **Priority** (`Critical`, `High`, `Medium`, `Low`), and **Status**, backed by an automated triage engine that suggests category, severity, and initial troubleshooting steps.
- **Relational Database Backend (SQLite)**: Normalized `users`, `tickets`, and `ticket_logs` tables with foreign-key integrity, SHA-256 credential hashing, full audit trail logging, and pre-seeded realistic ITSM records for immediate demonstration.
- **Role-Based Access Control (RBAC)**:
  - **User Portal**: Raise support tickets, preview or override automated category/priority triage, monitor real-time status, view engineer resolution notes, and inspect audit history.
  - **Engineer Workbench**: Filter prioritized queues by status, category, priority, or ownership; claim/assign tickets; log resolution notes; and update incident states.
  - **Admin Operations & Analytics**: Track SLA resolution rates, inspect category/priority/status distribution charts, override ticket assignments, manage user roles, and export ticket ledgers to CSV.

## Architecture & Directory Layout

```text
IT-Helpdesk-Ticket-Management-System/
├── .streamlit/
│   └── config.toml
├── pages/
│   ├── 1_User_Dashboard.py
│   ├── 2_Engineer_Dashboard.py
│   └── 3_Admin_Dashboard.py
├── ai_engine.py
├── app.py
├── auth.py
├── database.py
├── styles.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Database Schema

1. **`users`**: Stores `id`, `username`, `full_name`, `department`, `password_hash`, `role` (`User`, `Engineer`, `Admin`), and `created_at`.
2. **`tickets`**: Stores `id`, `ticket_code`, `title`, `description`, `category`, `priority`, `status`, `ai_suggestion`, `resolution_notes`, `created_by` (FK), `assigned_to` (FK), `created_at`, and `updated_at`.
3. **`ticket_logs`**: Stores `id`, `ticket_id` (FK), `action_by`, `action_detail`, and `timestamp` for complete incident auditability.

## Local Installation & Execution

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/IT-Helpdesk-Ticket-Management-System.git
   cd IT-Helpdesk-Ticket-Management-System
   ```
2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Launch the application:
   ```bash
   streamlit run app.py
   ```

## Demo Credentials

| Role | Username | Password | Workspace Access |
| :--- | :--- | :--- | :--- |
| **Admin** | `admin` | `admin123` | Full Analytics, Ticket Governance, Role Management, CSV Export |
| **Engineer** | `engineer` | `eng123` | Prioritized Queue, Ticket Assignment, Status & Resolution Updates |
| **User** | `user` | `user123` | Ticket Submission, Status Tracking, Resolution History |
