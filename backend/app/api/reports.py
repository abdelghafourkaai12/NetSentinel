from io import BytesIO
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import csv
import io
import json
from html import escape

from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse, Response

from app.core.database import get_scan_by_id

router = APIRouter(prefix="/api/v1/reports", tags=["Reports"])


def load_scan(scan_id: int):
    scan = get_scan_by_id(scan_id)

    if scan is None:
        raise HTTPException(status_code=404, detail="Scan not found")

    return scan


@router.get("/scan/{scan_id}/json")
def export_json(scan_id: int):
    scan = load_scan(scan_id)

    return Response(
        content=json.dumps(scan, indent=4, ensure_ascii=False),
        media_type="application/json",
        headers={
            "Content-Disposition": f'attachment; filename="netsentinel-scan-{scan_id}.json"'
        }
    )


@router.get("/scan/{scan_id}/csv")
def export_csv(scan_id: int):
    scan = load_scan(scan_id)

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Target", "Port", "Protocol", "Service",
        "Severity", "Finding", "Description", "Recommendation"
    ])

    for finding in scan.get("findings", []):
        writer.writerow([
            scan.get("target", ""),
            finding.get("port", ""),
            finding.get("protocol", ""),
            finding.get("service", ""),
            finding.get("severity", ""),
            finding.get("title", ""),
            finding.get("description", ""),
            finding.get("recommendation", "")
        ])

    return Response(
        content="\ufeff" + output.getvalue(),
        media_type="text/csv; charset=utf-8",
        headers={
            "Content-Disposition": f'attachment; filename="netsentinel-scan-{scan_id}.csv"'
        }
    )


@router.get("/scan/{scan_id}/html", response_class=HTMLResponse)
def export_html(scan_id: int):
    scan = load_scan(scan_id)

    target = escape(str(scan.get("target", "Unknown")))
    created_at = escape(str(scan.get("created_at", "Unknown")))
    risk_summary = scan.get("risk_summary", {})

    severity_colors = {
        "High": "#dc2626",
        "Medium": "#d97706",
        "Low": "#2563eb",
        "Info": "#64748b"
    }

    findings_html = ""

    for finding in scan.get("findings", []):
        severity = str(finding.get("severity", "Info"))
        color = severity_colors.get(severity, "#64748b")

        findings_html += f"""
        <tr>
            <td>{escape(str(finding.get("port", "")))}/{escape(str(finding.get("protocol", "TCP")))}</td>
            <td>{escape(str(finding.get("service", "Unknown")))}</td>
            <td style="color:{color};font-weight:bold">{escape(severity)}</td>
            <td>{escape(str(finding.get("title", "")))}</td>
            <td>{escape(str(finding.get("description", "")))}</td>
            <td>{escape(str(finding.get("recommendation", "")))}</td>
        </tr>
        """

    summary_html = ""

    for severity in ["High", "Medium", "Low", "Info"]:
        summary_html += f"""
        <div class="metric">
            <span>{severity}</span>
            <strong>{int(risk_summary.get(severity, 0))}</strong>
        </div>
        """

    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>NetSentinel Security Report - Scan #{scan_id}</title>
        <style>
            * {{ box-sizing: border-box; }}
            body {{
                margin: 0; padding: 40px;
                font-family: Arial, sans-serif;
                color: #1e293b; background: #f1f5f9;
            }}
            main {{
                max-width: 1100px; margin: auto; padding: 36px;
                background: white; border-radius: 14px;
            }}
            header {{ border-bottom: 3px solid #2563eb; padding-bottom: 20px; }}
            h1 {{ margin-bottom: 8px; color: #0f172a; }}
            .muted {{ color: #64748b; }}
            .summary {{
                display: grid; grid-template-columns: repeat(4, 1fr);
                gap: 12px; margin: 28px 0;
            }}
            .metric {{
                padding: 18px; background: #f8fafc;
                border: 1px solid #e2e8f0; border-radius: 10px;
            }}
            .metric span {{ display: block; color: #64748b; }}
            .metric strong {{ display: block; font-size: 28px; margin-top: 8px; }}
            .details {{ margin: 24px 0; line-height: 1.8; }}
            table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
            th, td {{
                padding: 12px; border: 1px solid #e2e8f0;
                text-align: left; vertical-align: top;
            }}
            th {{ background: #0f172a; color: white; }}
            tr:nth-child(even) {{ background: #f8fafc; }}
            .note {{
                margin-top: 28px; padding: 16px;
                background: #eff6ff; border-left: 4px solid #2563eb;
            }}
            button {{
                padding: 11px 18px; border: 0; border-radius: 8px;
                color: white; background: #2563eb; cursor: pointer;
            }}
            @media print {{
                body {{ padding: 0; background: white; }}
                main {{ padding: 10px; }}
                button {{ display: none; }}
                table {{ font-size: 10px; }}
            }}
            @media (max-width: 700px) {{
                body {{ padding: 10px; }}
                main {{ padding: 16px; overflow-x: auto; }}
                .summary {{ grid-template-columns: repeat(2, 1fr); }}
            }}
        </style>
    </head>
    <body>
    <main>
        <header>
            <h1>NetSentinel</h1>
            <p>Network Security Assessment Report</p>
            <p class="muted">Scan #{scan_id} · Generated from saved assessment</p>
        </header>

        <section class="details">
            <strong>Target:</strong> {target}<br>
            <strong>Date:</strong> {created_at}<br>
            <strong>Open Ports:</strong> {int(scan.get("total_open_ports", 0))}<br>
            <strong>Total Findings:</strong> {int(scan.get("total_findings", 0))}
        </section>

        <h2>Risk Distribution</h2>
        <section class="summary">{summary_html}</section>

        <h2>Security Findings</h2>
        <table>
            <thead>
                <tr>
                    <th>Port</th><th>Service</th><th>Severity</th>
                    <th>Finding</th><th>Description</th><th>Recommendation</th>
                </tr>
            </thead>
            <tbody>{findings_html}</tbody>
        </table>

        <div class="note">
            <strong>Assessment limitation:</strong>
            These findings are rule-based exposure observations.
            They do not confirm exploitable vulnerabilities.
            Review each recommendation and validate the host configuration.
        </div>

        <p style="margin-top:28px">
            <button onclick="window.print()">Print / Save as PDF</button>
        </p>
        <p class="muted">Generated by NetSentinel · Authorized security assessment only</p>
    </main>
    </body>
    </html>
    """

    return HTMLResponse(
        content=html,
        headers={
            "Content-Disposition": f'attachment; filename="netsentinel-scan-{scan_id}-report.html"'
        }
    )


@router.get("/scan/{scan_id}/excel")
def export_excel(scan_id: int):
    scan = load_scan(scan_id)

    workbook = Workbook()

    # Summary sheet
    summary = workbook.active
    summary.title = "Summary"

    summary.append(["NetSentinel Security Assessment"])
    summary.append(["Scan ID", scan_id])
    summary.append(["Target", scan.get("target", "")])
    summary.append(["Date", scan.get("created_at", "")])
    summary.append(["Open Ports", scan.get("total_open_ports", 0)])
    summary.append(["Total Findings", scan.get("total_findings", 0)])
    summary.append([])
    summary.append(["Risk Level", "Count"])

    risk_summary = scan.get("risk_summary", {})

    for level in ["High", "Medium", "Low", "Info"]:
        summary.append([level, risk_summary.get(level, 0)])

    summary["A1"].font = Font(bold=True, size=16, color="FFFFFF")
    summary["A1"].fill = PatternFill("solid", fgColor="172554")

    for cell in summary[8]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1D4ED8")

    summary.column_dimensions["A"].width = 28
    summary.column_dimensions["B"].width = 35

    # Findings sheet
    findings_sheet = workbook.create_sheet("Findings")

    headers = [
        "Port", "Protocol", "Service", "Severity",
        "Finding", "Description", "Recommendation"
    ]
    findings_sheet.append(headers)

    for cell in findings_sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="172554")
        cell.alignment = Alignment(horizontal="center")

    for finding in scan.get("findings", []):
        findings_sheet.append([
            finding.get("port", ""),
            finding.get("protocol", "TCP"),
            finding.get("service", ""),
            finding.get("severity", ""),
            finding.get("title", ""),
            finding.get("reason", finding.get("description", "")),
            finding.get("recommendation", "")
        ])

    widths = [12, 14, 24, 14, 32, 55, 55]

    for index, width in enumerate(widths, start=1):
        column = findings_sheet.cell(row=1, column=index).column_letter
        findings_sheet.column_dimensions[column].width = width

    findings_sheet.freeze_panes = "A2"
    findings_sheet.auto_filter.ref = findings_sheet.dimensions

    for row in findings_sheet.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)

    # Assessment limitation
    summary.append([])
    summary.append([
        "Note",
        "Rule-based exposure assessment. Findings do not confirm exploitable vulnerabilities."
    ])
    summary.column_dimensions["B"].width = 75

    output = BytesIO()
    workbook.save(output)
    output.seek(0)

    return Response(
        content=output.getvalue(),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={
            "Content-Disposition": f'attachment; filename="netsentinel-scan-{scan_id}.xlsx"'
        }
    )
