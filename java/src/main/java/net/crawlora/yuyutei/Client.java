package net.crawlora.yuyutei;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Yuyu-tei endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 10;
    public static final List<String> OPERATION_IDS = List.of(
            "yuyutei-card",
            "yuyutei-filters",
            "yuyutei-games",
            "yuyutei-sealed",
            "yuyutei-sealed-genres",
            "yuyutei-sealed-item",
            "yuyutei-sealed-search",
            "yuyutei-search",
            "yuyutei-set",
            "yuyutei-sets"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("yuyutei-card", new Operation("yuyutei-card", "GET", "/yuyutei/card", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of("ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"), "csv")), Map.entry("set", new Param("set", "query", true, "string", List.of(), "csv")), Map.entry("card_id", new Param("card_id", "query", true, "string", List.of(), "csv")), Map.entry("list", new Param("list", "query", false, "string", List.of("sell", "buy"), "csv")), Map.entry("condition", new Param("condition", "query", false, "string", List.of("normal", "damaged"), "csv"))), List.of("application/json")));
        operations.put("yuyutei-filters", new Operation("yuyutei-filters", "GET", "/yuyutei/filters", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of("ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"), "csv")), Map.entry("list", new Param("list", "query", false, "string", List.of("sell", "buy"), "csv"))), List.of("application/json")));
        operations.put("yuyutei-games", new Operation("yuyutei-games", "GET", "/yuyutei/games", Map.of(), List.of("application/json")));
        operations.put("yuyutei-sealed", new Operation("yuyutei-sealed", "GET", "/yuyutei/sealed", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of("ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"), "csv")), Map.entry("genre", new Param("genre", "query", true, "string", List.of("bag", "boosterbox", "boosterpack", "choice", "deck", "deckbox", "deckpack", "extrabox", "extrapack", "set", "ticket", "new_all", "new_charasleeve", "new_playmat", "new_deckcase", "new_cardbox", "new_other", "yoyaku_all", "yoyaku_charasleeve", "yoyaku_playmat", "yoyaku_deckcase", "yoyaku_cardbox", "yoyaku_other", "loader", "brank", "allsleeve", "bushiall", "broall", "charasleeve", "chara_ensky", "chara_bandai", "chara_takaratomy", "charaother", "sleeve", "playmat", "playmat_bushi", "playmat_bro", "playmat_other", "deckcase_all", "deckcase_bushi", "deckcase_bro", "deckcase_other", "cardbox_all", "cardbox_bushi", "cardbox_bro", "cardbox_other", "limited_all", "omk_all", "select", "other", "new", "yoyaku", "charapro_all"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yuyutei-sealed-genres", new Operation("yuyutei-sealed-genres", "GET", "/yuyutei/sealed-genres", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of("ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"), "csv"))), List.of("application/json")));
        operations.put("yuyutei-sealed-item", new Operation("yuyutei-sealed-item", "GET", "/yuyutei/sealed-item", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of("ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"), "csv")), Map.entry("ver", new Param("ver", "query", true, "string", List.of(), "csv")), Map.entry("item_id", new Param("item_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yuyutei-sealed-search", new Operation("yuyutei-sealed-search", "GET", "/yuyutei/sealed-search", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("genre", new Param("genre", "query", false, "string", List.of("loader", "allsleeve", "charapro_all", "playmat", "deckcase_all", "cardbox_all", "omk_all", "select"), "csv")), Map.entry("maker", new Param("maker", "query", false, "string", List.of("ブシロード", "ブロッコリー", "ムービック", "エンスカイ", "バンダイ", "タカラトミー", "遊々亭", "その他"), "csv")), Map.entry("sale_only", new Param("sale_only", "query", false, "boolean", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yuyutei-search", new Operation("yuyutei-search", "GET", "/yuyutei/search", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of("ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"), "csv")), Map.entry("list", new Param("list", "query", false, "string", List.of("sell", "buy"), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("set", new Param("set", "query", false, "array", List.of(), "multi")), Map.entry("rarity", new Param("rarity", "query", false, "array", List.of(), "multi")), Map.entry("card_type", new Param("card_type", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "array", List.of(), "multi")), Map.entry("word_type", new Param("word_type", "query", false, "string", List.of(), "csv")), Map.entry("in_stock", new Param("in_stock", "query", false, "boolean", List.of(), "csv")), Map.entry("sale_only", new Param("sale_only", "query", false, "boolean", List.of(), "csv")), Map.entry("condition", new Param("condition", "query", false, "string", List.of("normal", "damaged"), "csv")), Map.entry("sort", new Param("sort", "query", false, "integer", List.of("1", "2", "3", "4"), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "integer", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yuyutei-set", new Operation("yuyutei-set", "GET", "/yuyutei/set", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of("ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"), "csv")), Map.entry("set", new Param("set", "query", true, "string", List.of(), "csv")), Map.entry("list", new Param("list", "query", false, "string", List.of("sell", "buy"), "csv"))), List.of("application/json")));
        operations.put("yuyutei-sets", new Operation("yuyutei-sets", "GET", "/yuyutei/sets", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of("ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"), "csv")), Map.entry("list", new Param("list", "query", false, "string", List.of("sell", "buy"), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Yuyu-tei operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object card(Map<String, ?> params) { return request("yuyutei-card", params); }
    public Object filters(Map<String, ?> params) { return request("yuyutei-filters", params); }
    public Object games(Map<String, ?> params) { return request("yuyutei-games", params); }
    public Object sealed_(Map<String, ?> params) { return request("yuyutei-sealed", params); }
    public Object sealedGenres(Map<String, ?> params) { return request("yuyutei-sealed-genres", params); }
    public Object sealedItem(Map<String, ?> params) { return request("yuyutei-sealed-item", params); }
    public Object sealedSearch(Map<String, ?> params) { return request("yuyutei-sealed-search", params); }
    public Object search(Map<String, ?> params) { return request("yuyutei-search", params); }
    public Object set(Map<String, ?> params) { return request("yuyutei-set", params); }
    public Object sets(Map<String, ?> params) { return request("yuyutei-sets", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
