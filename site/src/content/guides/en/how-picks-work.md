---
title: "How our picks work"
description: "Where the % comes from, and how we keep score."
order: 5
---

Our picks come from a simple model and free public data. It is often wrong. It is not inside information.

## Who wins

We keep a rating for each team (Elo style), updated from results. When we have odds, we remove the bookmaker's margin and blend the two: 70% market odds, 30% our rating. When there are no odds, as with MLBB, we use the rating only. There are no free MLBB odds, so type your sportsbook's odds into the builder.

## Player props

For NBA props the projection weighs recent games (the latest ones most), the season average, playing time, the opponent and home or away. When we know a team's absences, it also adds what those absences free up for teammates. How much each of these counts was set by testing on past games. We also tried pace, defence by position, rest days and playing style, and left them out because they did not make the picks better. Props in other sports mix the last 10 games with the season average, then adjust for minutes, the opponent and home or away.

From the projection we work out the chance of going over the line. For NBA props, we then pull that number towards 50%, because checked against past games it was too sure of itself. The line we start from is our own estimate from the player's season average, not a sportsbook's, so the % only means something once you enter your sportsbook's real line.

## Labels

- **Confidence** (High, Medium, Low) depends on how many games we have and how far our % is from the odds. Without odds, it is how far from 50%.
- **Good value** means our % is at least 3 points above the % the odds imply, after removing the margin. For example 58% against 55%. It does not mean the pick will win.

## Keeping score

A pick can change between refreshes. The one that counts is frozen at the last refresh before the start. After the game it is marked Won or Lost. Postponed or cancelled games are Void and are left out of the hit rate.

The record tracks win picks and the props of the day. Losses are never hidden.
