from google.api_core.universe import resolve_client_universe as resolve_client_universe

GOOGLE_CLOUD_UNIVERSE_DOMAIN: str
DEFAULT_UNIVERSE: str

class APICoreVersionError(ValueError):
    def __init__(self) -> None: ...

HAS_UNIVERSE: bool

def check_api_core_compatible_with_credentials_universe(credentials) -> None: ...
def validate_request_credentials_universe(client_universe, credentials) -> None: ...
