# Fixed copy for the Noeta Advisory website (from the Website Developer Pack, 02-Website-Copy).
PHONE_DISPLAY = "+971 55 876 3398"
PHONE_TEL = "+971558763398"
WA_NUM = "971558763398"
WA_TEXT = "Hello%20Noeta%20Advisory%2C%20I%20would%20like%20a%20free%20consultation."
EMAIL = "info@noeta.ae"
EMAIL2 = "contact@noeta.ae"
ADDRESS = "DIFC, Dubai, United Arab Emirates"
HOURS = "Monday to Friday, 9:00 am to 6:00 pm (Gulf Standard Time). WhatsApp messages are answered seven days a week."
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
    (None, "Noeta Advisory ('we', 'us') respects your privacy. This policy explains what personal data we collect through this website and how we use it, in line with the UAE Federal Decree-Law No. 45 of 2021 on the Protection of Personal Data and, where applicable, the DIFC Data Protection Law."),
    ("What we collect", "The details you submit in our forms or booking tool (name, company, email, phone, message), and technical data such as IP address, browser and pages visited, collected through cookies with your consent."),
    ("Why we use it", "To respond to your enquiry, schedule consultations, send proposals, provide our services, send updates you have subscribed to, and improve this website."),
    ("Sharing", "We do not sell your data. We share it only with service providers who help us run the website, email and scheduling tools, with licensed partners where needed to deliver a service you have requested, or where the law requires."),
    ("Retention", "We keep enquiry data for as long as needed to respond and for our legal record-keeping obligations, then delete it."),
    ("Your rights", "You can ask to access, correct or delete your data, or withdraw consent to marketing at any time, by emailing <a href=\"mailto:info@noeta.ae\">info@noeta.ae</a>."),
    ("Security", "We use reasonable technical and organisational measures to protect your data."),
    ("Changes", "We may update this policy; the latest version is always on this page. Last updated: December 2026 (draft)."),
]
TERMS = [
    (None, "By using this website you agree to these terms. The content is provided for general information only and does not constitute professional, tax, legal or financial advice. You should obtain advice specific to your circumstances before acting."),
    ("No client relationship", "No client relationship is created by using this website or sending us a message. A client relationship begins only when an engagement letter is signed."),
    ("Accuracy", "While we aim to keep content accurate and up to date, UAE laws and regulations change frequently and we make no warranty as to completeness or accuracy. We are not liable for any loss arising from reliance on website content."),
    ("Intellectual property", "All content, logos and design on this website belong to Noeta Advisory and may not be copied without permission. Links to third-party websites are provided for convenience; we are not responsible for their content."),
    ("Governing law", "These terms are governed by the laws of the Dubai International Financial Centre / United Arab Emirates [legal adviser to confirm]."),
]
DISCLAIMER_PAGE = [
    (None, "Noeta Advisory provides accounting, tax and business advisory services. We are not a law firm, an audit firm or a regulated financial services provider. Where a service requires a licensed lawyer, auditor, registered tax agent or regulated provider, it is delivered by independent licensed partners under their own terms. Information on this website is general in nature and is not a substitute for advice on your specific circumstances."),
]
COOKIES = [
    (None, "We use essential cookies to make this website work and, with your consent, analytics cookies (Google Analytics) to understand how visitors use it. You can accept or reject non-essential cookies in the banner and change your choice at any time in your browser settings."),
    ("Current status", "At the time of writing this website sets no analytics or advertising cookies. If analytics are added, a consent banner will be shown first."),
]
