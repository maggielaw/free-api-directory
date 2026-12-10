
 # Free API Directory

A curated directory of 37 free APIs, with verified free quotas and usage rules for each one. Built because free-tier limits are scattered across official docs and often outdated — this list checks each API against its official pricing page and notes where sources disagree.

## Categories

- **AI large models (11):** Zhipu GLM, SiliconFlow, Alibaba Cloud Bailian, Volcengine Ark, iFlytek Spark, DeepSeek, Kimi, Google AI Studio (Gemini), Groq, OpenRouter, NVIDIA NIM
- **Financial data (9):** Tushare, Alpha Vantage, Finnhub, Twelve Data, CoinGecko, FRED, Yahoo Finance, Polygon (Massive), Tiingo
- **Developer tools (10):** GitHub API, JSONPlaceholder, PokeAPI, REST Countries, ip-api, ipinfo, Unsplash, Pexels, Lorem Picsum, Random User Generator
- **Life services (7):** QWeather, OpenWeather, Amap, Baidu Maps, Seniverse, Open-Meteo, PM25.in

## What is tracked for each API

- How to claim the free tier: no registration, register once for a key, or register with real-name verification
- Whether daily check-ins or points are required to keep using it
- Daily / periodic free limits, in the provider's own units (requests, tokens, or credits)
- Caveats: commercial-use restrictions, attribution requirements, and known quota changes

## Findings worth knowing

- Only 2 of the 37 require check-ins or points: Tushare (points-gated tiers) and Volcengine Ark (daily check-in for token rewards).
- OpenRouter free models: 20 RPM, 50 requests/day if lifetime purchases are under $10, 1,000/day above that.
- QWeather's old 1,000/day free tier was replaced in April 2025 by 50,000 free calls/month, with overage billed rather than cut off.
- Gemini free quota is per Google Cloud project, not per API key — multiple keys in one project share one pool.

## Notes

Quotas verified against official pricing/docs in December 2026. Providers change limits often; the official site always prevails.
