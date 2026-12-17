# Free API Directory

A curated directory of **53 free APIs** with verified free quotas and usage rules, plus a zero-dependency Python CLI to query it and an Agent Skill (`SKILL.md`) so coding agents can pick a free API for a task without guessing.

Free-tier limits are scattered across official docs and go stale fast. Every entry here was checked against the provider's official pricing/docs page in **December 2026**, and entries note where sources disagree. Offers that have ended or closed are kept for reference with an explicit `status` field instead of being silently dropped or presented as still claimable.

## Categories

| Category | Count | Examples |
| --- | ---: | --- |
| AI Models | 25 | Zhipu GLM, DeepSeek, Google AI Studio (Gemini), Groq, OpenRouter, NVIDIA NIM, Cloudflare Workers AI |
| Developer Tools | 12 | GitHub API, JSONPlaceholder, PokeAPI, ipinfo, Unsplash, Deepgram |
| Financial Data | 9 | Tushare, Alpha Vantage, Finnhub, Twelve Data, CoinGecko, FRED |
| Life Services | 7 | QWeather, OpenWeather, Amap, Baidu Maps, Open-Meteo |

## What is tracked for each API

- How to claim the free tier: no registration, register once for a key, real-name verification, or application-only
- Whether daily check-ins or points are required to keep using it (`needs_checkin`)
- Whether a payment method must be bound (`needs_card`)
- Daily / periodic free limits, in the provider's own units (requests, tokens, credits, points)
- Caveats: commercial-use restrictions, attribution requirements, auto pay-as-you-go traps, and known quota changes

The full dataset lives in [`data/apis.json`](data/apis.json).

## CLI usage

Python 3.8+, standard library only — nothing to install.

```bash
python3 freeapi.py categories
python3 freeapi.py list --category "AI Models"
python3 freeapi.py list --no-checkin --no-card
python3 freeapi.py search weather
python3 freeapi.py show OpenRouter
```

Real output:

```text
$ python3 freeapi.py categories
AI Models        25
Developer Tools  12
Financial Data   9
Life Services    7
TOTAL            53

$ python3 freeapi.py show OpenRouter
OpenRouter
  Category:    AI Models
  Status:      active
  Site:        https://openrouter.ai
  Base URL:    https://openrouter.ai/api/v1
  Free quota:  Models with a :free suffix: 20 requests/min, 50 requests/day; 1,000/day after $10 lifetime purchases
  Daily limit: :free models 20/min; daily cap depends on lifetime purchases (<$10: 50/day, >=$10: 1,000/day)
  Access:      Register and get a key; no check-in, no points
  Check-in:    no
  Card needed: no
  Note:        Failed requests can count toward the daily free cap; do not retry in a loop after a 429.
```

## Use it as an Agent Skill

`SKILL.md` in this repo is an Agent Skill: drop the repo into your agent's skills directory (or point the agent at it) and it will know when to consult this directory, how to query the CLI/data, and the caveats to pass on — quotas change, the official site prevails, and API keys never belong in public places.

## Findings worth knowing

- Only a handful of the 53 require check-ins or points: Volcengine Ark (daily check-in for token rewards), Coze (daily-login points), and Tushare (points-gated tiers). Everything else is register-once or no-registration.
- OpenRouter free models: 20 RPM, 50 requests/day if lifetime purchases are under $10, 1,000/day above that — and failed requests can count toward the daily cap.
- Gemini's free quota is per Google Cloud **project**, not per API key. Multiple keys in one project share one pool.
- QWeather's old 1,000/day free tier was replaced in April 2025 by 50,000 free calls/month, with overage billed rather than cut off.
- Several "free" offers require binding a payment method before a key can even be created (Cerebras; Meta's Ember during its free period). The `needs_card` flag marks these.
- Watch for pre-checked "switch to pay-as-you-go when exhausted" options when claiming token packs; uncheck them unless you mean it.

## Disclaimer

Quotas were verified against official pricing/docs in December 2026. Providers change limits, close signups, and end promotions without notice. **The official site always prevails** — check it before registering, binding a card, or building on a quota. This directory contains no API keys and no personal account data.

## 中文说明

这是一个免费 API 目录：53 个 API 的免费额度、领取方式、是否需要签到/积分、是否需要绑卡，都按 2026 年 12 月的官方页面核查过，并注明来源冲突和已结束的活动。`data/apis.json` 是完整数据，`freeapi.py` 是零依赖的命令行查询工具（Python 3.8+），`SKILL.md` 可以作为 Agent Skill 给编程智能体用。额度随时会变，注册或绑卡前请以官方页面为准。

## License

MIT — see [LICENSE](LICENSE). Quota corrections with official source links are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).
