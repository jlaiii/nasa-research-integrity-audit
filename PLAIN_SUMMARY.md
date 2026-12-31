# The short version (no jargon)

**An independent check of NASA's public papers, pictures and data. Done 31 December 2026.**
Open the visual version: [`index.html`](index.html) · The full report: [`report.md`](report.md)

---

## The short answer

> **We found no case where our own evidence proves someone made results up.**
> We did find retracted papers (all but a couple for ordinary mistakes), one 1990 chemistry paper that
> looks like it was published twice, and a public data catalogue that is messy to use. Most of the
> viral "NASA faked it" claims we checked turned out to be things NASA itself already documents.

---

## How to read a finding

Every finding has one of five badges. Each badge has its own **shape** as well as its own word, so
you never have to rely on colour.

| Badge | Shape | Means |
|---|---|---|
| **CONFIRMED** | solid circle | We checked it and it holds up |
| **SUPPORTED** | solid triangle | Several clues agree; some doubt remains |
| **UNRESOLVED** | hollow circle | Something is odd, we could not find the cause |
| **DISPROVEN** | × | The suspicion was wrong, or has an ordinary explanation |
| **NO ISSUE FOUND** | ✓ | We looked and found nothing wrong |

**Why keep DISPROVEN items?** Because a check that only lists hits is not trustworthy. Keeping the
misses shows how often our own screens were wrong.

---

## What we looked at (the actual numbers)

| What | How many |
|---|---|
| Publication records screened | 1,440 |
| NASA images fingerprinted and compared | 826 (about 256,000 image pairs) |
| Data-catalogue entries sampled | 600 |
| Download links tested | 320 |
| Temperature series checked, plus an archived old copy | 2 + an old copy |
| Findings on the board | 31 |

---

## The six things worth knowing

1. **Retractions exist, and there are more than a simple search shows.** 15 retracted papers come back
   from a proper search of NASA's field centres (14 clearly NASA, 1 unclear) and a 16th is listed only
   by Retraction Watch. A search on "NASA" as a single institution returns **1**. Reason in almost every
   case we read: an honest error, often reported by the authors themselves.

2. **The one uncomfortable case is a 2026 engineering paper.** Two of its six authors are at NASA
   Langley. It was retracted because many of its cited sources could not be found in the journals,
   volumes or pages given. The authors agreed to the retraction. The notice does **not** say anyone
   meant to cheat, and does not say why it happened.

3. **One 1990 chemistry paper looks like it was published twice.** Same title, same four authors, same
   lab, same 32 references — in two different issues of the same journal, three months apart. Nobody
   ever issued a correction or retraction. It could be a publisher's filing mistake; we could not tell
   without reading both full papers. A second, similar-looking pair turned out to be two genuinely
   different studies, so that one is marked DISPROVEN.

4. **NASA's temperature table is revised, openly and regularly.** 876 of 1,685 monthly values changed
   between 2020 and 2026, by at most 0.05 °C. Most changes made older values slightly colder, which
   nudges the 140-year warming trend up by 0.0005 °C per decade — negligible. NASA publishes a dated
   log of every update.

5. **The picture library is cleaner than the rumours suggest.** In 826 images we found no case of one
   photo being presented as two different things. The famous "same clouds" claim is true and NASA said
   so in 2011 (satellites leave gaps near the equator). The Pluto "composite" and Apollo "studio"
   claims are contradicted by NASA's own captions.

6. **The weakest link is the data catalogue, not the science.** 567 of 600 sampled datasets at
   data.nasa.gov have no file attached; 133 of 320 links are labelled "binary" but point at web pages;
   8 links out of 320 were dead. That is plumbing, not misconduct — but it makes NASA data harder to
   reuse than it should be.

---

## What we could not check

- **NASA's technical reports (NTRS).** That server was unreachable from our machine. This is a real
  gap: NASA's grey literature is not covered by this audit.
- **Full text of the 1990 duplicate-looking paper.** Needs a journal subscription.
- **Whether any NASA research-misconduct case was ever formally decided.** None is published; NASA
  sends these to its Inspector General and keeps them confidential. "Not found" is not "never happened".
- **PubPeer.** Its API needs a key; we could not search it.
- **Any picture caption that was edited after it was first published.** We had no revision history.

---

## Where to go next

| If you want… | Open |
|---|---|
| The visual, filterable version of this page | [`index.html`](index.html) |
| The full report, 15 sections | [`report.md`](report.md) |
| Every finding as data | [`reports/findings.json`](reports/findings.json) |
| The list of sources with dates | [`SOURCES.md`](SOURCES.md) |
| What changed after other teams tried to break it | [`CHANGELOG.md`](CHANGELOG.md) |
| The scripts, to re-run a check yourself | [`scripts/`](scripts/) |

**One rule this project keeps:** nothing here says anyone cheated. Findings describe records and
numbers, not motives. Every claim links to the file, page or database record it rests on.
