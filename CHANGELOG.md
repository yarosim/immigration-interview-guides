# Changelog — Free Immigration Interview Guides

## 2026-12-09 — On-site search and conversion
- Homepage title, description, canonical, Open Graph, and Twitter card tags use the approved copy. Branded 1200×630 `assets/og.png` (generated, no photos).
- `robots.txt` already pointed at the sitemap. Sitemap now lists the study pages and the Open Graph image.
- One JSON-LD block per page (WebSite, Organization, LearningResource, FAQPage, BreadcrumbList). No review or rating markup.
- Self-hosted `assets/utm.js` stores `utm_*` and the referrer in sessionStorage and copies them into form fields named `utm` and `source`. No cookies and no third-party script.
- Hero, mid-page, and sticky calls to action. Footer links to the N-400 binder and Family Scam Shield with cross-link campaign parameters.
- Study pages: N-400 civics PDF, marriage green card interview questions, I-751 interview.
- Email capture stays on the existing formsubmit form. Analytics is a comment only, until a provider is chosen.

## V7 — Publish-ready (2026-10-16)
- Final build packaged for GitHub Pages (main branch root): `immigration-interview-guides-site.zip`.

## V6 — Final review
- Every page has the disclaimer, PathwayUS CTA (UTM tagged), contact email, h1, meta description, canonical, OG tags. No "free sign-up" or pricing wording.
- 0 broken internal links; all 8 PDFs open, include disclaimer and source list.

## V5 — PDF quality
- Embedded Unicode font (DejaVu) with proper bold; checkbox checklists; indented civics answers; footer disclaimer and page numbers; PDF title/author metadata.
- VAWA PDF and page: Hotline 1-800-799-7233 shown in a highlighted safety box at the top.

## V4 — Design / SEO
- Mobile-first responsive CSS, cards grid, sitemap.xml, robots.txt, JSON-LD (WebPage, FAQPage), 404 page, .nojekyll. No external scripts, fonts or trackers.

## V3 — Accessibility
- Skip link, lang attribute, visible focus outlines, aria-current nav, semantic lists and details/summary, tel: links, AA-contrast colours.

## V2 — Accuracy against sources
- All 128 civics questions parsed verbatim from USCIS M-1778 (09/25); 128 questions and 20 starred (65/20) confirmed.
- Re-worded facts to match source text: I-751 90-day period; asylum 1-year deadline (cited to Affirmative Asylum Process page); VAWA confidentiality (8 U.S.C. § 1367) and self-petition without the abuser's knowledge; K-1 90-day marriage; F-1 SEVP/I-20.

## V1 — Initial build
- Home, guides index, 8 guide pages, FAQ, videos, about/disclaimer; 8 PDF guides.
- Email signup skipped: no way to do it without adding a new third-party service.
