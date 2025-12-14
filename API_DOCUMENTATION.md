# ArbitrageWatch API Documentation

Base URL: `https://tradegap-1.preview.emergentagent.com/api`

## Authentication

Most endpoints require JWT authentication. Include the token in the Authorization header:
```
Authorization: Bearer <your_jwt_token>
```

---

## 📌 Public Endpoints (No Authentication Required)

### 1. Health Check
```http
GET /api/
```

**Description:** Check if the API is running

**Response:**
```json
{
  "message": "Crypto Arbitrage Monitoring System API"
}
```

---

### 2. Register User
```http
POST /api/register
```

**Description:** Create a new user account

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "your_password"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user_email": "user@example.com"
}
```

**Errors:**
- `400 Bad Request` - Email already registered
- `422 Unprocessable Entity` - Invalid email format

---

### 3. Login User
```http
POST /api/login
```

**Description:** Login with existing credentials

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "your_password"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user_email": "user@example.com"
}
```

**Errors:**
- `401 Unauthorized` - Incorrect email or password

---

## 🔒 Protected Endpoints (Authentication Required)

### 4. Get Current User Info
```http
GET /api/me
```

**Description:** Get current authenticated user's information and settings

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
  "email": "user@example.com",
  "alert_settings": {
    "min_spread": 0.3,
    "min_confidence": "Medium",
    "enabled_pairs": ["BTC/USDT", "ETH/USDT"],
    "alerts_enabled": true
  },
  "created_at": "2025-11-10T14:30:00.000000+00:00"
}
```

**Errors:**
- `401 Unauthorized` - Invalid or expired token

---

### 5. Update Alert Settings
```http
PUT /api/settings
```

**Description:** Update user's alert preferences

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "min_spread": 0.5,
  "min_confidence": "High",
  "enabled_pairs": ["BTC/USDT", "ETH/USDT", "SOL/USDT"],
  "alerts_enabled": true
}
```

**Response:**
```json
{
  "message": "Settings updated successfully",
  "settings": {
    "min_spread": 0.5,
    "min_confidence": "High",
    "enabled_pairs": ["BTC/USDT", "ETH/USDT", "SOL/USDT"],
    "alerts_enabled": true
  }
}
```

**Errors:**
- `401 Unauthorized` - Invalid or expired token

---

### 6. Get Real-time Prices
```http
GET /api/prices
```

**Description:** Get current prices across all exchanges for all trading pairs

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
  "prices": [
    {
      "exchange": "Binance",
      "pair": "BTC/USDT",
      "price": 94535.23,
      "volume": 2145.67,
      "bid": 94530.15,
      "ask": 94540.31,
      "timestamp": "2025-11-10T14:45:30.123456+00:00"
    },
    {
      "exchange": "Coinbase",
      "pair": "BTC/USDT",
      "price": 94469.20,
      "volume": 1987.32,
      "bid": 94464.12,
      "ask": 94474.28,
      "timestamp": "2025-11-10T14:45:30.123456+00:00"
    }
    // ... more prices for all exchange/pair combinations
  ],
  "last_update": "2025-11-10T14:45:30.123456+00:00"
}
```

**Total Records:** 49 prices (7 exchanges × 7 pairs)

**Errors:**
- `401 Unauthorized` - Invalid or expired token

---

### 7. Get Arbitrage Opportunities
```http
GET /api/opportunities
```

**Description:** Get current arbitrage opportunities filtered by user's alert settings

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
[
  {
    "id": "abc12345",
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
    "timestamp": "2025-11-10T14:45:30.123456+00:00"
  },
  {
    "id": "def67890",
    "pair": "ETH/USDT",
    "buy_exchange": "Kraken",
    "sell_exchange": "Bitfinex",
    "buy_price": 3412.75,
    "sell_price": 3432.84,
    "spread": 20.09,
    "spread_percentage": 0.5889,
    "volume": 5234.12,
    "duration": 12,
    "confidence": "High",
    "risk_score": 2.18,
    "timestamp": "2025-11-10T14:45:30.123456+00:00"
  }
  // ... more opportunities (filtered by user settings)
]
```

**Filtering Logic:**
- Only returns opportunities for enabled trading pairs
- Only returns opportunities with spread ≥ user's min_spread
- Only returns opportunities with confidence ≥ user's min_confidence

**Confidence Levels:**
- `High`: Spread > 0.5% AND Volume > 5000
- `Medium`: Spread > 0.3% AND Volume > 1000
- `Low`: Spread > 0.1%

**Errors:**
- `401 Unauthorized` - Invalid or expired token

---

### 8. Get System Statistics
```http
GET /api/statistics
```

**Description:** Get overall system performance metrics

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
  "system_latency": 132.4,
  "detection_rate": 180.0,
  "risk_score": 3.32,
  "active_opportunities": 15,
  "total_detections": 2847,
  "avg_spread": 0.6698
}
```

**Field Descriptions:**
- `system_latency`: Average API response time in milliseconds
- `detection_rate`: Number of opportunities detected per minute
- `risk_score`: Average risk score (0-10, lower is better)
- `active_opportunities`: Current number of active opportunities
- `total_detections`: Total opportunities detected since startup
- `avg_spread`: Average spread percentage across all opportunities

**Errors:**
- `401 Unauthorized` - Invalid or expired token

---

### 9. Get Supported Exchanges
```http
GET /api/exchanges
```

**Description:** Get list of all supported cryptocurrency exchanges

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
  "exchanges": [
    "Binance",
    "Coinbase",
    "Kraken",
    "Huobi",
    "Bitfinex",
    "Gemini",
    "Bitstamp"
  ]
}
```

**Errors:**
- `401 Unauthorized` - Invalid or expired token

---

### 10. Get Trading Pairs
```http
GET /api/pairs
```

**Description:** Get list of all monitored trading pairs

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
  "pairs": [
    "BTC/USDT",
    "ETH/USDT",
    "BNB/USDT",
    "SOL/USDT",
    "XRP/USDT",
    "ADA/USDT",
    "DOGE/USDT"
  ]
}
```

**Errors:**
- `401 Unauthorized` - Invalid or expired token

---

## Error Responses

### 401 Unauthorized
```json
{
  "detail": "Could not validate credentials"
}
```

### 400 Bad Request
```json
{
  "detail": "Email already registered"
}
```

### 422 Unprocessable Entity
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "value is not a valid email address",
      "type": "value_error.email"
    }
  ]
}
```

---

## Authentication Flow

### 1. Register or Login
```bash
# Register
curl -X POST https://tradegap-1.preview.emergentagent.com/api/register \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password123"}'

# Response
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user_email": "user@example.com"
}
```

### 2. Store Token
Save the `access_token` in your application (localStorage for web, secure storage for mobile)

### 3. Make Authenticated Requests
```bash
curl -X GET https://tradegap-1.preview.emergentagent.com/api/opportunities \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

---

## Example Usage

### Complete Workflow Example

```javascript
// 1. Register
const registerResponse = await fetch('https://tradegap-1.preview.emergentagent.com/api/register', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    email: 'trader@example.com',
    password: 'securepassword123'
  })
});
const { access_token } = await registerResponse.json();

// 2. Get user info
const userResponse = await fetch('https://tradegap-1.preview.emergentagent.com/api/me', {
  headers: { 'Authorization': `Bearer ${access_token}` }
});
const userData = await userResponse.json();

// 3. Update settings
await fetch('https://tradegap-1.preview.emergentagent.com/api/settings', {
  method: 'PUT',
  headers: {
    'Authorization': `Bearer ${access_token}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    min_spread: 0.5,
    min_confidence: 'High',
    enabled_pairs: ['BTC/USDT', 'ETH/USDT'],
    alerts_enabled: true
  })
});

// 4. Get opportunities (filtered by settings)
const oppsResponse = await fetch('https://tradegap-1.preview.emergentagent.com/api/opportunities', {
  headers: { 'Authorization': `Bearer ${access_token}` }
});
const opportunities = await oppsResponse.json();

// 5. Get real-time prices
const pricesResponse = await fetch('https://tradegap-1.preview.emergentagent.com/api/prices', {
  headers: { 'Authorization': `Bearer ${access_token}` }
});
const { prices } = await pricesResponse.json();

// 6. Get statistics
const statsResponse = await fetch('https://tradegap-1.preview.emergentagent.com/api/statistics', {
  headers: { 'Authorization': `Bearer ${access_token}` }
});
const stats = await statsResponse.json();
```

---

## Rate Limiting

Currently, there are no rate limits implemented. For production use, consider:
- Rate limiting per user/IP
- WebSocket connections for real-time updates (instead of polling)
- Caching strategies

---

## Data Update Frequency

- **Price Updates**: Every 3-5 seconds (background task)
- **Arbitrage Detection**: Runs after each price update
- **Recommended Polling**: 4-5 seconds for frontend

---

## Notes

1. **JWT Token Expiry**: Tokens expire after 7 days. Implement token refresh logic in production.
2. **Password Security**: Passwords are hashed using bcrypt before storage.
3. **Demo Data**: All price data is simulated for demonstration purposes.
4. **CORS**: Currently set to allow all origins (`*`). Restrict in production.

---

## Support

For issues or questions, contact the development team or refer to the main README.md file.

**Last Updated:** November 10, 2025
