# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/kaankiziltug/logo-design-skill
- Source: https://github.com/kaankiziltug/logo-design-skill/tree/9e92d677c1c4b971c13f492d62d81a3de7d27442/skills/logo-design
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Sentences that told the assistant to open the logo files now point to the records or to files the user supplies.
- The `--refs-industry` option of `preview_sheet.py`, which opened the logo files, now stops with a message.

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- line 3:

  ````text
  - description: Professional logo and brand-mark design, from brief to production files. Guides discovery and the design brief, concept generation, choosing a mark type (wordmark, monogram, letterform, pictorial, abstract, emblem, mascot, combination), building clean geometric SVG logos, optical refinement, colour and typography, testing (16 px, one-colour, reversed, shelf test), client presentation, delivery variants and brand guidelines. Includes a searchable library of 1,400+ real-world SVG logos classified by type, technique, geometry and industry, plus scripts that audit SVGs and generate test sheets, presentation boards and export variants. Use this skill whenever the user wants a logo, logotype, wordmark, monogram, brand mark, symbol, app icon or favicon designed, redesigned, refreshed, critiqued or compared; asks for logo ideas or concepts; needs a design brief, logo guidelines, lockups or an identity system; or mentions branding a new company, product, app or project — even if they don't say the word "logo".
  + description: Professional logo and brand-mark design, from brief to production files. Guides discovery and the design brief, concept generation, choosing a mark type (wordmark, monogram, letterform, pictorial, abstract, emblem, mascot, combination), building clean geometric SVG logos, optical refinement, colour and typography, testing (16 px, one-colour, reversed, shelf test), client presentation, delivery variants and brand guidelines. Includes searchable records of 1,400+ real-world logos classified by type, technique, geometry and industry (the logo files are not included), plus scripts that audit SVGs and generate test sheets, presentation boards and export variants. Use this skill whenever the user wants a logo, logotype, wordmark, monogram, brand mark, symbol, app icon or favicon designed, redesigned, refreshed, critiqued or compared; asks for logo ideas or concepts; needs a design brief, logo guidelines, lockups or an identity system; or mentions branding a new company, product, app or project — even if they don't say the word "logo".
  ````

- after line 4: the notice line was added
- line 47:

  ````text
  - | `search_library.py` | Find reference logos by `--type`, `--technique`, `--geometry`, `--subject`, `--industry`, `--color`, `--mood`…; `--summary` shows a category's conventions; `--format paths` gives files to read |
  + | `search_library.py` | Find reference logos by `--type`, `--technique`, `--geometry`, `--subject`, `--industry`, `--color`, `--mood`…; `--summary` shows a category's conventions; `--format paths` prints names only, because the logo files are not in this copy |
  ````

- line 53:

  ````text
  - | `build_catalog.py` | Maintainers only: rebuild the library catalog |
  + | `build_catalog.py` | Maintainers only: rebuild the library catalog (cannot run in this copy) |
  ````

- line 72:

  ````text
  -    `search_library.py --industry <closest> --summary` (and look at a few files). The library skews to tech; for
  +    `search_library.py --industry <closest> --summary` (and read a few records). The library skews to tech; for
  ````

- line 86:

  ````text
  -   mark (`search_library.py --subject <thing>`), and study 3–5 exemplary files that use your technique to see how the
  +   mark (`search_library.py --subject <thing>`), and read the notes of 3–5 exemplary records that use your technique to see how the
  ````

- line 101:

  ````text
  - python3 scripts/preview_sheet.py concept-a.svg concept-b.svg concept-c.svg --refs-industry <industry> -o preview.html
  + python3 scripts/preview_sheet.py concept-a.svg concept-b.svg concept-c.svg --refs <competitor SVG files from the user> -o preview.html
  ````

- lines 113-114:

  ````text
  -   meet: no accidental notches, slivers, lumps or ink traps. (3) *Peer test* — put your mark next to 3–4 exemplary
  -   library marks at the same size (`preview_sheet.py yours.svg --refs <files from search_library.py --exemplary --format paths>`);
  +   meet: no accidental notches, slivers, lumps or ink traps. (3) *Peer test* — put your mark next to 3–4 strong
  +   marks the user supplies, at the same size (`preview_sheet.py yours.svg --refs <SVG files from the user>`);
  ````

- line 223:

  ````text
  - | `references/library-guide.md` | What's in the 1,400+ logo library, insights, curated examples by technique |
  + | `references/library-guide.md` | What's in the 1,400+ logo records, insights, curated examples by technique |
  ````


`references/library-guide.md`

- line 3:

  ````text
  - The skill ships with **1,400+ real-world SVG logos** (≈1,200 brands; 233 brands include both a full lockup and a
  + This copy has records that describe **1,400+ real-world logos**, not the logo files (≈1,200 brands; 233 brands include both a full lockup and a
  ````

- line 7:

  ````text
  - > **The logos are trademarks of their respective owners.** They are included only as study material.
  + > **The logos are trademarks of their respective owners.** The logo files are not in this copy.
  ````

- line 23:

  ````text
  -   svg/                  1,400+ logo files (brand.svg = full logo, brand-icon.svg = standalone symbol)
  ````

- line 27:

  ````text
  -   gallery.html          filterable visual browser for humans — open locally in a browser
  ````

- line 33:

  ````text
  - the shelf test from hand-picked files with `preview_sheet.py --refs …`, and rely on your own knowledge of the
  + the shelf test from files the user supplies with `preview_sheet.py --refs …`, and rely on your own knowledge of the
  ````

- line 38:

  ````text
  - - **Study a technique before using it**: pull 5–8 exemplary files and *read the SVG* to see how the geometry is
  + - **Study a technique before using it**: pull 5–8 exemplary records and read their notes to see how the geometry is
  ````

- line 40:

  ````text
  -   `python3 scripts/search_library.py --technique negative-space --exemplary --format paths`
  +   `python3 scripts/search_library.py --technique negative-space --exemplary --format table`
  ````

- line 45:

  ````text
  -   `python3 scripts/preview_sheet.py concept.svg --refs-industry developer-tools -o shelf.html`
  +   `python3 scripts/preview_sheet.py concept.svg --refs competitor-a.svg competitor-b.svg -o shelf.html`
  ````

- line 87:

  ````text
  - Every file below is in `assets/library/svg/`. Read them as SVG to study construction.
  + The files named below are not in this copy; the notes say how each mark is built.
  ````

- line 162:

  ````text
  - To add logos: place SVGs in `assets/library/svg/`, append classification objects with the same keys to
  + `build_catalog.py` cannot run in this copy, because the logo files are not included. In the author's repository: place SVGs in `assets/library/svg/`, append classification objects with the same keys to
  ````


`references/mark-types.md`

- line 5:

  ````text
  - `python3 scripts/search_library.py --type <type> --exemplary --format paths`.
  + `python3 scripts/search_library.py --type <type> --exemplary --format table`.
  ````


`references/testing-checklist.md`

- line 40:

  ````text
  - - [ ] **Peer test**: next to 3–4 exemplary library marks at the same size, yours looks equally resolved.
  + - [ ] **Peer test**: next to 3–4 strong marks the user supplies at the same size, yours looks equally resolved.
  ````

- line 43:

  ````text
  - - [ ] **Shelf test**: placed among competitors (`preview_sheet.py --refs-industry <industry>`), it stands out
  + - [ ] **Shelf test**: placed among competitors (`preview_sheet.py --refs <competitor SVG files>`), it stands out
  ````


`scripts/preview_sheet.py`

- line 227:

  ````text
  -         refs += refs_for_industry(a.refs_industry, a.refs_count)
  +         ap.error("--refs-industry is not available in AgentTask's copy, because the logo files are not included. Pass your own files with --refs.")
  ````


`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

- `assets/library/svg/` (1432 logo files). The author's `TRADEMARKS.md` says the MIT licence does not apply to them.
- `assets/library/gallery.html`, a page that only shows those files.

## Needs

- Python 3, without extra packages.
- A browser or another picture renderer already on the computer, to turn drawings into pictures.
