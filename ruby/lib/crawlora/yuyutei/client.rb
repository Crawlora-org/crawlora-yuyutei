require "json"
require "net/http"
require "uri"

module Crawlora
  module Yuyutei
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"yuyutei-card": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-card", "method": "GET", "params": [{"description": "Game code", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"description": "Set code, for example m07", "in": "query", "name": "set", "required": true, "type": "string"}, {"description": "Numeric card id from a search or set item, for example 10114", "in": "query", "name": "card_id", "required": true, "type": "string"}, {"default": "sell", "description": "Price list", "enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}, {"default": "normal", "description": "Card condition; damaged is sell list only", "enum": ["normal", "damaged"], "in": "query", "name": "condition", "type": "string"}], "path": "/yuyutei/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "card_id", "required": true, "type": "string"}, {"enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}, {"enum": ["normal", "damaged"], "in": "query", "name": "condition", "type": "string"}], "security": ["ApiKeyAuth"]}, "yuyutei-filters": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-filters", "method": "GET", "params": [{"description": "Game code", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"default": "sell", "description": "Price list", "enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "path": "/yuyutei/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "security": ["ApiKeyAuth"]}, "yuyutei-games": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-games", "method": "GET", "params": [], "path": "/yuyutei/games", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yuyutei-sealed": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-sealed", "method": "GET", "params": [{"description": "Game code, or supply", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}, {"description": "Genre code from sealed-genres: bag, boosterbox, boosterpack, choice, deck, deckbox, deckpack, extrabox, extrapack, set, ticket for a game; the supply codes for supply", "enum": ["bag", "boosterbox", "boosterpack", "choice", "deck", "deckbox", "deckpack", "extrabox", "extrapack", "set", "ticket", "new_all", "new_charasleeve", "new_playmat", "new_deckcase", "new_cardbox", "new_other", "yoyaku_all", "yoyaku_charasleeve", "yoyaku_playmat", "yoyaku_deckcase", "yoyaku_cardbox", "yoyaku_other", "loader", "brank", "allsleeve", "bushiall", "broall", "charasleeve", "chara_ensky", "chara_bandai", "chara_takaratomy", "charaother", "sleeve", "playmat", "playmat_bushi", "playmat_bro", "playmat_other", "deckcase_all", "deckcase_bushi", "deckcase_bro", "deckcase_other", "cardbox_all", "cardbox_bushi", "cardbox_bro", "cardbox_other", "limited_all", "omk_all", "select", "other", "new", "yoyaku", "charapro_all"], "in": "query", "name": "genre", "required": true, "type": "string"}, {"default": 1, "description": "Page number, 1 and up", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/yuyutei/sealed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}, {"enum": ["bag", "boosterbox", "boosterpack", "choice", "deck", "deckbox", "deckpack", "extrabox", "extrapack", "set", "ticket", "new_all", "new_charasleeve", "new_playmat", "new_deckcase", "new_cardbox", "new_other", "yoyaku_all", "yoyaku_charasleeve", "yoyaku_playmat", "yoyaku_deckcase", "yoyaku_cardbox", "yoyaku_other", "loader", "brank", "allsleeve", "bushiall", "broall", "charasleeve", "chara_ensky", "chara_bandai", "chara_takaratomy", "charaother", "sleeve", "playmat", "playmat_bushi", "playmat_bro", "playmat_other", "deckcase_all", "deckcase_bushi", "deckcase_bro", "deckcase_other", "cardbox_all", "cardbox_bushi", "cardbox_bro", "cardbox_other", "limited_all", "omk_all", "select", "other", "new", "yoyaku", "charapro_all"], "in": "query", "name": "genre", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yuyutei-sealed-genres": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-sealed-genres", "method": "GET", "params": [{"description": "Game code, or supply", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}], "path": "/yuyutei/sealed-genres", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yuyutei-sealed-item": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-sealed-item", "method": "GET", "params": [{"description": "Game code, or supply", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}, {"description": "Product family segment from a sealed item (pack, cset, chara, ...)", "in": "query", "name": "ver", "required": true, "type": "string"}, {"description": "Numeric product id from a sealed item, for example 11267", "in": "query", "name": "item_id", "required": true, "type": "string"}], "path": "/yuyutei/sealed-item", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei", "supply"], "in": "query", "name": "game", "required": true, "type": "string"}, {"in": "query", "name": "ver", "required": true, "type": "string"}, {"in": "query", "name": "item_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yuyutei-sealed-search": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-sealed-search", "method": "GET", "params": [{"description": "Keyword (Japanese text)", "in": "query", "name": "q", "type": "string"}, {"description": "Supply search genre from sealed-genres search_genres", "enum": ["loader", "allsleeve", "charapro_all", "playmat", "deckcase_all", "cardbox_all", "omk_all", "select"], "in": "query", "name": "genre", "type": "string"}, {"description": "Maker from sealed-genres makers", "enum": ["ブシロード", "ブロッコリー", "ムービック", "エンスカイ", "バンダイ", "タカラトミー", "遊々亭", "その他"], "in": "query", "name": "maker", "type": "string"}, {"description": "Only the items the site flags as special price (tokka_only)", "in": "query", "name": "sale_only", "type": "boolean"}, {"default": 1, "description": "Page number, 1 and up", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/yuyutei/sealed-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["loader", "allsleeve", "charapro_all", "playmat", "deckcase_all", "cardbox_all", "omk_all", "select"], "in": "query", "name": "genre", "type": "string"}, {"enum": ["ブシロード", "ブロッコリー", "ムービック", "エンスカイ", "バンダイ", "タカラトミー", "遊々亭", "その他"], "in": "query", "name": "maker", "type": "string"}, {"in": "query", "name": "sale_only", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yuyutei-search": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-search", "method": "GET", "params": [{"description": "Game code", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"default": "sell", "description": "Price list", "enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}, {"description": "Japanese keyword, 1-100 characters", "in": "query", "name": "q", "type": "string"}, {"collectionFormat": "multi", "description": "Set code from sets; repeat for several sets (at most 30)", "in": "query", "items": {"type": "string"}, "name": "set", "type": "array"}, {"collectionFormat": "multi", "description": "Rarity from filters; repeat for several (at most 30)", "in": "query", "items": {"type": "string"}, "name": "rarity", "type": "array"}, {"description": "Card type from filters (cannot be combined with several rarities, filter, word_type or damaged)", "in": "query", "name": "card_type", "type": "string"}, {"collectionFormat": "multi", "description": "Attribute filter field:value from filters, for example colors[]:赤 or atk_min:2000; repeat for several", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array"}, {"description": "What q is matched against, from filters word_types (name, text, ...)", "in": "query", "name": "word_type", "type": "string"}, {"description": "Only items in stock (sell list, normal condition)", "in": "query", "name": "in_stock", "type": "boolean"}, {"description": "Only special-price items (sell list)", "in": "query", "name": "sale_only", "type": "boolean"}, {"default": "normal", "description": "Card condition; damaged is sell list only", "enum": ["normal", "damaged"], "in": "query", "name": "condition", "type": "string"}, {"description": "Damaged only: 1 price high to low, 2 price low to high, 3 newest arrival first, 4 oldest arrival first (inside each rarity section; the arrival time is not shown, so cards that arrived together keep the site order)", "enum": [1, 2, 3, 4], "in": "query", "name": "sort", "type": "integer"}, {"description": "Damaged only: lowest price in yen", "in": "query", "maximum": 99999999, "minimum": 0, "name": "min_price", "type": "integer"}, {"description": "Damaged only: highest price in yen", "in": "query", "maximum": 99999999, "minimum": 0, "name": "max_price", "type": "integer"}], "path": "/yuyutei/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "set", "type": "array"}, {"collectionFormat": "multi", "in": "query", "name": "rarity", "type": "array"}, {"in": "query", "name": "card_type", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}, {"in": "query", "name": "word_type", "type": "string"}, {"in": "query", "name": "in_stock", "type": "boolean"}, {"in": "query", "name": "sale_only", "type": "boolean"}, {"enum": ["normal", "damaged"], "in": "query", "name": "condition", "type": "string"}, {"enum": ["1", "2", "3", "4"], "in": "query", "name": "sort", "type": "integer"}, {"in": "query", "name": "min_price", "type": "integer"}, {"in": "query", "name": "max_price", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yuyutei-set": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-set", "method": "GET", "params": [{"description": "Game code", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"description": "Set code from sets, for example m07", "in": "query", "name": "set", "required": true, "type": "string"}, {"default": "sell", "description": "Price list", "enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "path": "/yuyutei/set", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"in": "query", "name": "set", "required": true, "type": "string"}, {"enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "security": ["ApiKeyAuth"]}, "yuyutei-sets": {"bodyParam": null, "bodyRequired": false, "id": "yuyutei-sets", "method": "GET", "params": [{"description": "Game code", "enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"default": "sell", "description": "Price list", "enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "path": "/yuyutei/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ws", "wsr", "chaos", "vg", "pm", "re", "hocg", "zx", "wx", "lo", "fe", "sev", "poc", "ygo", "yrd", "dm", "bs", "ua", "digi", "opc", "gcg", "xs", "n7", "gab", "ei"], "in": "query", "name": "game", "required": true, "type": "string"}, {"enum": ["sell", "buy"], "in": "query", "name": "list", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["yuyutei-card", "yuyutei-filters", "yuyutei-games", "yuyutei-sealed", "yuyutei-sealed-genres", "yuyutei-sealed-item", "yuyutei-sealed-search", "yuyutei-search", "yuyutei-set", "yuyutei-sets"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-yuyutei-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('card') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yuyutei-card', params, response_type: response_type)
      end
      define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yuyutei-filters', params, response_type: response_type)
      end
      define_method('games') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yuyutei-games', params, response_type: response_type)
      end
      define_method('sealed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yuyutei-sealed', params, response_type: response_type)
      end
      define_method('sealed_genres') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yuyutei-sealed-genres', params, response_type: response_type)
      end
      define_method('sealed_item') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yuyutei-sealed-item', params, response_type: response_type)
      end
      define_method('sealed_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yuyutei-sealed-search', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yuyutei-search', params, response_type: response_type)
      end
      define_method('set') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yuyutei-set', params, response_type: response_type)
      end
      define_method('sets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yuyutei-sets', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
