import { YuyuTeiClient } from "../src/index.js";

const client = new YuyuTeiClient({ apiKey: "test-key" });
void client.card({"game": "ws", "set": "sample", "card_id": "sample"});
void client.request("yuyutei-card", {"game": "ws", "set": "sample", "card_id": "sample"});
const streamResponse: Promise<Response> = client.request("yuyutei-card", {"game": "ws", "set": "sample", "card_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("yuyutei-card", {"game": "ws", "set": "sample", "card_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.card({"game": "ws", "set": "sample", "card_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("yuyutei-card", {"game": "ws", "set": "sample", "card_id": "sample", "list": "sell", "condition": "normal"}, { responseType: "text" });
const rawText: Promise<string> = client.request("yuyutei-card", {"game": "ws", "set": "sample", "card_id": "sample"}, { responseType: "text" });
void rawText;


void client.games();
void client.request("yuyutei-games");
// @ts-expect-error The selected operation requires its documented params.
void client.card();
