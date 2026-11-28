[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![make.fun · rank](https://make.fun/badge/news-image-20261127/Xcryptoid/news-image-20261127-v2/rank.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![make.fun · reward](https://make.fun/badge/news-image-20261127/Xcryptoid/news-image-20261127-v2/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Day: 50 stories of Friday 27 November 2026

One image that sums up the world's news of Friday 27 November 2026:
a newspaper front page with 50 stories, verified against reporting
published on that day.

## What the image shows

- A masthead naming the day, and a red date-check line stating that
  every story on the page was reported on Friday 27 November 2026.
- Six lead stories: the US disabling a second ship at the Iran
  blockade, the EU failing to agree its budget and the €45bn Ukraine
  loan, Zelensky on Trump calling Putin a friend, Russian strikes on
  Ukraine's energy grid, the Congo Ebola outbreak passing 12,000
  cases, and Thanksgiving storms cutting power across the US.
- A schematic world map with the lead stories located by number.
- Two drawn scenes: a tanker and a warship in the Strait of Hormuz,
  and the BepiColombo probe at Mercury after ESA confirmed it safe
  in orbit.
- The remaining 44 stories in six sections — Conflict, Politics &
  Justice, Economy, Health & Climate, Science & Space, Sport &
  Society — with a full-day bar (00:00–23:59 UTC) and the named
  sources in the footer.

## How it is built

`render.py` draws `entry.png` (1024×1024) with Pillow from the 50
verified stories written in the script itself. `main.py` is a
standard-library-only copier: it copies `entry.png` into
`MAKEFUN_OUTPUT_DIR`, so both grader runs write identical bytes.

## Verify

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
python3 -c "import hashlib; print(hashlib.sha256(open('out/entry.png','rb').read()).hexdigest())"
```
