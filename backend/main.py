from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from pathlib import Path
import os
import logging
import asyncio

from routers import auth, arbitrage
from services.price_service import PriceService

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Initialize FastAPI app
app = FastAPI(
    title="Crypto Arbitrage Monitoring System",
    description="Real-time cryptocurrency arbitrage detection across multiple exchanges",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api", tags=["Authentication"])
app.include_router(arbitrage.router, prefix="/api", tags=["Arbitrage"])

# Initialize price service
price_service = PriceService()

@app.on_event("startup")
async def startup_event():
    """Initialize system and start background tasks"""
    logger.info("Starting Crypto Arbitrage Monitoring System...")

    # Store db instance for routers
    app.state.db = db
    app.state.price_service = price_service

    # Initialize price feeds from exchanges
    await price_service.initialize()

    # Start background price monitoring
    asyncio.create_task(price_service.start_monitoring())

    logger.info("System initialized successfully - Connected to exchanges")

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info("Shutting down system...")
    await price_service.stop_monitoring()
    client.close()
    logger.info("System shutdown complete")

@app.get("/")
async def root():
    return {
        "message": "Crypto Arbitrage Monitoring System API",
        "status": "operational",
        "version": "1.0.0"
    }