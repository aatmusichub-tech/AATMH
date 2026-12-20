# All About The Music Hub website

The website for All About The Music Hub CIC: www.allaboutthemusichub.org

The site is hosted on the Plesk server. Every push to the `main` branch triggers a GitHub webhook, and Plesk pulls the changes into `httpdocs`. The domain's document root is `httpdocs/site`.

## How it's organised
- `tools/build.py`: all page content and layout live here. Edit text, events or links here, then the build writes the pages.
- `site/`: the built pages plus `styles.css`, `site.js` and `logo.png`. Edit `styles.css` and `site.js` directly.
- The folders inside `site/` such as `what-s-on/`, `christmas-baskets/` and `events-item/...` forward old addresses from the previous site to the new pages.

To preview locally: `python tools/build.py`, then open `site/index.html` in a browser.

## Forms
- **Mailing list** forms post to MailerLite "Website form" (General group, double opt-in). The "I am a…" answer goes to the subscriber field `type`.
- **Volunteer** form (Community page) posts to MailerLite "Volunteer for community projects" (Community volunteers group), filling `how_i_can_help` and `availability`.
- **Concerts** page (`concerts.html`) records the heritage concerts and The Sound Exchange podcast; old SiteHub event addresses forward to its sections.
- **Melody & Mindfulness** form (Melody & Mindfulness page) posts to MailerLite "Melody & Mindfulness website signup" (Melody & Mindfulness group, double opt-in). Area goes to `city`; the interest tick boxes are joined into `mm_interest`.
- **Enquiry** form (Contact page) opens the visitor's email app addressed to hello@allaboutthemusichub.org. If they tick "Keep me updated", they are also subscribed through MailerLite "Message" (Students, Teachers and General groups, double opt-in).
- If test signups don't arrive, check that both forms are switched on in MailerLite under Forms > Embedded forms.

## Hosting setup (done 18 Dec 2026)
- Plesk > Git: remote repository `https://github.com/aatmusichub-tech/AATMH.git`, deployment mode Automatic, path `/httpdocs`.
- Plesk > Hosting: document root `httpdocs/site`.
- GitHub > Settings > Webhooks: Plesk's webhook URL, push events.
- The old SiteHub site was archived (zip, 18 Dec 2026). Its files also remain in `httpdocs` outside `site/`.
