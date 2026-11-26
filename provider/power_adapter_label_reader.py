from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from utils.client import AdapterSpotError, call


class PowerAdapterLabelReaderProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = (credentials.get("api_key") or "").strip()
        if not api_key:
            raise ToolProviderCredentialValidationError("Enter your AdapterSpot API key.")
        try:
            # /v1/usage needs a valid key and does not use any quota.
            call("GET", "/v1/usage", api_key, timeout=15)
        except AdapterSpotError as exc:
            raise ToolProviderCredentialValidationError(str(exc)) from None
