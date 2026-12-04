# Jobber

Jobber is a free, open-source job search assistant that runs on your own computer. It finds jobs that match **your** roles, locations and pay floor across job boards and company career pages, shows them in one clean dashboard with a CV fit score, tracks your applications, helps you fill application forms faster, and gets you ready for interviews.

Works for any field: product, engineering, data, design, marketing, sales, operations, finance, or your own custom list of titles. Works in any country and currency.

> **It never applies for you.** Jobber fills forms and drafts text, but you review and press Submit yourself, every time. It never sends messages to recruiters on your behalf.

## What you get

| Page | What it does |
|---|---|
| **Setup** (`/setup`) | First-run wizard: pick a role preset (or write your own titles), cities, remote preferences, currency and pay floor, experience, skills, job sources, your application details and your CV. |
| **Jobs** (`/`) | Every matching job, newest first, de-duplicated across sites. Fit % against your CV with reasons and gaps, salary, experience asked, source. Track each job: saved → applied → interviewing → offer / rejected, with notes. |
| **Batch apply** (`/apply`) | Queue jobs and open them a few at a time in Chrome. The included Chrome extension fills the form, attaches your CV and writes a cover letter. You press Submit. Per-site pacing avoids hammering one portal. |
| **Copilot** (`/copilot`) | Apply-today queue, follow-up reminders, outreach drafts and a contact tracker, cover letter templates, tailored CVs (printable to PDF), keyword gap vs your CV, funnel insights, company watchlist, funding news radar, optional Telegram daily digest. |
| **Referrals** (`/network`) | Every job gets a "Get a referral" box: one-click LinkedIn people searches for that company (your 1st/2nd-degree connections, alumni, ex-colleagues, recruiters) and a drafted referral message to copy. Jobs where you know someone rank higher. Also: jobs from LinkedIn hiring posts, found automatically by web search or pasted / saved from a post you're reading. |
| **Interview prep** (`/prep`) | Prep tailored to one job: a company brief (what they do, Wikipedia summary, recent news, peers, likely interview rounds, your fit vs the JD), the questions that job will likely ask (from the JD's requirements, your CV gaps and the role) with suggested answers drafted from your own CV and STAR stories, and a mock interview that asks one question at a time, takes typed or spoken answers, scores structure, specifics, ownership, relevance and length, rewrites a stronger answer and asks a follow-up. Works with no API key; a Claude key makes every part smarter. |

**AI is optional.** Everything above works with templates and rules. Add a [Claude API key](https://console.anthropic.com) (Copilot → Setup) to also get AI fit scores, written cover notes, rewritten CVs, screening answers, richer interview briefs, job-specific questions and feedback on your mock answers.

## Install (no Terminal, no Python)

Download the app from the **[latest release](https://github.com/fourthgenius/jobber/releases/latest)**:

| Your computer | Download | Then |
|---|---|---|
| **Mac with Apple chip** (M1 or newer) | `Jobber-mac-apple-silicon.dmg` | Open it, drag **Jobber** into **Applications**, open Jobber from Applications. |
| **Mac with Intel chip** | `Jobber-mac-intel.dmg` | Same as above. Not sure which Mac you have? Apple menu → About This Mac → "Chip". |
| **Windows 10 / 11** | `Jobber-Setup.exe` | Run it and click through. Jobber opens when it finishes, and it's in the Start menu. |

Jobber opens in your browser at **http://127.0.0.1:8765** at the Setup page and puts a small **J** icon in your menu bar (Mac) or system tray (Windows, bottom-right, maybe under the ^ arrow). Use that icon to reopen the dashboard, start a search, open your data folder, or quit. Fill in Setup, press **Save**, go to **Jobs** and press **Find new jobs**. The first full search takes about 5-10 minutes because LinkedIn and job sites are queried slowly on purpose.

**First open shows a warning.** Jobber is free and isn't signed with a paid Apple / Microsoft developer certificate, so your computer asks you to confirm once:
- **Mac:** you'll see *"Apple could not verify Jobber…"*. Click **Done**, then open **System Settings → Privacy & Security**, scroll down and click **Open Anyway** next to Jobber, and confirm with your password. (On older macOS: right-click Jobber → Open → Open.)
- **Windows:** you'll see *"Windows protected your PC"*. Click **More info → Run anyway**.

**Your data stays on your computer**, in a folder outside the app, so updating or reinstalling never touches it:
Mac `~/Library/Application Support/Jobber`, Windows `%APPDATA%\Jobber`. To update, just install the new version over the old one.

## Run from source (developers)

You need **Python 3.10+** ([python.org](https://www.python.org/downloads/)). On Windows, tick "Add Python to PATH" during install.

```bash
git clone https://github.com/fourthgenius/jobber.git
cd jobber
```

Then start it:

- **Windows:** double-click `start.bat`
- **Mac / Linux:** run `./start.sh` in a terminal

The first run creates a private Python environment (`.venv`) and installs dependencies, which takes a minute or two. Run from source, your personal files live in the project folder itself (all git-ignored).

<details><summary>Manual install (any OS)</summary>

```bash
python3 -m venv .venv
# Windows: .venv\Scripts\activate     Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
</details>

### Building the app yourself
GitHub Actions builds the Mac `.dmg` files and the Windows installer on every `v*` tag (`.github/workflows/desktop.yml`) and attaches them to the release; Actions → Desktop app → Run workflow builds them without releasing. To build locally: `pip install -r requirements.txt -r packaging/requirements-desktop.txt` then `pyinstaller packaging/jobber.spec` (output in `dist/`). The entry point is `jobber_desktop.py`; `paths.py` decides where data lives.

### LinkedIn (optional)
LinkedIn is read from its public job pages in a real, **logged-out** browser window, so no account is involved. It needs Google Chrome or Microsoft Edge installed. If neither is found, run `python -m playwright install chromium` once inside the virtual environment. To skip LinkedIn, untick it in Setup.

### Referrals and LinkedIn hiring posts
- **Referrals, no setup:** open any job and use **Get a referral**. The links open LinkedIn in your own browser; Jobber never visits LinkedIn as you. Tick **I know someone here** and that company's jobs move up (`network.referral_boost` in config.json, default +12). With the Chrome extension installed, opening a LinkedIn job page also records LinkedIn's own "N connections work here" note for the same boost.
- **Hiring posts:** many roles only appear in posts ("we're hiring", or lists of job links). With **LinkedIn hiring posts** ticked in Setup, each search runs a few web searches for public posts that mention your roles and cities, follows each job link (including lnkd.in short links) to the real job page, keeps the matching ones and tags them "LinkedIn post" with the poster as your contact. No LinkedIn login, nothing posted or sent. It uses DuckDuckGo by default; a free [Brave Search API](https://api-dashboard.search.brave.com/) key (or a Google Programmable Search key + engine ID) on the Referrals page is more reliable.
- **One post at a time:** paste a post on the Referrals page, or press **Save jobs from this post** in the extension popup while the post is in the middle of your screen.

### Chrome extension (for faster applying)
1. Open `chrome://extensions` and turn on **Developer mode**.
2. Click **Load unpacked** and choose the `chrome-extension` folder: in the app, click the Jobber menu bar / tray icon → **Open Chrome extension folder** (it lives in your data folder); from source, it's the folder in this project.
3. Pin "Jobber Autofill". On Greenhouse, Lever, Ashby, Workday, SmartRecruiters, Workable and most forms it fills your details from Setup and attaches your resume. Press Alt+Shift+F on any other site. It never presses Submit.

### Daily search + Telegram digest (optional)
- **Telegram:** create a bot with @BotFather, paste the token in Copilot → Setup, send "hi" to your bot, press **Find my chat** then **Send test**.
- **Mac and Windows:** Copilot → Setup → **Schedule daily 8:30** registers a daily search + digest (a Task Scheduler task on Windows, a LaunchAgent on Mac that also runs when the Mac wakes if it was asleep at 8:30). Works for the app and for source installs. Windows source installs can also run `install_daily.bat`.
- **Linux:** `crontab -e` and add `30 8 * * * /full/path/to/jobber/daily.sh`.

## Where to search

| Source | How |
|---|---|
| Company career portals: Greenhouse, Lever, Ashby, SmartRecruiters, Workable | Official public job APIs. Seed companies live in `config.json` → `company_boards`; more are discovered automatically from apply links. |
| Remotive, Remote OK, Himalayas, Jobicy, We Work Remotely | Official public APIs / RSS (remote jobs). |
| LinkedIn | Public job pages, logged-out browser, slow pacing. |
| Indeed, Naukri, Glassdoor | [python-jobspy](https://github.com/speedyapply/JobSpy), public listings, no login. Naukri is India-only. |
| Anything else (Wellfound, YC, company sites…) | Use the **Save to Jobber** bookmarklet on Copilot → Setup to add any job page to your tracker. |

Please respect each site's terms of use. The app keeps volumes low, uses your own internet connection, and never logs in anywhere.

### Getting more (relevant) jobs per search

- **Queries are widened for you.** Besides your search terms, each site is searched for your core and strong role titles and common synonyms (e.g. *product manager* → *product owner*, *product lead*; *chief of staff* → *founder's office*), up to `max_queries` (default 8). Turn off with `"auto_synonyms": false`.
- **Fewer silent drops.** Locations that only give a state (Indeed's `KA, India`) map to your city; jobs that only name your country (`India`, `Multiple locations, India`) are kept as **City not stated** and ranked lower; career-portal jobs stay for `portal_max_age_days` (default 45) because portals only list open roles. Remote jobs tied to another country (`Remote - USA`) are skipped.
- **Faster.** LinkedIn, Indeed/Naukri and the remote boards run side by side (`"parallel_sources": true`), each still at its own slow pace. `"linkedin_headless": true` hides the LinkedIn browser window; if LinkedIn blocks the hidden browser, Jobber retries once with the normal window.
- **See what's happening.** Every search logs fetched / relevant / new per site and why jobs were dropped (also saved to `last_search.json`). For a deeper look run `python diagnose.py` (or `python diagnose.py naukri indeed`): it runs each source once without saving and shows sample titles for every drop reason.

## Your data stays yours

Everything runs on `127.0.0.1` (your own machine). Your settings and data are plain files next to the app, and all of them are in `.gitignore` so they're never committed if you fork the project:

| File | What |
|---|---|
| `config.json` | Your search settings (created from `config.example.json`). |
| `profile.json` | Your application form answers (from `profile.example.json`). |
| `cv.md`, `resume.pdf` | Your CV text and the PDF attached to applications. |
| `secrets.json` | Optional Claude API key and Telegram token. |
| `jobs.db` | Jobs, statuses, notes, stories and practice history (SQLite). |

Back these up if you care about them; delete them to start fresh.

## Customising

- **Everything common** is on the Setup page.
- **Advanced** (Setup → Advanced, or edit `config.json`): `company_boards` (career portals to watch), `copilot.funding_feeds` (RSS feeds for the funding radar), `copilot.cv_angles` (role-specific CV summaries used by the rule-based CV tailor), `copilot.queue_min_fit` and other thresholds, `fx_to_home` exchange rates.
- **Interview questions:** add your own in `questions.json`; each role type has `match` words that pick it from a job title.
- **Cover letters:** edit templates on Copilot → Cover letters, or in `cover_templates.json`. Placeholders: `{role} {company} {hook} {name} {headline} {achievement} {current_company} {date}`.
- **Company directory:** `companies.json` powers the Radar tab. Replace it with companies in your own market.

## Project layout

```
app.py              local web server (stdlib only) and routes
settings.py         config / profile / CV loading and the Setup API
fetch.py            runs every enabled source, filters, stores
sources.py, ats.py, linkedin_browser.py   job sources
filters.py, fit.py  relevance filters, salary parsing, CV fit score
store.py            SQLite storage, de-duplication, status tracking
copilot.py, llm.py, alerts.py             Copilot, optional AI, Telegram
autofill.py         Batch apply + Chrome extension API
prep.py             Interview prep (routes, cache, story bank)
coach.py            Interview coach: JD parsing, question + answer drafting, answer scoring (no AI key needed)
network.py          Referrals (find referrers, boost) and jobs from LinkedIn hiring posts
*.html, theme.css   the pages
chrome-extension/   the autofill extension
```

## Contributing

Issues and pull requests are welcome: new job sources, better form-filling rules for more portals, more interview questions, translations. Please keep the two ground rules: **never auto-submit an application, and never log in to a job site on the user's behalf.**

## License

[MIT](LICENSE)
