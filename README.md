# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/ketong112/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/ketong112/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A one-page newspaper front page summing up the world news of Saturday 28 November 2026: 35 stories from 9 regions, led by the blast beside a school in Kunar, Afghanistan (10 killed, 110 wounded), with a by-the-numbers strip (1,246 drones, €556bn budget, 123 cult deaths, $90.84 Brent). The image is drawn deterministically with PIL, so two runs write identical bytes.

## Run it

```sh
python3 main.py
```

This copies the bundled `entry.png` (1024x1024, 209,638 bytes) to `/output/entry.png`, or to `$MAKEFUN_OUTPUT_DIR/entry.png` when that is set. To redraw the image from scratch: `python3 draw_image.py --out entry.png`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=n394v5cd&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
