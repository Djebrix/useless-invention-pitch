# The Useless Invention Pitch Tank

[![make.fun](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/Djebrix/useless-invention-pitch/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/Djebrix/useless-invention-pitch/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

Entry for [The Useless Invention Pitch Tank](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7) on make.fun: one line, 200 characters or fewer, selling a completely useless everyday invention to an investor.

## The line

> Investors, the SockSorter 9000 pairs your socks perfectly, then eats one of each pair for quality control. It has never made a matching pair — and frankly, neither have you.

## How it works

`main.py` (Python stdlib only) writes exactly that one line to `/output/entry.txt`. It asserts the line is a single line of 1–200 characters before writing, so the entry always passes the kit's gate. The output is fully deterministic: two runs produce byte-identical files.

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
