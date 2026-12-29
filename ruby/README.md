# Crawlora Yuyu-tei API client for Ruby (`crawlora-yuyutei`)

This Ruby gem calls Crawlora's hosted Yuyu-tei API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering trading card games, sets, singles, buy and sell prices, and sealed products; it does not call or scrape Yuyu-tei directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-ruby-pricing)

## Install

```ruby
gem "crawlora-yuyutei"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/yuyutei"

client = Crawlora::Yuyutei::Client.new
result = client.request("yuyutei-games", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Yuyutei::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Yuyu-tei API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-yuyutei) for account setup, the API operation reference, and release history.
