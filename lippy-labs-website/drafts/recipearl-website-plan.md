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
- **Stage 2 (C3): next and final major improvement before public launch;** waiting for Patrick's images (checklist sent Dec 4).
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
