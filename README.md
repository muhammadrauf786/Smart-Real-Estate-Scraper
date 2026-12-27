# Smart Real Estate Scraper: Listing Match Score, Honest Limits

A small Python sketch that opens buyer supplied listing pages in headless Chromium, flattens each page to text, and asks a language model to extract HOA fees, year built, yard and quiet flags, red flags, and a match score against a criteria file. Scores of 80 or more get an excellent match banner in the terminal.

Write-up with honest limits: https://muhammadrauf.com/smart-real-estate-scraper-property-match-score/

Educational, low volume use only. Listing portals generally restrict automated collection. Use authorised data, an MLS or licensed feed, or pages you have permission to read, and check site terms first.

## Honest scope

- Credit: headless browser rendering, scroll for lazy content, default criteria file, temperature 0.1, JSON mode, red flag reading idea.
- One listing at a time, no search anywhere. Buyer pastes every address, one fresh browser per listing, sequential loop, no pagination, deduplication, cache or cost ceiling. Response status never checked, so a block or sign in page is scored as a listing. Spoofed older Chrome user agent, fixed three second delay, robots never read.
- The page is flattened, the facts are not kept. Structured listing data in script tags is deleted unread. Address, price, beds, baths, area, lot, type, status, days on market and photos are never extracted, price per square foot cannot be computed. Only first 12,000 characters reach the model. Yard and quiet booleans conflate unknown with no. HOA number has no monthly or annual period.
- A score nobody computed. Model invents match arithmetic, no weights, hard fail or per criterion points. Price is not a criterion. Criteria file unvalidated and interpolated into the system prompt, hidden instruction verified reaching it. Corrupt criteria crashes, missing folder crashes, default file created before missing key exit, all verified.
- The reply is trusted. Score 999, year built 1200, HOA 9999, yard as word yes, quiet null, red flags as one string and extra field accepted verbatim, verified. String flags print character by character, string or null score crashes comparison, numeric flag crashes join, all verified. Provider failure and malformed JSON return score zero, indistinguishable from a terrible house. Listing text unfenced, seller copy can steer the score.
- Banner is not a shortlist. Nothing stored, sorted, exported or emailed, no history for price or status changes. Test covers criteria file creation only. README and licence were empty, MIT added.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Real-Estate-Scraper.git
cd Smart-Real-Estate-Scraper
pip install -r requirements.txt
playwright install chromium
# Create a .env file with OPENAI_API_KEY, then:
python -m src.alerter "LISTING_URL_1" "LISTING_URL_2" --criteria criteria.json
```

## Testing

Checked 28 December 2026. All five Python files compile. Behaviour verified by direct execution with stubbed dependencies, covering default criteria before missing key exit, unvalidated reply, provider failure, malformed JSON, corrupt criteria, criteria instruction in system prompt, missing folder, string flags and non numeric score crashes. Existing test suite not run, pytest, model library, dotenv, Playwright and HTML parser not installed. No live listing page or model call made.

## Build order

1. Authorised data, site terms, robots, honest user agent, real rate limits, disclaimer in README.
2. Extract decision fields as data with HOA period, source and fetch date, structured data before prose.
3. Deterministic scoring in code with weights, deal breakers, per criterion points and evidence.
4. Validate every reply field, clamp score, unknown distinct from no.
5. Criteria schema with units, no raw file text in system prompt, fence listing text.
6. Real stored shortlist with sorting, deduplication, export and price history, failures separate from low scores.
7. Offline tests for block page, truncation, corrupt criteria, string score, provider failure, duplicates.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep authorised data, auditable scoring and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
