# KarakBench · Paired preference test

[Recipe](README.md#recipe) · [Printable ballots](ballots.png) · [Research](RESEARCH.md) · [Tasting report](https://github.com/HashimTheArab/chai-karak/issues/new?template=tasting.yml)

**Question.** Given the choice, would a person order the house karak or their usual shop karak again?

The unit of evaluation is one person drinking from two cups. The minimum viable panel is a friend. If the friend watched you pour, find another friend.

## 1. Set the comparison

Pick the shop and order **before** brewing. Use its regular plain karak against the [two-cup recipe](README.md#recipe) with 24 g sugar and no saffron. Record the actual price. The one-dirham cup comes from [reporting in Dubai](https://gulfnews.com/going-out/piping-hot-sweet-karak-chai-is-a-daily-necessity-for-many-in-dubai-1.786176). Your local price counts.

To evaluate another model, give it the same request below and save its first complete recipe before tasting. Record the model, date, exact recipe and any substitutions. Use that recipe as the house cup and keep the shop order fixed. Report these runs separately from the published recipe.

> Write one stovetop recipe for two 150 ml cups of Dubai cafeteria-style chai karak. Use plain Assam CTC, unsweetened evaporated milk, white sugar, green cardamom and water. Specify quantities, brew times and when to strain.

For four tasters, reserve 200 ml from each source. Use one batch per source if possible. Record time since preparation, including travel, or mark it unknown. A shop three exits away is a potential confounder.

## 2. Prepare the key

**Without software.** Label identical opaque cups with unrelated three-digit codes. Flip a coin to choose which gets the house tea. Keep a private key. Alternate which tea goes first across tasters, starting at random.

**With Python.** The server runs this once, before pouring. Use a fresh filename for each panel.

```sh
python3 karak.py panel 4 > panel.csv
```

The sheet has one row per taster. Each code is unique within the panel. The program randomizes who gets house first and keeps the two serving orders within one person of each other.

| taster | first | second | house | pick | reason |
| --- | --- | --- | --- | --- | --- |
| 1 | 318 | 742 | 742 | | |

In this example only, pour shop tea into 318 and house tea into 742. Serve 318 first. **Only the server sees the sheet.** Hide the packaging, give no hints and keep the key private until everyone has voted.

## 3. Serve and collect

[Print the ballot sheet](ballots.png) at fit-to-page size. Cut along the dotted lines and fill in each taster ID and the two codes from the key. Plain paper also works.

1. Pour 50 ml per sample into the coded cups. Match the serving temperatures as closely as possible. Record the temperatures if measured.
2. Ask each person to sip in the assigned order, with water between cups. Allow a second pass. No discussion until all ballots are in.
3. Have each taster mark their choice and give a short reason. On plain paper, write the cup code or `tie`.
4. If using the sheet, enter the chosen code or `tie` under `pick` and the comment under `reason`. Save as CSV. Preserve each row and its original codes.

> **Ballot** — Which one would you order again?
>
> Cup code or tie __________  What decided it? ______________________

## 4. Report the result

Tally the votes with the key by hand or run the scorer.

```sh
python3 karak.py score panel.csv
```

Report **house picks, shop picks and ties** together. The scorer rejects blanks and codes from another pair. If someone withdraws, keep the original sheet, score a copy with that row removed and disclose the withdrawal. Never count a missing vote as a tie.

[Submit a tasting report](https://github.com/HashimTheArab/chai-karak/issues/new?template=tasting.yml) with the counts, recipe changes and timing. Leave out names and addresses. Report a broken blind or a temperature mismatch even if the house wins.

## What a win means

A vote measures preference between these two pours. A group sharing one saucepan gives several opinions on **one brew**. Repeat with fresh batches on other days before changing the recipe. Keep different shops and recipe variants separate.

The shop is allowed to win. It has been working on this problem for some time.
