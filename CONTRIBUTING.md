# Contributing

Quota corrections and new entries are welcome. Free tiers change constantly, so
accuracy matters more than volume.

## Proposing a quota update

1. Edit `data/apis.json` — one object per API, keeping the existing fields:
   `name`, `category`, `status`, `site_url`, `base_url`, `free_quota`,
   `daily_limit`, `access_rule`, `needs_checkin`, `needs_card`, `rule_note`.
2. In your pull request, link the **official** pricing/docs page that supports
   the change, and quote the relevant line. Third-party roundups alone are not
   enough; if sources conflict, say so in `rule_note` instead of picking one.
3. If an offer has ended or signups have closed, do not delete the entry —
   change its `status` (e.g. `free-period-ended`, `signups-closed`) and note
   the date in `rule_note`, so readers are not sent to a dead offer.
4. Run the tests before submitting:

   ```bash
   python3 -m unittest discover tests
   ```

## Rules

- No API keys, tokens, or personal account data anywhere in the repo.
- No affiliate/referral links. `site_url` should be the provider's official page.
- Mark `needs_card: true` whenever a payment method must be bound to claim or
  activate the free tier, and note any auto pay-as-you-go conversion.
- Keep quota wording in the provider's own units (requests, tokens, credits,
  points) rather than converting to a made-up common unit.
