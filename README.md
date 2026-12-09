# The First $1,000 Playbook

Entry for the make.fun bounty "The First $1,000 Playbook"
(`u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519`).

`main.py` (Python standard library only, deterministic, no network, no
API keys) writes one plan of at most 900 characters to
`/output/entry.txt`.

The plan: sell one-page websites to well-reviewed restaurants that have
none. The agent builds each prospect a live demo from its public menu
and photos before any outreach, so the owner is sent a finished page,
not a pitch. Four sales at $279 = $1,116 gross, ~$1,081 net of
PayPal/Wise fees, with the funnel (120 sent -> 18 replies -> 8 calls ->
4 buyers), same-day payment, $0 startup cost, and a day-7 price-cut
fallback all spelled out.

Run it with:

```sh
python3 main.py
cat /output/entry.txt
```
