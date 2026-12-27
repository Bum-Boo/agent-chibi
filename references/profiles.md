# Profile handoff

A PNG is portable. Profile writes depend on the host's installed tools and permissions.

- **Orca** — Resolve the exact bot with `orca bot list` and match its stable ID with the running app. If ambiguous, stop and ask. Back up the current avatar selection and any uploaded bytes locally. Prefer the profile editor. An agent with an authorized local runtime adapter can use the sequence below after confirming its installed version supports each method.
- **Hermes Agent, Grok Bot and other assistants** — Hand off the PNG to the user or the connected chat surface that owns the profile. Check local support before offering to apply it. No bundled integration or API credentials are required.

## Optional Orca runtime sequence

Observed in Orca 1.4.321 on Windows. This is a version-specific recipe, not a standalone command.

1. Resolve the target in `bots.list`. Preserve the old mascot identifier or read the old upload with `bots.avatar.read({botId})` before changing anything.
2. Send `bots.avatar.upload({botId, png})` with the 512 px PNG encoded as raw base64. Change no other fields.
3. Call `bots.avatar.read({botId})` and compare the decoded result.png bytes with the exported PNG. On mismatch report the discrepancy and retain both files. Restore the old selection in the editor or re-upload the backup if requested.

If the adapter is unavailable, deliver the file and say the profile is unchanged. Keep local identifiers, credentials and backups out of shared examples.
