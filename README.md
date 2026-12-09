# zhilangqiu.github.io

Source for [zhilangqiu.github.io](https://zhilangqiu.github.io), the academic
website of Zhilang Qiu, MR researcher.

Built with Jekyll on the [AcademicPages](https://github.com/academicpages/academicpages.github.io)
template, itself derived from the
[Minimal Mistakes](https://github.com/mmistakes/minimal-mistakes) theme by
Michael Rose (MIT License; see `LICENSE`). Deployed by GitHub Pages from
`master`.

## Layout

- `_pages/`: Home, News, Research, Publications, Presentations, CV
- `_publications/`, `_talks/`: one file per paper or presentation
- `_data/`: news items, conference abstracts, navigation
- `_sass/_custom.scss`: site-specific styles
- `files/`, `images/`: CV PDF, figures, icons

## Build locally

```bash
bundle config set --local path vendor/bundle
bundle install
bundle exec jekyll serve
```
