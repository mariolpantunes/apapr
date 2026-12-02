# Class 02 demos: runbook for the trainer (goose)

Deck: `slides/02_agents_prompts.md` (build: `make -C slides 02_agents_prompts.pdf`). Same use cases and demo data as the IAP course (`~/git/iap`, runbook `handouts/demos/class02_runbook.md`); here every demo runs in **goose**, not Claude. All data is fictional.

| # | Demo | How | Slide frames |
|:-:|:--|:--|:--|
| D1 | Install on a Windows PC | `install.ps1 -Agent goose` | "Install in one command", "The folders" |
| D2 | Mask, scan, restore | `~/git/iap`: `src/demos/run.sh mask` | "The agent never sees the originals" |
| D2b | Masked reader in goose | goose extension `masked-reader` | "The reader route" |
| D3 | Skills on masked mails | `~/git/iap`: `DEMO_PROVIDER=skynet src/goose-flm.sh` (or this repo's goose) | Part 7, use case 1 |
| D5 | Outlook extension (shown) | see below | "Outlook: two ways in", "Outlook in goose" |
| D6 | Browser MCP (shown) | see below | "Browser MCP" |
| D7 | Office-files MCP (shown) | see below | "Office files" |

## D1: install on a Windows PC

1. PowerShell: `git clone https://github.com/mariolpantunes/ai-skills; powershell -ExecutionPolicy Bypass -File ai-skills\install\install.ps1 -Agent goose` (no git: download the ZIP, unzip, run the same script).
2. Expect `[ok]` for goose Desktop, uv, Git, skills, links in `~\.agents\skills`, global hints in `%APPDATA%\Block\goose\config\.goosehints`, and `12 ok, 0 todo`. Re-running is safe. Tested on Windows 11 on 2026-11-24 (a live model call was not).
3. By hand in goose: **first choice IAedu** (run `setup-tools.ps1`, then `iaedu-bridge configure`, `iaedu-bridge goose-provider --install`, keep `iaedu-bridge serve` open; provider `iaedu`, model `iaedu-5.5`; the Windows provider folder `%APPDATA%\Block\goose\config\custom_providers` is unverified; check the lab can reach the IAedu API: sTIC could not). **If IAedu fails: Skynet** (custom provider, OpenAI type, `https://skynet.av.it.pt/api`, model `qwen3.8-27b`, one shared course key handed out by the trainer (replace/rotate it after the course); reachable from the lab by the trainer's assessment; goose ready test passed on the trainer PC 2026-11-24; reachability from the lab untested). **Last resort** provider **OpenRouter**, own free key per person (a shared key shares the 50 requests/day), model `nvidia/nemotron-3-ultra-550b-a55b:free` (the one model sTIC found working with goose, mail 2026-11-24; fallbacks `google/gemma-4-31b-it:free`, `openrouter/free`); Settings, Chat, Default mode: **Manual approval**; open `%USERPROFILE%\ai\work\masked` as the working folder; new chat.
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

0. Test PC (greatatuin, `winpc-6`): `read -rs WINPW; export WINPW; src/demos/tools/winpc.sh rdp 192.168.1.6 -u mario` opens the RDP session; `winpc.sh setup` does the first-time key-only SSH install (`-h` for usage).

1. goose installed with the provider working: ask *Reply with exactly: ready*.
2. Mode set to Manual approval; Developer extension on; the working folder is `ai-test` with the fictional files.
3. `~/git/iap`: `src/demos/run.sh check`; the skynet smoke test of the IAP runbook.
4. Node.js 20+ on the demo PC for D5 and D6; the Chrome extension installed in a second profile.

## D8: student guide (skill + Fetch MCP), in class

Guide: `handouts/guide_skill_mcp_en.pdf` / `_pt.pdf` (build `make -C handouts`). Parts 0-2 are for the lab PCs (uv only, no Node); part 3 (Browser MCP, needs Node and a Chrome extension) is shown by the trainer. Fetch MCP checked outside goose on 2026-11-24 (`uvx mcp-server-fetch`, tool `fetch`, example.com OK); the goose side (form, skill discovery with the free model) was **not run live**: do the guide once on a lab PC before the class.

## D9: OmniRoute and IAedu bridge (shown)

* OmniRoute: `npm install -g omniroute`, `omniroute` (dashboard, port 20128), connect providers, then `omniroute run goose --model <id>` (docs: cheaper-inference/OmniRoute, CLI-INTEGRATIONS). Not run here.
* IAedu bridge: `~/git/iaedu` (`iaedu-bridge serve`, `iaedu-bridge goose-provider --install`); worked with goose until the IAedu daily limit; the lab network cannot reach the IAedu API (sTIC, 2026-11-24).

## D10: tool check and install script

`~/git/ai-skills/install/setup-tools.ps1` (not committed yet): checks goose, git, uv, npm (Node.js LTS), iaedu-bridge and omniroute; installs the missing ones (winget for goose, git, uv, Node; `uv tool install` from the GitHub repo for iaedu-bridge; `npm install -g omniroute`). `-CheckOnly` reports only, `-Skip omniroute,iaedu-bridge` leaves tools out. Run: `powershell -ExecutionPolicy Bypass -File setup-tools.ps1`. Tested on winpc-6 on 2026-11-24 (check run, then full install of iaedu-bridge and omniroute: 2 min, no admin needed there; a lab PC may ask for UAC for winget packages).
OmniRoute tested 2026-11-24: Linux (Node 26) and winpc-6 (Windows, Node 26): install, `serve --headless`, `/v1/models` OK on Linux; with no provider connected `model auto` fails (keyless targets need Playwright or a closed beta key); adding a provider (OpenRouter, free key) is required. Set `OMNIROUTE_SERVER_HOST=127.0.0.1` (default binds 0.0.0.0 without an API key). Not tested end to end: no OpenRouter key here.
