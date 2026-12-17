# Research Funding Opportunities

Opportunity-matched grant teams for NYU Grossman School of Medicine —
Cell Biology, Institute for Systems Genetics, Pathology, Biochemistry and
Molecular Pharmacology, and Microbiology.

**Live site:** https://ben-tenoever.github.io/grants

## Contents

| File | What it is |
|---|---|
| `index.html` | The current slate. Self-contained; no build step, no dependencies. |
| `opportunities-2027.html` | The 2027 opportunity set and its matched team proposals. |
| `faculty-profiles.html` | Every intake profile, rendered from `data/faculty_profiles.json`. |
| `conjectures.html` | Claude Conjectures matched to primary Microbiology faculty, plus how to apply and the searchable catalog, rendered from `data/conjectures.json`. |
| `data/opportunities_2026.json` | Curated open opportunities with agency, deadline, award size and source URL. |
| `data/teams_2026.json` | The submissions: title, tier, contact PI, team with roles, aims with named owners, rationale, gating next step. |

## 2026 slate

50 submissions — 12 large multi-project teams, 8 mid-scale,
8 focused pairs and 22 single-investigator proposals — across 27
opportunities from NIH, NSF, CDC, FDA, ARPA-H, DARPA, DoD and the Gates
Foundation. 176 aims, each with a named owner. Opportunities verified against
primary sources on 7 September 2026 and refreshed against grants.gov on
30 September 2026.

The page also carries an HHMI section covering all five HHMI competitions by
career stage. The two faculty programmes, Freeman Hrabowski Scholars and
HHMI Investigator, are documented there in full; the postdoctoral and graduate
awards are cross-linked to the fellowship pages.

## Updating

`index.html` carries its data inline so the page works standalone. To refresh,
regenerate both the page and the JSON together, replace all three files, and
commit. Deadline countdowns compute in the browser against the current date, so
an un-refreshed page still shows honest "days left" figures and drops items whose
dates have passed.

Future cycles go in subdirectories (`/grants/2027`) so this URL never changes.

## Related sites

Part of the AI Grant and Collaboration Initiative:
https://ben-tenoever.github.io/grant-teams-hub/

## 2027 set

50 opportunities tracked and 17 matched team proposals, drawing on 20 named faculty.
Opportunities were refreshed on 11 December 2026 and every open item was re-verified
against its own Grants.gov record on 16 December 2026.

This product uses the Grants.gov API but is not endorsed or certified by the
U.S. Department of Health and Human Services.

## Roster, as of 16 December 2026

45 faculty across the five groups, 26 with complete structured profiles and 19 with a
research summary only.

- **Kenneth Stapleford removed entirely**, having left NYU, including the cross-references
  to him in other laboratories' complementary-areas fields.
- **Jeffrey N. Weiser carried as Microbiology**, not ISG.
- **J. Maximilian Fels added** with a full structured profile, from material supplied by the
  laboratory on 16 December 2026, and matched across the 2027 set (T06, T07, T14, T15, T17).

One correction carried into both pages: Grants.gov returns PAR-27-082, the NIAID
Investigator-Initiated Program Project, as closed on 7 December 2026. The viral-bacterial
synergy programme has been rebuilt on the NIH Parent P01, PA-27-061, as T16.
