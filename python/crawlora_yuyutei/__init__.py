"""Typed Yuyu-tei client for the Crawlora hosted API."""

from .platform import YuyuTeiClient, AsyncYuyuTeiClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = YuyuTeiClient
AsyncClient = AsyncYuyuTeiClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Yuyu-tei'
PLATFORM = 'yuyutei'
CONTRACT_REVISION = 'sha256:b520052a956db8cf13595bb80fe6acff36990af30bdd4251626f1fa96f7ff10d'

__all__ = [
    "YuyuTeiClient", "AsyncYuyuTeiClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
