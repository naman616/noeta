# Noeta Advisory website

The website of **Noeta Advisory**, a UAE advisory firm. It covers accounting, VAT, corporate tax, transfer pricing, structuring, business setup and compliance under one roof, from DIFC, Dubai.

> Every business question, one trusted adviser.

This is a plain static site: 58 pages of HTML, CSS and JavaScript. There is no framework, no build step and no database, so it can be opened locally or hosted anywhere.

## Quick start

- **Open it locally:** double-click `index.html`. Everything works offline, except the links that go out to WhatsApp, email, Google Maps and LinkedIn.
- **Serve it locally (optional):** run `python -m http.server 8000` in this folder, then open http://localhost:8000.

## Folder structure

```
index.html              Home page
services.html           All 16 service areas, with a search box
services/               One page for each service (scope, who it is for, deadlines, related notes)
business-setup.html     Mainland, free zone, DIFC, ADGM and offshore, plus a 90-day roadmap
packages.html           Service packages
deadlines.html          UAE tax and compliance calendar (filters, countdowns, add to calendar)
insights.html           Index of insight notes
insights/               26 insight articles
about.html  faq.html  contact.html  book.html  thank-you.html  404.html
privacy.html  terms.html  disclaimer.html  cookies.html   Legal pages
assets/css/             site.css (styles) and fonts.css (embedded fonts)
assets/js/              site.js (interactions) and deadlines.js (deadline data)
assets/img/             Favicons, social share image, hero portrait
assets/docs/            Corporate profile and Scope of Services PDFs
developer-source/       build.py and content.py, the page generator
DESIGN.md               Design system and guidelines
sitemap.xml  robots.txt
```

## Design

The design is called "Clear Water". It uses a deep teal gradient, Instrument Sans with an Instrument Serif italic accent, pill buttons, glass cards and an arched hero. All the rules are in **[DESIGN.md](DESIGN.md)**: colours, type scale, spacing, components, motion, imagery and accessibility. Follow it for any new page or change.

The fonts are embedded as base64 in `assets/css/fonts.css`, so nothing is loaded from Google and the fonts also work over `file://`.

## Updating content

- **Deadlines:** edit `assets/js/deadlines.js`, which has one entry per date. Past dates hide themselves automatically.
- **Insights:** an insight dated in the future stays hidden until its date arrives.
- **Page text:** edit the HTML directly for small changes. For bigger changes, regenerate the pages with `developer-source/build.py`. It reads the master content files (the service list `services_data.py`, the deadline calendar `.xlsx` and the LinkedIn posts `.txt`), which are kept outside this repository:

  ```
  python developer-source/build.py <services_data.py> <deadlines.xlsx> <posts.txt> <output-folder>
  ```

## Contact form

There is no server. The form opens the visitor's own email app, addressed to info@noeta.ae, or opens WhatsApp on +971 55 876 3398 (also the phone number), with the message already filled in. To receive submissions directly instead, connect the form (`form[data-enquiry]`, handled in `assets/js/site.js`) to Formspree, Netlify Forms or Zoho Forms.

## Deployment

**GitHub Pages:** go to Settings > Pages, set "Deploy from a branch", choose `main` and `/ (root)`, then Save. The site is published at `https://naman616.github.io/noeta/`.

**Any static host** (Netlify, Cloudflare Pages, Vercel, or cPanel's `public_html`): upload the whole folder as it is.

**Custom domain (noeta.ae):**
1. Point the DNS A or CNAME record at the host and turn on HTTPS.
2. Do not change the domain's MX (email) records.
3. `sitemap.xml` and `robots.txt` already use `https://noeta.ae/`.
4. On GitHub Pages, also add the domain under Settings > Pages, which creates a `CNAME` file.

## To-do before launch

- [x] Privacy Policy and Terms of Use written (December 2026)
- [x] Business hours (Mon to Fri, 9:00 to 18:00) and the DIFC, Dubai address confirmed
- [ ] Make sure the info@noeta.ae mailbox is live
- [ ] Connect the custom domain (noeta.ae) when ready
- [ ] Confirm the packages and the "from AED 3,600 / year" accounting price
- [ ] Optional: add a booking widget (Zoho Bookings or Calendly) on `book.html`
- [ ] Optional: analytics (if GA4 is added, add a cookie consent banner first)

## Content rules

- Brand-only voice: always "we / us", with no personal names anywhere.
- No statistics, testimonials or client logos that cannot be verified.
- No TRN or licence numbers.
- Legal work is described as "through licensed legal partners where needed". The firm is never called a law firm or an audit firm, and the site makes no statements about tax-agent or FTA registration status.
- One public email (info@noeta.ae) and one number for phone and WhatsApp (+971 55 876 3398).

---

© Noeta Advisory. All rights reserved.
