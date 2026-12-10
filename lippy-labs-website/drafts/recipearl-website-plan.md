# Recipearl website plan (record)

Website and app roadmaps are independent. Stability first, cost control second, new features third. $0 additional spending.

## Stage status
- **Stage 0 (accuracy fixes): PUBLISHED Dec 4, 2026** (site commit cb83792; rollback = revert cb83792, previous main 3a3b4f7).
  Privacy box rewritten (no "anonymous", no "only/never"), "no tracking" removed, "Never lose a recipe" -> "Safety nets",
  import wording, "Helping keep your recipes safe" heading (menu: "Keeping recipes safe"), 0.7 and 0.8 included.
- **Privacy policy corrections:** full before/after prepared Dec 4 (draft branch privacy-corrections, 9 changes, one file); revision 2 prepared (support-email wording, own-systems sentence, Billing "not yet verified"); drafted (8 sentences: "anonymous", "never/only", phone-to-phone transfer,
  Google Play Billing diagnostics). Awaiting separate approval. PRIORITY, to keep website, policy and Play Data Safety consistent.
- **Stage 1: PUBLISHED Dec 4, 2026** (site commit d68737d; rollback = revert d68737d, previous cb83792): new headline, plum strip, icons, 3 feature cards, compact privacy box, SEO + og-recipearl.jpg, dark-mode link contrast fixed.
- **Privacy policy corrections rev 2: PUBLISHED Dec 5, 2026** after App Claude's no-conflict confirmation (covers 0.35.2-beta1). Site commit 5161532; rollback = revert 5161532 (previous d68737d).
- **Next policy update needed when 0.35.x reaches testers/public:** add Share Recipe / Copy Recipe Text (notes off by default, ratings never included) and receiving photos from the Share menu; separate review.
- **Stage 2 (C3): design APPROVED Dec 5 2026, built and saved, ON HOLD.** Branch `stage2-c3` in patevan9.github.io (commit f7cf8bd), not merged to main. **Publish only when the advertised 0.35 features (Share Recipe, ratings, Paste Recipe Text) reach testers**, then: fast-forward main, push, verify deploy + app-ads.txt hash. Rollback = revert that commit.
  - Beta links: Step 1 https://groups.google.com/g/recipearl , Step 2 https://play.google.com/apps/testing/com.lippyrobotics.recipearl
  - 398-recipe count approved for display; page says screens show a sample collection and Recipearl starts empty (don't imply recipes are included).
  - Food photos are AI demo images, labelled on the page and on Facebook images. Not tested recipes, not customer photos.
  - Dark mode added (live page had it). Wording kept present tense.
  - Verified Dec 5: 17/17 images load at 320-1440 px, light and dark; AI note not clipped; no sideways scroll; links OK.
  - Promo graphics saved in `recipearl-promo/` (8 Play screenshots, dark settings last; feature graphic 1024x500; Facebook 1080x1080, 1080x1350, cover 1640x624). Source screenshots are 727 px wide (not full-res originals).
- ~~Stage 1 REQUIRED accessibility fix (recorded Dec 4, 2026):** dark-mode red link in the Recipearl privacy box is 4.2:1; must reach at least 4.5:1 (proposed #f07a80 = 5.8:1).
- **Stage 1 (basic SEO):** approved to prepare only. Title: "Recipearl Recipe Manager for Android | Save Recipes".
  Share image 1200x630 approved. Separate preview, tests and publishing approval.
- **C3 (future official website):** foundation agreed; not started.

## Design consideration for Stage 1 / C3 (recorded Dec 4, 2026)
The new Stage 0 privacy box is much longer than the original. Explore a more compact, welcoming presentation
(for example a short reassuring summary with the details one tap away, or icon rows) WITHOUT removing
important disclosures or weakening transparency. Technical detail belongs in the full privacy policy.

## C3 decisions
- Headline "Your recipes. Your kitchen. Your way."; app colors; warm cookbook look; family recipe section.
- Membership section and its menu links fully hidden until the plan is approved. No Lifetime references.
- Original AI demo food photos + original recipes (with ChatGPT), loaded into the app; genuine light and dark screenshots.
  AI photos labelled; never presented as family or customer photos.
- Language infrastructure built in but hidden until the app supports another language.
- Claims rechecked against the version testers actually have before any publish. Present-tense wording only
  (no "never/forever"), because of future Ask AI, membership and possible optional ads.
- Accessibility (Atkinson Hyperlegible, large text and buttons, WCAG AA), phone performance and SEO are top priorities.

## Future features: separate privacy review required (recorded Dec 4, 2026)
Ask AI, Discover Recipes, Connected AI, Recipearl Picks, Community and any advertising (including optional rewarded ads)
each need their own privacy review, privacy policy update and Play Data Safety update BEFORE release.
Never describe them on the website or in the policy as available until they are released to users.

## Outstanding
- Play Console: confirm 0.31.1-beta1 review finished; Data Safety declares ML Kit (device/other IDs, diagnostics) and Billing diagnostics.
- Exact Google Play Billing Library diagnostics: STILL UNVERIFIED (outstanding investigation; disclosure kept in the policy as 'not yet verified').
- Dark-mode contrast: red privacy link in the Recipearl privacy box is 4.2:1 (fix proposed for Stage 1).
- Homepage ClearBG section says "No tracking" (not part of Stage 0; ClearBG is a separate app, review separately if wanted).
- TalkBack check on Patrick's phone.

## Rename to Lippy Tech Labs (published Dec 7, 2026)
- Website-wide: name "Lippy Tech Labs", support email lippytechlabs@gmail.com, new gear logo (assets/labs-logo.png, favicons). Commits 0fe5dda + 4e026c8 on main; rollback = revert both.
- Unchanged on purpose: domain lippyroboticslabs.com, Play package IDs com.lippyrobotics.*, app-ads.txt.
- Privacy policies (Recipearl, ClearBG) "Last updated" set to December 7, 2026.
- Stage 2 draft branch stage2-c3 also updated (commit 0b3d706); still on hold.
- Patrick's manual steps: Gmail forwarding old -> new, vacation responder moved to new Gmail, Play Console developer name/email, Stripe business name/support email, in-app emails (each app's own Claude, next update).
- Dec 9, 2026: rename finished on the other sites. Tolliver site (Patevan9/lippyrobotics.github.io, 6be4881: name, email, embedded logo, privacy date Dec 8). Rollabop site (Patevan9/rollabop-website, 9a779d2: name, supportEmail, privacy lastUpdated 2026-12-08). Homepage Tolliver link (06bf869). Tolliver "Get Help" form uses Formspree form mqevwnjl; destination email is set in Patrick's Formspree account (he changes it). Pre-existing small-phone sideways scroll on several Tolliver pages and CAPTRAZE (not caused by rename, left alone).
- ClearBG Installer 1.1.3 published Dec 7 (bd9ec51); 1.1.2 backup in scratchpad.

- Dec 9, 2026: Tolliver support form fix published (lippyrobotics.github.io main bd30dd1): auto-scroll to "Message sent", button shows "Message sent ✓", empty email error box hidden, high-contrast success box. Live file hash verified.
- Dec 9, 2026: CAPTRAZE page overhaul published (patevan9.github.io main 11fb1ff): early-testing status, Beacons/Energy Grid/Overdrive/Reactor, 6 modes (all planned; Map Hub long-term), Play Your Way features, roadmap at Early testing. Kept 18+ gate, Crater Junction, Map Hub, no pay-to-win. Removed weapons list and fighter roster. Homepage card updated. Live hashes verified; app-ads.txt unchanged.
- Dec 9, 2026: CAPTRAZE roadmap ticks made solid bright green (main c608465). Live verified.
- Dec 9, 2026: Hearthwell Kitchen demo recipe site DRAFT on patevan9.github.io branch hearthwell-kitchen (e4e14b4), path /hearthwell-kitchen/ (noindex, not linked, not in sitemap). Stand-in photos from Stage 2 until Patrick sends ChatGPT photos (1536x1024). Build/test scripts in drafts/hearthwell-kitchen/. Not published.
- Dec 9, 2026: Hearthwell Kitchen PUBLISHED (patevan9.github.io main 34ae2c5) at lippyroboticslabs.com/hearthwell-kitchen/. All 13 live files match; JSON-LD images live (200); Share uses canonical live URLs; noindex; not in nav or sitemap. Main, CAPTRAZE, Recipearl, ClearBG, Tolliver, Rollabop, app-ads.txt, robots, sitemap unchanged. Docs: drafts/hearthwell-kitchen/README.md.
- Dec 10, 2026: Home page Google site name published (main 799611c): WebSite JSON-LD name "Lippy Tech Labs" with alternateName old name; Organization alternateName "Lippy Robotics Labs". Patrick to Request indexing in Search Console.
- Dec 10, 2026: CAPTRAZE 18+ age gate REMOVED (main 40a380e). Not an adults-only game: expected rating Teen/Mature (IARC at release), arcade blood optional, Clean default, offline only, no chat. Wording "Expected rating: Teen/Mature. Arcade blood can be switched off." on CAPTRAZE hero, rule 04 "Clear about content", homepage card and Explore list. CAPTRAZE page still noindex (Patrick to decide).
- Dec 10, 2026: CAPTRAZE mobile polish published (main 328a2e3): dark scrim behind hero text on <=860px, section scroll-margin-top 84px. Live verified.

- Dec 10, 2026: CAPTRAZE key art and official icon PUBLISHED (patevan9.github.io main 791fbe3). Page hero is now the 1024x500 key art (title kept for screen readers), homepage card uses it, official icon is the favicon and homepage icons. Live hashes verified; app-ads.txt unchanged.
- Dec 10, 2026: Sitemap PUBLISHED (main e55de2f): added 11 Tolliver pages + CAPTRAZE; removed noindex from CAPTRAZE page (now indexable). Live verified. Tolliver repo canonicals/sitemap still use patevan9.github.io (301 to new domain) - optional future tidy-up.
