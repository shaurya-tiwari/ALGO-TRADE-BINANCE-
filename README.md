<div align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Binance_Futures-API-yellow?style=for-the-badge&logo=binance" alt="Binance">
  <img src="https://img.shields.io/badge/Internship-Assessment-green?style=for-the-badge" alt="Assessment">
  <img src="https://img.shields.io/badge/Telegram-Enabled-blue?style=for-the-badge&logo=telegram" alt="Telegram">
</div>

# 🚀 Command-Line Trading Engine (Binance Futures)

> **A professional, robust, and cleanly abstracted CLI Trading application built specifically for placing Orders on the Binance USDT-M Futures Testnet.**

This repository is submitted as part of the **Anything.ai** Application Task for the Python Developer Internship position. It focuses heavily on code structure, strict validation, clean terminal outputs, comprehensive logging, and API stability.

---

## ✨ Features & Capabilities

- **Market & Limit Orders:** Effortlessly fire orders into the Binance Futures Testnet via a lightweight CLI.
- **Strict Validation Layer:** Intercepts typos and negative inputs *before* making network calls, saving bandwidth and API quotas.
- **Robust Exception Handling:** Gracefully handles and explains API rejections (e.g., minimum notional errors) instead of crashing entirely.
- **Clean Architecture Paradigm:** Deeply separates logic into `cli.py` (Controller), `client.py` (Connection wrapper), and `orders.py` (Execution layer) avoiding "spaghetti" scripts.
- **Dual-Stream Logging:** Generates isolated, timestamped log files in the `/logs` directory while simultaneously providing a clean, colorized-like terminal output for humans.
- **📱 Bonus - Telegram Notifications:** Will automatically ping a live, formatted alert directly to your mobile device detailing what was bought/sold and at what exact price the order was filled natively.

---

## 🏗️ Project Architecture Overview

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Abstracted Binance Futures API client
│   ├── logging_config.py  # Centralized logger (File & Stream handlers)
│   ├── orders.py          # Market & Limit execution & Telegram router
│   ├── validators.py      # Input sanitation and constraint checking
│   └── telegram_notifier.py # Asynchronous push notifications module
│
├── logs/                  # Auto-generated execution reports
├── cli.py                 # Primary argparse CLI entry point
├── requirements.txt       # Project dependencies
└── .env.example           # Environment template
```

---

## ⚙️ Quick Start Setup Guide

### 1. Installation
Clone the folder or extract the ZIP. Then install the dependencies securely using `pip`:

```bash
pip install -r requirements.txt
```

### 2. Environment Configuration
Create a `.env` file in the root directory (using `.env.example` as a template) and input your Binance Testnet keys. 

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_SECRET_KEY=your_testnet_secret_key_here

# (Optional Bonus) For mobile notifications
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
TELEGRAM_CHAT_ID=your_telegram_chat_id_here
```

---

## 💻 How To Run Examples (CLI)

The bot accepts intuitive flags powered by Python's `argparse`. All actions generate verbose log lines internally.

### Example 1: Immediate Execution (MARKET ORDER)
Buy `0.005` BTC directly at the current live testnet price.
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.005
```

### Example 2: Precision Target (LIMIT ORDER)
Place a standing order to automatically Sell `0.005` BTC if the testnet market hits exactly `$95,000`.
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.005 --price 95000
```

### Display the Help Menu
```bash
python cli.py --help
```

---

## 📬 Telegram Order Summaries (Bonus Module)
When a command is executed successfully via the CLI, the bot instantly fires off a highly-readable HTML confirmation to your Telegram Account:
* **Trade Executed:** `🟢 BUY` or `🔴 SELL`
* **Target Price:** (If Limit) The price you aimed for.
* **Filled Status:** Whether it was filled immediately (`avgPrice`) or stored in the books (`NEW`).

---
### 📋 Assumptions Made During Development
1. **Target Environment:** Hardcoded `testnet=True` into the constructor to strictly eliminate any chance of live capital risk.
2. **Contracts Executed:** Utilizes `futures_create_order` ensuring orders are driven entirely to USDT-M Perpetual platforms, avoiding spot limits.
3. **Persisted Output Encoding:** Employs standard `utf-8` on the internal Logger configuration file-handlers to ensure emoji compatibility across both Linux and Windows filesystems.

*Submitted independently by Shaurya for the Anything.ai pre-interview Assessment.*
