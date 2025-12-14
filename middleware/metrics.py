from prometheus_client import Counter, Histogram, Gauge, generate_latest, REGISTRY
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
import time

# Define metrics
http_requests_total = Counter(
    'http_requests_total',
    'Total HTTP requests',
    ['method', 'endpoint', 'status']
)

http_request_duration_seconds = Histogram(
    'http_request_duration_seconds',
    'HTTP request duration in seconds',
    ['method', 'endpoint']
)

arbitrage_opportunities_detected_total = Counter(
    'arbitrage_opportunities_detected_total',
    'Total arbitrage opportunities detected',
    ['pair', 'confidence']
)

arbitrage_opportunities_active = Gauge(
    'arbitrage_opportunities_active',
    'Current active arbitrage opportunities'
)

exchange_api_latency_seconds = Gauge(
    'exchange_api_latency_seconds',
    'Latency to exchange APIs',
    ['exchange']
)

system_latency_milliseconds = Gauge(
    'system_latency_milliseconds',
    'Overall system latency in milliseconds'
)

price_updates_total = Counter(
    'price_updates_total',
    'Total price updates received',
    ['exchange', 'pair']
)

user_alert_triggers_total = Counter(
    'user_alert_triggers_total',
    'Total user alerts triggered',
    ['user_email', 'alert_type']
)

mongodb_operations_total = Counter(
    'mongodb_operations_total',
    'Total MongoDB operations',
    ['operation', 'collection']
)

redis_operations_total = Counter(
    'redis_operations_total',
    'Total Redis operations',
    ['operation']
)

class PrometheusMiddleware(BaseHTTPMiddleware):
    """Middleware to collect Prometheus metrics"""

    async def dispatch(self, request: Request, call_next):
        # Skip metrics endpoint
        if request.url.path == "/metrics":
            return await call_next(request)

        # Start timer
        start_time = time.time()

        # Process request
        response = await call_next(request)

        # Calculate duration
        duration = time.time() - start_time

        # Record metrics
        http_requests_total.labels(
            method=request.method,
            endpoint=request.url.path,
            status=response.status_code
        ).inc()

        http_request_duration_seconds.labels(
            method=request.method,
            endpoint=request.url.path
        ).observe(duration)

        return response

def metrics_endpoint():
    """Endpoint to expose Prometheus metrics"""
    return Response(
        content=generate_latest(REGISTRY),
        media_type="text/plain"
    )

def update_arbitrage_metrics(opportunities, stats):
    """Update arbitrage-specific metrics"""
    # Update active opportunities gauge
    arbitrage_opportunities_active.set(len(opportunities))

    # Update system latency
    system_latency_milliseconds.set(stats.get("system_latency", 0))

    # Count opportunities by confidence
    for opp in opportunities:
        arbitrage_opportunities_detected_total.labels(
            pair=opp["pair"],
            confidence=opp["confidence"]
        ).inc()

def update_exchange_metrics(exchange: str, latency: float):
    """Update exchange API latency metrics"""
    exchange_api_latency_seconds.labels(exchange=exchange).set(latency)

def update_price_metrics(exchange: str, pair: str):
    """Update price update metrics"""
    price_updates_total.labels(exchange=exchange, pair=pair).inc()

def update_db_metrics(operation: str, collection: str):
    """Update database operation metrics"""
    mongodb_operations_total.labels(
        operation=operation,
        collection=collection
    ).inc()

def update_cache_metrics(operation: str):
    """Update cache operation metrics"""
    redis_operations_total.labels(operation=operation).inc()