"""Sabar end to end, on two phone sizes. Timers are sped up, so the one-minute pause passes in moments.
Run:  pip install pytest playwright && python -m playwright install chromium && pytest -q tests"""
import functools, http.server, threading
from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
FAST = "const _st=window.setTimeout;window.setTimeout=(f,d)=>_st(f,Math.min(d||0,5));const _si=window.setInterval;window.setInterval=(f,d)=>_si(f,Math.min(d||0,5));"
AXE = next((p for p in (Path("/tmp/axe.js"), ROOT / "node_modules" / "axe-core" / "axe.min.js") if p.exists()), None)


@pytest.fixture(scope="module")
def url():
    h = functools.partial(type("Q", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=str(ROOT))
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h); threading.Thread(target=s.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{s.server_address[1]}/index.html"; s.shutdown()


@pytest.fixture(scope="module")
def pw():
    with sync_playwright() as p:
        b = p.chromium.launch(); yield b; b.close()


def page(pw, w=390, h=844, scheme="light", tz="Asia/Kuala_Lumpur", fast=True):
    ctx = pw.new_context(viewport={"width": w, "height": h}, color_scheme=scheme, timezone_id=tz, locale="en-GB")
    if fast:
        ctx.add_init_script(FAST)
    return ctx, ctx.new_page()


def axe(p):
    if not AXE:
        return []
    p.add_script_tag(content=AXE.read_text())
    return p.evaluate("axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa']}}).then(r=>r.violations.map(v=>v.id+': '+v.nodes.slice(0,2).map(n=>n.target.join(' ')).join(' | ')))")


def through_pause(p):
    """The scam path: the pause, then the three questions."""
    p.click("#scam"); p.wait_for_selector("[data-q]", timeout=5000)


# Real phones lose about a sixth of the screen to the browser's address bar and the system's buttons, so test the space that is left:
# about 700 points tall on a typical phone (as on a Samsung with Chrome), 640 on a small one.
@pytest.mark.parametrize("w,h", [(390, 700), (360, 640)])
def test_the_home_screen_fits_with_room_to_breathe(pw, url, w, h):
    ctx, p = page(pw, w, h); p.goto(url)
    assert p.locator(".seed").count() == 89                                   # 89 seeds: a Fibonacci number
    for el in ("#go", "#scam"):
        box = p.locator(el).bounding_box()
        assert box["y"] + box["height"] <= h, el + " must be visible without scrolling"
    flower = p.locator("#flower").bounding_box()
    assert flower["height"] <= 0.27 * h, "the home flower is kept small, so the screen does not feel crowded"
    title = p.locator(".hero h1").bounding_box()
    assert flower["y"] - (title["y"] + title["height"]) >= 24, "space between the words and the flower"
    ctx.close()


SCALED = "const _st=window.setTimeout;window.setTimeout=(f,d)=>_st(f,(d||0)/50);const _si=window.setInterval;window.setInterval=(f,d)=>_si(f,(d||0)/50);"


def test_im_calm_now_moves_on_at_once_and_stays(pw, url):
    # time runs 50 times faster: the skip link appears after about 0.4 seconds, and the whole minute would end after about 1.2
    ctx = pw.new_context(viewport={"width": 390, "height": 700}); ctx.add_init_script(SCALED); p = ctx.new_page(); p.goto(url)
    p.click("#go"); p.wait_for_selector("#skip:not([hidden])", timeout=3000)
    p.click("#skip")
    assert p.locator("#yes").count() == 1, "the gentle check appears immediately"
    p.wait_for_timeout(800)
    assert p.locator("#yes").count() == 1, "and nothing from the stopped pause moves the screen on afterwards"
    ctx.close()


def test_the_whole_journey_with_a_warning_shows_both_countries_helplines(pw, url):
    ctx, p = page(pw); p.goto(url)
    assert p.locator("#country").count() == 0                                # language is the only setting
    through_pause(p)
    assert p.evaluate("window.__sabar.store().pauses") == 1
    p.click("[data-q=q1][data-a=yes]"); p.click("[data-q=q2][data-a=no]"); p.click("[data-q=q3][data-a=no]")
    p.click("#see")
    assert "warning signs of a scam" in p.inner_text(".verdict")
    calls = p.locator(".call")
    assert [calls.nth(i).get_attribute("href") for i in range(calls.count())] == ["tel:997", "tel:1799"]
    assert "in malaysia" in p.inner_text(".help").lower() and "in singapore" in p.inner_text(".help").lower()    # the labels are shown in capitals
    ctx.close()


def test_no_warning_signs(pw, url):
    ctx, p = page(pw); p.goto(url)
    through_pause(p)
    for q in ("q1", "q2", "q3"):
        p.click(f"[data-q={q}][data-a=no]")
    p.click("#see")
    assert "No common warning signs" in p.inner_text(".verdict") and "ScamShield" in p.inner_text(".help")
    ctx.close()


def test_not_sure_or_unanswered_is_treated_as_check_first(pw, url):
    ctx, p = page(pw); p.goto(url); through_pause(p)
    p.click("[data-q=q1][data-a=no]"); p.click("[data-q=q2][data-a=unsure]"); p.click("[data-q=q3][data-a=no]"); p.click("#see")
    assert "warning signs" in p.inner_text(".verdict")
    p.click("#again"); p.wait_for_selector("[data-q]", timeout=5000); p.click("[data-q=q1][data-a=no]"); p.click("#see")   # two unanswered
    assert "warning signs" in p.inner_text(".verdict")
    ctx.close()


def test_malay_throughout(pw, url):
    ctx, p = page(pw); p.goto(url); p.click("#lang")
    assert "Berhenti sekarang" in p.inner_text("#go") and p.evaluate("document.documentElement.lang") == "ms"
    through_pause(p)
    assert "Adakah mereka mendesak anda" in p.inner_text("main")
    for q in ("q1", "q2", "q3"):
        p.click(f"[data-q={q}][data-a=yes]")
    p.click("#see")
    assert "tanda-tanda amaran" in p.inner_text(".verdict") and "di malaysia" in p.inner_text(".help").lower()
    ctx.close()


def test_the_wildflower_has_34_petals_that_blow_away(pw, url):
    ctx, p = page(pw); p.goto(url)
    p.click("[data-f=wild]")
    assert p.locator(".seed").count() == 34 and p.get_attribute("[data-f=wild]", "aria-pressed") == "true"
    p.reload()
    assert p.locator(".seed").count() == 34                                   # the choice is remembered
    through_pause(p)
    assert p.evaluate("window.__sabar.store().pauses") == 1
    ctx.close()


@pytest.mark.parametrize("answer,words", [("stopped", "Well done"), ("notyet", "Take your time"), ("did", "It’s not your fault")])
def test_the_afterwards_question_answers_kindly(pw, url, answer, words):
    ctx, p = page(pw); p.goto(url)
    p.evaluate("window.__sabar.help(true)")
    p.click(f"[data-out={answer}]")
    assert words in p.inner_text("#outmsg")
    if answer == "did":
        assert "Call your bank now" in p.inner_text("#outmsg")
    ctx.close()


def test_no_counting_script_loads_while_testing(pw, url):
    ctx, p = page(pw); p.goto(url)
    assert p.evaluate("!document.querySelector('script[data-goatcounter]')")    # counting only on the live https site
    ctx.close()


def test_the_garden_grows_and_nothing_is_sent(pw, url):
    ctx, p = page(pw); sent = []
    p.on("request", lambda r: sent.append(r.url) if "127.0.0.1" not in r.url else None)
    p.goto(url)
    for _ in range(3):
        through_pause(p); p.click("[data-q=q1][data-a=no]"); p.click("#see"); p.click("#home")
    assert "3 pauses so far" in p.inner_text(".note")
    assert sent == [], "Sabar must not contact anything but its own files"
    ctx.close()


def test_a_general_pause_then_a_gentle_check(pw, url):
    ctx, p = page(pw); p.goto(url)
    p.click("#go"); p.wait_for_selector("#yes", timeout=5000)                # a general pause ends with a gentle question, not the scam check
    assert "Is someone rushing you" in p.inner_text("main") and p.evaluate("window.__sabar.store().pauses") == 1
    p.click("#yes"); p.wait_for_selector("[data-q]")                         # yes: on to the three questions
    p.evaluate("window.__sabar.home()"); p.click("#go"); p.wait_for_selector("#no", timeout=5000)
    p.click("#no")
    assert "Glad it helped" in p.inner_text("#bye")
    ctx.close()


def test_the_language_is_remembered_after_reopening(pw, url):
    ctx, p = page(pw); p.goto(url); p.click("#lang")
    p.close(); p = ctx.new_page(); p.goto(url)                               # close and reopen, as after a phone restart
    assert "Berhenti sekarang" in p.inner_text("#go")
    ctx.close()


@pytest.mark.parametrize("hour,sky", [(7, "morning"), (12, "day"), (17, "afternoon"), (21, "evening"), (2, "evening")])
def test_the_sky_follows_the_time_of_day_and_stays_readable(pw, url, hour, sky):
    ctx, p = page(pw, fast=False); p.goto(url)          # normal speed: sped-up timers would rerun the five-minute sky check at once
    p.evaluate(f"window.__sabar.setSky({hour})")
    assert p.evaluate("document.documentElement.dataset.sky") == sky
    found = {"home": axe(p)}
    p.evaluate("window.__sabar.help(true)"); found["help"] = axe(p)
    assert all(v == [] for v in found.values()), found
    ctx.close()


def test_every_screen_is_accessible(pw, url):
    ctx, p = page(pw); p.goto(url)
    found = {"home": axe(p)}
    p.evaluate("window.__sabar.questions()"); found["questions"] = axe(p)
    p.evaluate("window.__sabar.help(true)"); found["help"] = axe(p)
    p.evaluate("window.__sabar.calmEnd()"); found["after a general pause"] = axe(p)
    assert all(v == [] for v in found.values()), found
    ctx.close()


def test_works_offline_after_one_visit(pw, url):
    # The service worker registers on http://127.0.0.1 too: localhost is a secure
    # context, so offline use can be checked locally, not only on the live site.
    ctx, p = page(pw, fast=False); p.goto(url)
    p.wait_for_function("() => navigator.serviceWorker && !!navigator.serviceWorker.controller", timeout=10000)
    ctx.set_offline(True)
    p.reload()
    assert p.locator("#go").count() == 1, "the home screen must load with no connection"
    assert p.locator(".seed").count() == 89
    ctx.set_offline(False)
    ctx.close()
