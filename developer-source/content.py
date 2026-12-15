# Fixed copy for the Noeta Advisory website (from the Website Developer Pack, 02-Website-Copy).
PHONE_DISPLAY = "+971 55 876 3398"
PHONE_TEL = "+971558763398"
WA_NUM = "971558763398"
WA_TEXT = "Hello%20Noeta%20Advisory%2C%20I%20would%20like%20a%20free%20consultation."
EMAIL = "info@noeta.ae"
EMAIL2 = "info@noeta.ae"  # single public mailbox (15 Dec 2026)
ADDRESS = "DIFC, Dubai, United Arab Emirates"
HOURS = "Monday to Friday, 9:00 am to 6:00 pm (Dubai time). WhatsApp messages are welcome any time."
TAGLINE = "Every business question, one trusted adviser."
DISCLAIMER = ("Noeta Advisory provides accounting, tax and business advisory services. Legal, audit and regulated services are "
              "provided through independent licensed partners. Content on this website is general information, not advice for your specific situation.")

# Lifecycle groups for menus and the home page index
GROUPS = [
    ("Start", "Set up and get trading", ["business-setup", "banking", "visas", "licence-pro"]),
    ("Run", "Books, tax and filings", ["accounting", "vat", "corporate-tax", "e-invoicing"]),
    ("Grow & structure", "Groups, wealth and deals", ["wealth-structures", "transfer-pricing", "international-tax", "due-diligence"]),
    ("Protect", "Compliance, legal and people", ["compliance", "legal-support", "advisory", "private-clients"]),
]

RELATED = {
    "business-setup": ["banking", "visas", "corporate-tax", "vat"],
    "wealth-structures": ["international-tax", "private-clients", "legal-support"],
    "licence-pro": ["business-setup", "visas", "compliance"],
    "banking": ["business-setup", "compliance", "accounting"],
    "visas": ["business-setup", "licence-pro", "private-clients"],
    "accounting": ["vat", "corporate-tax", "e-invoicing", "advisory"],
    "vat": ["accounting", "e-invoicing", "corporate-tax"],
    "corporate-tax": ["transfer-pricing", "accounting", "vat", "international-tax"],
    "transfer-pricing": ["corporate-tax", "international-tax", "accounting"],
    "international-tax": ["wealth-structures", "transfer-pricing", "corporate-tax"],
    "e-invoicing": ["vat", "accounting", "corporate-tax"],
    "compliance": ["licence-pro", "banking", "legal-support"],
    "due-diligence": ["advisory", "legal-support", "international-tax"],
    "legal-support": ["due-diligence", "compliance", "wealth-structures"],
    "advisory": ["accounting", "due-diligence", "business-setup"],
    "private-clients": ["wealth-structures", "visas", "international-tax"],
}

# Short menu labels
SHORT = {
    "business-setup": "Business setup", "wealth-structures": "Holding, SPV & wealth structures",
    "licence-pro": "Licence changes, PRO & closure", "banking": "Bank account opening", "visas": "Visas & immigration",
    "accounting": "Accounting & bookkeeping", "vat": "VAT & excise tax", "corporate-tax": "Corporate tax",
    "transfer-pricing": "Transfer pricing", "international-tax": "International tax & Pillar Two",
    "e-invoicing": "E-invoicing readiness", "compliance": "AML, UBO & compliance", "due-diligence": "Due diligence & transactions",
    "legal-support": "Legal support (licensed partners)", "advisory": "Business advisory & virtual CFO",
    "private-clients": "Private clients",
}

JURISDICTIONS = [
    ("mainland", "Mainland", "Trade anywhere in the UAE",
     "Mainland Company Setup in Dubai and the UAE",
     "A mainland licence lets you trade anywhere in the UAE, work directly with government entities and open offices in any emirate. Most activities now allow 100% foreign ownership. We handle trade name, initial approval, MOA, office tenancy, licence, establishment card and visas, then register you for VAT and corporate tax.",
     "Trading across the UAE and working with government entities"),
    ("free-zone", "Free zone", "Fast setup, flexible offices",
     "Free Zone Company Setup",
     "Free zones offer fast setup, 100% ownership and flexible office options, and, for qualifying income, a 0% corporate tax rate. With more than 40 free zones, choosing the right one matters. We compare costs, activities, visa allocations and tax status, and set up your FZE, FZCO or FZ-LLC end to end.",
     "Fast setup, 100% ownership, flexible offices; 0% corporate tax on qualifying income"),
    ("difc", "DIFC", "Common-law holding & wealth",
     "DIFC Company, SPV, Foundation and VCC Setup",
     "The Dubai International Financial Centre runs on common law with its own courts. It is the home of holding companies, Prescribed Companies (SPVs), Foundations, Family Offices and, since 2026, the UAE's Variable Capital Company (VCC) regime. We design the structure and coordinate incorporation with licensed corporate service providers.",
     "Holding companies, SPVs, foundations, family offices and VCCs under common law"),
    ("adgm", "ADGM", "SPVs, foundations, holdings",
     "ADGM Company, SPV and Foundation Setup",
     "Abu Dhabi Global Market offers common-law SPVs, Restricted Scope Companies, Foundations and holding vehicles, widely used for asset holding, family wealth and group structures. We assess whether ADGM or DIFC suits you better and manage the setup and annual compliance.",
     "SPVs, Restricted Scope Companies, foundations and group holding vehicles"),
    ("offshore", "Offshore", "Hold assets, not trade",
     "Offshore Company Setup (JAFZA Offshore and RAK ICC)",
     "Offshore companies are used to hold assets, shares and property, not to trade in the UAE. We set up JAFZA Offshore and RAK ICC companies, coordinate the registered agent and keep the company compliant with UBO, economic and tax rules.",
     "Holding assets, shares and property, not trading in the UAE"),
]

PACKAGE_LINKS = {
    "New Business Launch": ["business-setup", "banking", "visas", "vat", "corporate-tax", "accounting"],
    "Monthly Compliance Retainer": ["accounting", "vat", "corporate-tax"],
    "Holding & Family Structure": ["wealth-structures", "international-tax", "private-clients"],
    "Tax Health Check": ["vat", "corporate-tax", "transfer-pricing"],
    "E-Invoicing Readiness": ["e-invoicing", "vat"],
    "Exit & Closure": ["licence-pro", "corporate-tax", "vat"],
}

STEPS = [
    ("Free consultation", "Tell us about your business and your question. 30 minutes, no obligation."),
    ("Clear proposal", "A written scope, timeline and fixed fee before any work starts."),
    ("Done for you", "We handle the paperwork, the portals and the follow-ups."),
    ("Always on time", "A compliance calendar and reminders, so no deadline is missed."),
]

WHO = [
    "Founders starting their first UAE company",
    "SMEs that need reliable books and tax filings",
    "Foreign investors and groups entering the UAE",
    "Families and investors structuring wealth through DIFC and ADGM",
]

APPROACH = [
    ("Practical", "Advice you can act on, in plain language, not theory."),
    ("Joined-up", "Setup, accounting, tax and structuring decided together, not in silos."),
    ("Transparent", "A written scope and fee before work starts, with no surprises."),
    ("Responsive", "A reply within one business day, on WhatsApp, email or phone."),
    ("Up to date", "We track every change from the FTA, Ministry of Finance and free zone authorities so you don't have to."),
]

FAQ = [
    ("Is the first consultation really free?", "Yes. The first 30-minute consultation is free and carries no obligation. If you want us to proceed, we send a written proposal with scope and fees.", "contact.html"),
    ("Mainland or free zone: which is better?", "It depends on where your customers are, the activity, the number of visas you need and your tax position. We compare the options side by side in the free consultation.", "business-setup.html"),
    ("Do I need to register for corporate tax if my profit is low?", "Yes. Every UAE company and free zone entity must register for corporate tax, even if no tax is payable. Small Business Relief may reduce the tax to zero, but registration and filing are still required.", "services/corporate-tax.html"),
    ("When must I register for VAT?", "Registration is mandatory once taxable supplies and imports exceed AED 375,000 in the last 12 months, or are expected to in the next 30 days. Voluntary registration is possible from AED 187,500.", "services/vat.html"),
    ("Can you open a bank account for my new company?", "Yes. We prepare a complete, bank-ready KYC file, match you to suitable banks and follow up until the account is open. Approval is always the bank's decision.", "services/banking.html"),
    ("Do you handle legal matters?", "We are not a law firm. Where a licensed lawyer is required, we coordinate the matter with our licensed legal partners and stay as your single point of contact.", "services/legal-support.html"),
    ("Which accounting software do you work with?", "Zoho Books, Xero, QuickBooks, Tally, Wafeq, Odoo and others. We can also set up and migrate your system.", "services/accounting.html"),
    ("Is e-invoicing mandatory for my business?", "UAE e-invoicing is being introduced in phases from 2027. Businesses below AED 50 million revenue must appoint an Accredited Service Provider by 31 March 2027 and go live on 1 July 2027.", "services/e-invoicing.html"),
    ("How are your fees charged?", "As a fixed fee per project or a fixed monthly retainer, agreed in writing before work starts. Government and third-party fees are passed on at cost.", "packages.html"),
]

ROLLING = [
    ("VAT return (all periods)", "28th day after the end of each tax period", "Monthly or quarterly depending on your assigned period", "vat"),
    ("Corporate tax return and payment", "Within 9 months of financial year-end", "Applies even if no tax is due", "corporate-tax"),
    ("Corporate tax registration (new companies)", "Within 3 months of incorporation (FTA Decision 3 of 2024)", "Late registration carries a penalty", "corporate-tax"),
    ("VAT registration", "Apply within 30 days of crossing AED 375,000 taxable supplies in 12 months", "Voluntary from AED 187,500", "vat"),
]

PRIVACY = [
    (None, "This Privacy Policy explains how Noeta Advisory (\"Noeta\", \"we\", \"us\") collects, uses, shares and protects personal data when you visit this website, contact us or use our services. We process personal data in line with UAE Federal Decree-Law No. 45 of 2021 on the Protection of Personal Data (PDPL) and, where it applies to us, DIFC Data Protection Law No. 5 of 2020."),
    ("Who we are", "Noeta Advisory is an accounting, tax and business advisory firm based in DIFC, Dubai, United Arab Emirates. For any privacy question or request, contact us at <a href=\"mailto:info@noeta.ae\">info@noeta.ae</a> or on +971 55 876 3398 (phone and WhatsApp)."),
    ("What we collect", "<b>Information you give us:</b> your name, company, email address, phone number and the details of your enquiry when you contact us by email, WhatsApp, phone or the forms on this website, and any documents you share with us when we work together (for example trade licences, passports, Emirates ID, financial records and tax information).<br><b>Information collected automatically:</b> when you visit this website, our hosting provider may record technical data such as your IP address, browser type, device and the pages you request, for security and to keep the site running. We do not use analytics or advertising cookies (see our Cookie Policy)."),
    ("How our forms work", "This website does not store form entries on a server. When you submit an enquiry or subscribe to deadline alerts, the website opens your own email app or WhatsApp with your message filled in, and nothing is sent until you press send. Your message then reaches us through your email or WhatsApp provider, under that provider's own privacy terms."),
    ("Why we use your data", "We use personal data to reply to your enquiry and arrange consultations; to prepare proposals and engagement letters; to deliver the services you engage us for, including filings and submissions made on your behalf; to meet our legal, regulatory, anti-money-laundering and record-keeping obligations; to send deadline alerts and updates you have asked for; and to keep this website secure."),
    ("Legal basis", "We process personal data on the basis of your consent (for example when you contact us or subscribe to updates), to take steps at your request before entering into a contract and to perform that contract, to comply with legal obligations that apply to us, and for our legitimate interests in running and protecting our business, where those interests are not overridden by your rights."),
    ("Sharing your data", "We do not sell or rent personal data. We share it only where needed: with UAE government authorities, free zone authorities, banks and other bodies when you instruct us to make an application or filing for you; with independent licensed partners (such as law firms, auditors and other regulated providers) when a service you request is delivered through them, with your agreement; with service providers who support our work, such as email, messaging, cloud storage, accounting software and website hosting, under appropriate confidentiality terms; and where the law, a court or a regulator requires it."),
    ("Transfers outside the UAE", "Some of our service providers store data outside the UAE. Where personal data is transferred abroad, we take the steps required by the PDPL to make sure it remains adequately protected."),
    ("How long we keep it", "We keep enquiry data for as long as needed to respond and follow up, and normally no longer than 24 months if no engagement follows. Client records are kept for as long as the engagement lasts and afterwards for the periods UAE law requires, including tax and anti-money-laundering record-keeping rules, which generally require records to be kept for at least five years. Data is then securely deleted or anonymised."),
    ("Security", "We use appropriate technical and organisational measures to protect personal data against loss, misuse and unauthorised access, including access controls, secure storage and confidentiality obligations. No method of transmission over the internet is completely secure, so please avoid sending highly sensitive documents through unsecured channels; we will tell you how to share them securely."),
    ("Your rights", "Under the PDPL you may ask us for access to the personal data we hold about you, to correct or complete it, to delete it where we no longer need it, to restrict or object to certain processing, to receive a copy in a portable format, and to withdraw your consent at any time, including to marketing. Some rights are limited where we must keep data by law. To make a request, email <a href=\"mailto:info@noeta.ae\">info@noeta.ae</a>. We will reply within 30 days. If you are not satisfied, you may complain to the UAE Data Office or, where applicable, the DIFC Commissioner of Data Protection."),
    ("Children", "Our website and services are intended for businesses and adults. We do not knowingly collect personal data from children."),
    ("Changes to this policy", "We may update this policy from time to time. The current version is always published on this page with its date. Last updated: 15 December 2026."),
]
TERMS = [
    (None, "These Terms of Use govern your use of this website, which is operated by Noeta Advisory (\"Noeta\", \"we\", \"us\"). By using the website you accept these terms. If you do not agree, please do not use the website."),
    ("Information only, not advice", "Content on this website, including articles, insights, deadline calendars, tools and examples, is general information about UAE business, accounting and tax matters. It is not professional, tax, legal or financial advice and is not tailored to your circumstances. UAE laws, regulations and authority practice change often, and dates or thresholds may be amended after publication. Please speak to us before acting on any information on this website."),
    ("No client relationship", "Using this website, sending us a message or booking a free consultation does not create a client relationship. A client relationship starts only when we both sign an engagement letter, which will set out the scope of work, fees and the terms that apply to our services. If an engagement letter conflicts with these terms, the engagement letter applies."),
    ("Our services", "We provide accounting, tax, business setup, structuring, compliance and advisory services. Where a matter requires a licensed lawyer, auditor or other regulated provider, it is carried out by independent licensed partners under their own terms and responsibility, and we coordinate the work with them on your behalf. Any timelines, fee estimates and descriptions on this website are indicative and are confirmed only in a written proposal."),
    ("No guarantee of outcomes", "Decisions on registrations, licences, visas, bank accounts, refunds, reconsiderations, penalties and other applications are made by government authorities, free zones and banks, not by us. While we prepare every matter with care, we cannot guarantee any approval, timeline, tax position or result."),
    ("Your responsibilities", "Our work relies on the information and documents you provide. You are responsible for making sure they are complete, accurate and provided on time, and for decisions you make based on our advice."),
    ("Limitation of liability", "To the fullest extent permitted by UAE law, we are not liable for any loss or damage arising from the use of, or reliance on, this website or its content, or from the website being unavailable, interrupted or affected by errors or viruses. This includes indirect or consequential loss and loss of profit, data or opportunity. Our liability for services is governed by the engagement letter for those services. Nothing in these terms excludes liability that cannot be excluded under UAE law."),
    ("Intellectual property", "The Noeta name, logo, text, designs and other content on this website belong to Noeta Advisory. You may view and print pages for your own information, and share links to them, but you may not copy, republish or use our content commercially without our written permission."),
    ("Links to other websites", "Links to government portals and other third-party websites are provided for convenience. We do not control those websites and are not responsible for their content, availability or privacy practices."),
    ("Acceptable use", "You must not misuse this website, including by attempting to gain unauthorised access, introducing malicious code, or using it for any unlawful purpose."),
    ("Privacy", "Our use of personal data is explained in our <a href=\"privacy.html\">Privacy Policy</a>."),
    ("Changes", "We may update these terms at any time by publishing a new version on this page. Continued use of the website after a change means you accept the updated terms."),
    ("Governing law", "These terms are governed by the laws of the Emirate of Dubai and the applicable federal laws of the United Arab Emirates, and the courts of Dubai have jurisdiction over any dispute arising from them. Last updated: 15 December 2026."),
]
DISCLAIMER_PAGE = [
    (None, "Noeta Advisory provides accounting, tax and business advisory services. We are not a law firm, an audit firm or a regulated financial services provider. Where a matter requires a licensed lawyer, auditor or other regulated provider, it is delivered by independent licensed partners under their own terms, and we coordinate it for you."),
    ("General information", "Information on this website is general in nature and is not a substitute for advice on your specific circumstances. UAE rules change frequently; please contact us before acting on any content here."),
    ("Outcomes", "Approvals, registrations, refunds and similar decisions rest with the relevant authorities, free zones and banks. We cannot guarantee any particular outcome or timeline."),
]
COOKIES = [
    (None, "This Cookie Policy explains how this website uses cookies and similar technologies. In short: we use no analytics, advertising or tracking cookies."),
    ("What we use", "<b>Strictly necessary storage only.</b> When you choose Accept or Decline in our cookie banner, your browser stores that choice (an item called <code>noeta-cookie-choice</code> in local storage) so the banner does not appear on every page. It contains no personal data and is never sent to us. Our hosting provider may also process technical data such as your IP address to deliver pages securely."),
    ("Your choice", "Declining has no effect on how the website works, because we set no optional cookies. If we add analytics or similar tools in future, they will run only after you click Accept, and this page will list them. You can change your choice at any time with the button below, or by clearing your browser's site data. <br><br><button type=\"button\" class=\"btn btn--sm btn--ghost\" data-cookie-reset>Change cookie choice</button>"),
    ("Third-party links", "When you click through to WhatsApp, LinkedIn, Google Maps or a government portal, those websites may set their own cookies under their own policies. Last updated: 15 December 2026."),
]
