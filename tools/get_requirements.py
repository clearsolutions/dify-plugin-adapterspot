from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from utils.client import AdapterSpotError, call


class GetRequirementsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        params: dict[str, Any] = {}
        for name in ("voltage", "current", "power"):
            value = tool_parameters.get(name)
            if value not in (None, ""):
                params[name] = value
        if len(params) < 2:
            raise ValueError("Give at least two of voltage, current and power.")
        connector = (tool_parameters.get("connector") or "").strip()
        if connector:
            params["connector"] = connector
        polarity = tool_parameters.get("polarity")
        if polarity in ("center_positive", "center_negative"):
            params["polarity"] = polarity
        try:
            result = call("GET", "/v1/requirements", self.runtime.credentials["api_key"], params=params)
        except AdapterSpotError as exc:
            raise ValueError(str(exc)) from None

        yield self.create_json_message(result)
        rules = (result.get("requirements") or {}).get("rules") or []
        yield self.create_text_message("\n".join(f"- {rule}" for rule in rules) or "No requirements returned.")
