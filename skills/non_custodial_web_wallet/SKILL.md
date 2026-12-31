# Non Custodial Web Wallet

## Choose the custody door before building

- Name which door the user is getting before any screen is built. A watch only vault reads a public address and cannot move funds, an external signer wallet builds the transaction and lets that wallet approve it, and a site wallet holds an encrypted key on the device and signs there. Each door promises a different thing, so never let one borrow the language of another.

- Keep the main wallet secret out of the site entirely. Its seed phrase or private key never enters the page, the chat, a screenshot or a server, so the main wallet connects through its own signer or stays watch only.

- Treat a site wallet as a pocket wallet with a small balance. Say plainly that the key lives only on that device, that losing the device or the backup can strand the funds, and that no support desk can restore it.

- Put deposit, withdraw and convert actions where the user can see them on the first screen when moving funds is the point of the product. A beautiful balance screen with the actions buried reads as a simulation, and the user will report that they cannot transfer or receive.

## Bind the displayed wallet to the signing wallet

- Derive every balance, address, deposit code and transaction from one selected wallet record. The header, the asset list, the review screen and the signer must all name the same account, because a screen showing one wallet while another empty wallet signs makes every transfer fail for a reason the user cannot see.

- Block signing when the unlocked signer address differs from the displayed address. Show both short addresses in the block message and offer switching or unlocking the displayed wallet, never a retry with the wrong signer.

- Repeat the short sender address, the destination, the amount, the network fee and the fee payer on the confirmation screen. Check that the sender holds enough native coin for the fee, and for token transfers enough for any account rent, before the user confirms.

- Read the identity off the user's screenshot before diagnosing a failed transfer. The unlocked address in the header settles which account signed, and guessing from the balance screen alone sends the fix to the wrong place.

## Never let one wallet overwrite another

- Store each wallet under its own address keyed record. Creating or restoring a wallet adds a record or fills a named empty slot, and it never replaces, clears or shadows an existing record as a side effect.

- Ship the remove and switch actions before any slot limit can bite. A capped list with no way to remove an entry turns the order of creation into a trap, so warn before a create or restore would take the last slot the user is saving for another wallet.

- Hide or disable create while a funded wallet exists without a verified backup. Creating a second wallet must be a deliberate act with the consequence stated, not the easiest button on the screen, because a warning line alone does not stop an overwrite.

- Verify the backup before inviting a deposit. Have the user re-enter the backup, or restore it into a temporary record that is removed after the address matches, while the balance is still zero. A checkbox saying the backup was written down is not proof, and the deposit prompt waits until the restore drill passes without consuming a wallet slot.

- Validate a pasted backup by format and derived address on the device, and say what was actually pasted when it fails. An address, a saved password and a full backup look alike to the user, so name the expected length and shape without ever asking them to send the secret anywhere for checking.

- Test the storage lifecycle with throwaway wallets before release. Create one, create a second, restore a third, switch between them, remove one, reload the page and confirm every remaining wallet still unlocks with its own password and shows its own address.

## Prove a real transfer on the network

- Label preflight simulation as a check, in words the user reads as a check. A simulation that passes proves the transaction builds, not that funds move, so never announce production transfer from simulation, a mocked signer or a create and unlock test.

- Prove the first transfer with a small real amount and confirm it at the destination on the network. Report the transaction signature and the destination balance change, and keep calling the feature unproven until that lands.

- Decode the deposit QR code and compare it character for character with the displayed address before release. Show the network name beside the address and warn that sending on another network can lose the funds.

- Show the conversion quote before signing, with the minimum received after slippage, the price impact, every fee and who receives it. Confirm the destination token balance changed by at least the minimum before calling a conversion done, because a landed transaction can still deliver less than the screen implied.

- Keep signing light enough for a weak phone. Measure the confirm tap to signed result on a throttled profile, show progress while it runs, and never leave a frozen screen with no state, because a frozen confirm reads as a broken wallet and invites a second tap.

- Treat an unknown outcome as unknown until the network settles it. When a send times out or the screen stalls after signing, check the sender and destination balances and the transaction status before any retry, and say whether funds moved, stayed or are still pending.

- Put a visible version marker on the wallet screen and check it in the user's screenshot. A cached old build can keep signing with the old bug while the fix sits on the server, so no retest request goes out before the new marker is confirmed served.

## Recover without endangering the funds

- Freeze creation and removal the moment a wallet with a balance cannot be opened. Every new wallet created during recovery risks taking the slot or the attention the stranded wallet needs.

- Check every candidate address on the network and state each balance plainly. Separate what is proven on chain from what is only shown on the device, and admit early when a balance is stranded without its backup instead of looping through fixes that cannot sign.

- Guide the backup search to the places a backup plausibly lives, such as the paper note, a password manager, device notes and screenshots, without asking the user to share what they find. The secret goes only into the restore field on their own device.

- Give one step at a time with the exact screen and field named. Money steps under stress need a single tap per message, with the wallet identity confirmed before the next step starts.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Solana Explorer](https://explorer.solana.com/) for confirming a Solana transaction signature, sender and destination balances and token accounts on the live network. Carry only public addresses and signatures into `browser.browse`, and verify the final status there before telling the user funds landed. Use the matching explorer for any other network.

## Alternatives for better results

- Use a maintained wallet adapter and signing library for the network instead of hand rolling key handling and transaction signing. Test its account change and disconnect events against the identity binding above, since an adapter that switches accounts silently reopens the wrong signer failure.

- Route conversions through an established aggregator quote when one covers the pair, rather than building the swap transaction by hand. Compare its minimum received and fees with the direct route and show the user the better net amount.
