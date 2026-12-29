import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class YuyuTeiClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  card(params: OperationParamsMap["yuyutei-card"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filters(params: OperationParamsMap["yuyutei-filters"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  games(params?: OperationParamsMap["yuyutei-games"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sealed(params: OperationParamsMap["yuyutei-sealed"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sealedGenres(params: OperationParamsMap["yuyutei-sealed-genres"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sealedItem(params: OperationParamsMap["yuyutei-sealed-item"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sealedSearch(params?: OperationParamsMap["yuyutei-sealed-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["yuyutei-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  set(params: OperationParamsMap["yuyutei-set"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sets(params: OperationParamsMap["yuyutei-sets"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  card(params: OperationParamsMap["yuyutei-card"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filters(params: OperationParamsMap["yuyutei-filters"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  games(params?: OperationParamsMap["yuyutei-games"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sealed(params: OperationParamsMap["yuyutei-sealed"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sealedGenres(params: OperationParamsMap["yuyutei-sealed-genres"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sealedItem(params: OperationParamsMap["yuyutei-sealed-item"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sealedSearch(params?: OperationParamsMap["yuyutei-sealed-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["yuyutei-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  set(params: OperationParamsMap["yuyutei-set"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sets(params: OperationParamsMap["yuyutei-sets"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  card(...args: OperationRequestArgs<"yuyutei-card">): Promise<OperationResponseMap["yuyutei-card"]>;
  filters(...args: OperationRequestArgs<"yuyutei-filters">): Promise<OperationResponseMap["yuyutei-filters"]>;
  games(...args: OperationRequestArgs<"yuyutei-games">): Promise<OperationResponseMap["yuyutei-games"]>;
  sealed(...args: OperationRequestArgs<"yuyutei-sealed">): Promise<OperationResponseMap["yuyutei-sealed"]>;
  sealedGenres(...args: OperationRequestArgs<"yuyutei-sealed-genres">): Promise<OperationResponseMap["yuyutei-sealed-genres"]>;
  sealedItem(...args: OperationRequestArgs<"yuyutei-sealed-item">): Promise<OperationResponseMap["yuyutei-sealed-item"]>;
  sealedSearch(...args: OperationRequestArgs<"yuyutei-sealed-search">): Promise<OperationResponseMap["yuyutei-sealed-search"]>;
  search(...args: OperationRequestArgs<"yuyutei-search">): Promise<OperationResponseMap["yuyutei-search"]>;
  set(...args: OperationRequestArgs<"yuyutei-set">): Promise<OperationResponseMap["yuyutei-set"]>;
  sets(...args: OperationRequestArgs<"yuyutei-sets">): Promise<OperationResponseMap["yuyutei-sets"]>;
}
export { YuyuTeiClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default YuyuTeiClient;
