# Profile image assets

- `profile.jpg` — the portrait used in the hero/profile card. If this file is
  removed, `script.js` falls back to `profile-placeholder.svg` automatically.
- `profile-og.jpg` — the 1200×630 image used by LinkedIn, Slack, Facebook and
  other link previews through the `og:image` and `twitter:image` tags in
  `index.html`.
- `profile-placeholder.svg` — fallback shown when no portrait is available.
- `favicon.svg` — browser tab icon.

Replace `profile.jpg` with a new portrait when needed, then regenerate the
social-preview image from the project root:

```sh
python3 build-og.py
```

A square image around 800 × 800 px or larger works best. The page uses
`object-fit: cover`, so a portrait crop is also fine.
