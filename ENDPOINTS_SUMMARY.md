# ArbitrageWatch API Endpoints - Quick Reference

## 📋 Summary

**Total Endpoints:** 10  
**Base URL:** `https://tradegap-1.preview.emergentagent.com/api`  
**Authentication:** JWT Bearer Token (except login/register)

---

## 🔓 Public Endpoints (3)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| `GET` | `/api/` | Health check | ❌ No |
| `POST` | `/api/register` | Create new user account | ❌ No |
| `POST` | `/api/login` | Login with credentials | ❌ No |

---

## 🔒 Protected Endpoints (7)

| Method | Endpoint | Description | Returns |
|--------|----------|-------------|---------|
| `GET` | `/api/me` | Get current user info | User data + settings |
| `PUT` | `/api/settings` | Update alert preferences | Updated settings |
| `GET` | `/api/prices` | Real-time prices (49 records) | All exchange prices |
| `GET` | `/api/opportunities` | Filtered arbitrage opportunities | User-specific opportunities |
| `GET` | `/api/statistics` | System performance metrics | Stats summary |
| `GET` | `/api/exchanges` | List of exchanges | Exchange names |
| `GET` | `/api/pairs` | List of trading pairs | Pair names |

---

## 🎯 Quick Start

### 1. Register & Get Token
```bash
curl -X POST https://tradegap-1.preview.emergentagent.com/api/register \
  -H "Content-Type: application/json" \
  -d '{"email":"your@email.com","password":"yourpassword"}'
```

**Response:**
```json
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer",
  "user_email": "your@email.com"
}
```

### 2. Use Token for Protected Endpoints
```bash
curl -X GET https://tradegap-1.preview.emergentagent.com/api/opportunities \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

## 📊 Data Structure Overview

### User Settings
```json
{
  "min_spread": 0.3,              // Minimum spread % to show
  "min_confidence": "Medium",      // Low/Medium/High
  "enabled_pairs": ["BTC/USDT"],   // Which pairs to monitor
  "alerts_enabled": true           // Enable/disable alerts
}
```

### Price Data (49 total - 7 exchanges × 7 pairs)
```json
{
  "exchange": "Binance",
  "pair": "BTC/USDT",
  "price": 94535.23,
  "volume": 2145.67,
  "bid": 94530.15,
  "ask": 94540.31,
  "timestamp": "2025-11-10T14:45:30Z"
}
```

### Arbitrage Opportunity
```json
{
  "id": "abc123",
  "pair": "BTC/USDT",
  "buy_exchange": "Kraken",
  "sell_exchange": "Gemini",
  "buy_price": 94241.55,
  "sell_price": 94807.39,
  "spread": 565.84,
  "spread_percentage": 0.6000,
  "volume": 2145.67,
  "duration": 30,
  "confidence": "Medium",
  "risk_score": 3.45,
  "timestamp": "2025-11-10T14:45:30Z"
}
```

### System Statistics
```json
{
  "system_latency": 132.4,         // ms
  "detection_rate": 180.0,         // opportunities/min
  "risk_score": 3.32,              // 0-10 scale
  "active_opportunities": 15,       // current count
  "total_detections": 2847,        // since startup
  "avg_spread": 0.6698             // average spread %
}
```

---

## 🎨 Frontend Integration

### React Example with Axios
```javascript
import axios from 'axios';

const API = 'https://tradegap-1.preview.emergentagent.com/api';
const token = localStorage.getItem('token');

// Set default authorization header
axios.defaults.headers.common['Authorization'] = `Bearer ${token}`;

// Fetch opportunities
const opportunities = await axios.get(`${API}/opportunities`);

// Update settings
await axios.put(`${API}/settings`, {
  min_spread: 0.5,
  min_confidence: 'High',
  enabled_pairs: ['BTC/USDT', 'ETH/USDT'],
  alerts_enabled: true
});
```

---

## 🔄 Recommended Polling Intervals

| Endpoint | Recommended Interval | Notes |
|----------|---------------------|-------|
| `/api/prices` | 4-5 seconds | Prices update every 3-5s on backend |
| `/api/opportunities` | 4-5 seconds | Updates with prices |
| `/api/statistics` | 10-15 seconds | Less frequent updates needed |

---

## 🛡️ Security Features

✅ **Password Hashing:** bcrypt with salt  
✅ **JWT Authentication:** 7-day expiry  
✅ **Protected Routes:** 401 if token invalid/expired  
✅ **Email Validation:** Server-side validation  
✅ **User Isolation:** Each user sees only their filtered data  

---

## 📈 Data Flow

```
User Registration/Login
        ↓
   Get JWT Token
        ↓
Store Token (localStorage)
        ↓
Make Authenticated Requests
        ↓
Backend Filters Data Based on User Settings
        ↓
Return Personalized Results
```

---

## 🚀 Performance

- **Backend Updates:** Every 3-5 seconds
- **Price Cache:** In-memory (fast access)
- **Opportunities:** Top 15 by spread percentage
- **Response Time:** ~50-150ms average

---

## 📝 Common Use Cases

### 1. Monitor Specific Pairs
```bash
# Update settings to watch only BTC
PUT /api/settings
{
  "enabled_pairs": ["BTC/USDT"]
}

# Now /api/opportunities only returns BTC opportunities
```

### 2. High-Confidence Alerts
```bash
# Set minimum confidence to High
PUT /api/settings
{
  "min_confidence": "High",
  "min_spread": 0.5
}

# Now /api/opportunities returns only High confidence with >0.5% spread
```

### 3. Dashboard Real-time Updates
```javascript
// Poll every 4 seconds
setInterval(async () => {
  const [prices, opps, stats] = await Promise.all([
    axios.get('/api/prices'),
    axios.get('/api/opportunities'),
    axios.get('/api/statistics')
  ]);
  
  updateDashboard(prices.data, opps.data, stats.data);
}, 4000);
```

---

## 🔍 Error Handling

| Status Code | Meaning | Common Cause |
|-------------|---------|--------------|
| `401` | Unauthorized | Token expired or invalid |
| `400` | Bad Request | Email already registered |
| `422` | Validation Error | Invalid email format |
| `500` | Server Error | Backend issue |

---

## 📖 Full Documentation

For detailed API documentation with examples, see:
- **[API_DOCUMENTATION.md](./API_DOCUMENTATION.md)** - Complete API reference
- **[README.md](./README.md)** - Project overview

---

**Last Updated:** November 10, 2025  
**API Version:** 1.0  
**Status:** ✅ All endpoints operational
