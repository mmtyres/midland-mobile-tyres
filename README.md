# Midland Mobile Tyres — website

A fast, simple static website (plain HTML/CSS, no frameworks) for Midland Mobile Tyres:
24/7 mobile tyre fitting, puncture repairs, battery and roadside assistance across the Midlands and Shropshire.

## What's in the folder

| File / folder | What it is |
|---|---|
| `index.html` | Home page |
| `areas/*.html` | Local SEO pages: Telford, Shrewsbury, Wellington, Newport, Bridgnorth, Oakengates |
| `services/*.html` | A page for each service: tyre replacement, puncture repair, locking wheel nut removal, battery, emergency roadside |
| `css/styles.css` | All styling. Brand colours are at the top (`--yellow`, `--black`) |
| `js/main.js` | Mobile menu and reviews slider |
| `images/` | Van photo and flyer |
| `sitemap.xml`, `robots.txt` | Help Google find every page |
| `404.html` | "Page not found" page |
| `tools/content.py` | Customer reviews and service-page wording |
| `tools/build_site.py` | Optional: rebuilds every page after changing the phone number, web address or towns |

## Put it online with GitHub Pages (free)

1. Sign in at github.com and click **New repository**.
2. Name it **`midland-mobile-tyres`**, set it to **Public**, and click **Create repository**.
3. Click **uploading an existing file**, then drag in **everything inside this folder** (the `areas`, `css`, `js`, `images` and `tools` folders, the `.nojekyll` file, and the loose files). Skip the `.claude` folder, which is only for local previewing. Click **Commit changes**.
   - `.nojekyll` is hidden on a Mac. In Finder press **Cmd + Shift + .** to show it.
4. Go to **Settings → Pages**. Under *Build and deployment*, choose **Deploy from a branch**, branch **main**, folder **/ (root)**, then **Save**.
5. After a minute or two the site is live at `https://YOUR-USERNAME.github.io/midland-mobile-tyres/`.

The live site is at **https://midlandmobiletyres.org**. The address is set by `BASE_URL` in `tools/build_site.py`, and the `CNAME` file keeps the domain connected, so don't delete it.

## After it's live: get found on Google

1. **Google Business Profile** (business.google.com) — the single biggest win for a local trade. Set it up as a *service-area business* covering Telford, Shropshire and the Midlands, with the same phone number.
2. **Google Search Console** (search.google.com/search-console) — add the site, then submit `sitemap.xml`.
3. When new Google reviews come in, add them to the top of `REVIEWS` in `tools/content.py`, update the count and rebuild. Copy genuine reviews word for word.
4. Ask happy customers for Google reviews.
5. Add real job photos over time (replace files in `images/`, keep the same names, or update the `<img>` tags).

## Changing things

- **Phone number, towns, FAQs, page wording:** edit `tools/build_site.py`, then run `python3 tools/build_site.py`.
- **Colours / fonts / spacing:** edit `css/styles.css`.
- **Quick one-off text fix:** you can also just edit the `.html` file directly (but it'll be overwritten if you run the build script later).
