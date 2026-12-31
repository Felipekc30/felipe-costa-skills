# WhatsApp Cloud API Onboarding

## Check the number before any console work

- Establish who owns the number first, before creating apps or tokens. A number already registered on WhatsApp, or held in a business portfolio the user does not administer, cannot be connected by effort alone, and finding that out after hours of setup is what makes users quit.

- Ask which route the user wants for that number, keeping the same number through official coexistence with the WhatsApp Business app, registering a number directly on the Cloud API without an app, or using a new number. Each route has different eligibility, so confirm the choice before touching a console.

- Offer the partner route early when the user is not technical or the console path looks long, with its cost priced against the direct route. A BSP or tech partner that performs the connection for clients is a real option, and presenting it only after frustration reads as surrender.

## Prepare the backend before asking for a single tap

- Build and test everything on your side first, including the webhook endpoint, signature verification, message handling and the client record the webhook will look up. A first message that arrives before its number is registered in your system gets ignored as unknown.

- Instrument before testing. Record the message id of every send and the final delivery status and literal error Meta returns on the status webhook, so a failed delivery explains itself instead of starting a guessing round.

- Name every secret exactly and say where it goes. Replacing an existing secret and creating a new secret with a descriptive name are different actions, and the second one leaves the old value in force while looking done. Confirm which action the user took before retesting.

- Keep tokens and app secrets out of chat and screenshots. Warn before the user opens a screen that shows one, and have them paste values only into the secret store of the service that needs them.

## Guide the console in single steps

- Give one screen and one action at a time, with a direct link to that screen. Long numbered lists across several Meta panels lose the user, and each panel renames the same concepts.

- Verify each step from your side before moving on, such as reading back the webhook subscription or the registered number. A user report of done plus your own check beats either alone.

- Watch for the frustration signal and stop pushing. When the user says it is too complicated or wants to delete everything, pause the setup, explain that leaving it parked costs nothing while deleting loses the app, token and webhook already configured, and offer the partner route or a later resume from the exact stopping point.

## Prove delivery, not acceptance

- Treat an accepted send as unproven. Meta accepting a message is not the message arriving, so report success only after a delivery status returns or the user confirms receipt on the handset.

- When a test message does not arrive, read the recorded status and literal error before changing anything. Common causes include a recipient not on the test allowlist, a token without permission to register or send for that number, and a webhook rejecting status callbacks over a mismatched app secret.

- Change one variable per retest. Swapping tokens, secrets and numbers in the same round destroys the evidence about which change mattered.

- Close with a real two way conversation on the production number before pointing public calls to action at it. A template hello arriving is not an agent answering customers.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Meta for Developers](https://developers.facebook.com/) for creating the app, configuring the WhatsApp product and subscribing the webhook. Carry the exact app and number the user chose into `browser.browse` and verify the subscription state there instead of trusting a screenshot alone.

- [Meta Business Suite](https://business.facebook.com/) for checking which business portfolio holds a number and who administers it. Verify portfolio ownership there before starting token or registration work.

## Alternatives for better results

- Prove the whole flow on a Meta test number in simulation first, then repeat only the registration step on the production number.

- Write the client installation guide while setting up the first number, since every later client repeats the same screens.
