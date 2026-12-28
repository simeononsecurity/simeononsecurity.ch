#!/usr/bin/env python3
"""Exercise all ad variants and locales in Hugo using an isolated fixture."""

import argparse
from dataclasses import dataclass, field
from hashlib import sha256
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
PARTIALS = ROOT / "layouts/partials/ads"
PLACEMENTS = ("eager", "lazy", "eager-floating")
VARIANT_SUFFIX = re.compile(r"-(eager-floating|eager|lazy)\.html$")
LOCALIZED_FIELDS = {"sponsored", "explore"}
PRIVACY_CAMPAIGN = "privacy/virtual-cards"
PRIVACY_REFERRAL = "https://app.privacy.com/join/SU86Y"
PRODUCT_CASES = {
    "product-dt-770-pro": ("Recommended Audio Gear", "B0016MNAAI"),
    "product-raspberry-pi-4": ("Which AI Models Can Run on a Raspberry Pi 4 or 5?", "B07V5JTMV9"),
    "product-shure-sm7b": ("Audio Connectors Explained: Types, Uses, and Quality", "B0002E4Z8M"),
    "product-streamcam": ("Recommended Webcams", "B07TYWPM67"),
    "product-ultra-fit": ("How to Download a Clean Windows ISO & Install from Scratch", "B07855LJ99"),
    "product-yubikey-5-nfc": ("A Guide to Multi-Factor Authentication", "B07HBD71HL"),
}
AMAZON_DISCLOSURE = "As an Amazon Associate I earn from qualifying purchases."
LAYOUT = """<!doctype html>
<html lang="{{ .Site.Language.Lang }}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="/fixture.css"></head>
<body class="dark-theme">
{{ range slice "eager" "lazy" "eager-floating" }}
  <section data-case="{{ . }}">{{ partial (printf "ads/random-%s.html" .) $ }}</section>
{{ end }}
{{ if .Params.all }}
  {{ range hugo.Data.ad_fixtures.paths }}
    <section data-case="{{ . }}">{{ partial "ads/render-campaign.html" (dict "page" $ "path" .) }}</section>
  {{ end }}
{{ end }}
<section data-case="content">{{ .Content }}</section>
<section data-case="disclosure">{{ partial "disclosurefooter.html" . }}</section>
</body></html>
"""


@dataclass
class Ad:
    attrs: dict
    text: list = field(default_factory=list)
    images: list = field(default_factory=list)
    motifs: list = field(default_factory=list)


class Rendered(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.cases = {}
        self.text = {}
        self.case = None
        self.ad = None
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "section" and "data-case" in attrs:
            self.case = attrs["data-case"]
            self.cases[self.case] = []
            self.text[self.case] = []
        if tag == "a" and self.case is not None:
            self.ad = Ad(attrs)
            self.cases[self.case].append(self.ad)
        if tag == "img" and self.ad is not None:
            self.ad.images.append(attrs)
        if tag == "span" and self.ad is not None and "data-motif" in attrs:
            assert attrs.get("aria-hidden") == "true", attrs
            self.ad.motifs.append(attrs["data-motif"])

    def handle_endtag(self, tag):
        if tag == "section":
            self.case = None
        if tag == "a":
            self.ad = None

    def handle_data(self, text):
        if self.case is not None:
            self.text[self.case].append(text)
        if self.ad is not None:
            self.ad.text.append(text)


def write_content(fixture, lang, name, title, *, body="", all_variants=False):
    frontmatter = {"title": title, "all": all_variants}
    slug = "_index" if name == "home" else name
    (fixture / "content" / f"{slug}.{lang}.md").write_text(
        f"{json.dumps(frontmatter, ensure_ascii=False)}\n\n{body}\n", encoding="utf-8"
    )


def setup_fixture(fixture, locales, variations):
    for directory in ("content", "layouts", "data", "static"):
        (fixture / directory).mkdir()
    shutil.copytree(PARTIALS, fixture / "layouts/partials/ads")
    shutil.copy2(ROOT / "layouts/partials/disclosurefooter.html", fixture / "layouts/partials")
    shutil.copytree(ROOT / "i18n", fixture / "i18n")
    shortcode = ROOT / "layouts/shortcodes/stscollective-ad.html"
    (fixture / "layouts/shortcodes").mkdir()
    shutil.copy2(shortcode, fixture / "layouts/shortcodes")
    shutil.copytree(ROOT / "assets/img/ads", fixture / "assets/img/ads")
    shutil.copytree(ROOT / "data/ad_copy", fixture / "data/ad_copy")
    shutil.copy2(ROOT / "data/ad_campaigns.yaml", fixture / "data")
    fixture_paths = [*variations, "nonexistent/nonexistent-eager.html"]
    (fixture / "data/ad_fixtures.json").write_text(json.dumps({"paths": fixture_paths}))
    css = (ROOT / "themes/soshellofriend/assets/style-base.css").read_bytes()
    css_name = f"fixture-{sha256(css).hexdigest()[:10]}.css"
    (fixture / "static" / css_name).write_bytes(css)
    for name in ("single", "home", "section"):
        (fixture / f"layouts/{name}.html").write_text(LAYOUT.replace("/fixture.css", f"/{css_name}"))
    config = '''baseURL = "https://ads.example.invalid/"
defaultContentLanguage = "en"
defaultContentLanguageInSubdir = true
disableKinds = ["taxonomy", "term"]
'''
    config += "\n".join(f'[languages.{lang}]\nlocale = "{lang}"\n' for lang in locales)
    (fixture / "hugo.toml").write_text(config)
    for lang, copy in locales.items():
        write_content(fixture, lang, "home", "Home")
        write_content(fixture, lang, "matrix", "All variants", all_variants=True)
        write_content(fixture, lang, "neutral", "Routine notes", body="A few links to FlockYou and UptimeRobot.")
        write_content(fixture, lang, "targeted", "RayHunter", body="See also FlockYou, Eye Spy, and Proton Mail.")
        write_content(fixture, lang, "flock-named", "Flock-You Setup Guide", body="See also Eye Spy and RayHunter.")
        write_content(fixture, lang, "eyespy-named", "Eye Spy", body="See also FlockYou and RayHunter.")
        write_content(fixture, lang, "named", "Proton Mail", body="RayHunter is mentioned here.")
        write_content(fixture, lang, "agents", "DigitalOcean with OpenClaw")
        write_content(fixture, lang, "monitoring", next(iter(copy.get("monitoring_topics", ["Website monitoring"]))))
        write_content(fixture, lang, "privacy-named", "Privacy.com")
        topic = "Virtual cards" if lang == "en" else copy["privacy_payment_topics"][0]
        write_content(fixture, lang, "privacy-topic", topic)
        write_content(fixture, lang, "drafts", "GL.iNet, Optery, HTB Academy, TryHackMe, Ubiquiti")
        write_content(fixture, lang, "sofi", "SoFi Checking and Savings")
        write_content(fixture, lang, "amazon", "Audible audiobooks")
        write_content(fixture, lang, "amazon-gift", "Audible gift memberships")
        write_content(fixture, lang, "prime", "Amazon Prime Student")
        for case, (title, _) in PRODUCT_CASES.items():
            write_content(fixture, lang, case, title)
        write_content(fixture, lang, "product-priority", "NextDNS and FIDO2 security keys")
        write_content(fixture, lang, "pawnsapp", "Pawns.app")
        write_content(fixture, lang, "bandwidth-sharing", "Share unused bandwidth")
        write_content(fixture, lang, "earnapp", "EarnApp")
        write_content(fixture, lang, "traffmonetizer", "Traffmonetizer")
        write_content(fixture, lang, "embed", "Direct placements", body=(
            '{{< stscollective-ad "rayhunter" >}}\n\n{{< stscollective-ad "nonexistent" >}}'
        ))
    section = fixture / "content/sofi-list"
    section.mkdir()
    (section / "_index.en.md").write_text("---\ntitle: SoFi Checking and Savings\n---\n")
    products = fixture / "content/product-list"
    products.mkdir()
    (products / "_index.en.md").write_text("---\ntitle: FIDO2 security keys\n---\n")
    write_content(fixture, "en", "affiliate", "Affiliate Disclosure", body="## Product image credits")


def build(hugo, fixture, destination):
    subprocess.run(
        [hugo, "--source", str(fixture), "--destination", str(destination),
         "--minify", "--panicOnWarning"],
        check=True,
    )


def expected_href(path):
    match = re.search(r'href="([^"]+)"', (PARTIALS / path).read_text())
    return html.unescape(match[1])


def verify_ad(ad, lang, translations, campaign, destination):
    assert ad.attrs["target"] == "_blank", ad
    assert set(ad.attrs["rel"].split()) == {"noopener", "nofollow", "sponsored"}, ad
    assert ad.attrs["href"] == destination, ad
    if lang == "en" and not campaign.get("english_html"):
        assert ad.images and all(img["alt"] for img in ad.images), ad
        return
    if campaign.get("amazon_product"):
        image = only(ad.images, 1)
        assert urlsplit(image["src"]).path.lstrip("/") == campaign["image"], image
        assert image["alt"] == campaign["image_alt"], image
        assert int(image["width"]) > 0 and int(image["height"]) > 0, image
        assert AMAZON_DISCLOSURE not in " ".join(ad.text)
    else:
        assert not ad.images, ad
    expected_art = [campaign["motif"]] if lang == "en" and campaign.get("motif") else []
    assert ad.motifs == expected_art, ad
    assert ad.attrs["lang"] == lang, ad
    assert ad.attrs["dir"] == ("rtl" if lang == "ar" else "ltr"), ad
    assert "localized-ad" in ad.attrs["class"].split(), ad
    text = " ".join(" ".join(ad.text).split())
    keys = {"sponsored", campaign["copy"]}
    if "note" in campaign:
        keys.add(campaign["note"])
    for key in keys:
        assert translations[key] in text, (lang, key, text)
    assert campaign["name"] in text, ad
    assert (campaign.get("cta") or translations["explore"]) in text, ad


def only(ads, count):
    assert len(ads) == count, ads
    if count == 1:
        return ads[0]
    return None


def verify_matrix(destination, locales, variations, campaigns):
    for lang, translations in locales.items():
        rotation_links = {
            spec["destination"] for spec in campaigns.values()
            if spec.get("translated") == "rotation" and lang in spec["locales"]
        }

        def page(name):
            path = destination / lang
            if name != "home":
                path /= name
            return Rendered(path / "index.html").cases

        def verify_rotation(ads):
            ad = only(ads, int(bool(rotation_links)))
            if ad:
                assert ad.attrs["href"] in rotation_links, (lang, ad)

        matrix = page("matrix")
        assert not matrix["nonexistent/nonexistent-eager.html"]
        for path in variations:
            campaign_id = VARIANT_SUFFIX.sub("", path)
            campaign = campaigns[campaign_id]
            active = campaign["status"] == "active" and lang in campaign.get("locales", [])
            ad = only(matrix[path], int(active))
            if active:
                href = campaign["destination"] if campaign.get("english_html") else expected_href(path)
                if lang != "en" or campaign.get("english_html"):
                    assert campaign["destination"] == href, (campaign_id, lang, href)
                verify_ad(ad, lang, translations, campaign, href)
                for image in ad.images:
                    src = urlsplit(image["src"]).path.lstrip("/")
                    assert (destination / src).is_file(), (lang, path, src)
                    if path.endswith("-eager-floating.html"):
                        assert image["loading"] == "lazy" and image["fetchpriority"] == "low", image

        assert all(not page("home")[placement] for placement in PLACEMENTS)
        targeted = {
            "targeted": "stscollective/rayhunter",
            "flock-named": "stscollective/flockyou",
            "eyespy-named": "stscollective/eyespy",
            "named": "proton/proton-mail",
            "agents": "digitalocean/digitalocean-agents",
            "monitoring": "uptimerobot/uptimerobot",
        }
        if lang == "en":
            targeted["product-priority"] = "nextdns/nextdns"
            targeted["sofi"] = "sofi/sofi"
            sofi = Rendered(destination / "en/sofi/index.html")
            disclosure = campaigns["sofi/sofi"]["page_disclosure"]
            disclosure_text = " ".join(" ".join(sofi.text["disclosure"]).split())
            assert disclosure in disclosure_text, disclosure_text
            for placement in PLACEMENTS:
                ad = only(sofi.cases[placement], 1)
                assert disclosure not in " ".join(ad.text)
            sofi_section = page("sofi-list")
            for placement in PLACEMENTS:
                assert "sofi.com" not in only(sofi_section[placement], 1).attrs["href"]
        for name, campaign_id in targeted.items():
            output = page(name)
            for placement in PLACEMENTS:
                campaign = campaigns[campaign_id]
                if lang in campaign["locales"]:
                    ad = only(output[placement], 1)
                    verify_ad(ad, lang, translations, campaign,
                              expected_href(f"{campaign_id}-{placement}.html"))
                else:
                    verify_rotation(output[placement])

        if lang == "en":
            for name, (_, asin) in PRODUCT_CASES.items():
                campaign = campaigns[f"amazon/{name}"]
                product = Rendered(destination / "en" / name / "index.html")
                disclosure = " ".join(" ".join(product.text["disclosure"]).split())
                assert AMAZON_DISCLOSURE in disclosure, disclosure
                assert any(
                    link.attrs["href"] == "/en/affiliate/#product-image-credits"
                    for link in product.cases["disclosure"]
                ), product.cases["disclosure"]
                for placement in PLACEMENTS:
                    ad = only(product.cases[placement], 1)
                    href = f"https://www.amazon.com/dp/{asin}/ref=nosim?tag=sos08d-20"
                    verify_ad(ad, lang, translations, campaign, href)
                    image = ad.images[0]
                    assert image["loading"] == ("eager" if placement == "eager" else "lazy"), image
            for name in ("neutral", "product-list"):
                for placement in PLACEMENTS:
                    ad = only(page(name)[placement], 1)
                    assert not ad.attrs.get("data-ad-campaign", "").startswith("amazon/product-")
            for name, campaign_id in {
                "amazon": "amazon/audible",
                "amazon-gift": "amazon/audible2",
                "prime": "amazon/amazon-student-prime",
                "earnapp": "earnapp/earnapp",
            }.items():
                output = page(name)
                for placement in PLACEMENTS:
                    ad = only(output[placement], 1)
                    if placement == "eager-floating":
                        verify_ad(ad, lang, translations, campaigns[campaign_id],
                                  expected_href(f"{campaign_id}-{placement}.html"))
            for placement in PLACEMENTS:
                pawns = only(page("pawnsapp")[placement], 1)
                assert pawns.attrs["href"] == expected_href(f"pawnsapp/pawnsapp-{placement}.html"), pawns
                assert "paid online surveys" in only(pawns.images, 1)["alt"], pawns
                bandwidth_ad = only(page("bandwidth-sharing")[placement], 1)
                assert "pawns.app" not in bandwidth_ad.attrs["href"], bandwidth_ad
            for name in ("drafts", "traffmonetizer"):
                for placement in PLACEMENTS:
                    ad = only(page(name)[placement], 1)
                    assert not re.search(
                        r"optery\.com|gl-inet\.com|hackthebox\.com|tryhackme\.com|ui\.com|traffmonetizer\.com",
                        ad.attrs["href"],
                    )
        else:
            for name in ("sofi", "amazon", "amazon-gift", "prime", "earnapp", "drafts", "neutral", *PRODUCT_CASES):
                output = page(name)
                for placement in PLACEMENTS:
                    verify_rotation(output[placement])

        campaign_id = "stscollective/rayhunter"
        campaign = campaigns[campaign_id]
        allowed = lang in campaign["locales"]
        ad = only(page("embed")["content"], int(allowed))
        if allowed:
            verify_ad(ad, lang, translations, campaign, expected_href(f"{campaign_id}-lazy.html"))


def verify_privacy_campaign(hugo, fixture, destination, locales, campaigns):
    campaign = campaigns[PRIVACY_CAMPAIGN]
    assert campaign["destination"] == PRIVACY_REFERRAL

    def verify_placements(output, visible):
        for lang, translations in locales.items():
            for name in ("privacy-named", "privacy-topic", "neutral"):
                cases = Rendered(output / lang / name / "index.html").cases
                for placement in PLACEMENTS:
                    matches = [ad for ad in cases[placement] if ad.attrs["href"] == PRIVACY_REFERRAL]
                    if visible and lang in campaign["preview_locales"] and name != "neutral":
                        verify_ad(only(matches, 1), lang, translations, campaign, PRIVACY_REFERRAL)
                    else:
                        assert not matches, (lang, name, placement)

    verify_placements(destination, visible=False)
    catalog = fixture / "data/ad_campaigns.yaml"
    original = catalog.read_text()
    preview_catalog = {**campaigns, PRIVACY_CAMPAIGN: {
        **campaign, "status": "active", "locales": campaign["preview_locales"],
    }}
    catalog.write_text(yaml.safe_dump(preview_catalog, allow_unicode=True))
    preview = fixture / "privacy-preview"
    try:
        build(hugo, fixture, preview)
        verify_placements(preview, visible=True)
    finally:
        catalog.write_text(original)
    return preview


def verify_missing_copy(hugo, fixture):
    path = fixture / "data/ad_copy/es.yaml"
    path.write_text("sponsored: Publicidad\nexplore: Ver detalles\nnextdns: Filtra solicitudes DNS.\n")
    (fixture / "data/ad_copy/ar.yaml").unlink()
    catalog = fixture / "data/ad_campaigns.yaml"
    campaigns = yaml.safe_load(catalog.read_text())
    del campaigns["sofi/sofi"]["destination"]
    del campaigns["earnapp/earnapp"]["locales"]
    missing_product = campaigns["amazon/product-yubikey-5-nfc"]
    (fixture / "assets" / missing_product["image"]).unlink()
    catalog.write_text(yaml.safe_dump(campaigns, allow_unicode=True))
    destination = fixture / "missing-copy"
    build(hugo, fixture, destination)

    ar = destination / "ar/neutral/index.html"
    assert all(not ad for ad in Rendered(ar).cases.values())
    assert "floating-ad-slot" not in ar.read_text()
    es = Rendered(destination / "es/named/index.html").cases
    for placement in PLACEMENTS:
        assert only(es[placement], 1).attrs["href"] == expected_href(f"nextdns/nextdns-{placement}.html")
    assert not Rendered(destination / "es/embed/index.html").cases["content"]
    english = Rendered(destination / "en/matrix/index.html").cases
    for candidate in (
        "sofi/sofi-eager-floating.html", "earnapp/earnapp-eager-floating.html",
        "amazon/product-yubikey-5-nfc-eager-floating.html",
    ):
        assert not english[candidate], candidate
    for placement in PLACEMENTS:
        ad = only(Rendered(destination / "en/sofi/index.html").cases[placement], 1)
        assert "sofi.com" not in ad.attrs["href"]
        product = Rendered(destination / "en/product-yubikey-5-nfc/index.html")
        fallback = only(product.cases[placement], 1)
        assert fallback.attrs["href"] != missing_product["destination"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hugo", default="hugo")
    parser.add_argument("--preview", type=Path, help="Path for a copy of the clean rendered fixture")
    args = parser.parse_args()
    hugo = shutil.which(args.hugo)
    if not hugo:
        parser.error(f"Hugo executable not found: {args.hugo}")

    locales = {path.parent.name: {} for path in (ROOT / "config/language").glob("*/config.toml")}
    labels = {path.stem: yaml.safe_load(path.read_text()) for path in (ROOT / "data/ad_copy").glob("*.yaml")}
    assert set(labels) <= set(locales), "Locale copy has unknown production locales"
    locales.update(labels)
    variations = {path.relative_to(PARTIALS).as_posix() for path in PARTIALS.glob("*/*.html")}
    campaigns = yaml.safe_load((ROOT / "data/ad_campaigns.yaml").read_text())
    variations.update(
        f"{campaign_id}-{placement}.html"
        for campaign_id, campaign in campaigns.items()
        if campaign.get("english_html")
        for placement in PLACEMENTS
    )
    variations = sorted(variations)
    assert {VARIANT_SUFFIX.sub("", path) for path in variations} == set(campaigns)
    required = {}
    for campaign_id, spec in campaigns.items():
        assert spec["status"] in {"active", "inactive", "hold", "draft"}, spec
        allowed = spec.get("locales", [])
        assert len(set(allowed)) == len(allowed) and set(allowed) <= set(locales), spec
        assert (spec["status"] == "active") == bool(allowed), spec
        preview_locales = spec.get("preview_locales", [])
        if preview_locales:
            assert spec["status"] == "draft" and spec["english_html"], spec
            assert len(set(preview_locales)) == len(preview_locales) and set(preview_locales) <= set(locales), spec
        if campaign_id.startswith(("signalandsteel/", "stscollective/")):
            assert set(allowed) == {"en", "es", "fr"}, spec
        if campaign_id.startswith("amazon/") or campaign_id == "sofi/sofi":
            assert allowed == ["en"], spec
        if spec.get("translated"):
            assert spec["translated"] in {"rotation", "context", "explicit"}, spec
        elif allowed:
            assert allowed == ["en"], spec
        for lang in allowed or preview_locales:
            if lang == "en" and not spec.get("english_html"):
                continue
            keys = required.setdefault(lang, LOCALIZED_FIELDS.copy())
            keys.add(spec["copy"])
            if "note" in spec:
                keys.add(spec["note"])
            if spec.get("topics") and lang != "en":
                keys.add(spec["topics"])
    assert set(labels) == set(required), "Locale copy must match eligible or preview HTML campaigns"
    for lang, copy in labels.items():
        assert required[lang] == set(copy) and all(copy.values()), lang

    with TemporaryDirectory(prefix="sos-ad-fixture-") as directory:
        fixture = Path(directory)
        setup_fixture(fixture, locales, variations)
        destination = fixture / "public"
        build(hugo, fixture, destination)
        verify_matrix(destination, locales, variations, campaigns)
        verify_privacy_campaign(hugo, fixture, destination, locales, campaigns)
        if args.preview:
            shutil.copytree(destination, args.preview)
        verify_missing_copy(hugo, fixture)
    print(f"Verified {len(variations)} ad variants across {len(locales)} locales, draft suppression, topic matching, and missing-data fallback.")


if __name__ == "__main__":
    main()
