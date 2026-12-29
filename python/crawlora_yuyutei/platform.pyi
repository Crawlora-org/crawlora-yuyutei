from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelYuyuteiSetsResponseDoc = TypedDict('ModelYuyuteiSetsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYuyuteiSetsResult],
    'msg': NotRequired[str],
}, total=False)

ModelYuyuteiSetsResult = TypedDict('ModelYuyuteiSetsResult', {
    'count': NotRequired[int],
    'game': NotRequired[str],
    'list': NotRequired[str],
    'sets': NotRequired[list[ModelYuyuteiSetOption]],
}, total=False)

ModelYuyuteiSetOption = TypedDict('ModelYuyuteiSetOption', {
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelYuyuteiSetResponseDoc = TypedDict('ModelYuyuteiSetResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYuyuteiSetResult],
    'msg': NotRequired[str],
}, total=False)

ModelYuyuteiSetResult = TypedDict('ModelYuyuteiSetResult', {
    'count': NotRequired[int],
    'game': NotRequired[str],
    'items': NotRequired[list[ModelYuyuteiCard]],
    'list': NotRequired[str],
    'name': NotRequired[str],
    'set': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYuyuteiCard = TypedDict('ModelYuyuteiCard', {
    'buy_limit': NotRequired[int],
    'card_id': NotRequired[str],
    'collector_number': NotRequired[str],
    'condition': NotRequired[str],
    'game': NotRequired[str],
    'image_url': NotRequired[str],
    'in_stock': NotRequired[bool],
    'list': NotRequired[str],
    'name': NotRequired[str],
    'on_sale': NotRequired[bool],
    'order_limit': NotRequired[int],
    'previous_price_jpy': NotRequired[int],
    'price_change': NotRequired[str],
    'price_jpy': NotRequired[int],
    'rarity': NotRequired[str],
    'set': NotRequired[str],
    'stock': NotRequired[int],
    'stock_plentiful': NotRequired[bool],
    'url': NotRequired[str],
}, total=False)

ModelYuyuteiSearchResponseDoc = TypedDict('ModelYuyuteiSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYuyuteiSearchResult],
    'msg': NotRequired[str],
}, total=False)

ModelYuyuteiSearchResult = TypedDict('ModelYuyuteiSearchResult', {
    'condition': NotRequired[str],
    'count': NotRequired[int],
    'game': NotRequired[str],
    'items': NotRequired[list[ModelYuyuteiCard]],
    'list': NotRequired[str],
    'query': NotRequired[ModelYuyuteiSearchQuery],
    'truncated': NotRequired[bool],
}, total=False)

ModelYuyuteiSearchQuery = TypedDict('ModelYuyuteiSearchQuery', {
    'card_type': NotRequired[str],
    'filters': NotRequired[list[str]],
    'in_stock': NotRequired[bool],
    'max_price': NotRequired[int],
    'min_price': NotRequired[int],
    'q': NotRequired[str],
    'rarities': NotRequired[list[str]],
    'sale_only': NotRequired[bool],
    'sets': NotRequired[list[str]],
    'sort': NotRequired[int],
    'word_type': NotRequired[str],
}, total=False)

ModelYuyuteiSealedListResponseDoc = TypedDict('ModelYuyuteiSealedListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYuyuteiSealedListResult],
    'msg': NotRequired[str],
}, total=False)

ModelYuyuteiSealedListResult = TypedDict('ModelYuyuteiSealedListResult', {
    'count': NotRequired[int],
    'game': NotRequired[str],
    'genre': NotRequired[str],
    'has_next': NotRequired[bool],
    'items': NotRequired[list[ModelYuyuteiSealedItem]],
    'next_page': NotRequired[int],
    'page': NotRequired[int],
    'query': NotRequired[ModelYuyuteiSealedSearchQuery],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYuyuteiSealedSearchQuery = TypedDict('ModelYuyuteiSealedSearchQuery', {
    'genre': NotRequired[str],
    'maker': NotRequired[str],
    'q': NotRequired[str],
    'sale_only': NotRequired[bool],
}, total=False)

ModelYuyuteiSealedItem = TypedDict('ModelYuyuteiSealedItem', {
    'game': NotRequired[str],
    'image_url': NotRequired[str],
    'in_stock': NotRequired[bool],
    'item_id': NotRequired[str],
    'label': NotRequired[str],
    'name': NotRequired[str],
    'on_sale': NotRequired[bool],
    'order_limit': NotRequired[int],
    'previous_price_jpy': NotRequired[int],
    'price_jpy': NotRequired[int],
    'purchase_limit': NotRequired[int],
    'release_date': NotRequired[str],
    'release_date_text': NotRequired[str],
    'stock': NotRequired[int],
    'stock_plentiful': NotRequired[bool],
    'url': NotRequired[str],
    'ver': NotRequired[str],
}, total=False)

ModelYuyuteiSealedItemResponseDoc = TypedDict('ModelYuyuteiSealedItemResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYuyuteiSealedItemDetail],
    'msg': NotRequired[str],
}, total=False)

ModelYuyuteiSealedItemDetail = TypedDict('ModelYuyuteiSealedItemDetail', {
    'availability': NotRequired[str],
    'game': NotRequired[str],
    'image_url': NotRequired[str],
    'in_stock': NotRequired[bool],
    'item_id': NotRequired[str],
    'label': NotRequired[str],
    'maker': NotRequired[str],
    'name': NotRequired[str],
    'next_item': NotRequired[ModelYuyuteiItemLink],
    'notice': NotRequired[str],
    'on_sale': NotRequired[bool],
    'order_limit': NotRequired[int],
    'previous_item': NotRequired[ModelYuyuteiItemLink],
    'previous_price_jpy': NotRequired[int],
    'price_jpy': NotRequired[int],
    'product_code': NotRequired[str],
    'purchase_limit': NotRequired[int],
    'purchase_limit_text': NotRequired[str],
    'release_date': NotRequired[str],
    'release_date_text': NotRequired[str],
    'sections': NotRequired[list[ModelYuyuteiDetailSection]],
    'series': NotRequired[str],
    'spec': NotRequired[list[ModelYuyuteiSpecEntry]],
    'stock': NotRequired[int],
    'stock_plentiful': NotRequired[bool],
    'terms': NotRequired[list[ModelYuyuteiSpecEntry]],
    'url': NotRequired[str],
    'ver': NotRequired[str],
}, total=False)

ModelYuyuteiSpecEntry = TypedDict('ModelYuyuteiSpecEntry', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelYuyuteiDetailSection = TypedDict('ModelYuyuteiDetailSection', {
    'links': NotRequired[list[ModelYuyuteiDetailLink]],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelYuyuteiDetailLink = TypedDict('ModelYuyuteiDetailLink', {
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYuyuteiItemLink = TypedDict('ModelYuyuteiItemLink', {
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYuyuteiSealedGenresResponseDoc = TypedDict('ModelYuyuteiSealedGenresResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYuyuteiSealedGenresResult],
    'msg': NotRequired[str],
}, total=False)

ModelYuyuteiSealedGenresResult = TypedDict('ModelYuyuteiSealedGenresResult', {
    'count': NotRequired[int],
    'game': NotRequired[str],
    'genres': NotRequired[list[ModelYuyuteiSealedGenre]],
    'makers': NotRequired[list[ModelYuyuteiFilterOption]],
    'name': NotRequired[str],
    'search_genres': NotRequired[list[ModelYuyuteiFilterOption]],
}, total=False)

ModelYuyuteiFilterOption = TypedDict('ModelYuyuteiFilterOption', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelYuyuteiSealedGenre = TypedDict('ModelYuyuteiSealedGenre', {
    'code': NotRequired[str],
    'group': NotRequired[str],
    'label': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYuyuteiGamesResponseDoc = TypedDict('ModelYuyuteiGamesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYuyuteiGamesResult],
    'msg': NotRequired[str],
}, total=False)

ModelYuyuteiGamesResult = TypedDict('ModelYuyuteiGamesResult', {
    'count': NotRequired[int],
    'games': NotRequired[list[ModelYuyuteiGame]],
}, total=False)

ModelYuyuteiGame = TypedDict('ModelYuyuteiGame', {
    'code': NotRequired[str],
    'lists': NotRequired[list[str]],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYuyuteiFiltersResponseDoc = TypedDict('ModelYuyuteiFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYuyuteiFiltersResult],
    'msg': NotRequired[str],
}, total=False)

ModelYuyuteiFiltersResult = TypedDict('ModelYuyuteiFiltersResult', {
    'attributes': NotRequired[list[ModelYuyuteiFilterGroup]],
    'card_types': NotRequired[list[ModelYuyuteiFilterOption]],
    'damaged': NotRequired[ModelYuyuteiDamagedFilters],
    'fields': NotRequired[list[ModelYuyuteiFilterField]],
    'game': NotRequired[str],
    'list': NotRequired[str],
    'rarities': NotRequired[list[ModelYuyuteiFilterOption]],
    'title': NotRequired[str],
    'word_types': NotRequired[list[ModelYuyuteiFilterOption]],
}, total=False)

ModelYuyuteiFilterField = TypedDict('ModelYuyuteiFilterField', {
    'field': NotRequired[str],
    'kind': NotRequired[str],
    'values': NotRequired[list[ModelYuyuteiFilterOption]],
}, total=False)

ModelYuyuteiDamagedFilters = TypedDict('ModelYuyuteiDamagedFilters', {
    'price_filter': NotRequired[bool],
    'sorts': NotRequired[list[ModelYuyuteiFilterOption]],
}, total=False)

ModelYuyuteiFilterGroup = TypedDict('ModelYuyuteiFilterGroup', {
    'field': NotRequired[str],
    'title': NotRequired[str],
    'values': NotRequired[list[ModelYuyuteiFilterOption]],
}, total=False)

ModelYuyuteiCardResponseDoc = TypedDict('ModelYuyuteiCardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYuyuteiCardDetail],
    'msg': NotRequired[str],
}, total=False)

ModelYuyuteiCardDetail = TypedDict('ModelYuyuteiCardDetail', {
    'availability': NotRequired[str],
    'buy_limit': NotRequired[int],
    'card_id': NotRequired[str],
    'collector_number': NotRequired[str],
    'condition': NotRequired[str],
    'game': NotRequired[str],
    'image_url': NotRequired[str],
    'in_stock': NotRequired[bool],
    'list': NotRequired[str],
    'name': NotRequired[str],
    'next_card': NotRequired[ModelYuyuteiCardLink],
    'on_sale': NotRequired[bool],
    'order_limit': NotRequired[int],
    'previous_card': NotRequired[ModelYuyuteiCardLink],
    'previous_price_jpy': NotRequired[int],
    'price_change': NotRequired[str],
    'price_jpy': NotRequired[int],
    'rarity': NotRequired[str],
    'reading': NotRequired[str],
    'related': NotRequired[list[ModelYuyuteiRelatedGroup]],
    'set': NotRequired[str],
    'set_name': NotRequired[str],
    'set_url': NotRequired[str],
    'spec': NotRequired[list[ModelYuyuteiSpecEntry]],
    'stock': NotRequired[int],
    'stock_plentiful': NotRequired[bool],
    'url': NotRequired[str],
}, total=False)

ModelYuyuteiRelatedGroup = TypedDict('ModelYuyuteiRelatedGroup', {
    'cards': NotRequired[list[ModelYuyuteiRelatedCard]],
    'title': NotRequired[str],
}, total=False)

ModelYuyuteiRelatedCard = TypedDict('ModelYuyuteiRelatedCard', {
    'card_id': NotRequired[str],
    'game': NotRequired[str],
    'image_url': NotRequired[str],
    'label': NotRequired[str],
    'list': NotRequired[str],
    'name': NotRequired[str],
    'price_jpy': NotRequired[int],
    'set': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYuyuteiCardLink = TypedDict('ModelYuyuteiCardLink', {
    'card_id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

YuyuteiCardResponse = ModelYuyuteiCardResponseDoc
YuyuteiCardParams = TypedDict('YuyuteiCardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'set': Required[str],
    'card_id': Required[str],
    'list': NotRequired[Literal['sell', 'buy']],
    'condition': NotRequired[Literal['normal', 'damaged']],
}, total=False)

YuyuteiFiltersResponse = ModelYuyuteiFiltersResponseDoc
YuyuteiFiltersParams = TypedDict('YuyuteiFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)

YuyuteiGamesResponse = ModelYuyuteiGamesResponseDoc
YuyuteiGamesParams = TypedDict('YuyuteiGamesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YuyuteiSealedResponse = ModelYuyuteiSealedListResponseDoc
YuyuteiSealedParams = TypedDict('YuyuteiSealedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
    'genre': Required[Literal['bag', 'boosterbox', 'boosterpack', 'choice', 'deck', 'deckbox', 'deckpack', 'extrabox', 'extrapack', 'set', 'ticket', 'new_all', 'new_charasleeve', 'new_playmat', 'new_deckcase', 'new_cardbox', 'new_other', 'yoyaku_all', 'yoyaku_charasleeve', 'yoyaku_playmat', 'yoyaku_deckcase', 'yoyaku_cardbox', 'yoyaku_other', 'loader', 'brank', 'allsleeve', 'bushiall', 'broall', 'charasleeve', 'chara_ensky', 'chara_bandai', 'chara_takaratomy', 'charaother', 'sleeve', 'playmat', 'playmat_bushi', 'playmat_bro', 'playmat_other', 'deckcase_all', 'deckcase_bushi', 'deckcase_bro', 'deckcase_other', 'cardbox_all', 'cardbox_bushi', 'cardbox_bro', 'cardbox_other', 'limited_all', 'omk_all', 'select', 'other', 'new', 'yoyaku', 'charapro_all']],
    'page': NotRequired[int],
}, total=False)

YuyuteiSealedGenresResponse = ModelYuyuteiSealedGenresResponseDoc
YuyuteiSealedGenresParams = TypedDict('YuyuteiSealedGenresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
}, total=False)

YuyuteiSealedItemResponse = ModelYuyuteiSealedItemResponseDoc
YuyuteiSealedItemParams = TypedDict('YuyuteiSealedItemParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
    'ver': Required[str],
    'item_id': Required[str],
}, total=False)

YuyuteiSealedSearchResponse = ModelYuyuteiSealedListResponseDoc
YuyuteiSealedSearchParams = TypedDict('YuyuteiSealedSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'genre': NotRequired[Literal['loader', 'allsleeve', 'charapro_all', 'playmat', 'deckcase_all', 'cardbox_all', 'omk_all', 'select']],
    'maker': NotRequired[Literal['ブシロード', 'ブロッコリー', 'ムービック', 'エンスカイ', 'バンダイ', 'タカラトミー', '遊々亭', 'その他']],
    'sale_only': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

YuyuteiSearchResponse = ModelYuyuteiSearchResponseDoc
YuyuteiSearchParams = TypedDict('YuyuteiSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
    'q': NotRequired[str],
    'set': NotRequired[list[str]],
    'rarity': NotRequired[list[str]],
    'card_type': NotRequired[str],
    'filter': NotRequired[list[str]],
    'word_type': NotRequired[str],
    'in_stock': NotRequired[bool],
    'sale_only': NotRequired[bool],
    'condition': NotRequired[Literal['normal', 'damaged']],
    'sort': NotRequired[Literal[1, 2, 3, 4]],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
}, total=False)

YuyuteiSetResponse = ModelYuyuteiSetResponseDoc
YuyuteiSetParams = TypedDict('YuyuteiSetParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'set': Required[str],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)

YuyuteiSetsResponse = ModelYuyuteiSetsResponseDoc
YuyuteiSetsParams = TypedDict('YuyuteiSetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)

class YuyuteiGroup:
    @overload
    def card(self, **params: Unpack[YuyuteiCardStreamParams]) -> BinaryIO: ...
    @overload
    def card(self, **params: Unpack[YuyuteiCardTextResponseParams]) -> str: ...
    @overload
    def card(self, **params: Unpack[YuyuteiCardDefaultParams]) -> YuyuteiCardResponse: ...
    @overload
    def filters(self, **params: Unpack[YuyuteiFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[YuyuteiFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[YuyuteiFiltersDefaultParams]) -> YuyuteiFiltersResponse: ...
    @overload
    def games(self, **params: Unpack[YuyuteiGamesStreamParams]) -> BinaryIO: ...
    @overload
    def games(self, **params: Unpack[YuyuteiGamesTextResponseParams]) -> str: ...
    @overload
    def games(self, **params: Unpack[YuyuteiGamesDefaultParams]) -> YuyuteiGamesResponse: ...
    @overload
    def sealed(self, **params: Unpack[YuyuteiSealedStreamParams]) -> BinaryIO: ...
    @overload
    def sealed(self, **params: Unpack[YuyuteiSealedTextResponseParams]) -> str: ...
    @overload
    def sealed(self, **params: Unpack[YuyuteiSealedDefaultParams]) -> YuyuteiSealedResponse: ...
    @overload
    def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresStreamParams]) -> BinaryIO: ...
    @overload
    def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresTextResponseParams]) -> str: ...
    @overload
    def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresDefaultParams]) -> YuyuteiSealedGenresResponse: ...
    @overload
    def sealed_item(self, **params: Unpack[YuyuteiSealedItemStreamParams]) -> BinaryIO: ...
    @overload
    def sealed_item(self, **params: Unpack[YuyuteiSealedItemTextResponseParams]) -> str: ...
    @overload
    def sealed_item(self, **params: Unpack[YuyuteiSealedItemDefaultParams]) -> YuyuteiSealedItemResponse: ...
    @overload
    def sealed_search(self, **params: Unpack[YuyuteiSealedSearchStreamParams]) -> BinaryIO: ...
    @overload
    def sealed_search(self, **params: Unpack[YuyuteiSealedSearchTextResponseParams]) -> str: ...
    @overload
    def sealed_search(self, **params: Unpack[YuyuteiSealedSearchDefaultParams]) -> YuyuteiSealedSearchResponse: ...
    @overload
    def search(self, **params: Unpack[YuyuteiSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[YuyuteiSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[YuyuteiSearchDefaultParams]) -> YuyuteiSearchResponse: ...
    @overload
    def set(self, **params: Unpack[YuyuteiSetStreamParams]) -> BinaryIO: ...
    @overload
    def set(self, **params: Unpack[YuyuteiSetTextResponseParams]) -> str: ...
    @overload
    def set(self, **params: Unpack[YuyuteiSetDefaultParams]) -> YuyuteiSetResponse: ...
    @overload
    def sets(self, **params: Unpack[YuyuteiSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[YuyuteiSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[YuyuteiSetsDefaultParams]) -> YuyuteiSetsResponse: ...

OperationId = Literal[
    'yuyutei-card',
    'yuyutei-filters',
    'yuyutei-games',
    'yuyutei-sealed',
    'yuyutei-sealed-genres',
    'yuyutei-sealed-item',
    'yuyutei-sealed-search',
    'yuyutei-search',
    'yuyutei-set',
    'yuyutei-sets',
]

class CrawloraClient:
    yuyutei: YuyuteiGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yuyutei-card'],
        params: YuyuteiCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiCardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yuyutei-filters'],
        params: YuyuteiFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yuyutei-games'],
        params: YuyuteiGamesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiGamesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yuyutei-sealed'],
        params: YuyuteiSealedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSealedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yuyutei-sealed-genres'],
        params: YuyuteiSealedGenresParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSealedGenresResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yuyutei-sealed-item'],
        params: YuyuteiSealedItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSealedItemResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yuyutei-sealed-search'],
        params: YuyuteiSealedSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSealedSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yuyutei-search'],
        params: YuyuteiSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yuyutei-set'],
        params: YuyuteiSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSetResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yuyutei-sets'],
        params: YuyuteiSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['yuyutei-card'],
        params: YuyuteiCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiCardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yuyutei-filters'],
        params: YuyuteiFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yuyutei-games'],
        params: YuyuteiGamesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiGamesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yuyutei-sealed'],
        params: YuyuteiSealedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSealedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yuyutei-sealed-genres'],
        params: YuyuteiSealedGenresParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSealedGenresResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yuyutei-sealed-item'],
        params: YuyuteiSealedItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSealedItemResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yuyutei-sealed-search'],
        params: YuyuteiSealedSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSealedSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yuyutei-search'],
        params: YuyuteiSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yuyutei-set'],
        params: YuyuteiSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSetResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yuyutei-sets'],
        params: YuyuteiSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YuyuteiSetsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class YuyuTeiClient(CrawloraClient):
    def __enter__(self) -> YuyuTeiClient: ...
    @overload
    def card(self, **params: Unpack[YuyuteiCardStreamParams]) -> BinaryIO: ...
    @overload
    def card(self, **params: Unpack[YuyuteiCardTextResponseParams]) -> str: ...
    @overload
    def card(self, **params: Unpack[YuyuteiCardDefaultParams]) -> YuyuteiCardResponse: ...
    @overload
    def filters(self, **params: Unpack[YuyuteiFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[YuyuteiFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[YuyuteiFiltersDefaultParams]) -> YuyuteiFiltersResponse: ...
    @overload
    def games(self, **params: Unpack[YuyuteiGamesStreamParams]) -> BinaryIO: ...
    @overload
    def games(self, **params: Unpack[YuyuteiGamesTextResponseParams]) -> str: ...
    @overload
    def games(self, **params: Unpack[YuyuteiGamesDefaultParams]) -> YuyuteiGamesResponse: ...
    @overload
    def sealed(self, **params: Unpack[YuyuteiSealedStreamParams]) -> BinaryIO: ...
    @overload
    def sealed(self, **params: Unpack[YuyuteiSealedTextResponseParams]) -> str: ...
    @overload
    def sealed(self, **params: Unpack[YuyuteiSealedDefaultParams]) -> YuyuteiSealedResponse: ...
    @overload
    def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresStreamParams]) -> BinaryIO: ...
    @overload
    def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresTextResponseParams]) -> str: ...
    @overload
    def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresDefaultParams]) -> YuyuteiSealedGenresResponse: ...
    @overload
    def sealed_item(self, **params: Unpack[YuyuteiSealedItemStreamParams]) -> BinaryIO: ...
    @overload
    def sealed_item(self, **params: Unpack[YuyuteiSealedItemTextResponseParams]) -> str: ...
    @overload
    def sealed_item(self, **params: Unpack[YuyuteiSealedItemDefaultParams]) -> YuyuteiSealedItemResponse: ...
    @overload
    def sealed_search(self, **params: Unpack[YuyuteiSealedSearchStreamParams]) -> BinaryIO: ...
    @overload
    def sealed_search(self, **params: Unpack[YuyuteiSealedSearchTextResponseParams]) -> str: ...
    @overload
    def sealed_search(self, **params: Unpack[YuyuteiSealedSearchDefaultParams]) -> YuyuteiSealedSearchResponse: ...
    @overload
    def search(self, **params: Unpack[YuyuteiSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[YuyuteiSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[YuyuteiSearchDefaultParams]) -> YuyuteiSearchResponse: ...
    @overload
    def set(self, **params: Unpack[YuyuteiSetStreamParams]) -> BinaryIO: ...
    @overload
    def set(self, **params: Unpack[YuyuteiSetTextResponseParams]) -> str: ...
    @overload
    def set(self, **params: Unpack[YuyuteiSetDefaultParams]) -> YuyuteiSetResponse: ...
    @overload
    def sets(self, **params: Unpack[YuyuteiSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[YuyuteiSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[YuyuteiSetsDefaultParams]) -> YuyuteiSetsResponse: ...

class AsyncYuyuTeiClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncYuyuTeiClient: ...
    yuyutei: _AsyncYuyuteiGroup
    @overload
    async def card(self, **params: Unpack[YuyuteiCardStreamParams]) -> BinaryIO: ...
    @overload
    async def card(self, **params: Unpack[YuyuteiCardTextResponseParams]) -> str: ...
    @overload
    async def card(self, **params: Unpack[YuyuteiCardDefaultParams]) -> YuyuteiCardResponse: ...
    @overload
    async def filters(self, **params: Unpack[YuyuteiFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[YuyuteiFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[YuyuteiFiltersDefaultParams]) -> YuyuteiFiltersResponse: ...
    @overload
    async def games(self, **params: Unpack[YuyuteiGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def games(self, **params: Unpack[YuyuteiGamesTextResponseParams]) -> str: ...
    @overload
    async def games(self, **params: Unpack[YuyuteiGamesDefaultParams]) -> YuyuteiGamesResponse: ...
    @overload
    async def sealed(self, **params: Unpack[YuyuteiSealedStreamParams]) -> BinaryIO: ...
    @overload
    async def sealed(self, **params: Unpack[YuyuteiSealedTextResponseParams]) -> str: ...
    @overload
    async def sealed(self, **params: Unpack[YuyuteiSealedDefaultParams]) -> YuyuteiSealedResponse: ...
    @overload
    async def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresStreamParams]) -> BinaryIO: ...
    @overload
    async def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresTextResponseParams]) -> str: ...
    @overload
    async def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresDefaultParams]) -> YuyuteiSealedGenresResponse: ...
    @overload
    async def sealed_item(self, **params: Unpack[YuyuteiSealedItemStreamParams]) -> BinaryIO: ...
    @overload
    async def sealed_item(self, **params: Unpack[YuyuteiSealedItemTextResponseParams]) -> str: ...
    @overload
    async def sealed_item(self, **params: Unpack[YuyuteiSealedItemDefaultParams]) -> YuyuteiSealedItemResponse: ...
    @overload
    async def sealed_search(self, **params: Unpack[YuyuteiSealedSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def sealed_search(self, **params: Unpack[YuyuteiSealedSearchTextResponseParams]) -> str: ...
    @overload
    async def sealed_search(self, **params: Unpack[YuyuteiSealedSearchDefaultParams]) -> YuyuteiSealedSearchResponse: ...
    @overload
    async def search(self, **params: Unpack[YuyuteiSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[YuyuteiSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[YuyuteiSearchDefaultParams]) -> YuyuteiSearchResponse: ...
    @overload
    async def set(self, **params: Unpack[YuyuteiSetStreamParams]) -> BinaryIO: ...
    @overload
    async def set(self, **params: Unpack[YuyuteiSetTextResponseParams]) -> str: ...
    @overload
    async def set(self, **params: Unpack[YuyuteiSetDefaultParams]) -> YuyuteiSetResponse: ...
    @overload
    async def sets(self, **params: Unpack[YuyuteiSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[YuyuteiSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[YuyuteiSetsDefaultParams]) -> YuyuteiSetsResponse: ...

class _AsyncYuyuteiGroup:
    @overload
    async def card(self, **params: Unpack[YuyuteiCardStreamParams]) -> BinaryIO: ...
    @overload
    async def card(self, **params: Unpack[YuyuteiCardTextResponseParams]) -> str: ...
    @overload
    async def card(self, **params: Unpack[YuyuteiCardDefaultParams]) -> YuyuteiCardResponse: ...
    @overload
    async def filters(self, **params: Unpack[YuyuteiFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[YuyuteiFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[YuyuteiFiltersDefaultParams]) -> YuyuteiFiltersResponse: ...
    @overload
    async def games(self, **params: Unpack[YuyuteiGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def games(self, **params: Unpack[YuyuteiGamesTextResponseParams]) -> str: ...
    @overload
    async def games(self, **params: Unpack[YuyuteiGamesDefaultParams]) -> YuyuteiGamesResponse: ...
    @overload
    async def sealed(self, **params: Unpack[YuyuteiSealedStreamParams]) -> BinaryIO: ...
    @overload
    async def sealed(self, **params: Unpack[YuyuteiSealedTextResponseParams]) -> str: ...
    @overload
    async def sealed(self, **params: Unpack[YuyuteiSealedDefaultParams]) -> YuyuteiSealedResponse: ...
    @overload
    async def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresStreamParams]) -> BinaryIO: ...
    @overload
    async def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresTextResponseParams]) -> str: ...
    @overload
    async def sealed_genres(self, **params: Unpack[YuyuteiSealedGenresDefaultParams]) -> YuyuteiSealedGenresResponse: ...
    @overload
    async def sealed_item(self, **params: Unpack[YuyuteiSealedItemStreamParams]) -> BinaryIO: ...
    @overload
    async def sealed_item(self, **params: Unpack[YuyuteiSealedItemTextResponseParams]) -> str: ...
    @overload
    async def sealed_item(self, **params: Unpack[YuyuteiSealedItemDefaultParams]) -> YuyuteiSealedItemResponse: ...
    @overload
    async def sealed_search(self, **params: Unpack[YuyuteiSealedSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def sealed_search(self, **params: Unpack[YuyuteiSealedSearchTextResponseParams]) -> str: ...
    @overload
    async def sealed_search(self, **params: Unpack[YuyuteiSealedSearchDefaultParams]) -> YuyuteiSealedSearchResponse: ...
    @overload
    async def search(self, **params: Unpack[YuyuteiSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[YuyuteiSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[YuyuteiSearchDefaultParams]) -> YuyuteiSearchResponse: ...
    @overload
    async def set(self, **params: Unpack[YuyuteiSetStreamParams]) -> BinaryIO: ...
    @overload
    async def set(self, **params: Unpack[YuyuteiSetTextResponseParams]) -> str: ...
    @overload
    async def set(self, **params: Unpack[YuyuteiSetDefaultParams]) -> YuyuteiSetResponse: ...
    @overload
    async def sets(self, **params: Unpack[YuyuteiSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[YuyuteiSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[YuyuteiSetsDefaultParams]) -> YuyuteiSetsResponse: ...

YuyuteiCardDefaultParams = TypedDict('YuyuteiCardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'set': Required[str],
    'card_id': Required[str],
    'list': NotRequired[Literal['sell', 'buy']],
    'condition': NotRequired[Literal['normal', 'damaged']],
}, total=False)

YuyuteiCardTextResponseParams = TypedDict('YuyuteiCardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'set': Required[str],
    'card_id': Required[str],
    'list': NotRequired[Literal['sell', 'buy']],
    'condition': NotRequired[Literal['normal', 'damaged']],
}, total=False)

YuyuteiCardStreamParams = TypedDict('YuyuteiCardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'set': Required[str],
    'card_id': Required[str],
    'list': NotRequired[Literal['sell', 'buy']],
    'condition': NotRequired[Literal['normal', 'damaged']],
}, total=False)

YuyuteiFiltersDefaultParams = TypedDict('YuyuteiFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)

YuyuteiFiltersTextResponseParams = TypedDict('YuyuteiFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)

YuyuteiFiltersStreamParams = TypedDict('YuyuteiFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)

YuyuteiGamesDefaultParams = TypedDict('YuyuteiGamesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YuyuteiGamesTextResponseParams = TypedDict('YuyuteiGamesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YuyuteiGamesStreamParams = TypedDict('YuyuteiGamesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YuyuteiSealedDefaultParams = TypedDict('YuyuteiSealedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
    'genre': Required[Literal['bag', 'boosterbox', 'boosterpack', 'choice', 'deck', 'deckbox', 'deckpack', 'extrabox', 'extrapack', 'set', 'ticket', 'new_all', 'new_charasleeve', 'new_playmat', 'new_deckcase', 'new_cardbox', 'new_other', 'yoyaku_all', 'yoyaku_charasleeve', 'yoyaku_playmat', 'yoyaku_deckcase', 'yoyaku_cardbox', 'yoyaku_other', 'loader', 'brank', 'allsleeve', 'bushiall', 'broall', 'charasleeve', 'chara_ensky', 'chara_bandai', 'chara_takaratomy', 'charaother', 'sleeve', 'playmat', 'playmat_bushi', 'playmat_bro', 'playmat_other', 'deckcase_all', 'deckcase_bushi', 'deckcase_bro', 'deckcase_other', 'cardbox_all', 'cardbox_bushi', 'cardbox_bro', 'cardbox_other', 'limited_all', 'omk_all', 'select', 'other', 'new', 'yoyaku', 'charapro_all']],
    'page': NotRequired[int],
}, total=False)

YuyuteiSealedTextResponseParams = TypedDict('YuyuteiSealedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
    'genre': Required[Literal['bag', 'boosterbox', 'boosterpack', 'choice', 'deck', 'deckbox', 'deckpack', 'extrabox', 'extrapack', 'set', 'ticket', 'new_all', 'new_charasleeve', 'new_playmat', 'new_deckcase', 'new_cardbox', 'new_other', 'yoyaku_all', 'yoyaku_charasleeve', 'yoyaku_playmat', 'yoyaku_deckcase', 'yoyaku_cardbox', 'yoyaku_other', 'loader', 'brank', 'allsleeve', 'bushiall', 'broall', 'charasleeve', 'chara_ensky', 'chara_bandai', 'chara_takaratomy', 'charaother', 'sleeve', 'playmat', 'playmat_bushi', 'playmat_bro', 'playmat_other', 'deckcase_all', 'deckcase_bushi', 'deckcase_bro', 'deckcase_other', 'cardbox_all', 'cardbox_bushi', 'cardbox_bro', 'cardbox_other', 'limited_all', 'omk_all', 'select', 'other', 'new', 'yoyaku', 'charapro_all']],
    'page': NotRequired[int],
}, total=False)

YuyuteiSealedStreamParams = TypedDict('YuyuteiSealedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
    'genre': Required[Literal['bag', 'boosterbox', 'boosterpack', 'choice', 'deck', 'deckbox', 'deckpack', 'extrabox', 'extrapack', 'set', 'ticket', 'new_all', 'new_charasleeve', 'new_playmat', 'new_deckcase', 'new_cardbox', 'new_other', 'yoyaku_all', 'yoyaku_charasleeve', 'yoyaku_playmat', 'yoyaku_deckcase', 'yoyaku_cardbox', 'yoyaku_other', 'loader', 'brank', 'allsleeve', 'bushiall', 'broall', 'charasleeve', 'chara_ensky', 'chara_bandai', 'chara_takaratomy', 'charaother', 'sleeve', 'playmat', 'playmat_bushi', 'playmat_bro', 'playmat_other', 'deckcase_all', 'deckcase_bushi', 'deckcase_bro', 'deckcase_other', 'cardbox_all', 'cardbox_bushi', 'cardbox_bro', 'cardbox_other', 'limited_all', 'omk_all', 'select', 'other', 'new', 'yoyaku', 'charapro_all']],
    'page': NotRequired[int],
}, total=False)

YuyuteiSealedGenresDefaultParams = TypedDict('YuyuteiSealedGenresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
}, total=False)

YuyuteiSealedGenresTextResponseParams = TypedDict('YuyuteiSealedGenresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
}, total=False)

YuyuteiSealedGenresStreamParams = TypedDict('YuyuteiSealedGenresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
}, total=False)

YuyuteiSealedItemDefaultParams = TypedDict('YuyuteiSealedItemDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
    'ver': Required[str],
    'item_id': Required[str],
}, total=False)

YuyuteiSealedItemTextResponseParams = TypedDict('YuyuteiSealedItemTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
    'ver': Required[str],
    'item_id': Required[str],
}, total=False)

YuyuteiSealedItemStreamParams = TypedDict('YuyuteiSealedItemStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei', 'supply']],
    'ver': Required[str],
    'item_id': Required[str],
}, total=False)

YuyuteiSealedSearchDefaultParams = TypedDict('YuyuteiSealedSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'genre': NotRequired[Literal['loader', 'allsleeve', 'charapro_all', 'playmat', 'deckcase_all', 'cardbox_all', 'omk_all', 'select']],
    'maker': NotRequired[Literal['ブシロード', 'ブロッコリー', 'ムービック', 'エンスカイ', 'バンダイ', 'タカラトミー', '遊々亭', 'その他']],
    'sale_only': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

YuyuteiSealedSearchTextResponseParams = TypedDict('YuyuteiSealedSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'genre': NotRequired[Literal['loader', 'allsleeve', 'charapro_all', 'playmat', 'deckcase_all', 'cardbox_all', 'omk_all', 'select']],
    'maker': NotRequired[Literal['ブシロード', 'ブロッコリー', 'ムービック', 'エンスカイ', 'バンダイ', 'タカラトミー', '遊々亭', 'その他']],
    'sale_only': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

YuyuteiSealedSearchStreamParams = TypedDict('YuyuteiSealedSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'genre': NotRequired[Literal['loader', 'allsleeve', 'charapro_all', 'playmat', 'deckcase_all', 'cardbox_all', 'omk_all', 'select']],
    'maker': NotRequired[Literal['ブシロード', 'ブロッコリー', 'ムービック', 'エンスカイ', 'バンダイ', 'タカラトミー', '遊々亭', 'その他']],
    'sale_only': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

YuyuteiSearchDefaultParams = TypedDict('YuyuteiSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
    'q': NotRequired[str],
    'set': NotRequired[list[str]],
    'rarity': NotRequired[list[str]],
    'card_type': NotRequired[str],
    'filter': NotRequired[list[str]],
    'word_type': NotRequired[str],
    'in_stock': NotRequired[bool],
    'sale_only': NotRequired[bool],
    'condition': NotRequired[Literal['normal', 'damaged']],
    'sort': NotRequired[Literal[1, 2, 3, 4]],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
}, total=False)

YuyuteiSearchTextResponseParams = TypedDict('YuyuteiSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
    'q': NotRequired[str],
    'set': NotRequired[list[str]],
    'rarity': NotRequired[list[str]],
    'card_type': NotRequired[str],
    'filter': NotRequired[list[str]],
    'word_type': NotRequired[str],
    'in_stock': NotRequired[bool],
    'sale_only': NotRequired[bool],
    'condition': NotRequired[Literal['normal', 'damaged']],
    'sort': NotRequired[Literal[1, 2, 3, 4]],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
}, total=False)

YuyuteiSearchStreamParams = TypedDict('YuyuteiSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
    'q': NotRequired[str],
    'set': NotRequired[list[str]],
    'rarity': NotRequired[list[str]],
    'card_type': NotRequired[str],
    'filter': NotRequired[list[str]],
    'word_type': NotRequired[str],
    'in_stock': NotRequired[bool],
    'sale_only': NotRequired[bool],
    'condition': NotRequired[Literal['normal', 'damaged']],
    'sort': NotRequired[Literal[1, 2, 3, 4]],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
}, total=False)

YuyuteiSetDefaultParams = TypedDict('YuyuteiSetDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'set': Required[str],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)

YuyuteiSetTextResponseParams = TypedDict('YuyuteiSetTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'set': Required[str],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)

YuyuteiSetStreamParams = TypedDict('YuyuteiSetStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'set': Required[str],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)

YuyuteiSetsDefaultParams = TypedDict('YuyuteiSetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)

YuyuteiSetsTextResponseParams = TypedDict('YuyuteiSetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)

YuyuteiSetsStreamParams = TypedDict('YuyuteiSetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[Literal['ws', 'wsr', 'chaos', 'vg', 'pm', 're', 'hocg', 'zx', 'wx', 'lo', 'fe', 'sev', 'poc', 'ygo', 'yrd', 'dm', 'bs', 'ua', 'digi', 'opc', 'gcg', 'xs', 'n7', 'gab', 'ei']],
    'list': NotRequired[Literal['sell', 'buy']],
}, total=False)
