# Product Requirements Document (PRD)

**Project Title:** Day 040 - Smart Real Estate Scraper
**Category:** Python - Autonomous AI Web Scrapers & Agents
**Target Audience:** Home Buyers, Real Estate Investors, Analysts.

## 1. Executive Summary & Objective
The "Smart Real Estate Scraper" navigates target real estate listings (e.g., Zillow, Redfin, or local equivalents), bypassing complex JavaScript rendering, and uses AI to extract hard-to-parse data like "HOA Fees", "Year Built", and "Price per SqFt" from the raw listing descriptions. It alerts the user to properties that match strict, personalized criteria.

## 2. Core Features & Capabilities
- **Headless Browsing:** Uses `Playwright` to load dynamic map-based interfaces and scroll to load lazy-loaded elements.
- **Description Analysis:** While basic scrapers get the price, this tool uses an LLM to read the "Agent Description" paragraph to find hidden gems or red flags (e.g., "Fixer-upper", "New roof", "Cash only").
- **Scoring System:** Assigns a "Match Score" based on the user's predefined `criteria.json` (e.g., Must have a yard, quiet neighborhood).
- **Email/Terminal Alerts:** Outputs a highly structured list of top matches.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Asynchronous scraping combined with batch LLM processing.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `playwright`, `beautifulsoup4`.

### 3.1 Required Directory Structure
```text
Day_040_Smart_Real_Estate_Scraper/
├── Day_040_Smart_Real_Estate_Scraper_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── scraper.py
│   ├── property_scorer.py
│   └── alerter.py
└── tests/
    ├── __init__.py
    └── test_scorer.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Investment/Finance" style. Focuses on ROI and finding off-market signals. "White-Hat Educational Disclaimer" included.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Project init: Real Estate Scraper`.
  - **Commit 2:** Message: `Add playwright scraping for dynamic listing pages`.
  - **Commit 3:** Message: `Add LLM description analysis and scoring logic`.

## 5. Security & Edge Cases
- **CAPTCHAs & IP Bans:** Real estate sites aggressively block scrapers. The script must implement random delays, realistic user agents, and explicitly state in the README that it is for educational, low-volume use only.
- **Data Inconsistencies:** The LLM must handle cases where square footage or year built is entirely missing from the listing without throwing errors.
