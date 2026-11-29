# Notes for Claude

- Owner: Patrick (often on iPad). Plain-English explanations, short PR descriptions.
- Work on a branch and open a PR; Patrick merges. The site itself commits `data/progress.json` straight to main when he ticks things off; that is expected.
- Before changing `data/progress.json` in a PR, check main for newer progress saves so you don't overwrite them.
- Never copy GTABASE (or other sites') map tiles or pin data. Map and pins are our own.
- The site is password-locked (StatiCrypt). Never put the password anywhere in the repo.
- Run `python -m unittest discover -s tests` before pushing.
- Goal: the most comprehensive GTA VI 100% tracker there is. When you add data from a guide that isn't already in `sources` in `data/catalog.json`, add it there (group, "Site: page title", exact https URL you read, what it was used for). The site's Sources tab shows this list.
