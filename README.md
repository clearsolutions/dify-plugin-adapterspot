# Power Adapter Label Reader

**Author:** adapterspot
**Version:** 0.1.0
**Type:** tool
**Source repository:** https://github.com/clearsolutions/dify-plugin-adapterspot

Send one photo of a power adapter label, or of the rating plate on a device, and get the output voltage, current, wattage, connector and polarity back as JSON. The result also says what a replacement power supply must meet, with plain-English rules your app or agent can show to a user.

The plugin uses the [Power Adapter Label Reader API](https://adapterspot.com/en/api/) by AdapterSpot.

## Tools

| Tool | What it does | Quota |
|---|---|---|
| **Read Power Adapter Label** | Reads a label photo (JPEG, PNG or WebP) and returns `output`, `connector` and a `requirements` object. | 1 label read |
| **Get Power Supply Requirements** | Turns at least two of voltage, current and power (plus optional connector and polarity) into the same `requirements` object. | free |

## Setup

1. Get a free API key on the [API page](https://adapterspot.com/en/api/#key). The free tier includes 10 label reads per month; requirement lookups are free.
2. In Dify, install the plugin from the Marketplace.
3. Open **Tools → Power Adapter Label Reader → Authorize** and paste your API key. The plugin checks the key once against `/v1/usage`, which does not use any quota.

## Usage

**In a workflow or chatflow:** add a file input (image), connect it to **Read Power Adapter Label**, then use `requirements.rules` or the text output in an Answer node.

**In an agent:** enable both tools. When a user uploads a photo of a power supply label, the agent calls **Read Power Adapter Label**; when the user types the ratings ("12 V, 5 A, 5.5 × 2.1 mm"), it calls **Get Power Supply Requirements**.

Example output of **Get Power Supply Requirements** for 12 V and 5 A with a 5.5 × 2.1 mm plug:

```json
{
  "input": { "voltage_v": 12, "current_a": 5, "power_w": 60, "computed_field": "power_w" },
  "requirements": {
    "voltage_v": 12, "min_current_a": 5, "min_power_w": 60,
    "connector": { "id": "b21", "name": "5.5 × 2.1 mm barrel" },
    "polarity": "center_positive",
    "complete": true,
    "rules": [
      "Use exactly 12 V DC. A different voltage can damage the device.",
      "Current rating at least 5 A (60 W). A higher rating is safe: the device only draws what it needs.",
      "Plug: 5.5 × 2.1 mm barrel.",
      "Polarity: center positive (+ on the inner pin)."
    ]
  }
}
```

Both tools also return a short text answer with the same rules.

## Credentials

| Credential | Where to get it |
|---|---|
| API key | Free by e-mail on the [API page](https://adapterspot.com/en/api/#key). Requesting a new key with the same address replaces the old one. |

## Connection requirements

The plugin makes outbound HTTPS calls to one host only: `api.adapterspot.com` (port 443). Self-hosted Dify needs outbound internet access to that host. A label read usually takes a few seconds; the plugin waits up to 60 seconds.

**Self-hosted Dify:** the label tool reads the uploaded photo through Dify's file URL, so `FILES_URL` must be set in your Dify `.env` (for the default Docker setup: `FILES_URL=http://api:5001`). Without it, Dify passes a relative file URL and the tool reports "Invalid file URL". This applies to every plugin that receives files.

## Errors

| Message | Meaning |
|---|---|
| API key missing or invalid | Check or request a new key. |
| The label could not be read | Retake the photo closer and sharper, with the output side of the label in view. |
| Free label reads used up | Wait for next month or mail info@adapterspot.com for a larger quota. |
| Temporarily at capacity | Try again in a few minutes. |

## Privacy

Photos are only used to read the label and are not stored. See [PRIVACY.md](PRIVACY.md) and the [AdapterSpot privacy policy](https://adapterspot.com/en/privacy/).

## Support

Questions or a higher quota: info@adapterspot.com. Issues and source code: https://github.com/clearsolutions/dify-plugin-adapterspot
