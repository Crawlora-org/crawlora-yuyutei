import { YuyuTeiClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new YuyuTeiClient({ apiKey });

  const games = await client.games({  });
  console.log("games", games);
  const sets = await client.sets({ game: "poc" });
  console.log("sets", sets);
