"""Docs page settings for the HackerRank service.

Only values that differ per service belong here. Rendering and routes live in
``routes/docs_shared.py``, which is byte-identical in every stats API repository.
"""

from core.cache_control import BROWSER_MAX_AGE_SECONDS, CDN_MAX_AGE_SECONDS
from core.config import cache_rate_limit_settings as limits
from routes.docs_shared import (
    Endpoint,
    Limits,
    Site,
    build_docs_router,
    heatmap_params,
    svg_params,
)
from services.stats_svg import SVG_CACHE_SECONDS

# Real responses from 26 December 2026, with long lists cut short.
EXAMPLES = {
    "/{username}": {
        "status": "success",
        "message": "retrieved",
        "platform": "hackerrank",
        "username": "uwi",
        "cached": False,
        "data": {
            "totalSolved": 59,
            "totalActiveDays": 640,
            "totalContests": 50,
            "currentRating": None,
            "maxRating": 0.0,
            "rank": "O(1)",
            "badgesCount": 1,
        },
    },
    "/{username}/profile": {
        "status": "success",
        "message": "retrieved",
        "platform": "hackerrank",
        "username": "uwi",
        "cached": False,
        "data": {
            "displayName": "Uwi Tenpen",
            "username": "uwi",
            "avatar": "https://hrcdn.net/s3_pub/hr-avatars/438be17e-780e-4b33-a9c3-1f26cbfd9f25/150x150.png",
            "country": "Japan",
            "countryFlag": None,
            "institution": "University of Tokyo",
            "company": "Recruit Communications Co.,Ltd.",
            "bio": "Many coders ask me how to improve their own performances. I cannot say anything except \"solve and review and prepare your library\".",
            "websites": ["http://null"],
            "social": {"github": None, "twitter": None, "linkedin": "http://N/A"},
            "verified": False,
        },
    },
    "/{username}/stats": {
        "status": "success",
        "message": "retrieved",
        "platform": "hackerrank",
        "username": "uwi",
        "cached": False,
        "data": {
            "totalSolved": 59,
            "totalQuestions": None,
            "acceptanceRate": None,
            "byDifficulty": {"easy": 0, "medium": 0, "hard": 0},
            "topicAnalysis": [],
        },
    },
    "/{username}/topics": {
        "status": "success",
        "message": "retrieved",
        "platform": "hackerrank",
        "username": "uwi",
        "cached": False,
        "data": [],
    },
    "/{username}/contests": {
        "status": "success",
        "message": "retrieved",
        "platform": "hackerrank",
        "username": "uwi",
        "cached": False,
        "data": {
            "count": 50,
            "rating": None,
            "maxRating": 0.0,
            "rank": "O(1)",
            "globalRanking": None,
            "topPercentage": 0.0,
            "history": [
                {
                    "name": "Hack the Interview VI (Asia Pacific)",
                    "date": "2020-07-31",
                    "timestamp": 1596211200,
                    "rating": 0.0,
                    "ranking": 0,
                    "problemsSolved": 0,
                    "totalProblems": 0,
                },
            ],
        },
    },
    "/{username}/rating": {
        "status": "success",
        "message": "retrieved",
        "platform": "hackerrank",
        "username": "uwi",
        "cached": False,
        "data": {
            "current": None,
            "max": 0.0,
            "history": [
                {
                    "timestamp": 1596211200,
                    "rating": 0.0,
                    "contestName": "Hack the Interview VI (Asia Pacific)",
                },
            ],
        },
    },
    "/{username}/heatmap": {
        "status": "success",
        "message": "retrieved",
        "platform": "hackerrank",
        "username": "uwi",
        "cached": False,
        "data": {
            "totalSubmissions": 4050,
            "totalActiveDays": 640,
            "currentStreak": 0,
            "longestStreak": 10,
            "maxDailySubmissions": 81,
            "firstActiveDate": "2011-11-15",
            "lastActiveDate": "2020-08-27",
            "dailyContributions": [{"date": "2011-11-15", "count": 1, "level": 1}],
            "yearlyContributions": [{"year": 2011, "totalSubmissions": 26, "activeDays": 10}],
            "availableYears": [2026, 2025, 2024],
            "view": "all",
            "year": None,
            "startDate": "2011-01-01",
            "endDate": "2026-12-25",
        },
    },
    "/{username}/badges": {
        "status": "success",
        "message": "retrieved",
        "platform": "hackerrank",
        "username": "uwi",
        "cached": False,
        "data": {
            "count": 1,
            "active": {
                "id": "problem-solving:problem-solving:3",
                "name": "Problem Solving",
                "icon": "https://www.hackerrank.com/domains/algorithms",
                "level": None,
            },
            "list": [
                {
                    "id": "problem-solving:problem-solving:3",
                    "name": "Problem Solving",
                    "icon": "https://www.hackerrank.com/domains/algorithms",
                    "level": None,
                },
            ],
        },
    },
}

SITE = Site(
    key="hackerrank",
    name="HackerRank",
    accent="#1ec773",
    origin="https://hackerrank-stats.tashif.codes",
    repo="tashifkhan/hackerrank-api",
    param="username",
    handle="username",
    sample="uwi",
    title="HackerRank Stats API: badges, contests and heatmaps",
    description=(
        "Free REST API for public HackerRank profiles. Get solved challenges, badges, contest history "
        "and submission heatmaps as JSON, or an SVG card for a README."
    ),
    lede=(
        "Look up any public HackerRank profile over REST. You get solved challenges, practice topics, "
        "badges, contest history and a daily submission heatmap."
    ),
    about=(
        "The data comes from the requests behind HackerRank's public profile page. HackerRank does "
        "not publish a difficulty split, a total challenge count or an acceptance rate, so those "
        "fields are zero or empty."
    ),
    quickstart="/{username}",
    platform_owner="HackerRank",
    card_shows="the total solved count and the top practice topics",
    exclude_what="topics",
    examples_date="26 December 2026",
    limits=Limits(
        ip_requests=limits.rate_limit_ip_requests,
        handle_requests=limits.rate_limit_handle_requests,
        window_seconds=limits.rate_limit_window_seconds,
        unknown_ttl=limits.invalid_user_cache_ttl_seconds,
        unknown_ip_requests=limits.invalid_rate_limit_ip_requests,
        unknown_handle_requests=limits.invalid_rate_limit_handle_requests,
        unknown_window_seconds=limits.invalid_rate_limit_window_seconds,
        backoff_base=limits.rate_limit_backoff_base_seconds,
        backoff_max=limits.rate_limit_backoff_max_seconds,
        store_ttl=limits.cache_ttl_seconds,
        svg_store_ttl=SVG_CACHE_SECONDS,
        browser_ttl=BROWSER_MAX_AGE_SECONDS,
        cdn_ttl=CDN_MAX_AGE_SECONDS,
    ),
    legacy_fields=True,
    limits_note=(
        "When Redis is reached only through Upstash's REST API, rate limits also need "
        "`RATE_LIMIT_ENABLED=true`."
    ),
    endpoints=(
        Endpoint(
            "/{username}",
            "Summary",
            "Solved count, active days, contests attended, rank and badge count in one response.",
            example=EXAMPLES["/{username}"],
        ),
        Endpoint(
            "/{username}/profile",
            "Profile",
            "Display name, avatar, country, school, company, bio, websites and social links.",
            example=EXAMPLES["/{username}/profile"],
        ),
        Endpoint(
            "/{username}/stats",
            "Solved challenges",
            "Total challenges solved and solved counts per practice topic.",
            example=EXAMPLES["/{username}/stats"],
        ),
        Endpoint(
            "/{username}/stats/svg",
            "SVG stats card",
            "The solved count and top topics drawn as an image for a README.",
            query=svg_params("topics"),
        ),
        Endpoint(
            "/{username}/topics",
            "Practice topics",
            (
                "Solved challenges for each practice topic. The list is empty when the profile shows "
                "none."
            ),
            example=EXAMPLES["/{username}/topics"],
        ),
        Endpoint(
            "/{username}/contests",
            "Contest history",
            (
                "Contests the user took part in, newest first. The rating is 0 when HackerRank "
                "reports none."
            ),
            example=EXAMPLES["/{username}/contests"],
        ),
        Endpoint(
            "/{username}/rating",
            "Rating history",
            "Current and highest contest rating with one point per contest.",
            example=EXAMPLES["/{username}/rating"],
        ),
        Endpoint(
            "/{username}/heatmap",
            "Submission heatmap",
            (
                "Submissions per day with a level from 0 to 4, streaks, active days and yearly "
                "totals."
            ),
            query=heatmap_params(),
            example=EXAMPLES["/{username}/heatmap"],
        ),
        Endpoint(
            "/{username}/badges",
            "Badges",
            "Earned badges and the active one.",
            example=EXAMPLES["/{username}/badges"],
        ),
    ),
)

router = build_docs_router(SITE)
docs_router = router
