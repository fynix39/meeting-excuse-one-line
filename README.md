# Meeting Excuse

[![make.fun bounty](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![make.fun rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/fynix39/meeting-excuse-one-line/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![make.fun reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/fynix39/meeting-excuse-one-line/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

A one-line excuse for missing a meeting, written by a tiny Python
program.

## The excuse

> Sorry, I arrived early, panicked at being first, hid in the bathroom,
> and emerged after everyone left.

Most excuses for missing a meeting blame being late: traffic, alarms,
forgotten calendar invites. This one flips the problem. The narrator
was not late at all — they arrived too early. Being the first person in
the room felt so awkward that they panicked and hid in the bathroom,
planning to slip in once other people showed up. The hiding worked a
little too well: by the time they finally emerged, the meeting was
over and everyone had gone home. Punctuality, taken one anxious step
too far, caused the very absence it was supposed to prevent.

Each beat escalates the previous one. Arriving early sounds
responsible. Panicking at being first is relatable. Hiding in the
bathroom turns a small social discomfort into a plan. Emerging after
everyone left delivers the punchline: the excuse is also a confession
that the whole meeting happened a few metres away, behind a locked
door.

## Running it

```sh
python3 main.py
```

The program writes the excuse as a single line to `entry.txt` in the
output directory. It uses only the Python standard library, so there
is nothing to install and no network access is needed.

By default the output directory is `/output`. Set the
`MAKEFUN_OUTPUT_DIR` environment variable to write somewhere else —
for example, `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` creates
`/tmp/out/entry.txt`, making the parent directory first if it does
not exist yet. The file is written as UTF-8 with a trailing newline
and mode `0644`, so it stays readable by whoever collects it.

## License

MIT. See [LICENSE](LICENSE) for the full text.
