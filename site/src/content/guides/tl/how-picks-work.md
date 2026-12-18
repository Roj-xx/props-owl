---
title: "Paano gumagana ang picks namin"
description: "Saan galing ang %, at paano kami nagbibilang."
order: 5
---

Galing sa simpleng model at libreng public data ang picks namin. Madalas itong magkamali. Hindi ito inside info.

## Sino ang mananalo

May rating ang bawat team (Elo style) na ina-update mula sa mga resulta. Kapag may odds, inaalis namin ang margin ng bookmaker saka pinaghahalo: 70% market, 30% rating namin. Kapag walang odds, gaya sa MLBB, rating lang ang gamit, kaya ilagay sa builder ang odds ng sportsbook mo.

## Player props

Sa NBA, pinakamabigat ang mga huling laro, saka ang season average, playing time, kalaban, home o away, at kung sino ang wala. Sa ibang sport, pinaghahalo ang huling 10 laro at season average. Mula sa projection, kinukuha ang chance na lumampas sa line, at inilalapit namin sa 50% ang chance sa NBA dahil sa mga test, sobra ang kumpiyansa nito.

Ang panimulang line namin ay sarili naming tantiya, hindi sa sportsbook. Ilagay ang line ng sportsbook mo sa pahina ng player para may saysay ang %.

## Mga label

- **Kumpiyansa** (High, Medium, Low): dami ng laro na hawak namin, at layo ng % namin sa odds (o sa 50% kapag walang odds).
- **Sulit ang odds:** 3+ points na mas mataas ang % namin kaysa sa ipinahihiwatig ng odds, halimbawa 58% laban sa 55%. Hindi ibig sabihing mananalo ang pick.

## Pagbibilang

Ang binibilang ay ang pick na naka-freeze sa huling refresh bago magsimula ang laro, saka mamarkahang Won o Lost. Void ang mga na-postpone o na-cancel na laro at hindi kasama sa hit rate. Hindi namin tinatago ang talo.
