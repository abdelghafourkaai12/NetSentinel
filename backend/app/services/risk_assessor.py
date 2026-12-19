class RiskAssessor:

    RULES = {
        135: {
            "severity": "Medium",
            "title": "Windows RPC exposed",
            "reason": "Remote Procedure Call is accessible on this host.",
            "recommendation": "Restrict access to trusted systems and review Windows Firewall rules."
        },
        139: {
            "severity": "Medium",
            "title": "NetBIOS service exposed",
            "reason": "NetBIOS session service is accepting connections.",
            "recommendation": "Disable NetBIOS if unnecessary and restrict network access."
        },
        445: {
            "severity": "Medium",
            "title": "SMB service exposed",
            "reason": "SMB is accessible and may expose file-sharing services.",
            "recommendation": "Restrict SMB to trusted networks, disable SMBv1, and review shared folders."
        },
        3306: {
            "severity": "High",
            "title": "MySQL database port exposed",
            "reason": "The MySQL service is reachable over the network.",
            "recommendation": "Restrict database access to authorized application hosts and review authentication settings."
        },
        8080: {
            "severity": "Low",
            "title": "HTTP service detected",
            "reason": "An HTTP service is accessible on port 8080.",
            "recommendation": "Verify whether HTTP is required and use HTTPS when sensitive data is transmitted."
        }
    }

    def assess(self, scan_result: dict):

        findings = []

        for host in scan_result.get("results", []):
            for port_info in host.get("open_ports", []):

                port = port_info["port"]
                rule = self.RULES.get(port)

                if rule:
                    finding = {
                        "ip": host["ip"],
                        "port": port,
                        "service": port_info.get("service", "unknown"),
                        **rule
                    }
                else:
                    finding = {
                        "ip": host["ip"],
                        "port": port,
                        "service": port_info.get("service", "unknown"),
                        "severity": "Info",
                        "title": "Unclassified open port",
                        "reason": "An open port was detected but no specific assessment rule exists.",
                        "recommendation": "Identify the application using this port and verify whether network access is required."
                    }

                findings.append(finding)

        summary = {
            "High": 0,
            "Medium": 0,
            "Low": 0,
            "Info": 0
        }

        for finding in findings:
            summary[finding["severity"]] += 1

        return {
            "target": scan_result.get("target"),
            "total_open_ports": sum(
                host.get("total_open_ports", 0)
                for host in scan_result.get("results", [])
            ),
            "total_findings": len(findings),
            "risk_summary": summary,
            "findings": findings,
            "assessment_note": (
                "Rule-based assessment only. Findings indicate exposure and configuration "
                "review priorities, not confirmed vulnerabilities."
            )
        }
