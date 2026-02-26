# CLAUDE CODE PROMPT — Copy and paste this into Claude Code

## What This Is
This is a Streamlit dashboard app for a manufacturing plant (Mativ, New Berlin facility). It's called "Win Now" and it visualizes daily operational KPIs: Safety, Orders, Sales, Inventory, and Cost Variances (Material, Labor, Fixed OH, Variable OH).

The plant team uploads an Excel file daily with their numbers, and the dashboard reads it and displays everything with RAG (Red/Amber/Green) status indicators.

## Files In This Folder
- `app.py` — The Streamlit dashboard application
- `requirements.txt` — Python dependencies
- `.streamlit/config.toml` — Streamlit theme config
- `Win_Now_Daily_Input_Template.xlsx` — The Excel template the client fills in (include as sample data)

## What I Need You To Do

### Step 1: Create a GitHub repo
Create a new public GitHub repo called `win-now-dashboard` and push all these files to it.

### Step 2: Deploy to Streamlit Community Cloud
The repo needs to be structured so I can connect it to share.streamlit.io:
- `app.py` at the root
- `requirements.txt` at the root  
- `.streamlit/config.toml` for theming
- The Excel template in a `/data` folder as sample data

### Step 3: Verify the app runs locally
Run `streamlit run app.py` and confirm it starts without errors. The app should:
1. Show sample data by default (no upload needed)
2. Have a file upload widget to drag-and-drop the Excel template
3. Display the dashboard with all KPI cards and RAG indicators

## Deployment Notes
- The app is self-contained — no database, no API keys, no secrets
- Streamlit Community Cloud is free and deploys directly from a GitHub repo
- After pushing to GitHub, I'll go to share.streamlit.io and click "New app" → select the repo → deploy
- The URL will be something like: https://win-now-dashboard.streamlit.app
