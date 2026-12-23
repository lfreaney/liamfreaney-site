# liamfreaney-site

One page for liamfreaney.com: `index.html` + `style.css`. No build step, no tracking, no external fonts.

Live at liamfreaney.com since Dec 1 2026 (Vercel project prj_ssP3eAlFTbxCi56DsJTHxa81UrUC, made by dashboard upload). Since Dec 8 2026 Git-connected to snickeringpeach/liamfreaney-site (git remote "vercel"): `gh auth switch -u snickeringpeach && git push vercel HEAD:main && gh auth switch -u lfreaney` deploys. origin (lfreaney/liamfreaney-site) is the backup copy and does not deploy.

## Deploy

Nothing deploys until this runs (from the repo root, after review):

```
cd ~/Projects/liamfreaney-site && git add index.html README.md && git commit -m "Work section: current public pieces" && gh auth switch -u snickeringpeach && git push vercel HEAD:main && gh auth switch -u lfreaney && git push origin HEAD:main
```

Preview locally first: `open index.html` (no build step; links to /work, /writing, /cv need `cleanUrls`, so they resolve only on Vercel or with `npx vercel dev`).

## Dec 20 2026 — work section (deployed Dec 22 2026, with Providence, on the record restored first and the EarthArXiv preprint added)

claude-opus-5-5, effort medium. The home page's Work list now points to five public pieces, each line checked against the live page on Dec 20 2026: the wildfire forecast page (start10 numbers, 34 → 55 of 240, from its "gusts at every start" section; START10-CLAIM.md in wildfire-maptest exists), the right-whale risk field (v1), the 311 vote tally (32,559 reports), github.com/lfreaney/fsim-checks, and the Gazette. Providence, on the record and Inside the Line moved off the home list; both are still on /work.

## Notes

- The bio is a marked blank in index.html: `<!-- BIO: Liam writes this -->`.
- Education is commented out in index.html; the three lines are verbatim from the resume repo.
- Where each line on the page came from: ~/Projects/plan/maine-listing/B2828/SOURCES.md
