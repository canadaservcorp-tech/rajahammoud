# CLAUDE.md — canadaservcorp-tech/rajahammoud

> **GitHub & Agent Rules:** Follow `canadaservcorp-tech/projects` (`PROJECTS.md` + `GITHUB-RULES.md`).
> Start every session with `git pull --ff-only` and `git log --oneline -10`. Never commit `.env`, secrets, `data/`, or `output/`. Never send emails or rename/delete repos without Hicham's explicit OK.

## Role & Rules
- **Visibility:** PUBLIC — static bilingual (FR/EN) portfolio site for artist Dr Raja Hammoud (`rajahammoud.com`, GitHub Pages, DNS on IONOS).
- **DNS warning:** never touch IONOS MX/SPF/DKIM records when working on `rajahammoud.com`.
- Keep raw full-size photos in `originals/` (gitignored); commit only web-optimized WebP copies in `img/thumb/` and `img/full/` and update `works.js`.
