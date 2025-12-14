# ArbitrageWatch - Cryptocurrency Arbitrage Monitoring System

## 📌 Project Overview

A real-time digital asset price monitoring system designed to identify cross-exchange arbitrage opportunities across 7 major cryptocurrency exchanges. This thesis project demonstrates the architecture and implementation of an automated arbitrage detection system with simulated market data.

## 🎯 Key Features

### 1. **Multi-Exchange Price Monitoring**
- Tracks prices across 7 exchanges: Binance, Coinbase, Kraken, Huobi, Bitfinex, Gemini, Bitstamp
- Monitors 7 major trading pairs: BTC/USDT, ETH/USDT, BNB/USDT, SOL/USDT, XRP/USDT, ADA/USDT, DOGE/USDT
- Real-time price updates every 3-5 seconds
- Simulated market data with realistic price fluctuations

### 2. **Arbitrage Detection**
- Cross-exchange arbitrage identification
- Spread percentage calculation
- Profit estimation (based on $10,000 trade amount)
- Volume filtering (ignores low-volume pairs)
- Confidence scoring (High/Medium/Low)
- Risk assessment

### 3. **Real-time Dashboard**
- **System Statistics**: Latency, Detection Rate, Profit Potential, Risk Score
- **Price Monitor**: Live price cards showing all exchanges for each trading pair
- **Arbitrage Opportunities**: Detailed table with buy/sell exchanges, spreads, profit estimates
- Auto-refresh capability (toggle ON/OFF)
- Manual refresh option

## 🏗️ System Architecture

### **Layered Architecture**

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend Layer                        │
│  (React + Tailwind CSS + Shadcn UI Components)          │
│  - Real-time Dashboard                                   │
│  - Auto-refresh (3-5 sec polling)                       │
│  - Price Visualization                                   │
└──────────────────┬──────────────────────────────────────┘
                   │ REST API
┌──────────────────▼──────────────────────────────────────┐
│                    Backend Layer                         │
│  (FastAPI + Python)                                      │
│  - API Endpoints                                         │
│  - Business Logic                                        │
│  - Data Aggregation                                      │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│               Data Service Layer                         │
│  - Mock Price Generator                                  │
│  - In-memory Price Cache                                │
│  - Arbitrage Detection Engine                           │
│  - Statistical Analysis                                  │
└─────────────────────────────────────────────────────────┘
```

## 🚀 API Endpoints

### Base URL: `https://tradegap-1.preview.emergentagent.com/api`

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/prices` | Get all current prices |
| GET | `/opportunities` | Get arbitrage opportunities |
| GET | `/statistics` | Get system statistics |
| GET | `/exchanges` | List supported exchanges |
| GET | `/pairs` | List trading pairs |

## 🔧 Technical Stack

- **Frontend**: React 19 + Tailwind CSS + Shadcn UI
- **Backend**: FastAPI + Python (asyncio)
- **Data Cache**: In-memory (simulating Redis)
- **Database**: MongoDB (available but not used for demo)
