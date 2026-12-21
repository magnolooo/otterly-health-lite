# Otterly Health Lite 🦦

**English** | [中文](README.zh-CN.md) | [日本語](README.ja.md) | [한국어](README.ko.md)

**An otter who knows whether you're tired today.**

Otterly Health turns your body numbers into one glanceable page: an otter
whose mood follows your HRV, a sleep score that calculates itself, a mood
calendar, a period countdown, and a home-screen widget you see the moment
you wake up.

**[▶ Try the zero-install demo](https://magnolooo.github.io/otterly-health-lite/)** — no account,
runs entirely in your browser, demo data clearly labelled.
**Install the skill** for Claude Code, Codex, and other agent clients:

```sh
npx skills add magnolooo/otterly-health-lite
```

![Otterly Health Lite demo in English: otter HRV state, sleep score, mood calendar and period countdown on a pale-yellow page](docs/screenshot-en.png)

The demo switches between **English / 中文 / 日本語 / 한국어** (English by
default) — the description and the preview screenshot follow the language
you pick. Screenshots: [English](docs/screenshot-en.png) ·
[中文](docs/screenshot-zh.png) · [日本語](docs/screenshot-ja.png) ·
[한국어](docs/screenshot-ko.png)

The demo shares the **same look as the full version** — pale yellow,
warm pixel otter, big type, capsule buttons. What the full version sells
is functionality (Apple Health sync, wrist-temperature ovulation
prediction, long-term trend reading, themes, mood monthly report), not
the interface.

## What you get free

- **HRV body state, four moods** — 超放松 / Chill / Tense / ストレス,
  judged against your own HRV distribution, with an energy bar.
- **Sleep score** — duration 50 + regularity 30 + interruptions 20,
  calculated for you (`skills/otterly-health-lite/scripts/sleep_score.py`).
- **Mood calendar** — pick today's mood in the evening, see the month
  fill with otter faces.
- **Period countdown** — basic cycle-average estimate, labelled as an
  estimate.
- **7-day trend** — last week's sleep scores as simple bars.
- **Widget preview** — the iPhone home-screen widget layout.

## Free vs full

| | Lite (this repo) | Otterly Health full |
|---|---|---|
| Otter HRV state / sleep score / mood calendar / period estimate / widget | ✅ demo + skill | ✅ synced from your Apple Health |
| Trend | last 7 days | long-term trend reading |
| Wrist-temperature pattern / ovulation prediction | — | ✅ |
| Theme outfits / mood monthly report / dream-talk notes | — | ✅ |
| Price | free | US$4.99 one-time on Capafy |

**Full version:** https://capafy.ai/zh/agent/otterly-health-%E5%B0%8F%E6%B0%B4%E7%8D%AD%E6%97%A5%E8%AE%B0-apple%E5%81%A5%E5%BA%B7-hrv-%E7%9D%A1%E7%9C%A0%E5%88%86-%E5%A7%A8%E5%A6%88%E9%A2%84%E6%B5%8B-%E5%B0%8F%E7%BB%84%E4%BB%B6/6201281932
(US$4.99 one-time, no subscription.)

## Honest requirements & boundaries

- The demo needs nothing; the skill needs an agent client that can run
  skills. The **full version** needs an iPhone with Apple Health;
  wrist temperature needs a supported Apple Watch.
- First open does not auto-sync; after one manual sync it syncs on open
  and aligns last night's sleep in the morning. Data that can't be
  fetched is shown as missing, never invented.
- Demo data is simulated and labelled "demo"; clear it in one tap.
- **Privacy:** health data stays in your own space / local. No uploading
  to third parties, no tracking.
- A diary and self-observation tool, **not a medical device**: no
  diagnosis or treatment advice. Period/ovulation figures are estimates.

## Sister projects

- [Otterly Lucky Lite](https://github.com/magnolooo/otterly-lucky-lite) — daily fortune, otter radio, Lenormand.
- [Otterly Daily Lite](https://github.com/magnolooo/otterly-daily-lite) — your AI has a schedule too.

## License

Code and text: MIT (see [LICENSE](LICENSE)). The otter character,
artwork, and UI design are © the author and **not** covered by MIT —
see [ASSETS.md](ASSETS.md).
