import ipaddress
import nmap


class NetworkScanner:

    def __init__(self):
        self.scanner = nmap.PortScanner()

    def discover_hosts(self, network: str):
        try:
            subnet = ipaddress.ip_network(network, strict=False)

            if not subnet.is_private:
                raise ValueError("Only private networks are allowed.")

            if subnet.num_addresses > 256:
                raise ValueError("Network range is too large. Maximum: 256 addresses.")

            self.scanner.scan(
                hosts=str(subnet),
                arguments="-sn -T3 --reason"
            )

            devices = []

            for host in self.scanner.all_hosts():
                details = self.scanner[host]

                addresses = details.get("addresses", {})

                devices.append({
                    "ip": host,
                    "mac": addresses.get("mac"),
                    "hostname": details.hostname() or "Unknown",
                    "status": details.state(),
                    "vendor": next(iter(details.get("vendor", {}).values()), "Unknown")
                })

            return {
                "network": str(subnet),
                "total_devices": len(devices),
                "devices": devices
            }

        except nmap.PortScannerError as error:
            raise RuntimeError(f"Nmap scanning error: {error}") from error

        except ValueError:
            raise

        except Exception as error:
            raise RuntimeError(f"Discovery failed: {error}") from error
