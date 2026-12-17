---
title: "Paano gumagana ang picks namin"
description: "Saan galing ang %, at paano kami nagbibilang."
order: 5
---

Galing sa simpleng model at libreng public data ang picks namin. Madalas itong magkamali. Hindi ito inside info.

## Sino ang mananalo

May rating kami sa bawat team (Elo style) na ina-update mula sa mga resulta. Kapag may odds, inaalis namin ang margin ng bookmaker saka pinaghahalo: 70% market odds, 30% rating namin. Kapag walang odds, gaya sa MLBB, rating lang ang gamit. Walang libreng MLBB odds, kaya ilagay sa builder ang odds ng sportsbook mo.

## Player props

Sa NBA props, tinitimbang ng projection ang mga huling laro (mas mabigat ang pinakabago), season average, playing time, kalaban, at kung home o away. Kapag alam namin kung sino ang wala sa team, idinadagdag din namin ang nababakanteng parte para sa mga kakampi. Sinukat sa mga nakaraang laro kung gaano kabigat ang bawat isa. Sinubukan din namin ang pace, depensa kada posisyon, araw ng pahinga at playing style, pero hindi namin isinama dahil hindi gumanda ang picks. Sa props ng ibang sport, pinaghahalo ang huling 10 laro at season average, saka ina-adjust sa minutes, kalaban, at home o away.

Mula sa projection, kinukuha ang chance na lumampas sa line. Para sa NBA props, inilalapit pa namin sa 50% ang numerong iyon, dahil nang ikumpara sa mga nakaraang laro, sobra ang kumpiyansa nito. Ang line na panimula namin ay sarili naming tantiya mula sa average ng manlalaro sa buong season, hindi sa sportsbook, kaya may saysay lang ang % kapag inilagay mo ang totoong line ng sportsbook mo.

## Mga label

- **Kumpiyansa** (High, Medium, Low): depende sa dami ng laro na hawak namin at layo ng % namin sa odds. Kapag walang odds, layo mula sa 50%.
- **Sulit ang odds**: mas mataas nang hindi bababa sa 3 points ang % namin kaysa sa % na katumbas ng odds, tanggal na ang margin. Halimbawa 58% laban sa 55%. Hindi ibig sabihing mananalo ang pick.

## Pagbibilang

Pwedeng magbago ang pick sa bawat refresh. Ang binibilang ay ang naka-freeze sa huling refresh bago magsimula ang laro. Pagkatapos ng laro, mamarkahan itong Won o Lost. Void ang mga na-postpone o na-cancel na laro at hindi kasama sa hit rate.

Kasama sa record ang win picks at ang props of the day. Hindi namin tinatago ang talo.
