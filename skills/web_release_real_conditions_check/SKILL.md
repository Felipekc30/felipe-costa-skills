# Web Release Real Conditions Check

## Treat a visual reference as the specification

- When the user sends reference videos or screenshots, confirm they arrived and watch start, middle and end frames before building. A prompt describing them is not the references.

- If a reference did not arrive or cannot be played, say so and ask again. Do not fill the gap with generic premium treatment or claim a match to an unseen reference.

- Write the reference mechanics down from observed frames before building, covering what moves, what stays fixed, how scroll and touch change the scene, typography placement and colour changes. Compare rendered frames side by side before delivery, and treat a mismatch in the moving element as not ready even when every route returns success.

- Prove interactive feel with the gesture itself, not with physics numbers in code. Drag the element slowly and fast, capture it mid drag and while settling, and compare deformation, lag and overshoot against the reference. A rigid piece rotating as one plate, however correct its swing angle, is not cloth, liquid or any material that bends, and a premium price quoted for matching the reference stays conditional until the user drags it on their phone and feels the match.

- When a new rendering of an element replaces an old one, remove or hide the old element before first paint in every state, including isolated view, front and back, colour change and customer photo. Screenshot the first frame and mid drag and count the element. Two copies stacked, the new correct one underneath the old stiff one, means the replacement never landed, and hiding that depends on a size calculation succeeding at one instant will fail on some phones.

- Preserve an approved layout under a new engine. Add motion without rebuilding structure, identity, cards, navigation, plans or selling flow, and regression check them by name.

## Apply the approved design knowledge by default

- Before building a new product page, load the approved flagship visual system, hero scale, living element, motion, colour, type size and readability, and apply it from version one. Accumulated creation knowledge is specification even when the brief omits it.

- Keep the audience constraint that made the approved version work, such as large type and touch targets for low literacy or weak phone users. Motion that costs readability is a regression.

- When the user reverses a visual experiment mid build, the latest instruction wins. Restore the approved look, keep only what they kept.

- Prove the signature landed before calling a design premium. Compare the rendered narrow frame beside the flagship and name shared elements, hero type, living element, marquee, colour glow, card and button size. Invisible code changes do not count.

## State the purpose before asking to publish

- Before offering a publish choice, state who it is for, what pain it solves, how it sustains itself and what it is not connected to. A pasted prompt or yes on a ready made option is not understanding.

- Separate built, published and earning. Neither loading nor being on the domain is earning until the conversion path below is proven.

## Prove the conversion path reaches the owner

- Walk the money and lead path as the visitor. Submit a test lead and confirm it reaches the server or owner panel. A lead only in the visitor browser is invisible.

- Check the shared link preview before recommending traffic, title, description and image as the messaging apps render them, and put a share action on the result screen when the result is the shareable moment.

## Treat device voice and avatar behaviour as unproven until heard and touched

- Never promise voice gender, age or quality from browser speech synthesis, which belongs to each device. Serve recorded or server audio, light enough for the deploy route, split when size limits refuse the whole.

- Prove an avatar by reactions, not presence. Tap it and trigger each claimed state, greeting by name, expression change, mouth movement, in the live deployment.

- When old behaviour persists after a fix, suspect cache first. Ship a versioned asset or cache busting link and give one concrete tap to test.

## Make the product AI the protagonist, and its chat the store

- When a product sells an AI companion, build the persona as the protagonist from version one, large in the hero and floating in a corner in continuous motion, blinking, waving, changing expression with context and calling attention with a speech bubble that stops once the chat opens. A persona buried in an embedded block in the middle of the page reads as a feature, not the product, and the user will send it back.

- Keep one conversation surface. When the floating avatar opens the chat, remove any embedded chat block instead of running both, and let result screen buttons open that same chat. Two chat surfaces split history and attention.

- Make the chat carry the whole relationship. It greets by name with the visitor diagnostic or history, keeps the conversation across close and reopen, accepts photo and file attachments, and presents the plan proposal and checkout inside the conversation so closing needs no other screen. Prove that path by tapping the avatar, attaching a photo, and reaching the checkout call from inside the chat without a charge.

- Never let the persona pretend to perceive what it cannot. When an attachment stays on the device or no vision model reads it, say so in the chat, ask what is in it, and answer from the reply. A privacy notice beside the attachment control states where the file goes.

- Probe subject depth before calling the persona intelligent. Ask the hard everyday questions of the niche, emotional triggers, weekends and eating out, plateau, relapse, tight budget, then answer with short follow ups such as yes or I could not, and confirm replies vary, use the diagnostic and check in context, end with a next step, and keep health, money and safety guardrails. A local rules engine that passes is fine when named honestly, and it is not a cloud model.

- Choose a visual identity that is not the category default. A green wellness page, a blue finance page or any template palette reads generic even with motion added. Pick a distinctive palette and material, such as a saturated ultraviolet ground with translucent glass cards and buttons, apply it to hero, chat and share image together, and when the user still says generic, change palette, material and persona scale rather than adding more animation.

- When the same product is served from a second address for advertising, prove the second origin as its own store. Its share preview and canonical point at the ad address, campaign parameters are captured and stored with the lead, checkout accepts that origin and returns only to an allowlisted address, and a pending checkout from the new origin succeeds without a charge. Apply every later visual or copy change to both addresses and check a version marker on each, because the two copies drift silently.

## Reproduce the conditions the user actually has

- Test on a phone under weak conditions before calling it ready, small viewport with throttled CPU and memory, not only fast desktop or headless.

- Test unstable network, very slow, full drop mid load, then return. Confirm it resumes or explains itself instead of freezing on a percentage.

- Test a return visit with an old cached version present. Version loader and assets by content and confirm the old version corrects itself.

- Test the installed app path, reopening from the home screen icon. Its shell can hold different cache and session state.

## Prove the first visit as a stranger

- Enter as a first time visitor from a shared link, no cache, account, session or service worker, smallest phone size. Logged in tests hide first entry failures.

- Include an older browser and in app webview. Feature detect loader APIs such as stream decompression, give fallbacks such as transport compression, cap retries and name the real reason instead of retrying a doomed step.

- Check first screen geometry. The main call to action fits without scrolling and a tall centred card keeps its top reachable, measured in the rendered small frame.

- Require a clean first visit network log. Not found preloads on every cold visit are defects, and the build should remove dead preloads.

## Keep the first load survivable

- Count initial requests and bytes before release, and prefer fewer, larger compressed parts when the deploy route allows them, since many small parts multiply failure points.

- Keep download concurrency low and adaptive. Reduce concurrency automatically when failures appear.

- Bound the worst wait after failure. Detect a stalled transfer in seconds and cap the pause before retrying.

- Persist partial progress so a reload resumes instead of restarting, with progress messages in plain words. Never promise it runs on literally any device, and state hard limits such as no connection or no required graphics support.

- Render first paint immediately, hydrate session and auth after. A blank page during session check reads as broken.

- Degrade quality on a weak phone, never the experience. Lower pixel ratio, shadows and particles while keeping motion, with a cheap fallback renderer. Less motion only when the user asked.

- Keep technical controls off the customer surface. Quality selectors, level pickers, light mode badges and device apology text read as defects. Seller choices live in the panel or link parameters.

- Capture a rendered narrow frame before publishing a visual change across variants. Simulated geometry does not prove overlap, and floating chips have shipped over the business name. If rendering cannot run, say unverified and keep floaters in a safe area or drop them.

## Test with real volume, not sample data

- Load lists and panels at worst case volume, hundreds of records, dozens of jobs. Render a window, summarise queues, expand on demand.

- Exercise load more with more items than one page. Confirm it appends, reaches a clear end, never silently does nothing.

- Check session survival across reopening and token expiry. A panel forgetting login reads as lost work.

- Coalesce or deduplicate repeated queued requests where the same search or job can be submitted many times.

## Verify identity on shared links

- Derive name, contact, category and imagery on a shared link from that business record, never copied parameters.

- Open the exact generated link fresh and check every call to action against the record. Route around unconfirmed contact channels instead of guessing.

- Match preview imagery and offers to what that category actually sells.

## Walk the whole path with the exact real inputs

- Start where the user starts and walk every step in order, with no teleport, shortcut, seeded state or starting at the destination. A start line, summit or dashboard reached directly proves nothing about the climb, entry or setup that leads there, so cover the approach, the transitions between modes, a fall or failure and its recovery, and the finish.

- Treat visible geometry as unproven until it carries the user. Ramps, platforms, buttons and panels can render without collision, a working handler or a real destination, so step on, tap and submit each one along the path instead of judging from a screenshot.

- Scope every new limit or guard to the mode and place that needed it, then regression test the neighbouring paths that legitimately exceed it. A ceiling, cap, timeout or block added for one mode has silently broken another mode sharing the same code.

- Prove entry with the exact account the user will use, created from scratch through the real signup path. Check the identifier length and format against the input field limit, any silent truncation, the database constraint and any automatic or device account that can shadow it, and prove both sides: the owner gets in and another account does not.

- Play a real session at the smallest phone size with every transient overlay up at once, such as toast, mission card, open chat, social rail, minimap, profile and currency. The centre and the avatar stay visible, secondary panels start collapsed without removing any function, and every primary mechanic has a labelled button beside the core controls, never only inside a settings menu or on a keyboard key. Tap it and confirm its state label flips, such as fly to land.

- Prove adaptive quality actually downgrades. Throttle the device or feed sustained long frames while moving, and confirm the tier drops within seconds, shadows and pixel ratio fall, and frame rate recovers. A long frame must count as a slow sample, never reset or discard the measurement so the weakest device stays on the highest tier. Weak hardware starts on the light tier instead of earning it through stutter.

- Count and check copy against the destination before handing it over to paste. Verify the field character limit, expiry or duration setting and audience visible in the user's screenshot, and give a counted version that fits, instead of correcting after the user is about to save it.

## Propagate approved copy to the system in use

- When copy improves in draft or chat, find every surface still generating or storing the old version before calling it done.

- Update the generator and the stored records that have not been sent or contacted yet, and leave sent, contacted and historical records untouched so their history stays true. Keep the surrounding structure unchanged when the user asked for a copy fix only.

- Sample regenerated records across categories for their own name, rating, link and call to action. Report changed, untouched and one example.

## Split surfaces without leaving the other half behind

- When a product splits into a public user app and a separate admin area, search the served public bundle for admin identifiers, handlers and routes after the split. Leftover admin code has broken the whole list rendering while other sections looked fine, and the split is not done until the public surface runs with none of it present.

- Render the public app as an anonymous visitor and count what appears against what the page claims. The number of cards or items visible by default equals the count in the hero or header, the full list shows up front with no search or filter interaction required, and empty categories and stale counts are removed so hero, filters and list agree. A hero promising items over an empty list is a failed release, whatever the data file contains.

- Tap the public controls in that anonymous render, including category filters, search, the main finder or match action and cookie choice, and confirm each changes the list or state as labelled. Dead buttons beside an empty list point at a script error early in rendering, so read the console before announcing a cause.

- Test every outbound link the page earns from, one by one, for a successful response and for the owner referral or tracking parameters arriving intact at the final destination. Appending generic tracking parameters can break a referral link, so keep referral destinations exactly as issued.

- After a screenshot of an empty or dead public page, make no fixed claim from a code change alone. Reopen the live address, render and count the list, tap the controls, then report, because announcing the same empty page fixed twice makes the user the quality control.

## Prove the fix is in the live deployment

- Fetch the exact address the user opens after publishing and confirm the domain or alias points at the new deployment, then search the served code or bundle for a marker of the fix. A successful deploy and a correct local diff are not proof, because a fix has been announced while only the visual change shipped and the user retested the old behaviour.

- Reproduce the exact logged in tap or submit yourself with a test account before asking the user to retest. A server side success such as an integration token being issued proves the backend only, not the client button, session, content security policy or redirect the user actually touches.

- Prove the entry point in the served panel, not in the code. Open the live panel as the owner and see the new button rendered and tappable before naming it to the user. A button merged but not yet published, or published to a second address while the panel deploy lags, reads to the user as missing, and each address needs its own check because login on one domain does not carry to another.

- Check every dialog in its initial state on a fresh load. It starts closed, opens only after the selection it acts on, keeps that selection, and closes by its cancel control and backdrop. A purchase window born open by a style error, with nothing selected and no way out, traps the first visitor, and fixing only the error message inside it leaves the trap standing.

- When the user reports the same screen after a fix, reproduce that exact state from their screenshot before naming a cause. The first plausible cause has already been announced and disproven once in this pattern, so verify the served file carries the fix and the initial state is clean before asking for another tap.

- Wait for the deploy itself to finish before announcing anything live. A backgrounded or accepted deploy command is not a deployment, and announcing the product live before its completion result returns leaves the claim unproven even when the link later works.

- Never trust an omitted deploy target to mean preview on a brand new project. The first deployment can be born in production, finish in seconds and refuse cancellation. Set deployment protection or an explicit preview target before the first deploy when only preview is authorised, then read back the target field and public reachability before handing over any link.

- Make failure states name the reason, such as the status or provider message, instead of a generic error. One screenshot should be enough to diagnose the next fix without another blind retest.

## Verify claimed infrastructure and console configuration

- Check the connected accounts for every named project, database and deployment in an imported brief before building on it. When it is in no connected account, treat the brief as unverified, say so once with what was checked, and hand over no manual SQL or console steps for an account you cannot reach.

- When the user then directs you to build it here with their data and no more questions, rebuild in the connected accounts instead of re-asking. Reuse the login and panel they already use, isolate new records, seed enough real looking data, and leave only the genuinely external dependency pending.

- When the user must paste keys into a provider console, name the exact project and environment first, including Preview versus Production, and warn them not to screenshot values or the open keyboard with its suggestions.

- After each console save, verify server side by variable name and environment only, never by value, then redeploy when the platform requires it and test the endpoint before claiming the integration is on. Report which names are present and which one is still missing, so the user repeats only the missing step.

- Treat scheduled infrastructure as unproven until it fires unattended. Code containing a schedule is not a registered schedule, and a manual first run or heartbeat proves only that run. Read the schedule back from the provider, then observe one tick nobody forced, or say plainly that round the clock running is not proven yet. A watcher announced as checking every few minutes while its clock was never registered is blind exactly when it is needed.

- Separate registered from running for agents and skills moved to a new host. A database row naming an agent and its skill, plus a shared memory table, is a registry, not that skill executing there. State what actually runs on the host within its per request limits, what still runs elsewhere, and prove one real task end to end before calling the move complete or fully functional.

## Keep the plan promise identical everywhere

- When features differ by paid plan, write one feature matrix and make home, preview, plan selector, order, tracking, panel and outreach copy all state the same inclusions and exclusions. A preview that demos the top tier must label it as that tier demonstration and show what the chosen plan actually includes.

- Enforce the plan cap on the server, not only in the interface. Prove it with a test order that asks for a feature above its plan and confirm the stored order carries only what that plan includes, at the server price, then cancel the test order.

## Deliver proof the user can actually open

- When the user asks for a proof video because their phone display is poor, send a light compressed version first, with a frame or two beside it, and give a status update before they have to chase for it.

- When a delivered file does not open, resend lighter or as a direct link, never the same file, and confirm it opened before counting it delivered.

## Announce only what was proven

- Report the conditions tested, request and byte counts, time to usable under the slow profile, full path walked, exact account proven and live deployment checked alongside any ready claim. Separate what simulation proved from what still needs the user's own device.

- Treat a fresh failure report from the user's device as new evidence that outranks the simulation. Reproduce that exact state first, look for the worst case wait and the request count before repeating the previous explanation, and do not announce the same fix twice.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prefetch likely next assets during a step where the user is already waiting or choosing, skipping data saver and very slow connections, so the heavy screen opens from cache.

- Keep a known good deploy identified before publishing a loading change, so a regression can roll back in one step.
