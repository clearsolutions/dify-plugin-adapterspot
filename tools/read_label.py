import base64
from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from utils.client import AdapterSpotError, call

MAX_BYTES = 3_700_000
IMAGE_TYPES = {"image/jpeg", "image/png", "image/webp"}


class ReadLabelTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        image = tool_parameters.get("image")
        if image is None:
            raise ValueError("Add a photo of the power adapter label.")
        mime = (getattr(image, "mime_type", None) or "").lower()
        if mime and mime not in IMAGE_TYPES:
            raise ValueError(f"Unsupported file type {mime}. Send a JPEG, PNG or WebP photo.")
        data = image.blob
        if len(data) > MAX_BYTES:
            raise ValueError("The photo is too large (max about 3.7 MB). Resize it to about 1600 px on the long side.")

        body = {"image": base64.b64encode(data).decode("ascii")}
        lang = tool_parameters.get("lang") or "en"
        if lang in ("en", "nl", "fr"):
            body["lang"] = lang
        try:
            result = call("POST", "/v1/label", self.runtime.credentials["api_key"], json=body, timeout=60)
        except AdapterSpotError as exc:
            raise ValueError(str(exc)) from None

        yield self.create_json_message(result)
        yield self.create_text_message(summary(result))


def summary(result: dict) -> str:
    """Plain-text answer for chat apps and agents."""
    if not result.get("readable"):
        return result.get("note") or "The label could not be read."
    lines = [result.get("note") or "Label read."]
    req = result.get("requirements") or {}
    lines += [f"- {rule}" for rule in req.get("rules") or []]
    return "\n".join(lines)
