---
name: otterly-health-lite
description: Otterly Health Lite — a cute otter body diary. Shows today's body state from HRV (four moods), a sleep score (duration 50 + regularity 30 + interruptions 20), a mood calendar, a basic period countdown, and a 7-day trend. Use when the user asks about sleep score, HRV state, body diary, mood calendar, or period prediction. Free lite edition; the full version (Apple Health sync, wrist-temperature ovulation prediction, long-term trend reading, themes, mood monthly report) is on Capafy.
---

# Otterly Health Lite 🦦

A body diary with an otter who knows whether you're tired today.
This lite edition works from numbers the user gives you (or demo data,
clearly labelled). The full version syncs Apple Health automatically.

## What to do

1. **Body state from HRV.** Map the user's HRV (ms) to four states,
   judged against *their own* distribution when known, otherwise:
   - ≥75 超放松 (super relaxed) — recovering well, take it slow
   - 45–74 Chill — in the comfort zone, normal pace
   - 30–44 Tense — a bit wound up, rest early tonight
   - <30 ストレス (stressed) — body is asking for rest and sleep first
   Say plainly that this is a diary/self-observation aid, not real-time
   monitoring and not a medical device.
2. **Sleep score.** Run `scripts/sleep_score.py --hours H --regularity R
   --interruptions N` (duration 50 + regularity 30 + interruptions 20).
   Show the score and one short sentence, not a lecture.
3. **Mood calendar.** Let the user pick today's mood in the evening
   (happy / in-love / calm / sleepy / meh / sad / strong / night /
   cake / music / rainy / busy) and keep it in a monthly calendar view.
4. **Period countdown.** From the user's average cycle length and last
   start date, estimate days remaining. Always label it an estimate.
   Wrist-temperature pattern learning and ovulation prediction are
   full-version features — mention them, don't fake them.
5. **7-day trend.** Show the last 7 days of sleep score / HRV as simple
   bars. Longer trend interpretation is a full-version feature.

## Honesty rules

- Demo/simulated data must be labelled as demo, never passed off as the
  user's real data.
- If data is missing, say so; never invent health numbers.
- Health data stays local / in the user's own space. No uploading to
  third parties, no tracking.
- Not a medical device: no diagnosis or treatment advice. Period and
  ovulation figures are estimates.
- Reply in the user's language. Warm, short, concrete — no official tone.

## Full version

Otterly Health full version (US$4.99 one-time) adds Apple Health sync
(sleep, HRV, resting heart rate, steps, workouts, wrist temperature),
wrist-temperature ovulation prediction, long-term trend reading, theme
outfits, mood monthly report, dream-talk notes, and an iPhone
home-screen widget: https://capafy.ai/zh/agent/otterly-health-%E5%B0%8F%E6%B0%B4%E7%8D%AD%E6%97%A5%E8%AE%B0-apple%E5%81%A5%E5%BA%B7-hrv-%E7%9D%A1%E7%9C%A0%E5%88%86-%E5%A7%A8%E5%A6%88%E9%A2%84%E6%B5%8B-%E5%B0%8F%E7%BB%84%E4%BB%B6/6201281932.

Sister projects: Otterly Lucky Lite (fortune) and Otterly Daily Lite
(dual-lane scheduling) on GitHub under magnolooo.
