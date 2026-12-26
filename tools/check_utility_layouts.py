"""Check utility frames and quiz feedback in a minified English alternate build."""

import argparse
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright


REPO = Path(__file__).resolve().parents[1]
ORIGIN = "https://simeononsecurity.com"
WIDTHS = (320, 390, 768, 1440)


def routes():
    catalog = (REPO / "content/tools/index.en.md").read_text(encoding="utf-8")
    tools = set(re.findall(r"\]\((/[\w-]+/)\)", catalog)) - {"/sibling-sites/"}
    quizzes = {
        f"/{page.parent.name}/"
        for page in (REPO / "content").glob("*-practice-test/_index.en.md")
    } | {"/quiz/"}
    return tools, quizzes


def serve_local_build(route, output):
    url = urlsplit(route.request.url)
    if f"{url.scheme}://{url.netloc}" != ORIGIN:
        route.abort()
        return
    target = (output / unquote(url.path.lstrip("/"))).resolve()
    if target.is_dir():
        target /= "index.html"
    if target.is_relative_to(output) and target.is_file():
        route.fulfill(path=target)
    else:
        route.fulfill(status=404, body="")


def check_width(page, viewport):
    page.set_viewport_size({"width": viewport, "height": 850})
    geometry = page.locator(".content > main.utility-frame").evaluate("""frame => {
      const box = frame.getBoundingClientRect();
      const parent = frame.parentElement.getBoundingClientRect();
      const gutter = parseFloat(getComputedStyle(document.documentElement).fontSize);
      const controls = frame.querySelectorAll('input, select, textarea, button');
      return {
        width: box.width,
        expected: Math.min(parent.width - 2 * gutter, 800),
        centerOffset: (box.left + box.right - parent.left - parent.right) / 2,
        pageOverflow: document.documentElement.scrollWidth - window.innerWidth,
        outside: [...controls].filter(control => {
          const rect = control.getBoundingClientRect();
          return rect.width && (rect.left < box.left - 1 || rect.right > box.right + 1);
        }).map(control => control.id || control.tagName)
      };
    }""")
    assert abs(geometry["width"] - geometry["expected"]) <= 1, geometry
    assert abs(geometry["centerOffset"]) <= 1, geometry
    assert geometry["pageOverflow"] <= 1, geometry
    assert not geometry["outside"], geometry


def check_quiz(page, output, bank_url):
    assert bank_url, "No quiz bank request"
    bank_path = output / urlsplit(bank_url).path.lstrip("/")
    questions = json.loads(bank_path.read_text(encoding="utf-8"))
    assert len(questions) > 1, bank_path
    for question in questions:
        assert question["correctanswer"] in question["answers"], question["question"]

    page.set_viewport_size({"width": WIDTHS[0], "height": 850})
    first_answer = page.locator("#answers label span").first
    first_answer.wait_for()
    first_wrong = next(key for key in questions[0]["answers"] if key != questions[0]["correctanswer"])
    page.locator(f'#answers label:has(input[value="{first_wrong}"]) span').click()
    assert page.locator(f'#answers input[value="{first_wrong}"]').is_checked()
    page.locator("#submit-button").click()
    page.locator("#continue-button").wait_for()
    assert "undefined" not in page.locator("#correct-answer").inner_text()
    check_width(page, WIDTHS[0])
    page.locator("#continue-button").click()
    assert page.locator("#answers").evaluate("el => getComputedStyle(el).display") == "grid"
    assert page.locator("#continue-button").is_hidden()
    assert page.locator("#question").inner_text().strip()
    return len(questions)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Directory containing rendered HTML")
    engine = parser.add_mutually_exclusive_group()
    engine.add_argument("--channel", help="Installed Chromium channel, such as chrome")
    engine.add_argument("--webkit", action="store_true", help="Run against Playwright WebKit")
    args = parser.parse_args()
    output = args.output.resolve(strict=True)
    tools, quizzes = routes()
    failures = []
    questions_checked = 0

    with sync_playwright() as playwright:
        browser = (playwright.webkit if args.webkit else playwright.chromium).launch(channel=args.channel)
        context = browser.new_context(service_workers="block")
        context.route("**/*", lambda route: serve_local_build(route, output))
        # The banks shuffle in place. Keep their original order for the feedback check.
        context.add_init_script("Math.random = () => 0.999999")
        for path in sorted(tools | quizzes):
            page = context.new_page()
            bank_urls = []
            page_errors = []
            page.on("pageerror", lambda error: page_errors.append(str(error)))
            page.on("response", lambda response: bank_urls.append(response.url)
                    if "/quiz-dicts/" in response.url and response.ok else None)
            try:
                response = page.goto(ORIGIN + path, wait_until="load", timeout=10000)
                assert response and response.ok, f"Unexpected document response for {path}"
                assert page.locator("#utility-frame-styles").count() == 1, "Missing shared frame styles"
                assert page.locator(".utility-frame h1").is_visible(), "Missing utility title"
                if path in quizzes:
                    page.locator("#answers input").first.wait_for(timeout=5000)
                    assert page.locator("#practice-quiz-styles").count() == 1, "Missing quiz styles"
                for width in WIDTHS:
                    check_width(page, width)
                if path in quizzes:
                    questions_checked += check_quiz(page, output, next(iter(bank_urls), None))
                assert not page_errors, page_errors
            except Exception as error:
                failures.append(f"{path} {error}")
            finally:
                page.close()
        print(f"{browser.version}: checked {len(tools)} tools and {len(quizzes)} quizzes "
              f"at {', '.join(map(str, WIDTHS))} px, validated {questions_checked} answer keys")

    if failures:
        parser.exit(1, "\n".join(failures) + "\n")


if __name__ == "__main__":
    main()
