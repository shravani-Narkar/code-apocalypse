# ☠️ Code Apocalypse: Survivor Registration

A Streamlit registration portal for **Code Apocalypse**, a coding battle event where teams solve programming challenges level by level. Registrations are stored in **Supabase (PostgreSQL)**, so simultaneous submissions never overwrite each other.

<p align="center">
  <img src="static/new_preview.png" width="100%">
</p>

## ✨ Features

- Individual or Duo registration, with partner details shown only for Duo
- Themed UI: custom background, neon-bordered images, snow animation and a welcome card on success
- Input cleaning: whitespace trimmed on all fields, emails lowercased, length limits on every input
- Validation:
  - All required fields filled (whitespace-only is rejected)
  - Valid email format
  - Valid 10-digit Indian mobile number (starts with 6-9)
  - Both required checkboxes ticked (rules and physical availability)
  - Participant and teammate cannot share an email
- Duplicate protection: an email is rejected if it already exists as a participant **or** a teammate email, backed by `UNIQUE` constraints in the database
- Double-click handling: a second click shows a warning instead of an error, creates no duplicate row, and still shows the success screen
- Background image is cached, so it is not re-encoded on every rerun

## 🧱 Tech Stack

- [Streamlit](https://streamlit.io/): UI and hosting (Streamlit Community Cloud)
- [Supabase](https://supabase.com/): PostgreSQL database
- Python 3.10+

## 📁 Project Structure

```
code-apocalypse/
├── app.py                  # Main application
├── requirements.txt        # Dependencies
├── setup.sql               # Database table (run once in Supabase)
├── .gitignore
├── static/
│   ├── Crimson_Moon_Zombie_Wasteland.png
│   ├── Code Apocalypse_ Survivor Registration.png
│   └── welcome_card.jpeg
└── .streamlit/
    └── secrets.toml        # Local only, never commit
```

File names are case-sensitive on Linux hosts, so keep the `static/` file names exactly as above.

## 🚀 Setup

### 1. Supabase

1. Create a project at [supabase.com](https://supabase.com/).
2. Open **SQL Editor**, paste the contents of `setup.sql` and run it.
3. Go to **Project Settings → API** and copy the **Project URL** and the **service_role** key.

### 2. Run locally

```bash
pip install -r requirements.txt
```

Create `.streamlit/secrets.toml`:

```toml
SUPABASE_URL = "https://YOUR-PROJECT-ID.supabase.co"
SUPABASE_KEY = "YOUR-SERVICE-ROLE-KEY"
```

Then start the app:

```bash
streamlit run app.py
```

### 3. Deploy on Streamlit Community Cloud

1. Push this repo to GitHub (without `secrets.toml`).
2. On [share.streamlit.io](https://share.streamlit.io/), click **Create app** and select the repo, branch `main` and file `app.py`.
3. Under **Advanced settings → Secrets**, paste the same two lines as in `secrets.toml`.
4. Deploy.

## 🗄️ Database

Table: `registrations`

| Column | Notes |
|---|---|
| `id` | Auto-generated primary key |
| `created_at` | Timestamp, defaults to now |
| `participation` | `Individual` or `Duo` |
| `name`, `email`, `contact`, `college`, `domain`, `year` | Participant details (`email` is `UNIQUE`, `NOT NULL`) |
| `teammate_*` | Partner details, `NULL` for Individual (`teammate_email` is `UNIQUE`) |
| `coding_language` | Python, C or Java |

Row Level Security is enabled with no public policies, so only the server-side `service_role` key can read or write data.

## 🔐 Security Notes

- Never commit `.streamlit/secrets.toml` or expose the `service_role` key.
- The key lives only in Streamlit secrets, on the server side.
- Registrations contain personal data (emails and phone numbers), so do not make the table public.

## 🧪 Testing Checklist

- [x] Individual registration succeeds
- [x] Duplicate email is rejected
- [x] Double click shows a warning with no duplicate row
- [x] Duo registration succeeds
- [x] Duo with an already registered teammate email is rejected

To clear test data before the event, run this in the Supabase SQL Editor:

```sql
truncate table registrations restart identity;
```

Do not run this once real registrations have started.

## 🛠️ Maintenance Tips

- Free-tier Supabase projects pause after about a week of inactivity, so check the dashboard before the registration window opens.
- Export the table as CSV from the Table Editor now and then as a backup.
- If saving fails, check the Streamlit Cloud logs (**Manage app → Logs**) for the actual error. Users only see a generic message.

## ⚠️ Known Limitation

The `UNIQUE` constraints cover `email` and `teammate_email` separately. If two people submit at the exact same moment using each other's email in different roles, the database cannot catch that cross-column clash. The app-level check covers every normal case.

---

Built for **Technotion**: only the smartest survive. 🧟
