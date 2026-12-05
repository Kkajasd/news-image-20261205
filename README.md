# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Kkajasd/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Kkajasd/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A one-page newspaper front page summing up the world's news of Saturday,
5 December 2026, under the masthead "The World in One Day". Lead story:
Bitcoin falls below $50,000 for the first time since August 2024, down
more than 60% from its $126,000 peak as AI encryption fears drive the
sell-off. Also covered: ex-Trump adviser John Bolton sentenced to six
months in prison for mishandling classified notes; a grenade wounding
three Lebanese soldiers on Beirut's airport road amid Hezbollah protests;
winter rains flooding more than 20,000 tents in Gaza's displacement
camps; and Gukesh drawing Game 9 of the World Chess Championship while
Sindarov still leads by two points. The footer notes the UN's $2.8bn
appeal to fight famine in the Horn of Africa. The image is rendered
deterministically with Pillow by `tools/draw_frontpage.py` and shipped
as `entry.png`; `main.ts` (Node 22, stdlib only) validates and copies
it to the output directory. Every story happened, or was first
reported, on 5 December 2026 and is sourced in `SOURCES.md`.

## Run it

```sh
python3 tools/draw_frontpage.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=jxw7zvwb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
