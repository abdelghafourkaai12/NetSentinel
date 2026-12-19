import ipaddress
import nmap


class PortScanner:

    def __init__(self):
        self.scanner = nmap.PortScanner()

    def scan_ports(self, target: str, top_ports: int = 100):

        try:
            address = ipaddress.ip_address(target)

            if not address.is_private:
                raise ValueError("Only private IP addresses are allowed.")

            if not 1 <= top_ports <= 1000:
                raise ValueError("top_ports must be between 1 and 1000.")

            self.scanner.scan(
                hosts=str(address),
                arguments=f"-sV --top-ports {top_ports} -T3"
            )

            results = []

            for host in self.scanner.all_hosts():
                details = self.scanner[host]
                open_ports = []

                for protocol in details.all_protocols():
                    for port, service in details[protocol].items():
                        open_ports.append({
                            "port": port,
                            "protocol": protocol,
                            "state": service.get("state"),
                            "service": service.get("name", "unknown"),
                            "product": service.get("product", ""),
                            "version": service.get("version", "")
                        })

                results.append({
                    "ip": host,
                    "status": details.state(),
                    "open_ports": open_ports,
                    "total_open_ports": len(open_ports)
                })

            return {
                "target": str(address),
                "scanned_ports": top_ports,
                "results": results
            }

        except nmap.PortScannerError as error:
            raise RuntimeError(f"Nmap scanning error: {error}") from error

        except ValueError:
            raise

        except Exception as error:
            raise RuntimeError(f"Port scanning failed: {error}") from error
