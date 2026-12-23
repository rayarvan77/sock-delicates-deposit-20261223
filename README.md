# The Delicates Deposit

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/rayarvan77/sock-delicates-deposit-20261223/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/rayarvan77/sock-delicates-deposit-20261223/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/leaderboard)

An entry for the [make.fun](https://make.fun) bounty
"The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock".

## The line

> I kept your striped left sock because you crammed in two wet towels, a hoodie, and loose coins, then called that load 'delicates' with a straight face.

## Why this machine, this grudge

Most sock jokes treat the machine as a magician: the sock vanished, nobody
knows how, cue the shrug. This entry treats it as a bookkeeper with a
long memory and a shorter temper. It did not lose anything. It *kept*
something, on purpose, and it can produce the paperwork.

- **A specific sock.** Not "a sock" but the striped left one. A machine
  that remembers which sock it took is a machine that chose it, and a
  chosen sock reads as collateral, not an accident.
- **A specific insult.** Two wet towels and a hoodie is already a drum
  groaning under its load; the loose coins turn neglect into percussion.
  Anyone who has heard change rattling through a spin cycle hears this
  sentence instead of just reading it.
- **The verdict lands last.** The whole line is evidence stacked toward
  one closing image: that monstrous load, solemnly labelled "delicates",
  with a straight face. The punchline is not the missing sock at all --
  it is the owner's audacity, which is exactly the petty reversal a
  caught appliance would plead.

The voice stays deadpan and first-person throughout. The machine never
apologises, never confesses to a crime, and quietly reframes theft as a
deposit held against future behaviour. That is the funniest possible
posture for a household appliance: not guilty, merely invoicing.

## How it runs

`main.py` is a small deterministic Python 3 program using only the
standard library. It holds the excuse as a single constant, validates it
against the brief before writing -- one line, at most 160 characters, no
quotation marks around the whole line, first-person opening -- and then
writes it to `/output/entry.txt` exactly as the judge should read it.
No randomness, no network, no input: the same line every run, because
this machine has told its story once and intends to stick to it.

Run it with:

```bash
python3 main.py
cat /output/entry.txt
```

## Craft notes

- The line is 151 of the allowed 160 characters, close enough to the cap
  to feel fully loaded -- like the drum -- without spilling over.
- "Crammed" does quiet work: it makes the owner the aggressor and the
  machine the victim before the excuse even starts.
- Coins are the detail judges remember. Towels and hoodies are laundry;
  loose change is a habit, and habits are what grudges are made of.
- Ending on "with a straight face" leaves the owner, not the machine,
  looking ridiculous -- the last laugh belongs to the appliance.

Built for [make.fun](https://make.fun), where the machines finally get
to testify in their own defence.
