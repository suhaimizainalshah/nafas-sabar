<p align="center"><img src="brand/logo.png" width="420" alt="Nafas Sabar logo: a dandelion clock with seeds drifting away, beside the words Nafas Sabar, pause before you act"></p>

# Nafas Sabar: pause before you act

*Sabar* means “be patient” or “hold on” in Malay and Indonesian.

Nafas Sabar is a small mobile web app for a hard moment: a minute to breathe with a flower before you act. It suits any moment of
pressure, and it has a special path for the most dangerous one: **being rushed by a scammer**. Scams work by rushing people: *your
account will be frozen*, *the police are on their way*, *click this link*, *read me the code*.

**Two ways in:** tap **Pause now** (or shake the phone) for a general pause, after which Nafas Sabar gently asks whether someone is
rushing you; or tap **“Being rushed to pay, click or share a code? Check for a scam”**, and Nafas Sabar:

1. **Guides one calm minute:** breathe in for four seconds, out for six. On every breath out, seeds drift off a dandelion clock.
2. **Asks three questions** about the warning signs scams share: being rushed; being asked for money or a code; being told to keep it secret.
3. **Points to real help:** one-tap calls to **verified** scam helplines, each labelled with its country, plus calling your bank and telling
   someone you trust. Then it asks, optionally, whether they paid or shared anything, with support if they did.

Each pause grows a wildflower in your garden. Choose a **dandelion** or a **wildflower** to breathe with. In **English and Malay**,
with helplines for Malaysia and Singapore. Works offline once opened.

## Privacy, and how Nafas Sabar knows whether it helps
**Your answers stay on your phone.** The three questions, your language, flower and garden are kept in your browser only.
No accounts, no location, no cookies.

**Anonymous counting, with GoatCounter.** On the live site, Nafas Sabar counts visits and a few events: a pause started or completed,
help shown, a helpline tapped, and which button was pressed for the optional question *“Afterwards: did you pay or share anything?”*
(*No, I stopped* · *Not yet* · *Yes, I did*). Nothing else: no phone numbers, no answers to the three questions, nothing about the
person. GoatCounter uses no cookies. **Counting is skipped entirely if the browser sends Do Not Track or Global Privacy Control**,
and never runs while testing. Set your own GoatCounter address in `COUNTER`, near the top of the script in `index.html`.

**What the counts can and cannot tell you.** “No, I stopped” is the closest measure of success, but it is self-reported: many
people will not answer, and some may answer kindly rather than accurately. Read it as an encouraging signal, not proof, and look
at trends (the share of completed pauses that end in “No, I stopped”) rather than single numbers. Pauses taken offline are not
counted.

## The behavioural science behind it
- **Urgency and present bias.** Under time pressure, people weigh the immediate (avoiding the threatened loss now) far more than
  the later (the money gone for good). Scams exploit this deliberately.
- **Cooling-off periods.** A pause before an irreversible decision is one of the best-established protections in consumer
  policy, for the same reason: it gives the reflective mind time to catch up with the alarmed one.
- **EAST.** The Behavioural Insights Team, now part of Nesta, recommends making good behaviour **Easy, Attractive, Social and
  Timely**. Nafas Sabar is one tap (Easy), calm and beautiful (Attractive), suggests telling someone you trust (Social), and is there at
  the moment of pressure (Timely).
- **A little friction, used kindly.** “Skip” only appears after 20 seconds. The friction that slows good choices elsewhere
  (*sludge*, in Richard Thaler's term) here slows a hasty, harmful one.
- **Choice architecture** (Richard Thaler and Cass Sunstein, *Nudge*, 2008): the whole journey makes the safe choice, stopping
  and checking, the easy one.

**When in doubt, check first:** “Not sure”, or a question left unanswered, is treated as a warning sign.

## Offline
Once Nafas Sabar has been opened **once with internet** on its hosted address, it works **with no connection at all**, best when added
to the home screen. Calling a helpline needs no internet either, since calls use the phone network. Anonymous counts are not sent
while offline.

The service worker (`sw.js`) caches the app itself — the page, manifest and icons — so the pause, the three questions and the helplines all work offline. It registers on any secure context: the live https site, and `http://localhost` for checking offline use locally. A first visit still needs internet, to fetch and cache the app; and if one cached file fails to save, the rest still cache, so a single missing icon cannot break offline use.

## Opening Nafas Sabar after a phone call
Web apps cannot detect phone calls: browsers do not allow it, which protects everyone's privacy. On **Android**, a free automation
app can do it instead. With **MacroDroid**, for example (menu names may differ slightly between versions):
1. Add a macro. Trigger: **Phone → Call ended**.
2. Action: **Open website**, with the address `https://aibenar.dev/nafas-sabar/` (or open the Nafas Sabar icon on the home screen).
3. Save it. After every call, Nafas Sabar opens, ready for a pause.

This suits an older relative well, set up together with them. Choose a well-known automation app, and only allow it what this needs.
On **iPhone**, no app or shortcut can react to a call ending, so place Nafas Sabar's icon next to the Phone app, where it is easy to reach.

## The design
- **The dandelion** has **89 seeds**, a Fibonacci number, placed on the **golden-angle spiral** (about 137.5°), the pattern real
  dandelion and sunflower heads grow in. It is drawn in code (`dandelion()` in `index.html`), so it stays sharp on any screen.
- **The wildflower** to breathe with has **34 petals** around a centre of **55 florets** on the golden spiral (both Fibonacci numbers).
- **The garden's wildflowers** have Fibonacci petal counts (3, 5, 8, 13).
- **A sky that follows the time of day,** from the phone's own clock: light turquoise in the morning, bright turquoise in the middle of
  the day, light blue in the late afternoon, and a soft, normal blue in the evening and at night, never dark. Text stays easy to read
  on every sky (tested).
- **Large tap targets**, gentle vibrations at each breath, and stillness for anyone who prefers reduced motion.
- **Your language, flower and garden are remembered** on the phone, so Nafas Sabar opens the way you left it.

## Logo and icons
Every mark is built on the same idea as the app: a dandelion clock, its seeds on the **golden-angle spiral**, a few drifting away.

| File | What it is for |
| --- | --- |
| `favicon.svg`, `favicon-32.png` | **The browser tab.** A bold version with **13 larger seeds** (a Fibonacci number) and a thick stem, because fine detail blurs at 16 pixels |
| `icon.svg`, `icon-180.png`, `icon-192.png`, `icon-512.png` | **The app icon** on home screens: the detailed dandelion, 55 seeds |
| `icon-maskable-512.png` (`brand/icon-maskable.svg`) | **Android's adaptive icon:** a full square background, with the flower inside the safe zone, so phones can crop it to a circle or squircle |
| `brand/logo.svg`, `brand/logo.png` | **The logo:** the dandelion with “Nafas Sabar” and “pause before you act” |
| `brand/logo-wildflower.svg`, `.png` | **The wildflower logo:** 34 petals around 55 golden-spiral florets, matching the app's second flower |
| `og-image.png` (`brand/og-image.svg`) | **The picture shown when the link is shared** on WhatsApp, LinkedIn or elsewhere (1200 × 630) |

<p align="center"><img src="brand/logo-wildflower.png" width="320" alt="Nafas Sabar logo with a wildflower"> &nbsp; <img src="og-image.png" width="420" alt="Nafas Sabar's sharing image: the dandelion, the name, and the words: Breathe for a minute. Check for a scam. Call a verified helpline."></p>

The logos' text uses a rounded sans-serif (Nunito, or the system's closest), so it can look slightly different on each computer.
For print or a fixed design, use the PNG versions.

## Where the helplines come from
From the **Pertolongan** registry, where each service is verified from an official government source, with the date checked:
Malaysia's **National Scam Response Centre (997)**, and Singapore's **ScamShield Helpline (1799, or +65 6869 1799 from overseas)**.
Both are shown, each labelled with its country, rather than guessing where the person is. Their descriptions are in English for
now, also in the Malay version: translating them is a good next step.
In an emergency, both countries use **999**. When a helpline changes, update Pertolongan's registry first, then Nafas Sabar.
Helplines change: the numbers here were last checked against their official sources on 29 November 2026. Before relying on a
number, check it against the official source first.

## Install
It is a website you can add to your home screen: open it in your phone's browser, then **Share → Add to Home Screen** (iPhone)
or **⋮ → Add to Home screen** (Android). To host it, put these files in a GitHub repository named `nafas-sabar` with GitHub Pages
switched on: it will appear at `aibenar.dev/nafas-sabar/`.

## Language review
The Malay text, including the three questions and the messages after them, was **reviewed by a native speaker** (Suhaimi Zainal
Shah) on 30 November 2026. When you change any wording, ask a native speaker to check it again: someone reading it under pressure
needs to understand it instantly. The helpline descriptions are still in English in both versions, as they come from the
Pertolongan registry; adding Malay descriptions there is the next language step.

## Limits
Nafas Sabar does not detect scams, block calls or contact anyone for you. It helps a person pause, think and reach real help. It covers
Malaysia and Singapore for now. It is not a substitute for the police or your bank.

## Tests
`pip install pytest playwright && python -m playwright install chromium && pytest -q tests`: the journey on two phone sizes,
both paths, both languages, the “not sure” rule, the garden, the remembered language, that nothing is sent while testing, and
readability on every sky, and that the app still opens with the connection off after one visit.

## About
Made by [AI Benar Advisory](https://aibenar.dev/), alongside Samaran, Pertolongan and Selut. MIT licence.
