# crawlora-yuyutei — Yuyu-tei API client for Python

Python client for Crawlora's hosted Yuyu-tei API. It exposes 10 API endpoints covering trading card games, sets, singles, buy and sell prices, and sealed products. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-python-homepage); the package does not run a browser or scrape
Yuyu-tei locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Yuyu-tei or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-python-pricing)

## Install

```sh
python -m pip install crawlora-yuyutei
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_yuyutei import YuyuTeiClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with YuyuTeiClient(api_key=api_key) as client:
    result_1 = client.games()
    print(result_1)
    result_2 = client.sets(game='poc')
    print(result_2)
```

The package also exports `Client` as an alias for `YuyuTeiClient`. Operation
methods are available directly in snake_case and through the `yuyutei`
group. The async package client is `AsyncYuyuTeiClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_yuyutei import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.games()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/examples/python.py) for a complete usage example.

## Supported Yuyu-tei API endpoints

This package exposes every route below through direct snake_case methods and the `yuyutei` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/yuyutei/card` | `yuyutei-card` | Get a Yuyu-tei card |
| `GET` | `/yuyutei/filters` | `yuyutei-filters` | Get the Yuyu-tei search filter value space of a game |
| `GET` | `/yuyutei/games` | `yuyutei-games` | List the Yuyu-tei card games |
| `GET` | `/yuyutei/sealed` | `yuyutei-sealed` | List the products of a Yuyu-tei sealed-product or supply genre |
| `GET` | `/yuyutei/sealed-genres` | `yuyutei-sealed-genres` | List the Yuyu-tei sealed-product genres of a game or of supply |
| `GET` | `/yuyutei/sealed-item` | `yuyutei-sealed-item` | Get a Yuyu-tei sealed-product or supply item |
| `GET` | `/yuyutei/sealed-search` | `yuyutei-sealed-search` | Search the Yuyu-tei supply products |
| `GET` | `/yuyutei/search` | `yuyutei-search` | Search Yuyu-tei card prices |
| `GET` | `/yuyutei/set` | `yuyutei-set` | Get a whole Yuyu-tei set |
| `GET` | `/yuyutei/sets` | `yuyutei-sets` | List the sets of a Yuyu-tei game |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
