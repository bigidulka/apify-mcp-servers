/**
 * Example: Invoke any bigidulka/* Apify Actor from TypeScript / Node 18+.
 * Usage: APIFY_TOKEN=... npx tsx examples/typescript/run_actor.ts
 */

const token = process.env.APIFY_TOKEN;
if (!token) {
  throw new Error("Please set APIFY_TOKEN environment variable.");
}

async function runActor<T = Record<string, unknown>>(
  slug: string,
  input: Record<string, unknown>,
): Promise<T[]> {
  const url = `https://api.apify.com/v2/acts/bigidulka~${slug}/run-sync-get-dataset-items?token=${encodeURIComponent(token!)}`;
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(input),
  });
  if (!res.ok) {
    throw new Error(`Apify API error ${res.status}: ${await res.text()}`);
  }
  return (await res.json()) as T[];
}

async function main() {
  const hotels = await runActor("booking-hotels-scraper", {
    destination: "Paris",
    adults: 2,
    rooms: 1,
    currency: "USD",
    maxResults: 5,
  });
  console.log(`Returned ${hotels.length} hotels:`, hotels.slice(0, 2));
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
