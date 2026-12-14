NOETA ADVISORY WEBSITE  v2 "Clear Water" design (December 2026)
=======================================

HOW TO OPEN IT
  Double-click  index.html  in this folder. It opens in your web browser.
  No internet connection or installation is needed to view it.
  Every page, button and link works offline, except WhatsApp, email,
  Google Maps and LinkedIn, which open those apps or sites.

WHAT IS INSIDE (58 pages)
  index.html            Home page
  services.html         All 16 service areas (with a search box)
  services\             One page for each service (scope, who it is for,
                        deadlines, related notes, related services)
  business-setup.html   Mainland, free zone, DIFC, ADGM, offshore + 90-day roadmap
  packages.html         The 6 packages
  deadlines.html        UAE tax and compliance calendar with filters,
                        countdowns and "Add to calendar" buttons
  insights.html         Notes from our LinkedIn posts (insights\ folder)
  about.html, faq.html, contact.html, book.html
  privacy.html, terms.html, disclaimer.html, cookies.html  (DRAFTS: need legal review)
  assets\docs\          Company profile and Scope of Services PDFs (download buttons)

HOW THE CONTACT FORM WORKS
  There is no server, so the form opens the visitor's own email app
  (to info@noeta.ae, copy to contact@noeta.ae) or WhatsApp
  (+971 55 876 3398) with their message already typed in.

EASY UPDATES (open the file in Notepad)
  Deadlines:  assets\js\deadlines.js   one line per date. Copy a line, change it,
              keep the commas. Past dates hide themselves automatically.
  Insights:   notes dated in the future stay hidden until their date arrives.

FOR THE WEB DEVELOPER (hosting on noeta.ae, domain still to be confirmed)
  - Pure static site: HTML, CSS and JavaScript. No build step, no database.
  - Upload the whole folder to any static host (Netlify, Cloudflare Pages,
    Vercel, GitHub Pages, or normal cPanel hosting: put files in public_html).
  - Point noeta.ae DNS (A/CNAME) at the host and turn on free SSL (HTTPS).
    Do NOT change the domain's email (MX) records.
  - sitemap.xml and robots.txt already use https://noeta.ae/. 404.html is ready.
  - Fonts are embedded (assets\css\fonts.css), so nothing loads from Google.
  - To receive form messages directly instead of opening the visitor's email
    app, connect the form to Formspree, Netlify Forms or Zoho Forms
    (form tag: data-enquiry, script: assets\js\site.js).
  - Booking calendar: add a Zoho Bookings or Calendly embed on book.html if wanted.
  - Analytics: none installed. If GA4 is added, add a cookie consent banner first.
  - developer-source\build.py regenerates all pages from the master content
    (services_data.py, deadline calendar xlsx and LinkedIn posts txt, all in
    the project files). Only needed for large content changes.

DESIGN
  All design rules (colours, fonts, spacing, components, motion) are in DESIGN.md.
  Fonts: Instrument Sans + Instrument Serif (embedded). Main accent: deep teal.

RULES KEPT
  Brand-only (we/us, no personal names), no statistics or testimonials,
  no TRN or licence number, legal work "through licensed partners".
