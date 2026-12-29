# Crawlora Yuyu-tei API client for Java

The official Java client for Crawlora's hosted Yuyu-tei API. It exposes 10 endpoints covering trading card games, sets, singles, buy and sell prices, and sealed products. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-yuyutei</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-java-console) to get an API key.

```java
import net.crawlora.yuyutei.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.games(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Yuyu-tei API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-yuyutei)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yuyutei-java-api-docs)
