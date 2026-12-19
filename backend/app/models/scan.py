from pydantic import BaseModel, Field


class DiscoveryRequest(BaseModel):
    network: str = Field(
        ...,
        description="Private network in CIDR notation, e.g. 192.168.28.0/24",
        examples=["192.168.28.0/24"]
    )
from pydantic import BaseModel, Field


class PortScanRequest(BaseModel):
    target: str = Field(
        ...,
        description="Private IP address to scan",
        examples=["192.168.28.254"]
    )

    top_ports: int = Field(
        default=100,
        ge=1,
        le=1000,
        description="Number of common TCP ports to scan"
    )
