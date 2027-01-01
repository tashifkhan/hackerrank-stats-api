import asyncio

from services.client import HackerRankAPI
from services.decoders.heatmap import decode_heatmap


async def get_user_heatmap(username: str):
    (profile, error), (submission_history, history_error) = await asyncio.gather(
        HackerRankAPI.fetch_user_profile(username),
        HackerRankAPI.fetch_user_submission_history(username),
    )
    if error:
        return None, error

    if history_error:
        return None, history_error

    return decode_heatmap(str(profile.get("username") or username), submission_history), None

__all__ = ["get_user_heatmap"]
