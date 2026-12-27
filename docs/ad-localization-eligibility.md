# Ad localization eligibility review

Reviewed December 26, 2026. Scope covers every branded partial under
`layouts/partials/ads/`, the footer, inline and floating slots, and the
`stscollective-ad` shortcode. The [campaign catalog](../data/ad_campaigns.yaml)
records the approved locales. Each rendered ad needs an active campaign and
approval for the page's locale. Localized HTML also needs copy in that locale.
Tests exercise all 34 campaigns and 88 brand partials across all 17 locales.

English uses existing approved images for current creatives. The refreshed
U.S. banners use CSS illustrations and offer copy from the catalog. Translated
banners use their locale's text and the same theme colors and CTA style. The
site's disclosure area carries affiliate compensation text.

## Markets and translated placements

The site uses the edition's language to select ads. It does not identify a
reader's country. Market checks used provider terms and public redirect probes
with representative country and language settings. The review used the U.S.
for English-only offers, France for French, Spain for Spanish and Catalan,
the UAE for Arabic, Bangladesh for Bengali, India for Hindi and Punjabi, Brazil
for Portuguese, and the respective home markets for the other editions.
The probes confirm public landing pages and redirects. They do not establish
availability from every network, billing eligibility, or paid referral
attribution.

| Campaign | Approved placement | Evidence and limits |
|---|---|---|
| NextDNS | General rotation, excluding Russian and Chinese | The Bangladesh, Brazil, Italy, and Romania probes loaded the referral landing page. NextDNS staff report network blocks in Russia. The Chinese landing preserved the referral parameter, but DNS service access has reported blocks in mainland China. [Affiliate program](https://help.nextdns.io/t/h7ht88s/affiliation-program) · [Global network](https://help.nextdns.io/t/h7hmvak/what-is-anycast) · [Russia report](https://help.nextdns.io/t/m1yjdjq/blocking-in-russia) · [China report](https://help.nextdns.io/t/p8ylhfn/notification-doh-service-blocked-in-mainland-china) |
| Proton Mail Plus, Drive Plus, Pass Plus | General rotation and named matches, excluding Russian and Chinese | The three existing links opened their corresponding plans. Representative market checks included India, Spain, Japan, Poland, Bangladesh, and the UAE. Proton documents Indian availability and Russian access and payment limits. Mainland China access for the referral and paid upgrade remained unverified. [Referral terms](https://proton.me/legal/terms-referral-program) · [India availability](https://proton.me/blog/india-block-proton-mail) · [Russia payments](https://proton.me/support/pay-russia) |
| DigitalOcean VPS and agent hosting | VPS rotation and agent hosting on relevant titles, excluding Russian and Chinese | The shared link retained the referral code in Germany, the Netherlands, Brazil, India, Bangladesh, and the UAE. The public account form also opened with Bangladesh and UAE probe settings. The service terms include export restrictions. Russia and mainland China remain outside this campaign's verified rollout. [Referral documentation](https://docs.digitalocean.com/platform/teams/how-to/refer-others/) · [Terms, section 5.7](https://www.digitalocean.com/legal/terms-of-service-agreement) |
| UptimeRobot | Monitoring titles in all 17 editions | The referral landing and public signup form opened with Russian and mainland China probe settings. UptimeRobot offers a free service without a credit card and lists Russia in its published pricing. [Free plan](https://uptimerobot.com/free-uptime-monitoring/) · [Pricing](https://uptimerobot.com/pricing/) · [Referral terms, section 16](https://uptimerobot.com/terms/) · [Independent China availability history](https://en.greatfire.org/uptimerobot.com) |
| STS Collective, RayHunter, FlockYou, Eye Spy | English, French, and Spanish | The owner approved these three editions. The storefront loaded with French and Spanish probe settings. Localized ads retain the store or product destination and direct readers to confirm shipping at checkout. [Shipping policy](https://stscollective.com/policies/shipping-policy) · [Store FAQ](https://stscollective.com/pages/faqs) |
| Signal & Steel and its banner variant | English, French, and Spanish | The owner approved these three editions. The storefront loaded with French and Spanish probe settings. Localized ads cover clothing and accessories, with a shipping check at checkout. [Shipping policy](https://signalandsteel.com/policies/shipping-policy) |

Russian and Chinese show UptimeRobot on matching monitoring pages. Their other
pages have no house or referral ad from this catalog.

## English placements and holds

| Campaign | Decision | Evidence and limits |
|---|---|---|
| Audible gift membership | English floating ad with a U.S. Amazon.com label | The existing image advertises the same gift membership shown at the destination. Amazon's OneLink requires per-market setup and verification. [Gift landing page](https://amzn.to/3O8lBV9) · [OneLink](https://affiliate-program.amazon.com/help/node/topic/G8JHEWQ9GTDUN7EH) |
| Audible introductory banner | English floating ad | The U.S. redirect opened Audible Standard. The destination showed a paid $0.99-per-month promotion through January 3, 2027, with renewal at $8.99. The banner points to the current offer and leaves pricing to Amazon. [Landing page](https://amzn.to/3O5yM9p) |
| Amazon Prime Student placement | English floating ad | The U.S. redirect retains the Amazon Student route and the offer names Prime for Young Adults. The banner uses the current name and states age or student eligibility. [Landing page](https://amzn.to/3x9NuY6) · [U.S. bounty table](https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ) |
| SoFi Checking and Savings | English banking articles | The U.S. redirect reached the bank referral signup with its parameters intact. The banner states U.S. eligibility. The article's existing disclosure area carries the referrer compensation text from the current terms. Publisher-specific permission for website placement remains unverified. [Account eligibility](https://support.sofi.com/hc/en-us/articles/what-personal-information-do-i-need-to-be-eligible-to-open-sofi-checking-and-savings-accounts) · [Referral rules](https://www.sofi.com/terms-of-use/) |
| Proton VPN Plus and Unlimited | Existing English placements only | VPN availability and legality vary by country. Unlimited includes VPN. Localized page language alone does not establish a market for these products. [Proton VPN country guidance](https://protonvpn.com/blog/are-vpns-illegal) · [Proton referral support](https://proton.me/support/referral-program) |
| Venice AI | Existing English placements only | The provider confirms the API credit for a qualifying Pro upgrade. The service has international restrictions. The U.S. referral navigation opened Venice Agent. The redirect did not establish post-signup credit attribution. [Referral FAQ](https://venice.ai/faqs/all) · [Terms, section 20.9](https://venice.ai/legal/tos) |
| Pawns.app and EarnApp | Existing contextual English placements only | The public referral destinations opened. The offers involve routing third-party traffic through a reader's connection. Availability, allowed use, and cash-out vary. EarnApp lists unsupported markets, including India and Russia. [Pawns.app terms](https://pawns.app/terms-of-use/) · [EarnApp country list](https://help.earnapp.com/hc/en-us/articles/10088544277265-In-Which-Countries-is-EarnApp-Available) |
| Traffmonetizer | Hold | Two public checks could not resolve the domain. Restore the campaign after verifying the referral destination. [Advertised destination](https://traffmonetizer.com/) |
| Bitdefender consumer and business, OrangeWebsite, Presearch, StartMail and its alternate floating creative | Inactive | These assets are present in the template tree without a live selector. The review did not establish current campaign-level tracking and market approval for these legacy variants. [Bitdefender affiliate program](https://www.bitdefender.com/en-us/partners/affiliate-partners/) · [OrangeWebsite affiliate program](https://orangewebsite.com/company/affiliate-program) · [Presearch](https://presearch.com/) · [StartMail affiliate program](https://www.startmail.com/affiliate) |
| Optery, GL.iNet, HTB Academy, TryHackMe, Ubiquiti | Draft | The current templates use public product URLs. Tracked campaign approval is pending. Optery's individual product supports the U.S., Canada excluding Quebec, Australia, New Zealand, and South Africa. [Optery countries](https://help.optery.com/en/article/does-optery-work-in-other-countries-than-the-united-states-eg-canada-uk-australia-netherlands-1fr62gn/) · [Optery affiliate terms overview](https://help.optery.com/en/article/does-optery-have-an-affiliate-program-or-referral-program-1jy7vw8/) · [GL.iNet](https://www.gl-inet.com/) · [HTB Academy](https://academy.hackthebox.com/) · [TryHackMe](https://tryhackme.com/) · [Ubiquiti](https://ui.com/) |

The review verified public destinations. Providers determine referral
attribution, customer eligibility, and payouts after signup or checkout.
