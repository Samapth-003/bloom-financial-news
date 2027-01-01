# Bloom Financial News

Indian market, policy and company news in one searchable list, in English and Indian languages.

It is one of the independent Bloom functions. It works alone, has no dependencies, and runs in any current browser and in Node 22.13 or newer.

## Use it

**In a browser.** Open `index.html` from any web host, including GitHub Pages. It starts with sample or bundled data. Records you add stay in that browser. On a phone, choose "Add to Home Screen" to keep it as an app. After the first visit it also opens without a connection.

**As a service**, when several devices should share the same data:

```sh
npm start
```

This starts a sample workspace at http://127.0.0.1:8302/ and prints a key for this run. For real data, choose a long random key and keep it private:

```sh
MODE=live SERVICE_KEY="paste-32-or-more-characters" npm start
```

Add `BIND=0.0.0.0` to reach it from a phone on the same network, then open `http://<this computer's address>:8302/`. Everyone with the key can read and change the data. Outside your own network, put it behind HTTPS.

**In your own code:**

```js
import { parseBatch } from "./shared/bloom-core.js";
import { record, summarize } from "./src/index.js";

const records = parseBatch(record, rows);
console.log(summarize(records));
```

## What it does

- Searches headlines and text in any script, and filters by category and company.
- Counts stories by category, company, source, country and day.
- Finds the same story carried by several publishers within three days.
- Gives each feed item a category by keyword. This is a simple guess, and the rules are in `classify`.

## Real data

`collect.mjs` reads the official feeds of the Press Information Bureau, the Reserve Bank of India and SEBI. It keeps headlines, dates and links, and leaves the full text with the publisher. On 1 January 2027 the SEBI feed and both Press Information Bureau feeds (English and Hindi) worked. The Reserve Bank feed address, still the one listed on its website, answered with an error. A feed that fails is reported and does not stop the others. News agencies and newspapers need their own licence.

Fetch from a public source into a running live service:

```sh
SERVICE_KEY="the same key" node collect.mjs            # lists the sources and their terms
SERVICE_KEY="the same key" node collect.mjs <source> --every 30
```

You can import CSV or JSON on the page. Dates are read day first, a time without a zone is Indian time, and a column such as `revenue (crore)` is converted to rupees.

## Files

| File | Purpose |
|---|---|
| `src/index.js` | The rules. No network, storage or clock |
| `src/page.js` | The page |
| `src/import.js`, `src/kit.js` | File import, saving and forms |
| `src/sample.json` | Invented sample records |
| `shared/` | Common Bloom files. Change them in bloom-infrastructure, not here |
| `server.js` | The optional service |

The service speaks Bloom contract v2: `GET /healthz`, `GET /v2/schema`, `GET /v2/view`, `GET /v2/stream` and `POST /v2/ingest`. Run the tests with `npm test`.

Bloom gives information, not investment advice.
