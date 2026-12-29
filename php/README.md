# Crawlora Yuyu-tei API client for PHP (`crawlora/yuyutei`)

This PHP package calls Crawlora's hosted Yuyu-tei API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering trading card games, sets, singles, buy and sell prices, and sealed products. It does not call or scrape Yuyu-tei directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-php-pricing)

## Install

```sh
composer require crawlora/yuyutei
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Yuyutei\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("yuyutei-games", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 10 API operations.

## Supported Yuyu-tei API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-yuyutei). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/docs/usage.md).
