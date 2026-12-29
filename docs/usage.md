# Yuyu-tei API endpoint reference and client usage

This reference lists all 10 public Yuyu-tei API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/yuyutei`, `crawlora-yuyutei`, and `crawlora-yuyutei` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Yuyu-tei locally; Crawlora is independent from and not endorsed by Yuyu-tei or its owners.

The package tracks the public API contract revision `sha256:b520052a956db8cf13595bb80fe6acff36990af30bdd4251626f1fa96f7ff10d` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `yuyutei`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `card` | `card` | `yuyutei.card` | `GET /yuyutei/card` | `game` (query, required; values: `ws`, `wsr`, `chaos`, `vg`, `pm`, `re`, `hocg`, `zx`, `wx`, `lo`, `fe`, `sev`, `poc`, `ygo`, `yrd`, `dm`, `bs`, `ua`, `digi`, `opc`, `gcg`, `xs`, `n7`, `gab`, `ei`), `set` (query, required), `card_id` (query, required), `list` (query, optional; values: `sell`, `buy`), `condition` (query, optional; values: `normal`, `damaged`) | Get a Yuyu-tei card |
| `filters` | `filters` | `yuyutei.filters` | `GET /yuyutei/filters` | `game` (query, required; values: `ws`, `wsr`, `chaos`, `vg`, `pm`, `re`, `hocg`, `zx`, `wx`, `lo`, `fe`, `sev`, `poc`, `ygo`, `yrd`, `dm`, `bs`, `ua`, `digi`, `opc`, `gcg`, `xs`, `n7`, `gab`, `ei`), `list` (query, optional; values: `sell`, `buy`) | Get the Yuyu-tei search filter value space of a game |
| `games` | `games` | `yuyutei.games` | `GET /yuyutei/games` | — | List the Yuyu-tei card games |
| `sealed` | `sealed` | `yuyutei.sealed` | `GET /yuyutei/sealed` | `game` (query, required; values: `ws`, `wsr`, `chaos`, `vg`, `pm`, `re`, `hocg`, `zx`, `wx`, `lo`, `fe`, `sev`, `poc`, `ygo`, `yrd`, `dm`, `bs`, `ua`, `digi`, `opc`, `gcg`, `xs`, `n7`, `gab`, `ei`, `supply`), `genre` (query, required; values: `bag`, `boosterbox`, `boosterpack`, `choice`, `deck`, `deckbox`, `deckpack`, `extrabox`, `extrapack`, `set`, `ticket`, `new_all`, `new_charasleeve`, `new_playmat`, `new_deckcase`, `new_cardbox`, `new_other`, `yoyaku_all`, `yoyaku_charasleeve`, `yoyaku_playmat`, `yoyaku_deckcase`, `yoyaku_cardbox`, `yoyaku_other`, `loader`, `brank`, `allsleeve`, `bushiall`, `broall`, `charasleeve`, `chara_ensky`, `chara_bandai`, `chara_takaratomy`, `charaother`, `sleeve`, `playmat`, `playmat_bushi`, `playmat_bro`, `playmat_other`, `deckcase_all`, `deckcase_bushi`, `deckcase_bro`, `deckcase_other`, `cardbox_all`, `cardbox_bushi`, `cardbox_bro`, `cardbox_other`, `limited_all`, `omk_all`, `select`, `other`, `new`, `yoyaku`, `charapro_all`), `page` (query, optional) | List the products of a Yuyu-tei sealed-product or supply genre |
| `sealedGenres` | `sealed_genres` | `yuyutei.sealed_genres` | `GET /yuyutei/sealed-genres` | `game` (query, required; values: `ws`, `wsr`, `chaos`, `vg`, `pm`, `re`, `hocg`, `zx`, `wx`, `lo`, `fe`, `sev`, `poc`, `ygo`, `yrd`, `dm`, `bs`, `ua`, `digi`, `opc`, `gcg`, `xs`, `n7`, `gab`, `ei`, `supply`) | List the Yuyu-tei sealed-product genres of a game or of supply |
| `sealedItem` | `sealed_item` | `yuyutei.sealed_item` | `GET /yuyutei/sealed-item` | `game` (query, required; values: `ws`, `wsr`, `chaos`, `vg`, `pm`, `re`, `hocg`, `zx`, `wx`, `lo`, `fe`, `sev`, `poc`, `ygo`, `yrd`, `dm`, `bs`, `ua`, `digi`, `opc`, `gcg`, `xs`, `n7`, `gab`, `ei`, `supply`), `ver` (query, required), `item_id` (query, required) | Get a Yuyu-tei sealed-product or supply item |
| `sealedSearch` | `sealed_search` | `yuyutei.sealed_search` | `GET /yuyutei/sealed-search` | `q` (query, optional), `genre` (query, optional; values: `loader`, `allsleeve`, `charapro_all`, `playmat`, `deckcase_all`, `cardbox_all`, `omk_all`, `select`), `maker` (query, optional; values: `ブシロード`, `ブロッコリー`, `ムービック`, `エンスカイ`, `バンダイ`, `タカラトミー`, `遊々亭`, `その他`), `sale_only` (query, optional), `page` (query, optional) | Search the Yuyu-tei supply products |
| `search` | `search` | `yuyutei.search` | `GET /yuyutei/search` | `game` (query, required; values: `ws`, `wsr`, `chaos`, `vg`, `pm`, `re`, `hocg`, `zx`, `wx`, `lo`, `fe`, `sev`, `poc`, `ygo`, `yrd`, `dm`, `bs`, `ua`, `digi`, `opc`, `gcg`, `xs`, `n7`, `gab`, `ei`), `list` (query, optional; values: `sell`, `buy`), `q` (query, optional), `set` (query, optional), `rarity` (query, optional), `card_type` (query, optional), `filter` (query, optional), `word_type` (query, optional), `in_stock` (query, optional), `sale_only` (query, optional), `condition` (query, optional; values: `normal`, `damaged`), `sort` (query, optional; values: `1`, `2`, `3`, `4`), `min_price` (query, optional), `max_price` (query, optional) | Search Yuyu-tei card prices |
| `set` | `set` | `yuyutei.set` | `GET /yuyutei/set` | `game` (query, required; values: `ws`, `wsr`, `chaos`, `vg`, `pm`, `re`, `hocg`, `zx`, `wx`, `lo`, `fe`, `sev`, `poc`, `ygo`, `yrd`, `dm`, `bs`, `ua`, `digi`, `opc`, `gcg`, `xs`, `n7`, `gab`, `ei`), `set` (query, required), `list` (query, optional; values: `sell`, `buy`) | Get a whole Yuyu-tei set |
| `sets` | `sets` | `yuyutei.sets` | `GET /yuyutei/sets` | `game` (query, required; values: `ws`, `wsr`, `chaos`, `vg`, `pm`, `re`, `hocg`, `zx`, `wx`, `lo`, `fe`, `sev`, `poc`, `ygo`, `yrd`, `dm`, `bs`, `ua`, `digi`, `opc`, `gcg`, `xs`, `n7`, `gab`, `ei`), `list` (query, optional; values: `sell`, `buy`) | List the sets of a Yuyu-tei game |

## Client forms

- JavaScript: import `YuyuTeiClient` (also exported as `Client`) from `@crawlora-org/yuyutei`; use `new YuyuTeiClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `YuyuTeiClient` (also exported as `Client`) from `crawlora_yuyutei`; use `with YuyuTeiClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncYuyuTeiClient`, used with `async with` and `await`.
- Rust: add `crawlora-yuyutei` with Cargo; import `Client` and the generated operation parameter struct, then call `client.yuyutei.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-yuyutei/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
