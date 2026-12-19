<div align="center">

<img src="docs/banner.svg" alt="NetSentinel" width="100%"/>

### ðŸ›¡ï¸ Discover. Assess. Secure.

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React_19-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Nmap](https://img.shields.io/badge/Nmap-4682B4?style=for-the-badge&logo=nmap&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

![Status](https://img.shields.io/badge/status-MVP_1.0.0-blue?style=flat-square)
![Use](https://img.shields.io/badge/use-authorized_testing_only-red?style=flat-square)
![Scope](https://img.shields.io/badge/scope-private_networks-success?style=flat-square)

**A web-based platform that discovers devices on private networks, finds exposed TCP services, and turns them into prioritized, actionable security findings.**

[Demo](#-live-demo) Â· [Features](#-features) Â· [Screenshots](#-screenshots) Â· [Quick start](#-quick-start) Â· [API](#-api-reference) Â· [Risk rules](#-risk-classification)

</div>

---

## ðŸŽ¬ Live Demo

<div align="center">

<img src="docs/demo.gif" alt="NetSentinel demo" width="90%"/>

ðŸ“¹ [Watch the full-quality video](docs/demo.mp4)

</div>

---

## âœ¨ Features

<table>
<tr>
<td width="50%" valign="top">

### ðŸŒ Network Discovery
Find active hosts on an authorized private subnet. IP, hostname, MAC address and vendor are collected for every device that responds.

### ðŸ” Port Scanning
Scan common TCP ports with Nmap and identify the services listening behind them.

### âš ï¸ Risk Assessment
A rule-based engine classifies every exposure as **High**, **Medium**, **Low** or **Info**.

</td>
<td width="50%" valign="top">

### ðŸ§­ Security Recommendations
Each finding ships with a short description and a clear remediation step.

### ðŸ—‚ï¸ Scan History
Every assessment is stored in SQLite so you can reopen and compare previous scans.

### ðŸ“„ One-click Reports
Export any scan as **JSON**, **CSV**, **HTML** or **Excel (XLSX)**.

### ðŸ“Š Interactive Dashboard
Live statistics, a risk distribution chart, system status and recent scans in one workspace.

</td>
</tr>
</table>

### ðŸ”’ Built-in safety guardrails

- Discovery accepts **private IPv4 ranges only**, limited to **256 addresses** per request
- Port scans validate **private IP targets** and cap the number of ports scanned
- Findings are **exposure observations**, not confirmed vulnerabilities

---

## ðŸ–¼ï¸ Screenshots

<table>
<tr>
<td align="center" width="50%">
<img src="screenshots/01-dashboard.png" alt="Dashboard"/><br/>
<b>ðŸ“ˆ Security Overview</b><br/><sub>Stats, risk distribution, system status, recent scans</sub>
</td>
<td align="center" width="50%">
<img src="screenshots/02-network-discovery.png" alt="Network Discovery"/><br/>
<b>ðŸŒ Network Discovery</b><br/><sub>Find active devices on a private subnet</sub>
</td>
</tr>
<tr>
<td align="center">
<img src="screenshots/03-risk-assessment.png" alt="Risk Assessment"/><br/>
<b>ðŸ›¡ï¸ Risk Assessment</b><br/><sub>Exposed services with severity and recommendations</sub>
</td>
<td align="center">
<img src="screenshots/04-scan-history.png" alt="Scan History"/><br/>
<b>ðŸ•˜ Scan History</b><br/><sub>Every assessment saved locally, with report downloads</sub>
</td>
</tr>
<tr>
<td align="center">
<img src="screenshots/05-html-report.png" alt="HTML report"/><br/>
<b>ðŸŒ HTML Report</b><br/><sub>Shareable report with a full findings table</sub>
</td>
<td align="center">
<img src="screenshots/06-excel-report.png" alt="Excel report"/><br/>
<b>ðŸ“— Excel Report</b><br/><sub>Summary sheet with risk counts</sub>
</td>
</tr>
</table>

---

## âš™ï¸ How It Works

```mermaid
flowchart LR
    A([ðŸ‘¤ User]) --> B[âš›ï¸ React Dashboard]
    B --> C[ðŸš€ FastAPI REST API]

    C --> D[ðŸŒ Network Discovery]
    C --> E[ðŸ” Port Scanner]
    D --> F{{Nmap}}
    E --> F

    E --> G[âš ï¸ Risk Assessment Engine]
    G --> H[(ðŸ—„ï¸ SQLite)]

    H --> I[ðŸ•˜ Scan History]
    H --> J[ðŸ“„ Report Generator]

    J --> K[JSON]
    J --> L[CSV]
    J --> M[HTML]
    J --> N[Excel]
```

| Step | What happens |
|:---:|---|
| **1ï¸âƒ£ Discover** | Enter a private CIDR range and list the hosts that are up |
| **2ï¸âƒ£ Scan** | Pick a host and scan common TCP ports through Nmap |
| **3ï¸âƒ£ Assess** | Detected services are matched against exposure rules |
| **4ï¸âƒ£ Store** | The assessment is saved to SQLite |
| **5ï¸âƒ£ Report** | Download the results in the format you need |

---

## ðŸš¦ Risk Classification

| Severity | Meaning | Example finding |
|:---:|---|---|
| ðŸ”´ **High** | Exposure requiring high-priority review | MySQL database port exposed (`3306`) |
| ðŸŸ  **Medium** | Service exposure requiring security review | Windows RPC (`135`), NetBIOS (`139`), SMB (`445`) |
| ðŸ”µ **Low** | Lower-priority observation | HTTP service detected (`8080`) |
| âšª **Info** | Informational finding | Unclassified open port |

> [!IMPORTANT]
> Classification is based on predefined exposure rules. It **does not confirm exploitable vulnerabilities** and does not replace a dedicated vulnerability scanner.

---

## ðŸ§° Technology Stack

| Layer | Technologies |
|---|---|
| **Backend** | Python Â· FastAPI Â· python-nmap Â· SQLite Â· Pydantic Â· OpenPyXL |
| **Frontend** | React 19 Â· TypeScript Â· Vite Â· Tailwind CSS Â· Axios Â· Recharts Â· Lucide React |
| **Tools** | Nmap / Npcap Â· Git Â· GitHub |

---

## ðŸš€ Quick Start

### Prerequisites

- Python **3.12+**
- Node.js and npm
- [Nmap](https://nmap.org/download) available in your `PATH` (`nmap --version`)
- Git

### 1. Clone the repository

```bash
git clone https://github.com/abdelghafourkaai12/NetSentinel.git
cd NetSentinel
```

### 2. Start the backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

| | URL |
|---|---|
| API | `http://127.0.0.1:8000` |
| Interactive docs | `http://127.0.0.1:8000/docs` |

### 3. Start the frontend

Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the Vite URL shown in the terminal (usually `http://localhost:5173`).
The frontend talks to the backend at `http://127.0.0.1:8000/api/v1`.

---

## ðŸ“¡ API Reference

<details>
<summary><b>ðŸ” Scanning endpoints</b></summary>

| Method | Endpoint | Description |
|:---:|---|---|
| `GET` | `/api/v1/health` | Backend health check |
| `POST` | `/api/v1/scans/discovery` | Discover active network devices |
| `POST` | `/api/v1/scans/ports` | Scan TCP ports and identify services |
| `POST` | `/api/v1/scans/assessment` | Run a security assessment |
| `GET` | `/api/v1/scans/history` | Retrieve scan history |
| `GET` | `/api/v1/scans/history/{scan_id}` | Retrieve a specific assessment |

</details>

<details>
<summary><b>ðŸ“„ Report endpoints</b></summary>

| Method | Endpoint | Format |
|:---:|---|:---:|
| `GET` | `/api/v1/reports/scan/{scan_id}/json` | JSON |
| `GET` | `/api/v1/reports/scan/{scan_id}/csv` | CSV |
| `GET` | `/api/v1/reports/scan/{scan_id}/html` | HTML |
| `GET` | `/api/v1/reports/scan/{scan_id}/excel` | XLSX |

</details>

---

## ðŸ—‚ï¸ Project Structure

<details>
<summary><b>Show the folder tree</b></summary>

```text
NetSentinel/
â”œâ”€â”€ backend/
â”‚   â”œâ”€â”€ app/
â”‚   â”‚   â”œâ”€â”€ api/         # scans.py, reports.py
â”‚   â”‚   â”œâ”€â”€ core/        # database.py
â”‚   â”‚   â”œâ”€â”€ models/      # scan.py
â”‚   â”‚   â”œâ”€â”€ services/    # network_scanner.py, port_scanner.py, risk_assessor.py
â”‚   â”‚   â””â”€â”€ main.py
â”‚   â””â”€â”€ requirements.txt
â”œâ”€â”€ frontend/
â”‚   â”œâ”€â”€ src/
â”‚   â”‚   â”œâ”€â”€ services/    # api.ts
â”‚   â”‚   â”œâ”€â”€ App.tsx
â”‚   â”‚   â””â”€â”€ main.tsx
â”‚   â””â”€â”€ package.json
â”œâ”€â”€ docs/                # banner and demo
â”œâ”€â”€ screenshots/
â”œâ”€â”€ .gitignore
â””â”€â”€ README.md
```

</details>

---

## ðŸ—„ï¸ Database

Completed assessments are stored in a local SQLite database, created automatically by the backend. Each record keeps the target, open port count, total findings, risk summary, finding details and scan timestamp.

---

## ðŸ—ºï¸ Roadmap

- [x] Network discovery on private subnets
- [x] TCP port scanning with service detection
- [x] Rule-based risk assessment with recommendations
- [x] Scan history in SQLite
- [x] JSON, CSV, HTML and Excel reports
- [x] Interactive dashboard
- [ ] Advanced service fingerprinting
- [ ] Configurable assessment rules
- [ ] Historical risk trend analysis
- [ ] Authentication and role-based access control
- [ ] Additional report customization

---

## âš–ï¸ Security Notice

> [!WARNING]
> NetSentinel is meant for **education, authorized security assessments and controlled lab environments**. Only scan networks and devices you have explicit permission to test.

---

<div align="center">

**ðŸ›¡ï¸ NetSentinel â€” Discover. Assess. Secure.**

<sub>Developed as a cybersecurity and network security project.</sub>

</div>

