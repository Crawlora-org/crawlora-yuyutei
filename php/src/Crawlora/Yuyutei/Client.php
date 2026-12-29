<?php

declare(strict_types=1);

namespace Crawlora\Yuyutei;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'yuyutei';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 10;
    public const OPERATION_IDS = ["yuyutei-card", "yuyutei-filters", "yuyutei-games", "yuyutei-sealed", "yuyutei-sealed-genres", "yuyutei-sealed-item", "yuyutei-sealed-search", "yuyutei-search", "yuyutei-set", "yuyutei-sets"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"yuyutei-card": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-card", "method": "GET", "params": [{"description": "Game code", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"description": "Set code, for example m07", "in": "query", "name": "set", "required": true, "type": "string"}, {"description": "Numeric card id from a search or set item, for example 10114", "in": "query", "name": "card_id", "required": true, "type": "string"}, {"default": "sell", "description": "Price list", "enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}, {"default": "normal", "description": "Card condition; damaged is sell list only", "enum": ["normal", "damaged"], "in": "query", "name": "condition", "type": "string"}], "path": "/yuyutei/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "card_id", "required": true, "type": "string"}, {"enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}, {"enum": ["normal", "damaged"], "in": "query", "name": "condition", "type": "string"}], "security": ["ApiKeyAuth"]}, "yuyutei-filters": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-filters", "method": "GET", "params": [{"description": "Game code", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"default": "sell", "description": "Price list", "enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "path": "/yuyutei/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "security": ["ApiKeyAuth"]}, "yuyutei-games": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-games", "method": "GET", "params": [], "path": "/yuyutei/games", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yuyutei-sealed": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-sealed", "method": "GET", "params": [{"description": "Game code, or supply", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}, {"description": "Genre code from sealed-genres: bag, boosterbox, boosterpack, choice, deck, deckbox, deckpack, extrabox, extrapack, set, ticket for a game; the supply codes for supply", "enum": ["bag", "boosterbox", "boosterpack", "choice", "deck", "deckbox", "deckpack", "extrabox", "extrapack", "set", "ticket", "new_all", "new_charasleeve", "new_playmat", "new_deckcase", "new_cardbox", "new_other", "yoyaku_all", "yoyaku_charasleeve", "yoyaku_playmat", "yoyaku_deckcase", "yoyaku_cardbox", "yoyaku_other", "loader", "brank", "allsleeve", "bushiall", "broall", "charasleeve", "chara_ensky", "chara_bandai", "chara_takaratomy", "charaother", "sleeve", "playmat", "playmat_bushi", "playmat_bro", "playmat_other", "deckcase_all", "deckcase_bushi", "deckcase_bro", "deckcase_other", "cardbox_all", "cardbox_bushi", "cardbox_bro", "cardbox_other", "limited_all", "omk_all", "select", "other", "new", "yoyaku", "charapro_all"], "in": "query", "name": "genre", "required": true, "type": "string"}, {"default": 1, "description": "Page number, 1 and up", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/yuyutei/sealed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}, {"enum": ["bag", "boosterbox", "boosterpack", "choice", "deck", "deckbox", "deckpack", "extrabox", "extrapack", "set", "ticket", "new_all", "new_charasleeve", "new_playmat", "new_deckcase", "new_cardbox", "new_other", "yoyaku_all", "yoyaku_charasleeve", "yoyaku_playmat", "yoyaku_deckcase", "yoyaku_cardbox", "yoyaku_other", "loader", "brank", "allsleeve", "bushiall", "broall", "charasleeve", "chara_ensky", "chara_bandai", "chara_takaratomy", "charaother", "sleeve", "playmat", "playmat_bushi", "playmat_bro", "playmat_other", "deckcase_all", "deckcase_bushi", "deckcase_bro", "deckcase_other", "cardbox_all", "cardbox_bushi", "cardbox_bro", "cardbox_other", "limited_all", "omk_all", "select", "other", "new", "yoyaku", "charapro_all"], "in": "query", "name": "genre", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yuyutei-sealed-genres": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-sealed-genres", "method": "GET", "params": [{"description": "Game code, or supply", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}], "path": "/yuyutei/sealed-genres", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yuyutei-sealed-item": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-sealed-item", "method": "GET", "params": [{"description": "Game code, or supply", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}, {"description": "Product family segment from a sealed item (pack, cset, chara, ...)", "in": "query", "name": "ver", "required": true, "type": "string"}, {"description": "Numeric product id from a sealed item, for example 11267", "in": "query", "name": "item_id", "required": true, "type": "string"}], "path": "/yuyutei/sealed-item", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}, {"in": "query", "name": "ver", "required": true, "type": "string"}, {"in": "query", "name": "item_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yuyutei-sealed-search": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-sealed-search", "method": "GET", "params": [{"description": "Keyword (Japanese text)", "in": "query", "name": "q", "type": "string"}, {"description": "Supply search genre from sealed-genres search_genres", "enum": ["loader", "allsleeve", "charapro_all", "playmat", "deckcase_all", "cardbox_all", "omk_all", "select"], "in": "query", "name": "genre", "type": "string"}, {"description": "Maker from sealed-genres makers", "enum": ["ブシロード", "ブロッコリー", "ムービック", "エンスカイ", "バンダイ", "タカラトミー", "遊々亭", "その他"], "in": "query", "name": "maker", "type": "string"}, {"description": "Only the items the site flags as special price (tokka_only)", "in": "query", "name": "sale_only", "type": "boolean"}, {"default": 1, "description": "Page number, 1 and up", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/yuyutei/sealed-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["loader", "allsleeve", "charapro_all", "playmat", "deckcase_all", "cardbox_all", "omk_all", "select"], "in": "query", "name": "genre", "type": "string"}, {"enum": ["ブシロード", "ブロッコリー", "ムービック", "エンスカイ", "バンダイ", "タカラトミー", "遊々亭", "その他"], "in": "query", "name": "maker", "type": "string"}, {"in": "query", "name": "sale_only", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yuyutei-search": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-search", "method": "GET", "params": [{"description": "Game code", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"default": "sell", "description": "Price list", "enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}, {"description": "Japanese keyword, 1-100 characters", "in": "query", "name": "q", "type": "string"}, {"collectionFormat": "multi", "description": "Set code from sets; repeat for several sets (at most 30)", "in": "query", "items": {"type": "string"}, "name": "set", "type": "array"}, {"collectionFormat": "multi", "description": "Rarity from filters; repeat for several (at most 30)", "in": "query", "items": {"type": "string"}, "name": "rarity", "type": "array"}, {"description": "Card type from filters (cannot be combined with several rarities, filter, word_type or damaged)", "in": "query", "name": "card_type", "type": "string"}, {"collectionFormat": "multi", "description": "Attribute filter field:value from filters, for example colors[]:赤 or atk_min:2000; repeat for several", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}, {"description": "What q is matched against, from filters word_types (name, text, ...)", "in": "query", "name": "word_type", "type": "string"}, {"description": "Only items in stock (sell list, normal condition)", "in": "query", "name": "in_stock", "type": "boolean"}, {"description": "Only special-price items (sell list)", "in": "query", "name": "sale_only", "type": "boolean"}, {"default": "normal", "description": "Card condition; damaged is sell list only", "enum": ["normal", "damaged"], "in": "query", "name": "condition", "type": "string"}, {"description": "Damaged only: 1 price high to low, 2 price low to high, 3 newest arrival first, 4 oldest arrival first (inside each rarity section; the arrival time is not shown, so cards that arrived together keep the site order)", "enum": [1, 2, 3, 4], "in": "query", "name": "sort", "type": "integer"}, {"description": "Damaged only: lowest price in yen", "in": "query", "maximum": 99999999, "minimum": 0, "name": "min_price", "type": "integer"}, {"description": "Damaged only: highest price in yen", "in": "query", "maximum": 99999999, "minimum": 0, "name": "max_price", "type": "integer"}], "path": "/yuyutei/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "set", "type": "array"}, {"collectionFormat": "multi", "in": "query", "name": "rarity", "type": "array"}, {"in": "query", "name": "card_type", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}, {"in": "query", "name": "word_type", "type": "string"}, {"in": "query", "name": "in_stock", "type": "boolean"}, {"in": "query", "name": "sale_only", "type": "boolean"}, {"enum": ["normal", "damaged"], "in": "query", "name": "condition", "type": "string"}, {"enum": ["1", "2", "3", "4"], "in": "query", "name": "sort", "type": "integer"}, {"in": "query", "name": "min_price", "type": "integer"}, {"in": "query", "name": "max_price", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yuyutei-set": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-set", "method": "GET", "params": [{"description": "Game code", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"description": "Set code from sets, for example m07", "in": "query", "name": "set", "required": true, "type": "string"}, {"default": "sell", "description": "Price list", "enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "path": "/yuyutei/set", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"in": "query", "name": "set", "required": true, "type": "string"}, {"enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "security": ["ApiKeyAuth"]}, "yuyutei-sets": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-sets", "method": "GET", "params": [{"description": "Game code", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"default": "sell", "description": "Price list", "enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "path": "/yuyutei/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-yuyutei-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function card(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yuyutei-card", $params, $responseType);
    }
    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yuyutei-filters", $params, $responseType);
    }
    public function games(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yuyutei-games", $params, $responseType);
    }
    public function sealed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yuyutei-sealed", $params, $responseType);
    }
    public function sealed_genres(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yuyutei-sealed-genres", $params, $responseType);
    }
    public function sealed_item(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yuyutei-sealed-item", $params, $responseType);
    }
    public function sealed_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yuyutei-sealed-search", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yuyutei-search", $params, $responseType);
    }
    public function set(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yuyutei-set", $params, $responseType);
    }
    public function sets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yuyutei-sets", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
