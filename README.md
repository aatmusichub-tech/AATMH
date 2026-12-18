# All About The Music Hub website

The website for All About The Music Hub CIC: www.allaboutthemusichub.org

Every push to the `main` branch rebuilds the site and publishes it to GitHub Pages automatically (see `.github/workflows/deploy.yml`). The Actions tab shows each deployment.

## How it's organised
- `tools/build.py`: all page content and layout live here. Edit text, events or links here, then the build writes the pages.
- `site/`: the built pages plus `styles.css`, `site.js` and `logo.png`. Edit `styles.css` and `site.js` directly.
- The folders inside `site/` such as `what-s-on/` and `christmas-baskets/` send old addresses from the previous site to the new pages.

To preview locally: `python tools/build.py`, then open `site/index.html` in a browser.

## Forms
- **Mailing list** forms post to MailerLite "Website form" (General group, double opt-in). The "I am a…" answer goes to the subscriber field `type`.
- **Volunteer** form (Community page) posts to MailerLite "Volunteer for community projects" (Community volunteers group), filling `how_i_can_help` and `availability`.
- **Enquiry** form (Contact page) opens the visitor's email app addressed to hello@allaboutthemusichub.org. If they tick "Keep me updated", they are also subscribed through MailerLite "Message" (Students, Teachers and General groups, double opt-in).
- If test signups don't arrive, check that both forms are switched on in MailerLite under Forms > Embedded forms.

## One-time setup

### 1. Turn on GitHub Pages
Repo **Settings > Pages > Build and deployment > Source: GitHub Actions**. Then open the **Actions** tab and re-run "Deploy website" (or push any change). The site appears at `https://aatmusichub-tech.github.io/AATMH/` (the address is shown under Settings > Pages).

### 2. Before switching the domain
Paste the Privacy policy and Legal notice text from the old site into `tools/build.py` (search for "To be completed").

### 3. Connect allaboutthemusichub.org
1. In **Settings > Pages > Custom domain**, enter `www.allaboutthemusichub.org` and save.
2. Where the domain's DNS is managed (your registrar, or SiteHub), set:
   - `www`: **CNAME** to `aatmusichub-tech.github.io`
   - `@` (the bare domain): four **A** records: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - Remove any old A/CNAME records that point to SiteHub.
   - **Leave MX records alone**, or your @allaboutthemusichub.org email will stop.
3. Wait for DNS to update (minutes to 24 hours), then tick **Enforce HTTPS** in Settings > Pages.
4. Once the new site is live, cancel the SiteHub plan.
