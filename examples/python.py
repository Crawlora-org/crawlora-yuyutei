import os

from crawlora_yuyutei import YuyuTeiClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with YuyuTeiClient(api_key=api_key) as client:
    games = client.games()
    print('games', games)
    sets = client.sets(game='poc')
    print('sets', sets)
