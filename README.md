# Grok AI Telegram 代理 - 全功能生產版

## 快速本地啟動
1. `pip install -r requirements.txt`
2. copy `.env.example` → `.env`，填 TOKEN/API key。
3. `python main.py`

## 全指令
- `/start /help`: 歡迎
- 任意訊息: xAI agent (tools + 歷史)
- `/add_tool def func(): ...`: 新工具
- `/queue task`: 入佇列
- `/schedule cron task`: 定時

## 部署 Railway (5分上線，免費)
1. [railway.app](railway.app) GitHub 登入。
2. New Project → Deploy from GitHub repo (push 本專案)。
3. Variables → TELEGRAM_TOKEN, XAI_API_KEY。
4. Deploy！bot 24/7 跑。

## VPS (DigitalOcean $5/mo)
```bash
apt update && apt install python3-pip screen
git clone your-repo
cd grokAgent
pip install -r requirements.txt
screen -S bot python main.py  # CtrlA D detach
```

安全：db.sqlite auto backup, rate limit in code。

享受你的 AI 代理！⭐