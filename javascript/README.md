# @crawlora-org/yuyutei — Yuyu-tei API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Yuyu-tei API.
It exposes 10 API endpoints for trading card games, sets, singles, buy and sell prices, and sealed products through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-javascript-homepage). It does not run a browser or scrape Yuyu-tei locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Yuyu-tei or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-javascript-pricing)

## Install

```sh
npm install @crawlora-org/yuyutei
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { YuyuTeiClient } from "@crawlora-org/yuyutei";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new YuyuTeiClient({ apiKey });
const result1 = await client.games({});
console.log(result1);
const result2 = await client.sets({ game: "poc" });
console.log(result2);
```

The client also exports `Client` as an alias for `YuyuTeiClient`. Operation
methods are available directly in camelCase and through the `yuyutei`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Yuyu-tei API endpoints

This package exposes each route below as a direct method and through the `yuyutei` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
