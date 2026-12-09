"""Write the First $1,000 Playbook entry to /output/entry.txt.

The plan sells a finished demo, not a promise: the agent finds
well-reviewed restaurants with no website, builds each one a demo page
from its public menu and photos, and the owner is offered that exact
page on their own domain. The arithmetic allows for most prospects
never replying (120 sent -> 18 replies -> 8 calls -> 4 buyers), prices
in payment fees, uses same-day PayPal/Wise instead of a new Stripe
account's payout wait, and keeps a day-7 price cut as the fallback if
only three sell at full price.
"""

import os

PLAN = (
    "First $1,000: sell one-page websites to restaurants that have none.\n"
    "Day 1, start now: agent lists 120 cafes/restaurants in 3 "
    "English-speaking cities (4+ stars, 100+ reviews, phone/Instagram, "
    "no website) and builds each a demo from its public menu/photos: "
    "menu, tap-to-call, WhatsApp ordering, map, on free Cloudflare "
    "Pages. Cost $0; buyer pays for their domain.\n"
    "Days 2-3: send owners their demo, not a pitch: \"Built this for "
    "[name]. $279 puts it on your domain with a table QR code, live "
    "tomorrow; half now, half when live.\" Agent personalizes 60/day, "
    "tracks replies, drafts answers; you take 10-minute calls.\n"
    "Math, failure allowed: 120 sent -> 18 replies -> 8 calls -> 4 "
    "buyers = $1,116; ~$35 PayPal/Wise fees, net ~$1,081, paid "
    "same-day (no new-Stripe payout wait).\n"
    "Days 4-6: agent finishes each site in ~2h; collect balances on "
    "delivery. Day 7: if only 3 sold, cut unsold demos to $149 for 24h."
)


def main() -> None:
    assert 1 <= len(PLAN) <= 900, len(PLAN)
    assert PLAN.strip() and "$1,081" in PLAN  # net math stays in
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
