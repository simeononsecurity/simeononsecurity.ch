---
name: sos-link-previews
description: "Prepare or verify the Open Graph and X link-preview image for a SimeonOnSecurity article. Use when a shared website link shows the wrong image, poor framing or missing image description."
---

# Prepare an article link preview

Read [visual design](../sos-visual-design/SKILL.md) and open the article in the website checkout. Start with its cover and `coverAlt`. Compare the [Open Graph partial](../../../layouts/partials/opengraph.html) and [X card partial](../../../layouts/partials/twitter_cards.html) if their output differs.

1. Follow the selection order in both partials. A page cover takes precedence, then the first `images` entry, then a slug match under `static/img/cover/`, then the site default. A declared cover with a missing resource still emits a URL. Check the actual target before adjusting metadata.
2. For a new article cover, follow [cover images](../sos-cover-images/SKILL.md). The partials make a `1200x630 webp q80` derivative from a resolved cover resource. Inspect that derivative for distortion, legibility and framing, particularly for diagrams and faces. A separately requested share graphic belongs at the brief's destination.
3. For website integration, render the target page using [Hugo validation](../sos-hugo-validation/SKILL.md). Read the emitted `og:image`, dimensions and alt, plus `twitter:image`, `twitter:image:alt` and `twitter:card`. Map each local URL to its rendered file, decode the image, and check its actual dimensions against the declared values. Review the title and description alongside the image at card size. A source-only check establishes the intended selection. A local render establishes the emitted card. [Open Graph image properties](https://ogp.me/)
