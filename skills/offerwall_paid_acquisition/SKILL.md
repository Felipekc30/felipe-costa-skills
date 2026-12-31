# Offerwall Paid Acquisition

Use this for rewarded task networks where users earn a bonus for completing an action, whether the user wants to buy those completions as an advertiser or to host the offers as a publisher.

## Name the side before any form

- State which side the request is in one plain line before recommending a network or touching a signup. The advertiser pays per completed task so the product appears as a task inside partner apps. The publisher embeds the offerwall in their own product so their users earn rewards and the network pays the publisher.

- Answer the side the user asked for first. Present the opposite side only as a clearly separate option after the asked side is answered, never as a substitute recommendation that sends the user to the other signup.

- Read a signup screenshot for its side before guiding it. Fields for daily active users, monthly revenue and integrating an offerwall into your app signal a publisher form. Fields for campaign budget, cost per action, target country, task definition and tracking signal an advertiser form.

- Stop when the form side and the asked side differ. Do not fill fields or supply form copy for the wrong door. Name the mismatch, point to the correct door on the same network, and confirm the side with the user before continuing.

## Check the task economics before the network

- Compare the user bonus, the cost per completion and any spend the task demands, all in the same currency, before choosing a network. The bonus is normally smaller than the cost per completion the advertiser pays, because the network keeps a margin. A task only converts when the bonus is worth the effort or spend it demands.

- Reject a purchase task whose required spend is larger than the bonus a completion can fund. A player asked to spend more than the reward returns rarely converts, and networks can refuse the task for that reason. Move the paid task to a cheaper action such as creating an account and reaching a level, and let purchases happen organically after.

- Treat the user's per completion cap as a task filter, not a wish. Show which task types fit under the cap and which do not, with the arithmetic visible, before naming networks.

- Separate the per completion price from the minimum deposit. A low price per completion says nothing about the prepaid amount needed to activate a campaign.

- Show the test budget as completions bought at each price scenario, then the cost per retained user at a few retention rates. Agree the stop rule, such as a minimum share returning the next day, before any deposit, because bonus driven users often leave once paid.

## Verify network fit and eligibility before applying

- Confirm on the network's own advertiser page that it accepts the product type. Many networks require a store listed app, while some accept websites and web games. A search snippet or a publisher page does not prove advertiser acceptance.

- Confirm target country availability, whether campaign setup is self serve or sales led, and how completion is reported back. Carry the product link, task definition, country and per completion cap into any `browser.browse` check, and verify those exact terms there.

- Present compared networks with what each official page actually states and mark unpublished prices and minimums as unpublished. Do not rank networks on invented deposit or price figures.

- When a network does not publish whether it accepts the exact product type, country and per completion cap, send a short eligibility question with those three facts and the minimum deposit before a formal advertiser application. A formal refusal with no stated reason teaches nothing and can burn the account profile for a later, eligible product.

- Treat a refusal without a detailed reason as unknown cause. Do not guess which field failed, do not reapply with larger numbers, and confirm to the user that no campaign opened and no deposit left before discussing alternatives.

- Compare the next networks on that same eligibility first. When every paid route needs an eligibility milestone the product has not reached, such as a store app or proven revenue, recommend parking paid offerwall until that milestone and name the in product substitute, such as a referral code rewarding both sides only after the invited user really plays, with the choice left to the user.

## Fill forms with honest numbers

- Enter the true band for daily users, revenue and traffic, choosing the lowest band when the product is new. Networks can check traffic after connection, and inflated bands risk rejection or a later ban, while honest small numbers are normal for a new product.

- Write the business description for the side being joined. An advertiser description names the product, the task, the target country and the traffic or retention goal. A publisher description names the audience and where the wall will sit. Do not reuse copy written for the other side.

## Prove tracking before deposit

- Design the completion proof before money moves. A campaign link carries a click identifier, the identifier binds to the new account, the server checks the task condition itself, and only then a postback tells the network the task completed, with duplicate completions blocked.

- Flag that a web product proves completion more weakly than an installed app, so the server side check and the account binding carry the proof. Build and test that path without spend, or confirm the network accepts the method, before recommending a deposit.

- Keep the first test narrow. One task, one country and a capped test budget make the result readable and bound the loss if bonus hunters dominate.

- Put the full plan in front of the user before signup or deposit, with task, price scenarios, budget, tracking to build, risks and the recommendation. Signup, talking to the network and depositing stay the user's decision, and nothing is spent on the strength of the plan alone.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Compare the paid task against the organic channel already bringing users, such as short video, and judge the paid test by cost per retained user rather than cost per completion.
