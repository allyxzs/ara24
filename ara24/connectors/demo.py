from datetime import datetime, timezone
from ara24.connectors.base import DeliveryResult

class DemoConnector:
    def __init__(self, platform: str):
        self.platform = platform
    def publish(self, content: str, media_url: str | None = None) -> DeliveryResult:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
        return DeliveryResult(
            external_id=f"demo-{self.platform}-{stamp}",
            status="simulated",
            details={"mode": "demo", "message": "Nenhuma rede social foi contatada.", "media_attached": bool(media_url)},
        )
