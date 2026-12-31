# Narrated Short Video Production

## Treat a reference as the specification

- When the user sends a reference link, screenshot or photo and asks for videos in that same model, treat it as the specification for that front, not as loose inspiration. Actually watch the reference before claiming to understand it or starting production, inspecting frames from the start, middle and end and listening to or transcribing its audio. A caption, description, title, thumbnail or other metadata is not watching it.

- Write the format down from what was observed before building: canvas, background, image placement and orientation, on-screen text position, colour, weight and words per beat, voice, music, opening, closing and whether a follow call to action exists. Mark anything not observed as unknown.

- If the reference cannot be played or its frames and audio cannot be reached, say so before producing and ask for a screenshot or the clip itself. Never fill the gap with another series format, voice, captions or closing.

- Keep a reference format scoped to the profile or series the user named for it. Do not carry that format into other fronts, and do not carry another front's defaults into it.

- Match the format mechanics while keeping the words, poem or script original, unless the user supplies their own text to use.

- Before delivery, compare rendered frames from the start, middle and end against the reference and listen to the voice against its character. A mismatch in layout, text or voice means remake, not ready.

- When the request names known characters or real people and asks for their exact likeness in the reference scene, say early that the generator may refuse that likeness or deliver only a resemblance, and name the route that can use real photos when one exists. An original archetype in similar clothes is a different product, so label it as such and never present it as the named character.

- Confirm the composition before generating, especially ensemble together against one character per clip, and generate one probe first. Wait for approval of its likeness and composition before generating the rest.

## Queue the work around the generation limit

- Treat video generation as one shared budget across every series, with daily and weekly windows other fronts can exhaust. Ask for priority only when two ready episodes compete for the same remaining budget.

- Keep one visible queue with front, episode, destination, assets ready and next retry time, updated on every failure.

- Probe with one scene before launching the rest whenever the remaining budget is uncertain, after heavy generation that day or week or any recent limit failure. Fan out only after the probe succeeds, and probe before telling the user the video is in production.

- When generation fails on a daily or weekly limit, stop for that episode, finish what needs no clips (script, voices, captions, description, cover), and schedule one retry after the expected reset. When the reset is not given, say it is unknown and offer real alternatives beside waiting, such as the user recording speaking scenes for assembly here. Never schedule several same day retries at guessed times. When the user completes and publishes it themselves, close the item and do not resume without a new request.

- Treat a content policy refusal as a different block from a limit. Do not retry the same prompt or schedule a resume expecting a reset. Finish the scenes that can generate, keep the episode unbuilt rather than padding it, and offer concrete alternatives that keep real movement.

- Never silently downgrade the format when the limit blocks production. A still image loop is a different product from real moving clips. Offer any fallback explicitly and use it only with approval for that episode.

- Plan scenes against the clip budget before generating, writing the script in segments that match the clips the narration actually needs.

## Match every scene to the narration

- Map each narration segment to its scene before generating or assembling anything. The image or clip on screen must show exactly the object, person or place being spoken about in that segment.

- Keep the series identity fixed across episodes, including narrator voice, character voices and caption style, plus an embedded cover and closing invitation only where that series format includes them. For documentary series, never put the creator name in the closing narration, captions or endcard. Ask for all three actions, follow, comment and share, in the closing narration, captions and endcard, then end. Make the endcard clean, theme background lightly darkened, large legible text, no box behind it, no clutter, and check its frame in the gate. A reference format with no cover or no follow call to action stays that way, and where a cover is part of the format, embed it inside the video instead of delivering it as a separate file. When a closing rule changes mid queue, apply it to episodes not yet rendered and say plainly which ready episodes still carry the old closing instead of implying the whole queue changed.

- Reject generated clips that are garbled, off subject or watermarked instead of padding the episode with them. A shorter honest delay beats a published defect the user may have to delete by hand.

## Give scenes life and expression

- Documentary episodes need images with life and expression when they are shown, so a plain zoom in or out on a still is not the standard for that format. Episodes already produced and queued before a visual standard changes are not remade or republished without a new order, and a new standard is proven on one episode for approval before it becomes the queue standard.

- Render living scenes with the reusable engine in this skill folder instead of hand writing zoompan per episode, with layered parallax, themed particles, a breathing light pulse on the spoken object and an impact shake and flash on the strong narration beat. Gate the movement in the final file, because a scene that renders static is a failed build, same as silent audio. Declare the honest limit when reporting. This is layered motion built from the generated scene image, not generated video clip by clip, and never present it as generated footage.

- Engine parameters, particle choices by theme, the approved reference pattern and the builder for episodes made from a user clip live in the detail file listed at the end. Open it before rendering living scenes.

## Mix audio in a way that cannot fail silently

- Process the narration into its own finished file first, applying tempo, delay and padding there, then mix that file with the music bed in a second step. Combining tempo and delay with the mix in one ffmpeg graph has silently produced near empty audio here, so keep the stages separate.

- Verify the mixed audio before muxing it into the video. Count its frames and measure its mean volume, and abort the build when either is far below what the duration and source levels predict.

- Mux the verified audio into the final video with stream copy so the checked audio is the audio that ships.

## Gate the final file before delivery or publishing

- Check the final MP4 itself, never only the source files, the duration or the resolution. A correct looking file can still carry silent or broken audio.

- Count audio frames in the final file with `ffprobe -count_frames -select_streams a` and measure loudness with the ffmpeg `volumedetect` filter. For a 90 second episode expect roughly 3800 or more AAC frames and a mean volume near minus 22 dB, and scale the frame expectation with duration for other lengths.

- Compare rendered captions against the script segment by segment, including highlighted keywords. Caption completeness is its own check, not covered by listening.

- Confirm the aspect ratio and destination account on the final file, and confirm the embedded cover and closing invitation where the series format includes them, or their absence where it does not. Say a file is checked only after every one of these checks has actually run on that file.

- When the build was adapted from a previous episode, search script, captions, cover and description for the previous title, number and next episode call before rendering, then read the opening frame, cover and closing card in the rendered file.

- If any check fails, fix and recheck the final file before delivering it. When a defect is found after publishing, tell the user plainly, name the affected episode, check whether neighbouring episodes share it and offer a corrected version.

## Publish a long queue without losing your place

- Validate every episode before the first publish, including description length against the destination limit. One overlong description paused a queue mid run and forced edits to all remaining episodes.

- Restate the exact batch before the first publish: every title, version, destination, count and order, resolving pointing words to named items. When two readings are plausible, confirm which one before anything posts, because a published post cannot be undone from here.

- When the user narrows the day to one batch only, stop and hold everything outside it, including posts already scheduled, and confirm the held list before continuing. The newest instruction for the day overrides the earlier schedule, and producing a video is not permission to post it.

- Ready is not authorised. When the user says to post everything that is ready inside an earlier instruction scoped to one series, keep that scope and leave ready episodes of other series held, naming them separately as held. Do not fold another series in just because it is ready and shares the destination, and do not treat a quick yes to a mixed list as widening the scope when each item origin was not unmistakable.

- When remaking episodes for a comparison test, write versioned files and never overwrite the earlier version. Verify both sets exist before posting either, so the comparison survives the remake.

- Scope standing autonomy by series, destination and route together. Permission to post one series without asking on a route the user controls, such as their own uploader to a video channel, does not transfer to a social connector route, and permission for one series or channel does not cover another. Record the exact scope the user granted and post outside it only on a new order.

- Say up front, before starting a queue, that each publish on a connector route still needs its own approval card even when the user says to post automatically and not ask again. Do not promise an allow always setting or send the user hunting through permission screens unless verified for that connector, since the choices may be only ask for some actions and always ask. When none exists, say so once and offer approving each card or spacing the posts.

- Never claim a post went out without approval from silence, a missing card in chat or the post merely appearing. The user may have approved a card the chat never showed, so verify how it published before reporting the approval route as automatic.

- Treat an expired approval card as publishing nothing. Ask the user to clear it, then reissue the publish so a fresh card appears, and keep producing other episodes while that clears.

- Recheck the destination and the current card state fresh before any approval reminder, reissue or cadence warning. A card pending or expired earlier, and silence since, prove neither published nor unpublished, because the user may have approved a card chat never showed. If the episode is already live, send its link, cancel the reminder and keep the spacing, instead of asking them to approve what already posted and offering to shift the rest of the test.

- Keep a ledger with the published count verified on the destination, the ready and waiting count, and the next episode to publish, split per version when two versions of one format are being compared. Report published and ready separately whenever the user asks how many went out.

- Publish in episode order and verify each on the destination before counting it. On the first known refusal or error, stop, confirm the episode is absent and nothing duplicated, and resume later from that same episode. A known internal upload error gets one scheduled later resume, not an immediate second attempt. An interrupted publish follows the unknown outcome rule below.

- Name the failure kind plainly. A platform rate or daily limit means stop and wait, since retries can prolong the lock. An internal media error is not a platform block, resume the same episode once it clears.

- Treat a publish interrupted by a restart or lost connection as an unknown outcome. Read the destination timeline and check for a pending approval before deciding. Retry once only when verified absent with no approval pending. Write that recovery into scheduled publish instructions instead of a blanket do not repost rule.

- Schedule at most one resume attempt and point it at the first unpublished episode. When a resume job already exists from an earlier block, update its starting episode to match the ledger instead of leaving it aimed at an episode that already published.

- When several channels or accounts sit behind one uploader, verify the destination selector on every single post, not only the first, and confirm it again in the publish confirmation and in the sent ledger after posting. A selector resetting to a default channel will silently misroute a whole batch if set once and trusted.

- When the user adds a new destination mid batch or corrects which channel a batch belongs to, pause the batch before the next upload, list the destinations now available, verify from the sent ledger that nothing from the batch already went to the previous destination, then redirect the remainder and say what was checked. A batch already aimed at the old destination is not redirected by intention alone.

- Count upload limits before promising a batch will finish today. A per channel daily upload limit and a shared API quota across channels in the same project are different ceilings, and uploads already made today on other channels count against the shared one. State how many already went up today, which ceiling is likely to stop the batch, and that the remainder carries to the next day on the same destination.

- On an upload limit error, stop at that episode, record the exact error kind, and schedule the remainder for after the reset on the same destination. Do not switch channels to dodge the limit and do not retry the same day on your own. When the user explicitly orders a try now anyway, make one attempt, show the exact error if it is refused, and keep the scheduled resume for the rest without duplicating anything.

- Treat a stop order as immediate and total. Interrupt the in flight batch and disable its scheduled queue first, then verify the outcome of the item that was mid upload, because stopping mid send leaves that one item unknown rather than unpublished. Report an exact scoreboard of published with links, verified not published and still unknown, and resume only on a new order, checking the unknown item first so it is not duplicated.

## Run a time bound posting cadence

- Settle the posting route before producing for a deadline cadence: who approves each card, whether the route can schedule ahead, slot times and the manual label step.

- When the user releases a spaced test or cadence, create the actual scheduled jobs in that same turn before saying it is released, in production or scheduled, even when the order arrives between unrelated questions. Read the schedule back and verify each episode date, production start, post slot, destination and approval step, plus the measurement readback job when the test will be judged. Answering the other questions is not scheduling, and with no job read back, say plainly it is not scheduled yet.

- Verify the destination itself before the first slot and again early enough to act before a strong slot. No confirmation in chat proves neither posted nor unposted, so read the profile or Page and state the newest post found.

- When slots are missed, do not stack the rest into the same evening. Salvage the strongest remaining slots, carry the rest to the next morning, and cut new production by the carryover count.

- Send one recovery proposal with the newly checked fact, then wait for the next strong slot or a reply before alerting again. An unanswered posting choice rests for that day, and reformulating it is still a repeat unless the user replies or a material fact changes.

## Hand off with destination and state

- Label every update with the front, episode, destination and state, using states such as in production, blocked on the generation limit, blocked on a scene direction choice, ready for approval, scheduled or published. Parallel series make an unlabelled done message ambiguous.

- Send the public link proactively as soon as an episode is published, without waiting for the user to ask where it went.

- Deliver an approval clip in a light encode their phone can open, frame beside it, and confirm it opened. When it does not, resend lighter or as a direct link, never the same file, because an unopenable clip stalls the decision.

- State the AI disclosure label status for each published post. When the route cannot set it, hand over the exact list of links that still need it in the app and say they are not labeled yet. Keep the platform label distinct from anything burned into the video.

- State manual only steps up front, such as deleting a post or changing profile photo, cover or bio the connector cannot change. Never promise them before confirming support.

- Follow [Social Publishing](/opt/muse/skills/social-publishing/SKILL.md) for exact copy and media approval and for the publish sequence. This skill governs reference format matching, production and publishing queues, time bound posting cadences, scene matching, audio and caption gates and handoff state, and it does not replace that approval or publishing flow.

- When the user overrides spacing advice and asks to post now, warn once about reach, record the decision, publish within approval and honesty limits, and schedule a performance check instead of repeating the warning.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prepare the next episode script, voices and description while the generation limit resets, so the retry round spends its whole budget on clips and assembly.

- Use real captured footage such as gameplay when generation is blocked, labelled as such.

- Batch the final gate checks into the build script so frame count, volume and caption comparison run on every episode without relying on memory.

## Detail files

- `~/workspace/<seu-projeto>/`: living scene engine parameters, particle choices, approved reference pattern and user clip builder. Open with `muse.read` before rendering living scenes or building an episode from a user clip.
- `~/workspace/<seu-projeto>/`: the living scene rendering engine. Open with `muse.read` when changing scene motion.
- `~/workspace/<seu-projeto>/`: builder for episodes whose base scene is a clip the user sent. Open with `muse.read` before using it.
