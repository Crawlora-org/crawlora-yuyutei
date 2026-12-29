import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class YuyuTeiClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-yuyutei-js/0.1.0" });
    this["card"] = (...args) => this.request("yuyutei-card", ...args);
    this["filters"] = (...args) => this.request("yuyutei-filters", ...args);
    this["games"] = (...args) => this.request("yuyutei-games", ...args);
    this["sealed"] = (...args) => this.request("yuyutei-sealed", ...args);
    this["sealedGenres"] = (...args) => this.request("yuyutei-sealed-genres", ...args);
    this["sealedItem"] = (...args) => this.request("yuyutei-sealed-item", ...args);
    this["sealedSearch"] = (...args) => this.request("yuyutei-sealed-search", ...args);
    this["search"] = (...args) => this.request("yuyutei-search", ...args);
    this["set"] = (...args) => this.request("yuyutei-set", ...args);
    this["sets"] = (...args) => this.request("yuyutei-sets", ...args);
  }
}

export { YuyuTeiClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default YuyuTeiClient;
