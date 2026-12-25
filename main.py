from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.analytics import AnalyticsMiddleware
from core.middleware import CacheRateLimitMiddleware
from core.runtime import RequestBudgetMiddleware

from routes.badges import router as badges_router
from routes.contests import router as contests_router
from routes.docs import router as docs_router
from routes.docs_shared import add_docs_headers
from routes.heatmap import router as heatmap_router
from routes.legacy import router as legacy_router
from routes.profile import router as profile_router
from routes.rating import router as rating_router
from routes.stats import router as stats_router
from routes.topics import router as topics_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="HackerRank Stats API",
        description="A FastAPI service for exploring public HackerRank profiles, stats, and activity.",
        version="0.1.0",
    )

    # Last added runs first: CORS wraps the budget, so a 504 still carries CORS
    # headers, and the budget wraps the cache so store calls count against it.
    app.add_middleware(CacheRateLimitMiddleware, platform="hackerrank")
    app.add_middleware(RequestBudgetMiddleware)
    # Outside the cache so cache hits and 429s are counted; inside CORS.
    app.add_middleware(AnalyticsMiddleware, api="hackerrank", wait=True)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    add_docs_headers(app)
    app.include_router(docs_router)
    app.include_router(contests_router)
    app.include_router(profile_router)
    app.include_router(badges_router)
    app.include_router(heatmap_router)
    app.include_router(rating_router)
    app.include_router(topics_router)
    app.include_router(stats_router)
    app.include_router(legacy_router)
    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=58352, reload=True)
