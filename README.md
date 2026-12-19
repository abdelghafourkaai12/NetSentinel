# NetSentinel
### Intelligent Network Discovery & Security Assessment Platform

NetSentinel is a web-based cybersecurity platform designed to discover active devices on private networks, identify exposed TCP ports and services, and evaluate potential security risks through a rule-based assessment engine.

The platform combines a Python FastAPI backend, Nmap network scanning capabilities, SQLite data persistence, and a React-based dashboard.

## Key Features

- **Network Discovery:** Identify active hosts on authorized private networks.
- **Port Scanning:** Detect open TCP ports and identify services using Nmap.
- **Risk Assessment:** Classify detected exposures into High, Medium, Low, and Info severity levels.
- **Security Recommendations:** Provide remediation guidance for identified findings.
- **Scan History:** Store and retrieve previous assessments using SQLite.
- **Report Export:** Generate reports in JSON, CSV, HTML, and Excel (XLSX).
- **Interactive Dashboard:** Visualize scan statistics, findings, and assessment history.

## Architecture

```mermaid
flowchart TD
    A[User] --> B[React Dashboard]
    B --> C[FastAPI REST API]

    C --> D[Network Discovery Service]
    C --> E[Port Scanning Service]

    D --> F[Nmap]
    E --> F

    E --> G[Risk Assessment Engine]
    G --> H[SQLite Database]

    H --> I[Scan History]
    H --> J[Report Generation]

    J --> K[JSON]
    J --> L[CSV]
    J --> M[HTML]
    J --> N[Excel XLSX]

    I --> C
    K --> C
    L --> C
    M --> C
    N --> C
```

## Technology Stack

### Backend
- Python
- FastAPI
- Nmap
- python-nmap
- SQLite
- Pydantic
- OpenPyXL

### Frontend
- React 19
- TypeScript
- Vite
- Tailwind CSS
- Axios
- Recharts
- Lucide React

### Tools
- Git
- GitHub
- Nmap / Npcap

## Project Structure

```text
NetSentinel/
|
|-- backend/
|   |-- app/
|   |   |-- api/
|   |   |   |-- scans.py
|   |   |   |-- reports.py
|   |   |
|   |   |-- core/
|   |   |   |-- database.py
|   |   |
|   |   |-- models/
|   |   |   |-- scan.py
|   |   |
|   |   |-- services/
|   |   |   |-- network_scanner.py
|   |   |   |-- port_scanner.py
|   |   |   |-- risk_assessor.py
|   |   |
|   |   |-- main.py
|   |
|   |-- requirements.txt
|
|-- frontend/
|   |-- src/
|   |   |-- services/
|   |   |   |-- api.ts
|   |   |
|   |   |-- App.tsx
|   |   |-- App.css
|   |   |-- index.css
|   |   |-- main.tsx
|   |
|   |-- package.json
|
|-- docs/
|-- reports/
|-- screenshots/
|-- .gitignore
|-- README.md
```

## Prerequisites

Make sure the following tools are installed:

- Python 3.12 or newer
- Node.js and npm
- Nmap
- Git

Verify Nmap installation:

```powershell
nmap --version
```

Nmap must be installed and accessible through the system PATH.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/abdelghafourkaai12/NetSentinel.git
cd NetSentinel
```

### 2. Configure the Backend

```powershell
cd backend

python -m venv .venv

.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

### 3. Start the Backend

From the backend directory:

```powershell
uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 4. Configure the Frontend

Open a second terminal:

```powershell
cd frontend

npm install

npm run dev
```

Open the Vite URL displayed in the terminal, usually:

```text
http://localhost:5173
```

The frontend communicates with the FastAPI backend at:

```text
http://127.0.0.1:8000/api/v1
```

## API Endpoints

### Network Scanning

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/health` | Backend health check |
| POST | `/api/v1/scans/discovery` | Discover active network devices |
| POST | `/api/v1/scans/ports` | Scan TCP ports and identify services |
| POST | `/api/v1/scans/assessment` | Run a security assessment |
| GET | `/api/v1/scans/history` | Retrieve scan history |
| GET | `/api/v1/scans/history/{scan_id}` | Retrieve a specific assessment |

### Report Export

| Method | Endpoint | Format |
|---|---|---|
| GET | `/api/v1/reports/scan/{scan_id}/json` | JSON |
| GET | `/api/v1/reports/scan/{scan_id}/csv` | CSV |
| GET | `/api/v1/reports/scan/{scan_id}/html` | HTML |
| GET | `/api/v1/reports/scan/{scan_id}/excel` | Excel XLSX |

## Risk Classification

NetSentinel applies a rule-based assessment to detected open ports and services.

| Severity | Description |
|---|---|
| High | Exposure requiring high-priority review |
| Medium | Service exposure requiring security review |
| Low | Lower-priority observation |
| Info | Informational finding |

Each finding includes a description and a security recommendation.

**Important:** Risk classification is based on predefined exposure rules. It does not confirm exploitable vulnerabilities or replace a dedicated vulnerability scanner.

## Database

NetSentinel uses SQLite to store completed security assessments.

Stored information includes:
- Scan target
- Number of open ports
- Total findings
- Risk summary
- Finding details
- Scan timestamp

The database is initialized automatically by the backend when required.

## Security Notice

NetSentinel is intended for educational purposes, authorized security assessments, and controlled lab environments.

Only scan networks and devices for which you have explicit authorization.

Network discovery is restricted to private IPv4 networks with a maximum of 256 addresses per discovery request. Port scanning validates private IP targets and limits the requested number of common TCP ports.

## Future Improvements

Potential extensions include:
- Advanced service fingerprinting
- Configurable assessment rules
- Historical risk trend analysis
- Authentication and role-based access control
- Additional report customization

## Author

Developed as a cybersecurity and network security project.

---

**NetSentinel â€” Discover. Assess. Secure.**

## Screenshots

### Dashboard
![NetSentinel Dashboard](screenshots/01-dashboard.png)

### Network Discovery
![Network Discovery](screenshots/02-network-discovery.png)

### Risk Assessment
![Risk Assessment](screenshots/03-risk-assessment.png)

### Scan History
![Scan History](screenshots/04-scan-history.png)

### Excel Report
![Excel Report](screenshots/05-excel-report.png)

### HTML Report
![HTML Report](screenshots/06-HTML-report.png)

