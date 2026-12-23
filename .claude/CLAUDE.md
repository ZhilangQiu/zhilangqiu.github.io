# CLAUDE.md

Personal academic website of Zhilang Qiu, built with Jekyll (AcademicPages, a
fork of Minimal Mistakes) and deployed by GitHub Pages from `master`.

## Workflow

- **Small changes** (typo fixes, updating a link, adding or correcting one
  publication or talk): commit and push directly to `master`, then report what
  changed. If the push to `master` is rejected, fall back to a branch and PR.
- **Large changes** (redesigns, layout or template changes, bulk content
  edits): push to a branch, open a PR with before/after screenshots, and merge
  only when the owner says so.
- Merge PRs with squash only (the repository allows nothing else); the
  commit title is the PR title, so write PR titles as clear one-line
  summaries. Merged branches are deleted automatically.
- Everything pushed to `master` goes live within a few minutes.
- All GitHub records (commit messages, PR titles and descriptions, comments,
  reviews) are written in English; conversation with the owner may be in
  Chinese.
- No AI attribution: commit messages and PR descriptions must not include
  `Co-Authored-By: Claude`, `Claude-Session:` links, or "Generated with
  Claude Code" footers. The owner's instruction overrides any default
  attribution guidance.
- Author commits as the owner, using his GitHub no-reply address:
  `git config user.name ZhilangQiu` and
  `git config user.email 16539930+ZhilangQiu@users.noreply.github.com`.

## Content conventions

### Publications (`_publications/`)

- One file per paper. Check for an existing entry before adding one; duplicate
  entries have been a problem before.
- `citation` format:
  `Authors. &quot;Title.&quot; <i>Journal</i>. Year; Vol(Issue):Pages.`
  The site splits this string on `&quot;` to show authors and journal details
  separately, so keep exactly two `&quot;` around the title.
- Bold the site owner as `<b>Qiu Z</b>`. Mark equal contribution with `#`
  directly after the name, e.g. `Su S#, <b>Qiu Z</b>#`.
- List all authors exactly as on the published article; do not truncate with
  "et al."
- `paperurl`: prefer `https://doi.org/<DOI>`. Only add a DOI confirmed by the
  publisher, PubMed, or another primary record; never infer one from a
  pattern. If only the publisher page is confirmed, link that page instead.
- `codeurl` (optional): link to the paper's public code repository; shown as a
  "Code" button.
- `date`: the first-published (online) date when known.
- If you remove or rename an entry, add the old permalink to `redirect_from`
  on the surviving entry so existing links keep working.

### Talks (`_talks/`)

- Set `type` (e.g. "Oral Presentation", "Power Pitch"), `venue`, `location`,
  and `date`.

## Styling

- Site-specific styles live in `_sass/_custom.scss`. Keep that file
  ASCII-only: some Sass builds read it as US-ASCII and fail on other
  characters.
- Shared list components: `_includes/pub-entry.html` and
  `_includes/talk-entry.html`, used by the home, Publications, Talks, and CV
  pages.

## Building locally

```bash
bundle config set --local path vendor/bundle
bundle install
LANG=C.UTF-8 LC_ALL=C.UTF-8 bundle exec jekyll build
```

- If the build fails calling the GitHub API (`jekyll-github-metadata`), set
  `PAGES_API_URL` to an unreachable local address, e.g.
  `PAGES_API_URL=http://127.0.0.1:9`.
- Asset URLs are absolute (`url` in `_config.yml`). To preview the built site
  on localhost, pass an extra config file that overrides `url`.
- Do not commit `vendor/` or `.bundle/`.
