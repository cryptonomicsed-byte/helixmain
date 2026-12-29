# Meantime pass — CARD-only eval, discovery drafts, directory query mock, owner worksheet

Local/mock only. No key, spending, outreach, push, or publish. Discovery files are drafts on disk, not deployed.

## CARD-only eval: 99/99 cases passed (PASS)

| card | cases | passed | failed |
|---|---|---|---|
| collette | 17 | 17 | 0 |
| kn-premier-realty | 19 | 19 | 0 |
| maracana-barbers | 15 | 15 | 0 |
| marios-pizza-orlando | 13 | 13 | 0 |
| nostlink | 19 | 19 | 0 |
| orlando-museum-of-art | 16 | 16 | 0 |

Cases per card: every critical null (refusal, stays null), every conflict (disclosed, never picked), sampled present fields (grounded value + draft status), unknown field (refusal), AI/draft disclosure present.

## Discovery drafts (per benchmark CARD, in `meantime/discovery/<slug>/`)
`llms.txt`, `robots.txt`, `sitemap.xml`, `.well-known/card.json`, `.well-known/agent-card.json` — generated from CARD claims only, nulls omitted/listed, marked DRAFT/not published.

## Directory taxonomy query mock

- `category=travel` -> ['maracana-barbers', 'nostlink', 'orlando-museum-of-art']
- `category=food` -> ['collette', 'kn-premier-realty', 'marios-pizza-orlando']
- `door=ordering` -> ['collette', 'marios-pizza-orlando']
- `door=booking` -> []
- `has offers.items` -> ['marios-pizza-orlando']
- `text=pizza` -> ['marios-pizza-orlando']

## NostLink owner-confirm worksheet
8 prioritized items (Jev mock priority, owner decides) in `nostlink-owner-worksheet.md` + answers template JSON compatible with owner_confirm.py.

1. identity.phone (mock priority 0.75)
2. identity.hours (mock priority 0.75)
3. policies.allergen (mock priority 0.75)
4. doors.booking (mock priority 0.75)
5. identity.name (mock priority 0.25)
6. identity.address (mock priority 0.25)
7. offers.items (mock priority 0.25)
8. doors.ordering (mock priority 0.25)

## Honest finding: taxonomy heuristic is weak
Directory query works mechanically, but inferred taxonomy is wrong on 4/6
benchmark CARDs (Collette travel -> food/restaurant, KN Premier real estate
-> food/restaurant, Maracana barbers -> travel/lodging, Orlando Museum ->
travel/agency; only Mario's food/restaurant/pizza and NostLink travel/agency
are right). Keyword semantic layer needs Jev/LLM classification or owner
confirm before directory taxonomy can be trusted. Query mock faithfully
surfaces the bad data instead of hiding it.
