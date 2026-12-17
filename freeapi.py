#!/usr/bin/env python3
"""Query the Free API Directory from the command line.

Zero dependencies: Python 3.8+ standard library only.

Examples:
    python3 freeapi.py list
    python3 freeapi.py list --category "AI Models"
    python3 freeapi.py search weather
    python3 freeapi.py show OpenRouter
    python3 freeapi.py list --no-checkin --no-card
    python3 freeapi.py categories
"""
import argparse
import json
import os
import sys

DEFAULT_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "apis.json")


def load_apis(path=DEFAULT_DATA):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data.get("meta", {}), data["apis"]


def matches(api, keyword):
    haystack = " ".join(
        str(api.get(field) or "")
        for field in ("name", "category", "free_quota", "daily_limit",
                      "access_rule", "rule_note", "status")
    ).lower()
    return keyword.lower() in haystack


def apply_filters(apis, category=None, no_checkin=False, no_card=False,
                  active_only=False):
    out = []
    for api in apis:
        if category and api["category"].lower() != category.lower():
            continue
        if no_checkin and api.get("needs_checkin"):
            continue
        if no_card and api.get("needs_card"):
            continue
        if active_only and api.get("status") != "active":
            continue
        out.append(api)
    return out


def print_table(apis):
    if not apis:
        print("No APIs match.")
        return
    width = max(len(a["name"]) for a in apis)
    for api in apis:
        flags = []
        if api.get("needs_checkin"):
            flags.append("check-in")
        if api.get("needs_card"):
            flags.append("card")
        if api.get("status") != "active":
            flags.append(api["status"])
        suffix = "  [%s]" % ", ".join(flags) if flags else ""
        print("%-*s  %-16s  %s%s" % (width, api["name"], api["category"],
                                     api["free_quota"], suffix))
    print("\n%d API(s)." % len(apis))


def print_detail(api):
    print(api["name"])
    print("  Category:    %s" % api["category"])
    print("  Status:      %s" % api["status"])
    if api.get("site_url"):
        print("  Site:        %s" % api["site_url"])
    if api.get("base_url"):
        print("  Base URL:    %s" % api["base_url"])
    print("  Free quota:  %s" % api["free_quota"])
    print("  Daily limit: %s" % api["daily_limit"])
    print("  Access:      %s" % api["access_rule"])
    print("  Check-in:    %s" % ("yes" if api.get("needs_checkin") else "no"))
    print("  Card needed: %s" % ("yes" if api.get("needs_card") else "no"))
    if api.get("rule_note"):
        print("  Note:        %s" % api["rule_note"])


def find_one(apis, name):
    exact = [a for a in apis if a["name"].lower() == name.lower()]
    if exact:
        return exact[0]
    partial = [a for a in apis if name.lower() in a["name"].lower()]
    if len(partial) == 1:
        return partial[0]
    if len(partial) > 1:
        print("Ambiguous name %r; matches: %s"
              % (name, ", ".join(a["name"] for a in partial)), file=sys.stderr)
    else:
        print("No API named %r. Try: python3 freeapi.py search %s"
              % (name, name), file=sys.stderr)
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="freeapi.py",
        description="Query a curated directory of free APIs and their verified free quotas.")
    parser.add_argument("--data", default=DEFAULT_DATA,
                        help="path to apis.json (default: data/apis.json next to this script)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="list APIs, optionally filtered")
    p_list.add_argument("--category", help='e.g. "AI Models", "Financial Data"')
    p_list.add_argument("--no-checkin", action="store_true",
                        help="only APIs that need no daily check-in or points")
    p_list.add_argument("--no-card", action="store_true",
                        help="only APIs that need no payment method")
    p_list.add_argument("--active-only", action="store_true",
                        help="only entries with status 'active'")

    p_search = sub.add_parser("search", help="search names, quotas and notes by keyword")
    p_search.add_argument("keyword")

    p_show = sub.add_parser("show", help="show full details for one API")
    p_show.add_argument("name", help='API name, e.g. OpenRouter or "Google AI Studio (Gemini)"')

    sub.add_parser("categories", help="list categories with counts")

    args = parser.parse_args(argv)
    try:
        _meta, apis = load_apis(args.data)
    except (OSError, ValueError, KeyError) as exc:
        print("Could not load data file %s: %s" % (args.data, exc), file=sys.stderr)
        return 1

    if args.command == "list":
        print_table(apply_filters(apis, args.category, args.no_checkin,
                                  args.no_card, args.active_only))
    elif args.command == "search":
        print_table([a for a in apis if matches(a, args.keyword)])
    elif args.command == "show":
        api = find_one(apis, args.name)
        if api is None:
            return 1
        print_detail(api)
    elif args.command == "categories":
        counts = {}
        for api in apis:
            counts[api["category"]] = counts.get(api["category"], 0) + 1
        for category in sorted(counts):
            print("%-16s %d" % (category, counts[category]))
        print("%-16s %d" % ("TOTAL", len(apis)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
