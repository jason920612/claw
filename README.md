# Grok AI Telegram 代理

## 快速啟動 (Windows/PowerShell)
1. `pip install -r requirements.txt`
2. **手動**：`copy .env.example .env`，用記事本填入：
   ```
   TELEGRAM_TOKEN=your_bot_token
   XAI_API_KEY=your_xai_key
   ```
3. `python main.py`

## 測試 Phase 1
- Telegram 加 bot → `/start` → 任意文字 → 看「Echo: xxx」

## 下階段
- Phase 2: 傳訊息 → xAI Grok 智能回應 (agentic tools)

問題？問我！🚀