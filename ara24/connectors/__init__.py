from ara24.connectors.base import Connector, DeliveryResult, NotConfigured
from ara24.connectors.demo import DemoConnector
from ara24.config import settings

def get_connector(platform: str) -> Connector:
    if settings.demo_mode:
        return DemoConnector(platform)
    # Production adapters are intentionally fail-closed until their OAuth scopes,
    # app review and platform-specific publishing workflow are configured.
    raise NotConfigured(f"Conector {platform} ainda não foi configurado para publicação real.")
