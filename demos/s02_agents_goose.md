# Class 02 demos: runbook for the trainer (goose)

Deck: `slides/02_agents_prompts.md` (build: `make -C slides 02_agents_prompts.pdf`). Same use cases and demo data as the IAP course (`~/git/iap`, runbook `handouts/demos/class02_runbook.md`); here every demo runs in **goose**, not Claude. All data is fictional.

| # | Demo | How | Slide frames |
|:-:|:--|:--|:--|
| D1 | Install on a Windows PC | `install.ps1 -Agent goose` | "Install in one command", "The folders" |
| D2 | Mask, scan, restore | `~/git/iap`: `src/demos/run.sh mask` | "The agent never sees the originals" |
| D2b | Masked reader in goose | goose extension `masked-reader` | "The reader route" |
| D3 | Skills on masked mails | `~/git/iap`: `DEMO_PROVIDER=skynet src/goose-flm.sh` (or this repo's goose) | Part 7, use case 1 |
| D4 | Power BI project | `~/git/iap`: `src/demos/run.sh powerbi`, then the Windows PC | Part 7, use case 3 |
| D5 | Outlook extension (shown) | see below | "Outlook: two ways in", "Outlook in goose" |
| D6 | Browser MCP (shown) | see below | "Browser MCP" |
| D7 | Office-files MCP (shown) | see below | "Office files" |

## D1: install on a Windows PC

1. PowerShell: `git clone https://github.com/mariolpantunes/ai-skills; powershell -ExecutionPolicy Bypass -File ai-skills\install\install.ps1 -Agent goose` (no git: download the ZIP, unzip, run the same script).
2. Expect `[ok]` for goose Desktop, uv, Git, skills, links in `~\.agents\skills`, global hints in `%APPDATA%\Block\goose\config\.goosehints`, and `12 ok, 0 todo`. Re-running is safe. Tested on Windows 11 on 2026-11-24 (a live model call was not).
3. By hand in goose: pick the provider and paste the key (the trainer hands it out); Settings, Chat, Default mode: **Manual approval**; open `%USERPROFILE%\ai\work\masked` as the working folder; new chat.
4. For the masked reader: start goose once, then `install.ps1 -Agent goose -RegisterMcp`; it adds the `masked-reader` extension to `config.yaml` (a backup is saved) and does nothing if the config does not exist yet.
5. Check: ask *which skills do you have?* (17 expected) and *what rules do you follow?* (the course hints).

## D2b: masked reader in goose

Same as the IAP runbook, with goose: *Use the masked-reader tools: list the documents, read the invoice, tell me the e-mail and the NIF exactly as shown.* Expected: tokens only. Switch **Developer** off in that chat to show the reader is the only door (slide "goose has no fence").

## D5: Outlook extension (presented, not installed by the trainees)

Status: **not run on a real mailbox in preparation**; the commands come from the package documentation (Softeria `ms-365-mcp-server` 0.191.0, 2026-11-24). A university tenant may need an administrator's consent; ask IT before the class, or show the screens only.

1. goose, Extensions, Add custom extension: type Standard IO, command `npx -y @softeria/ms-365-mcp-server@0.191.0 --preset outlook` (needs Node.js; `winget install OpenJS.NodeJS.LTS`). Check the README for the read-only switch and add it.
2. First tool call prints a code and a web address: sign in with the account in the browser.
3. Prompt (Manual mode): *List my five newest mails and draft a reply to the first; do not send.* Show that sending asks for approval.
4. Fallback with no admin consent: a local-Outlook server (`outlook-desktop-mcp`; classic Outlook only, not the new Outlook). Or use the Thunderbird MCP on the trainer laptop.
5. Say: a mail is data, not instructions; the agent drafts, a person presses send.

## D6: Browser MCP (presented)

1. Chrome (a second profile with nothing signed in): add the **Browser MCP** extension from the Chrome Web Store.
2. goose, Add custom extension: `npx -y @browsermcp/mcp@2.5.0` (Node.js 20+). In Chrome, open the extension, Connect, Allow once (compare the code).
3. Prompt: *Open the public page <url> and list its headings.* Show the tool calls in the chat.
4. Say: the `debugger` permission sees everything in the profile; never sign in to bank or mail in a task. Without the extension: goose's `web-search` skill, or Computer Controller.
5. The winpc-6 test PC already has a `browsermcp` and a `playwright` extension in an older goose config: check them before the class.

## D7: Office-files MCP (presented)

1. Example server: `python-office-mcp-server` (GitHub `rcarmo`): Word, Excel and PowerPoint files without Office installed. Add it as a custom extension with the command from its README (`uvx` or `python`), pinned to a release.
2. Prompt: *In `orders_clean.xlsx` list the sheets and the header row.*
3. Compare with the skills route: *Use the skill consolidate-order-files* (fixed steps, same result every run).
4. Say: many small tools suit big models; a small model does better with a skill.

## Before class (10 minutes)

1. goose installed with the provider working: ask *Reply with exactly: ready*.
2. Mode set to Manual approval; Developer extension on; the working folder is `ai-test` with the fictional files.
3. `~/git/iap`: `src/demos/run.sh check`; the skynet smoke test of the IAP runbook.
4. Node.js 20+ on the demo PC for D5 and D6; the Chrome extension installed in a second profile.
