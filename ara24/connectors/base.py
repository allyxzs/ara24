from dataclasses import dataclass
from typing import Protocol

@dataclass
class DeliveryResult:
    external_id: str
    status: str
    details: dict

class NotConfigured(RuntimeError):
    pass

class Connector(Protocol):
    platform: str
    def publish(self, content: str, media_url: str | None = None) -> DeliveryResult: ...
