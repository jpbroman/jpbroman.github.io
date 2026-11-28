# Peter Broman — portfolio site

A dependency-free static web page presenting Peter Broman’s expertise, experience,
education and contact details in an employer-friendly format.

The site is configured for **<https://jpbroman.github.io/>**.

## Open the site

Open `index.html` in a browser, or serve the folder locally:

```sh
cd /home/peter/Skrivbord/peter-broman-portfolio
python3 -m http.server 8080
```

Then visit <http://localhost:8080>.

## Publish on GitHub Pages

1. Create a public GitHub repository named `jpbroman.github.io`.
2. Push this folder to the `main` branch.
3. In GitHub, open **Settings → Pages**.
4. Select **Deploy from a branch**, then `main` and `/(root)`.
5. Save and wait a few minutes for the site to appear.

The canonical URL, Open Graph tags, `robots.txt` and `sitemap.xml` already point to
`https://jpbroman.github.io/`.

After publishing, verify the site in **Google Search Console** and **Bing Webmaster Tools**,
request indexing of the homepage, and submit:

```text
https://jpbroman.github.io/sitemap.xml
```

## Profile picture

The page uses `assets/profile.jpg` and switches to `assets/profile-placeholder.svg`
automatically if the JPEG is missing. Replace the JPEG with a new portrait when needed.

A square image around 800 × 800 px or larger works best. The page uses
`object-fit: cover`, so a portrait crop is also fine.

Regenerate the social-preview image after replacing the portrait:

```sh
python3 build-og.py
```

See [`assets/README.md`](assets/README.md) for details.

## Downloadable CV

The site links to `downloads/Peter_Broman_CV_EN.pdf`.

The editable source is `cv/Peter_Broman_CV.md`. After editing it, regenerate both
the printable HTML and PDF with:

```sh
python3 build-cv.py
```

This uses Python `markdown` and headless Google Chrome, both available on this machine.

## Files

- `index.html` — page structure, content, metadata and structured data
- `styles.css` — responsive visual design
- `script.js` — scroll reveal, active navigation, profile-image fallback
- `build-cv.py` — regenerates printable CV HTML and PDF
- `build-og.py` — regenerates the 1200×630 social-preview image
- `robots.txt` — allows indexing and points to the sitemap
- `sitemap.xml` — public URLs for search engines
- `cv/` — CV source and printable HTML
- `downloads/` — downloadable PDF
- `assets/` — profile picture, social-preview image, placeholder and favicon
