import sqlite3
import json
from pathlib import Path
from datetime import datetime, timezone


DB_PATH = Path(__file__).resolve().parents[2] / "netsentinel.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    connection.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            target TEXT NOT NULL,
            total_open_ports INTEGER NOT NULL,
            total_findings INTEGER NOT NULL,
            risk_summary TEXT NOT NULL,
            findings TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    return connection


def save_scan(assessment: dict):
    created_at = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO scans (
                target,
                total_open_ports,
                total_findings,
                risk_summary,
                findings,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            assessment["target"],
            assessment["total_open_ports"],
            assessment["total_findings"],
            json.dumps(assessment["risk_summary"]),
            json.dumps(assessment["findings"]),
            created_at
        ))

        scan_id = cursor.lastrowid

    return scan_id, created_at


def get_scan_history(limit: int = 20):
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT id, target, total_open_ports,
                   total_findings, risk_summary, created_at
            FROM scans
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

    results = []

    for row in rows:
        item = dict(row)
        item["risk_summary"] = json.loads(item["risk_summary"])
        results.append(item)

    return results


def get_scan_by_id(scan_id: int):
    with get_connection() as connection:
        row = connection.execute("""
            SELECT * FROM scans WHERE id = ?
        """, (scan_id,)).fetchone()

    if row is None:
        return None

    result = dict(row)
    result["risk_summary"] = json.loads(result["risk_summary"])
    result["findings"] = json.loads(result["findings"])

    return result
