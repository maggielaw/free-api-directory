---
name: free-api-directory
description: Pick a free API for a task from a curated directory of 53 APIs with verified free quotas (AI models, financial data, developer tools, life services). Use when a user needs a free LLM/chat API, weather, maps, IP lookup, stock/crypto data, placeholder data, speech-to-text, or asks what free quota a provider offers, whether it needs check-ins/points, or whether it requires binding a card.
---

# Free API Directory

A curated dataset of 53 free APIs (`data/apis.json`) with verified free quotas,
claim rules, and caveats, plus a zero-dependency CLI (`freeapi.py`) to query it.
Quotas were verified against official pricing/docs pages in December 2026.

## When to use

- The user needs an API for a task and wants a free option (LLM chat, embeddings,
  weather, maps/geocoding, IP lookup, market data, fake/test data, images,
  speech-to-text).
- The user asks how much free quota a provider gives, how to claim it, whether it
  needs daily check-ins/points, or whether it requires binding a payment method.
- The user is comparing free tiers before registering anywhere.

Do not use it for paid-plan pricing decisions, and do not present an entry whose
`status` is not `active` as currently claimable (ended free periods, closed
signups, paused key issuance, and application-only programs are marked as such).

## How to query

Run the CLI from this skill's directory (Python 3.8+, standard library only):

```bash
python3 freeapi.py categories                       # categories with counts
python3 freeapi.py list --category "AI Models"      # list one category
python3 freeapi.py list --no-checkin --no-card      # low-friction options only
python3 freeapi.py search weather                   # keyword over names/quotas/notes
python3 freeapi.py show OpenRouter                  # full details for one API
```

Or read `data/apis.json` directly. Each entry has: `name`, `category`, `status`,
`site_url`, `base_url` (when there is a single obvious one), `free_quota`,
`daily_limit`, `access_rule`, `needs_checkin`, `needs_card`, and `rule_note`.

## How to answer

1. Match the task to a category, then filter by the user's constraints first:
   no check-in (`--no-checkin`), no card binding (`--no-card`), region/language
   fit, and whether a one-time token pack is acceptable versus a renewing quota.
2. Recommend one primary option and at most one or two alternatives. State the
   free quota, the daily/periodic limit, how to claim it, and the base URL.
3. Always pass on the entry's `rule_note` caveats that matter: per-project vs
   per-key quotas, failed requests counting toward caps, overage being billed
   instead of cut off, pre-checked "switch to pay-as-you-go" options, commercial
   use and attribution restrictions, and expiry of token packs.
4. Say when the data was verified (December 2026) and that the official site
   prevails. If the decision involves binding a card or spending money, tell the
   user to confirm the current terms on the official page first.

## Safety rules

- Never ask the user to paste an API key into a public place (public repo, issue,
  forum, shared doc), and never commit a key to a repository. Keys belong in
  environment variables or a secret manager.
- This directory contains no keys and no personal account data; do not add any.
- A "free" offer that requires binding a payment method can turn into charges
  (pre-authorizations, auto pay-as-you-go after a pack runs out). Flag
  `needs_card: true` entries and auto-conversion notes before recommending them.
- Third-party relay/reseller APIs are not in this directory. If the user brings
  one up, warn that the operator can see submitted content.
