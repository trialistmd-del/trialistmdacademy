# TrialistMD Academy

Clinical trial education platform: content-driven modules, quizzes, progress tracking, email sign-in and verifiable PDF certificates.

Stack: Next.js 15 (App Router) · PostgreSQL (Supabase works) · Resend for email · pdf-lib for certificates. Free at launch; no payments.

---

## 1. Run it locally (no accounts needed)

```bash
npm install
npm run dev            # http://localhost:3000
```

Without `DATABASE_URL` the app uses a JSON file (`.data/dev-db.json`). Without `RESEND_API_KEY`, emails are printed to the terminal and saved in `.data/outbox/`, so you can copy the sign-in code from there. To make yourself admin locally, run `ADMIN_EMAILS=you@example.com npm run dev`.

## 2. Deploy (about 30 minutes)

1. **Database.** Create a Supabase project (or any Postgres 14+). In the SQL editor, run `db/schema.sql`. Copy the connection string (transaction pooler, port 6543).
2. **Email.** Create a Resend account, verify your sending domain (for example `trialistmd.com`) and create an API key.
3. **Hosting.** Push this folder to a GitHub repository and import it in Vercel (or any Node host). Set the variables from `.env.example`: `DATABASE_URL`, `SESSION_SECRET`, `RESEND_API_KEY`, `EMAIL_FROM`, `SITE_URL`, `ADMIN_EMAILS`.
4. **Domain.** Point a subdomain such as `academy.trialistmd.com` at the host and set `SITE_URL` to match.
5. Sign in with an address listed in `ADMIN_EMAILS`. You'll get the admin role and see **Admin** in the menu.

`npm run build` runs the content check first, so a broken content file stops the deploy instead of breaking the live site.

## 3. Adding content (no code changes)

Everything a learner sees comes from `content/`:

```
content/
  manifest.json            course, categories, ordered module list, tools, "coming soon" cards
  glossary.json            term → plain-language definition (hover/tap tooltips)
  modules/<id>.md          one file per module
  figures/<id>.svg         diagrams and illustrations, referenced by id
  tools/<id>.json          calculators: input and output schema + engine name
```

### Add a module = one file + one manifest line

1. Create `content/modules/biostatistics-essentials.md` (copy an existing module as a template).
2. Add `{ "id": "biostatistics-essentials", "file": "modules/biostatistics-essentials.md" }` to `modules` in `content/manifest.json`.
3. Run `npm run check:content`.

Every published module with `"required": true` (the default) counts toward the certificate. To publish a module without changing who already holds a certificate, set `"required": false`. Use `"status": "draft"` to hide a module.

### Module file format

```markdown
---
id: biostatistics-essentials        # must match the manifest id
title: Biostatistics essentials
category: biostatistics             # one of the manifest categories
minutes: 40
summary: One or two sentences for cards.
illustration: some-figure-id        # optional, shown at the top
passMark: 70                        # default 70
reviewedBy: Your name               # optional, shown under sources
updated: 2027-01-15
objectives:
  - First learning objective.
references:
  - "Author A, et al. Journal 2020;1:1–10. doi:…"
quiz:                               # 5 to 10 questions
  - id: q1
    type: mcq
    prompt: Question text?
    options: [Option A, Option B, Option C, Option D]
    answer: 1                       # index of the correct option, starting at 0
    explanation: One line shown after the learner answers.
  - id: q2
    type: tf
    prompt: A true/false statement.
    answer: true
    explanation: Why.
---

## First section title {#optional-anchor}

Paragraphs in Markdown. Glossary terms: [[hazard ratio]] or [[shown text|glossary key]].

{{figure:km-curves|Caption shown under the figure.}}

:::callout Example: a trial name
Callout text in Markdown.
:::

## Second section title
```

Each `## ` heading starts a section, and reading progress is tracked per section. Figures are inline SVG files in `content/figures/`. Give them a `<title>` (and `<desc>`) so screen readers can describe them.

### Add a calculator

Create `content/tools/<id>.json` with `inputs`, `outputs`, an `engine` name and a `group`, then list it under `tools` in the manifest. The group (one of `toolGroups` in the manifest: sample size, first-in-human, PK and dosing, phase 2, effect measures, analysis, trial execution, library) decides where the tool appears in the **Tools** dropdown in the top menu and on the Tools page. Links to calculators that live inside library pages go under `toolLinks` (`href` must point to an element id on the page; `npm run check:content` verifies it).

There are 30 engines in `lib/tools.ts` (sample size for means, proportions, survival, non-inferiority, equivalence, single-arm, cluster, crossover and bioequivalence; first-in-human HED/MRSD and MABEL; 3+3; BSA; half-life; loading dose; renal function; Simon two-stage; exact CI; rare AEs; risk measures; HR to medians; group-sequential boundaries; Holm/Hochberg; recruitment, sites, screening funnel, event projection, timelines, drug supply and visit windows). `npm run test:tools` checks them against published values (for example Simon 1989 Table 1, Schoenfeld events, CKD-EPI 2021); `python scripts/e2e_tools.py` checks the menu and every tool page in a browser. A calculator that needs new maths takes one function in `lib/tools.ts`; that is the only kind of addition that needs code.

### Editing in the admin area

**Admin → Edit** opens a module's full source. Saving checks it against the same rules and stores the edited version in the database, where it replaces the file version on the site immediately. **Revert** goes back to the file. Copy edits you want to keep into the repository file so they are version-controlled. New modules are added as files.

## 4. Accounts, progress and certificates

- **Sign-in:** the learner enters an email (and a name the first time) and receives a 6-digit code plus a one-click link, valid for 15 minutes. Limits: 5 code attempts, one email per minute. Sessions last 30 days.
  - Only hashes of codes are stored.
  - The link opens a confirmation page first, so email scanners can't use it up.
- **Progress:**
  - A section counts as read once it has been scrolled into view. Learners can resume from the last section.
  - A module is complete when its quiz is passed (default 70%). Retakes are unlimited and the best score is kept.
  - Answers are checked on the server, and the first answer to each question is final within an attempt.
- **Certificate:**
  - Issued automatically when every required module is passed, with a unique ID such as `TMD-7K3Q-9XPA-2M`.
  - Emailed as a PDF and downloadable from the dashboard.
  - Anyone can check it at `/verify`, which shows only the name, course and date.
- **Deletion:** under **Account**, the learner types their email to confirm. This deletes the account, progress, attempts and certificate record. The certificate then stops verifying.

## 5. What is stored

Only the following, all in `db/schema.sql`: name, email, reading progress, quiz attempts and scores, completions, certificate records, admin-edited module text and pending sign-in codes. There are no analytics or tracking cookies. The privacy notice (`/privacy`) and terms (`/terms`) are drafts and should be reviewed by a qualified adviser before launch.

## 6. Testing

```bash
npm test                                    # content check (incl. counts in page copy), calculator engines, quiz answer keys
npm run test:embedded                       # Playwright: every calculator embedded in the library pages (serves public/ itself)
ALLOW_DEV_STORE=1 ADMIN_EMAILS=admin@example.com SITE_URL=http://localhost:3000 npm run build && npx next start &
python3 scripts/e2e_test.py                 # Playwright: full learner journey + axe WCAG A/AA checks
python3 scripts/e2e_features.py             # library counts, sample quiz, demo certificate, search, homepage tools
```

What the automated checks cover:

- **Counts in page copy** (`scripts/check-counts.ts`, run by `check:content` and so before every build): every
  "N modules / volumes" in course descriptions, library blurbs and series index pages must match the data, and
  pages under `app/` and `components/` may not contain a typed count at all; they must compute it.
- **Standalone calculators** (`npm run test:tools`): every engine has at least one published or hand-computed
  reference value (the run fails if a new engine has none), every tool gives finite results at its defaults, and
  no input at its minimum or maximum makes the engine throw.
- **Embedded calculators** (`npm run test:embedded`): all library calculators load without script errors, show a
  result with defaults, never show NaN/undefined/Infinity, and every input changes the result. Inputs that only
  matter in another mode are listed, with the reason, in `CONDITIONAL` at the top of the script.
- **Quiz answer keys** (`npm run test:quiz`): every answer is a valid option, options are distinct, every
  question has an explanation and a valid review section, no prompt is repeated across modules, no module has
  every answer in the same position, and the guest sample quiz never copies a graded question.

The end-to-end test covers:
- signing up with a code and with a magic link
- reading, failing then passing a quiz
- progress after signing out and back in
- receiving and downloading the certificate
- public verification
- admin report, edit and revert
- the sample-size tool
- mobile layout
- account deletion
- axe accessibility checks on the main pages

## 7. Phase status

| Phase | Scope | Status |
|---|---|---|
| 1 | Home, foundations course, quizzes, progress, email sign-in, certificate | Done |
| 2 | Admin editor and learner report, verification page, learner dashboard | Done (the editor works on existing modules; new modules are added as files) |
| 3 | Calculators, chart reading, more designs, search | Done: standalone and library calculators, Reading Trial Charts, More Trial Designs, site search with filters, guest sample quiz, demo certificate on /verify |
| 4 | Biostatistics essentials | On the roadmap (listed in `comingSoon` in the manifest; shown in the site footer) |

## Reference library

The **Library** pages (`/library`) are static HTML in `public/library/`, built from the scripts in
`library-source/`. To change a volume or module, edit its source file and run
`python library-source/build_library.py`, or ask Claude to do it. See `library-source/README.md`.

## Courses and certificates

`content/manifest.json` lists six courses. Each module belongs to one course (`"course"`), and passing
every quiz in a course issues that course's certificate (PDF, emailed, verifiable at `/verify`).

| Course | Modules | Source |
|---|---|---|
| Clinical Trial Foundations | 3 lessons | `content/modules/*.md` (editable in Admin) |
| Oncology Trial Designs | 13 library volumes | `library-source/` → `content/library/onc-*.json` |
| Non-oncology Trial Designs | 16 library volumes | `library-source/` → `content/library/non-*.json` |
| Regulatory Approval Pathways | 10 library modules | `library-source/` → `content/library/reg-*.json` |
| Reading Trial Charts | 14 library modules | `library-source/charts/` → `content/library/chr-*.json` |
| More Trial Designs | 12 library modules | `library-source/designs/` → `content/library/mtd-*.json` |

Library modules are static pages in `public/library/` restyled in the Academy design; `/modules/<id>`
redirects to them, and their quizzes use the same quiz and certificate engine as the lessons.

## Quiz remediation and trial registry links

- Every quiz question can carry `section` (a section id of its module). When a learner answers wrongly, the
  feedback links to that section (new tab, so the quiz is kept) and the question is added to
  **My learning → Review missed topics**, stored in the browser (`lib/missed.ts`). It clears when answered correctly later.
- Library quizzes get `section` automatically at build time (`library-source/lib/quiz_sections.py`, word overlap with each
  section). Lesson modules are matched at request time (`lib/remediation.ts`). Set `section` by hand in a quiz file to override.
- `library-source/registry.json` maps a cited DOI to its ClinicalTrials.gov ID; the build adds the registry link after that
  DOI and turns bare NCT numbers into links. Add a pair only after checking the registry record.
- The reviewer line on each library page is `REVIEWER` / `REVIEWED` at the top of `library-source/build_library.py`.
- Test: `python3 scripts/e2e_remediation.py` (demo server running).
