# Privacy Policy

This plugin is published by AdapterSpot (Clear Solutions BV, Bosdreef 8, 2910 Essen, Belgium).

## What the plugin sends

- **Read Power Adapter Label** sends the photo you pass to the tool, base64-encoded, to the AdapterSpot API at `https://api.adapterspot.com/v1/label`, together with your API key and the chosen note language.
- **Get Power Supply Requirements** sends only the values you enter (voltage, current, power, connector, polarity) and your API key to `https://api.adapterspot.com/v1/requirements`.
- When you save the credentials, the plugin calls `https://api.adapterspot.com/v1/usage` once to check the key.

The plugin itself does not store, log or collect any user data. Your API key is stored by Dify as an encrypted credential.

## What the AdapterSpot API does with it

- Photos are forwarded to our AI provider (Anthropic) only to read the label. We do not store them.
- For your API key we store your e-mail address, the key in hashed form and a monthly usage counter. We use them only to send you the key, apply the free quota and answer support questions.
- To prevent abuse we keep a daily counter per hashed IP address. We do not store IP addresses themselves.

Full policy: https://adapterspot.com/en/privacy/

## Data retention and deletion

Photos are not retained. To have your e-mail address, key and usage counter deleted, mail info@adapterspot.com.

## Contact

info@adapterspot.com
