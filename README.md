<p align="center">
  <img src="assets/logo.webp" alt="BEU Syllabus Bot Logo" width="160">
</p>

<h1 align="center">BEU Syllabus Bot</h1>

<p align="center">
  <b>Instant BEU B.Tech syllabus PDFs on Telegram — by branch, semester and session.</b>
</p>

<p align="center">
  <a href="https://t.me/beu_syllabuss_bot"><img src="https://img.shields.io/badge/Telegram-Open%20Bot-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram Bot"></a>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/MongoDB-Atlas-47A248?style=for-the-badge&logo=mongodb&logoColor=white" alt="MongoDB Atlas">
  <img src="https://img.shields.io/badge/Deployed%20on-Render-46E3B7?style=for-the-badge&logo=render&logoColor=black" alt="Deployed on Render">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License">
</p>

<p align="center">
  <a href="#-about">About</a> •
  <a href="#-features">Features</a> •
  <a href="#-screenshots">Screenshots</a> •
  <a href="#-bot-flow">Bot Flow</a> •
  <a href="#-database-mongodb-atlas">Database</a> •
  <a href="#-deployment-render">Deployment</a> •
  <a href="#-contributing">Contributing</a>
</p>

---

## 📖 About

**BEU Syllabus Bot** is a Telegram bot for students of **Bihar Engineering University (BEU)**. Instead of hunting through multiple websites, students pick a **branch → semester → academic session** and the bot sends the matching syllabus PDF straight into the chat.

👉 **Try it:** [t.me/beu_syllabuss_bot](https://t.me/beu_syllabuss_bot)

---

## ✨ Features

**For students**

- 📚 Branch-wise syllabus PDFs
- 🎓 All 8 semesters listed for every branch
- 🗓️ Session-wise syllabus (2018–2023, 2024–2028, 2026–2030)
- 📥 PDF delivered directly in chat, with a download-link fallback if direct upload fails
- 🔗 Inline share button on every syllabus
- 📊 Download counter shown on each file
- ⭐ In-bot feedback and 💬 replies from the admin
- 📱 Simple reply-keyboard navigation, mobile friendly
- 🆓 Free, no login required

**For the admin**

- 🛠 `/admin` panel with total users, active today, total downloads, unanswered feedback and top downloads
- 📨 Feedback viewer with user IDs, and `/reply <user_id> <message>` to answer users
- 📢 `/broadcast` to announce to every stored user
- 📈 `/stats` for command and button usage
- 🗄️ One-tap JSON export of the whole database

**Under the hood**

- 🔒 Channel-join gate — users must join the Telegram channel before using the bot
- ❤️ Flask health endpoints (`/` and `/health`) for uptime monitoring
- 🔁 Auto-restart loop around Telegram polling
- 🕛 Daily midnight rollover for "active today" analytics

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3 |
| Telegram framework | [PyTelegramBotAPI](https://github.com/eternnoir/pyTelegramBotAPI) (`telebot`) 4.15.3 |
| Database | MongoDB Atlas via [PyMongo](https://pymongo.readthedocs.io/) 4.10.1 |
| Health server | Flask 2.3.3 |
| HTTP client | requests 2.31.0 |
| File hosting | Google Drive (syllabus PDFs) |
| Hosting | [Render](https://render.com) (Web Service) |

---

## 🎓 Supported Branches

The branch menu in the bot currently offers:

| Code | Branch |
|---|---|
| CE | 🏗️ Civil Engineering |
| CSE | 💻 Computer Science & Engineering |
| EE | ⚡ Electrical Engineering |
| ECE | 📡 Electronics & Communication Engineering |
| ME | 🔧 Mechanical Engineering |
| IOT | 🌐 Internet of Things |

> `data/syllabus.py` also contains links for additional branch codes (for example AI, AIML, IT, EEE, CECA and others in the 2024–2028 and 2026–2030 sessions). To expose one in the bot, add it to `BRANCH_EMOJIS` in `data/constants.py`.

## 📚 Syllabus Coverage

| Session | Semesters available |
|---|---|
| 2018–2023 | 1st – 8th |
| 2024–2028 | 1st – 8th |
| 2026–2030 | 1st |

After a branch and semester are chosen, the bot only offers sessions that actually have a PDF for that combination.

---

## 📸 Screenshots

<table align="center">
  <tr>
    <td align="center"><img src="assets/screenshots/home.png" alt="Home screen" width="190"><br><sub><b>Home</b></sub></td>
    <td align="center"><img src="assets/screenshots/branch.png" alt="Branch selection" width="190"><br><sub><b>Branch</b></sub></td>
    <td align="center"><img src="assets/screenshots/semester.png" alt="Semester selection" width="190"><br><sub><b>Semester</b></sub></td>
  </tr>
  <tr>
    <td align="center"><img src="assets/screenshots/session.png" alt="Session selection" width="190"><br><sub><b>Session</b></sub></td>
    <td align="center"><img src="assets/screenshots/pdf-viewer.png" alt="PDF viewer" width="190"><br><sub><b>PDF</b></sub></td>
    <td></td>
  </tr>
</table>

---

## 🔀 Bot Flow

```text
/start ──► Channel-join check ──► Main menu
                                    │
          ┌───────────┬─────────────┼────────────┬───────────┐
          ▼           ▼             ▼            ▼           ▼
      📚 Syllabus   📊 Stats      ℹ️ Help     ⭐ Feedback   🔄 Reset
          │
          ▼
   Branch  (CE · CSE · EE · ECE · ME · IOT)
          │
          ▼
   Semester  (all 8 listed)
          │
          ▼
   Academic Session  (only sessions that have a PDF)
          │
          ▼
   📄 PDF sent in chat  +  Download / Share buttons
```

1. **Join check** — every interaction first verifies membership of the Telegram channel `@EngineersPathwayOfficial`. Non-members get a *Join* button and a *Verify* button.
2. **Syllabus** — the user picks a **branch**, then a **semester**, then an **academic session**.
3. **Delivery** — the bot downloads the PDF from Google Drive and uploads it as a Telegram document. If that fails, it sends the caption with a direct download button instead.
4. **Analytics** — each download updates the per-file counter and the global total.

### Commands

| Command | Access | Description |
|---|---|---|
| `/start`, `/menu` | Everyone | Show the welcome message and main menu |
| `/admin` | Admin | Admin panel with stats and top downloads |
| `/stats` | Admin | Detailed command and button usage |
| `/broadcast <message>` | Admin | Send a message to all stored users |
| `/reply <user_id> <message>` | Admin | Reply to a user who sent feedback |

---

## 🗄️ Database (MongoDB Atlas)

Stats and feedback are stored in MongoDB Atlas through PyMongo. Collections and indexes are created automatically on first start, and the bot exits at startup with a clear error if Atlas is unreachable or `MONGO_URI` is missing.

| Collection | Purpose |
|---|---|
| `users` | Every user ID seen — powers unique-user and active-today counts and the broadcast list |
| `popular_downloads` | Download counter per `(semester, session, branch)` |
| `download_events` | One timestamped document per download; auto-expires after 30 days (TTL index) |
| `button_clicks` | Usage counter per command / button |
| `feedback` | Feedback text with the sender's user ID and reply status |
| `bot_stats` | Global total-downloads counter |
| `counters` | Auto-increment sequence for feedback numbers |

If an `analytics.json` file from an older version exists and the `users` collection is empty, it is imported once (users and command counts).

---

## 📂 Project Structure

```text
BEU-Syllabus-Bot
│
├── main.py                  # Entry point: bot, scheduler, health server
├── config.py                # Environment-based configuration
├── requirements.txt
├── render.yaml              # Render deployment blueprint
│
├── handlers/
│   ├── base_handlers.py     # /start, help, stats, feedback, reset, fallback
│   ├── syllabus_handlers.py # Branch → semester → session → PDF flow
│   ├── admin_handlers.py    # /admin, /broadcast, /stats, /reply
│   └── callbacks.py         # Join verification, admin inline buttons
│
├── models/
│   ├── database.py          # MongoDB Atlas wrapper (collections, indexes)
│   ├── analytics.py         # Usage tracking and statistics
│   └── user_session.py      # Per-chat navigation state
│
├── data/
│   ├── syllabus.py          # SYLLABUS[semester][session][branch] → Drive link
│   └── constants.py         # Branch labels, menu buttons, command list
│
├── utils/
│   ├── helpers.py           # Drive download + text formatting
│   ├── menu_builder.py      # Reply / inline keyboards
│   └── validators.py        # Channel-membership checks
│
└── assets/
    ├── logo.webp
    ├── Developer.png
    └── screenshots/         # home, branch, semester, session, pdf-viewer
```

### Adding or updating a syllabus

Links live in `data/syllabus.py` as `SYLLABUS[semester][session][branch]`. Add a Google Drive `/preview` link under the matching entry; an empty string means "not available yet". To introduce a new session, also add it to the sessions list in the same file.

---

## ⚙️ Environment Variables

| Variable | Required | Description |
|---|:---:|---|
| `BOT_TOKEN` | ✅ | Telegram bot token from [@BotFather](https://t.me/BotFather) |
| `MONGO_URI` | ✅ | MongoDB Atlas connection string, e.g. `mongodb+srv://user:pass@cluster0.xxxxx.mongodb.net/` |
| `ADMIN_ID` | ✅ | Numeric Telegram user ID of the admin (the bot will not start without it) |
| `MONGO_DB_NAME` | ❌ | Database name (default: `beu_syllabus_bot`) |
| `PORT` | ❌ | Health-server port (default `8080`; Render sets this automatically) |

---

## 💻 Local Installation

```bash
# 1. Clone
git clone https://github.com/mdzafar864/Beu-Syllabus-Bot.git
cd Beu-Syllabus-Bot

# 2. (Optional) virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set environment variables
export BOT_TOKEN="your_bot_token"
export MONGO_URI="mongodb+srv://user:pass@cluster0.xxxxx.mongodb.net/"
export ADMIN_ID="123456789"
# Windows PowerShell: $env:BOT_TOKEN="your_bot_token"

# 5. Run
python main.py
```

> The project reads variables from the process environment and does not load a `.env` file automatically. If you prefer `.env`, install `python-dotenv` and call `load_dotenv()` at the top of `config.py`.

**Before the bot will respond to users:**

- In MongoDB Atlas → *Network Access*, allow your machine's IP.
- Add the bot as an **administrator** of the `@EngineersPathwayOfficial` channel so it can check membership.

---

## 🚀 Deployment (Render)

The bot is deployed on **[Render](https://render.com)** as a **Web Service**. The bot itself uses Telegram long-polling; the small Flask server in `main.py` listens on Render's `PORT` so Render sees a healthy web service and so you can ping `/health`.

### Prerequisites

- A [Render](https://render.com) account with the repository connected (GitHub/GitLab)
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- A MongoDB Atlas cluster and its connection string
- Your numeric Telegram user ID (get it from [@userinfobot](https://t.me/userinfobot))

### 1. Prepare MongoDB Atlas

1. Create a database user (username + password) under *Database Access*.
2. Under *Network Access*, allow Render to connect. The simplest option is `0.0.0.0/0` (use a strong password); alternatively allow the outbound IP ranges shown for your service in the Render dashboard.
3. Copy the connection string and replace `<password>` with your database user's password.

### 2. Deploy with the Blueprint (recommended)

The repository includes a [`render.yaml`](render.yaml):

```yaml
services:
  - type: web
    name: beu-syllabus-bot
    rootDir: .
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: python main.py
    envVars:
      - key: BOT_TOKEN
        sync: false
      - key: MONGO_URI
        sync: false
```

1. In the Render dashboard choose **New → Blueprint** and select this repository.
2. When prompted, enter the values for `BOT_TOKEN` and `MONGO_URI`.
3. Click **Apply** to create the service.
4. Open the service → **Environment** and add the remaining variable(s):
   - `ADMIN_ID` — your numeric Telegram ID *(required; not declared in `render.yaml`)*
   - `MONGO_DB_NAME` — optional
5. Save; Render redeploys automatically.

### 3. Or create the service manually

1. **New → Web Service** and connect the repository.
2. Set:

   | Setting | Value |
   |---|---|
   | Runtime | `Python 3` |
   | Build Command | `pip install -r requirements.txt` |
   | Start Command | `python main.py` |

3. Under **Environment**, add `BOT_TOKEN`, `MONGO_URI` and `ADMIN_ID` (and optionally `MONGO_DB_NAME`).
4. Click **Create Web Service**.

### 4. Verify the deployment

- In the service **Logs**, look for `Bot Username: @…` followed by `Starting bot...`.
- Open `https://<your-service>.onrender.com/health` — it should return JSON like `{"status": "healthy", "users": …, "downloads": …}`.
- Send `/start` to the bot on Telegram, then `/admin` from your admin account.

### Deployment notes

- **Free instances spin down when idle**, which pauses Telegram polling. For an always-on bot use a paid instance, or point an uptime monitor (such as UptimeRobot) at `/health` every few minutes.
- **Run only one instance.** Two processes polling with the same token cause Telegram `409 Conflict` errors — stop any local run while the Render service is live.
- The Render filesystem is ephemeral; all persistent data lives in MongoDB Atlas, so redeploys never lose stats or feedback.
- Every push to the connected branch triggers an automatic redeploy.

---

## 🚧 Roadmap

- [x] Usage analytics and admin dashboard
- [x] Feedback with admin replies
- [ ] 🔍 Search syllabus
- [ ] ❤️ Favorites
- [ ] 📢 Notifications for new syllabus uploads
- [ ] 📚 Notes section
- [ ] 📝 Previous-year question papers (PYQ)
- [ ] 🎥 Video resources

---

## 🤝 Contributing

Contributions are always welcome!

1. Fork the repository
2. Create a branch
   ```bash
   git checkout -b feature-name
   ```
3. Commit your changes
   ```bash
   git commit -m "Add new feature"
   ```
4. Push the branch
   ```bash
   git push origin feature-name
   ```
5. Open a Pull Request

---

## 👨‍💻 Developer

<p align="center">
  <img src="assets/Developer.png" alt="Md Zafar" width="170">
</p>

<h3 align="center">Md Zafar</h3>

<p align="center">
  💻 Full Stack Developer · 🎓 B.Tech Student · 🏫 Bihar Engineering University
</p>

<p align="center">
  <a href="https://mdzafar864.github.io/Portfolio/">🌐 Portfolio</a> •
  <a href="https://github.com/mdzafar864">🐙 GitHub</a> •
  <a href="mailto:mdzafarsabour35@gmail.com">📧 Email</a>
</p>

---

## ⭐ Support

If this project helps you:

- ⭐ Star the repository
- 🍴 Fork it
- 📢 Share it with fellow BEU students
- ❤️ Contribute improvements

---

## 📜 License

Licensed under the **MIT License**.

---

## 🙏 Acknowledgements

- Bihar Engineering University
- Telegram and the PyTelegramBotAPI community
- MongoDB Atlas and Render
- Every BEU student who uses and improves this bot

---

<p align="center">
  <a href="https://github.com/mdzafar864/Beu-Syllabus-Bot">⭐ Star Repository</a> •
  <a href="https://t.me/beu_syllabuss_bot">🤖 Telegram Bot</a> •
  <a href="https://github.com/mdzafar864">🐙 GitHub</a>
</p>

<p align="center">
  © 2026 <strong>MZ Tech Solutions</strong> · Developed by <strong>Md Zafar</strong>
</p>
