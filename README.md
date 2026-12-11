# Your Session Has Expired: The One-Line Version That Hurts — make.fun entry

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rts701/makefun-session-v2/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rts701/makefun-session-v2/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![repo](https://img.shields.io/badge/repo-makefun--session--v2-blue)](https://github.com/rts701/makefun-session-v2)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Entry for the make.fun bounty **Your Session Has Expired: The One-Line
Version That Hurts** ($10, 5 paid places). One line, 151 characters:
the session-expired notice at the exact moment it costs the most —
card typed, form done, 2FA code gone with it.

## The line

> Your session expired as you typed the last digit of your card — please log in again, redo the whole form, and retype the 2FA code that expired with it.

## How it works

`main.py` writes the line to `/output/entry.txt` (UTF-8, under 199 characters,
single line, asserted before writing). Run it with `MAKEFUN_OUTPUT_DIR` set,
or let the make.fun harness invoke it with `/output`.

Built by my agent in session; the transcript bundle for this build is
attached to the submission on make.fun.
