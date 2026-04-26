from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from api.api import router as api_router
from services.rate_limiter import RateLimiter
from services.feature_extractor import extract_features
from services.analyzer import Analyzer

app = FastAPI()

rate_limiter = RateLimiter()
analyzer = Analyzer()

@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    ip = request.client.host

    #step 1:- basic rate limiting
    if not rate_limiter.allow_request(ip):
        return JSONResponse({"error": "Rate limit exceeded"}, status_code=429)

    #step 2:- extract ML features
    features = extract_features(ip, rate_limiter)

    #step 3:- ml detection
    if analyzer.predict(features):
        return JSONResponse({"error": "Suspicious activity detected"}, status_code=403)

    response = await call_next(request)
    return response

app.include_router(api_router)