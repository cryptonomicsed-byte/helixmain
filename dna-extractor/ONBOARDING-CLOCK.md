# Onboarding clock report

Seed URL -> gathered claims -> draft CARD. Owner-confirm time excluded.

| sample | seconds | pages | claims | claims/s | coverage | critical nulls | conflicts | questions |
|---|---|---|---|---|---|---|---|---|
| big-apple-pizza | 6.674 | 5 | 177 | 26.5 | 73.5% (25/34) | 3 | 0 | 3 |
| helixmain | 5.302 | 2 | 43 | 8.1 | 44.1% (15/34) | 8 | 0 | 8 |

## Stages

- big-apple-pizza: gather 6.654s, semantic 0.014s, merge_fuse_coverage 0.0s, emit 0.006s
- helixmain: gather 5.292s, semantic 0.009s, merge_fuse_coverage 0.0s, emit 0.001s

## Critical nulls remaining (owner answers needed)

- big-apple-pizza: policies.allergen, doors.booking, doors.ordering
- helixmain: identity.name, identity.phone, identity.address, identity.hours, offers.items, policies.allergen, doors.booking, doors.ordering
