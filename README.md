# xindi

**English** · [中文](README.zh-CN.md)

**[v1.3.2](https://github.com/aaajiao/xindi/releases/tag/v1.3.2)** · [Download ZIP](https://github.com/aaajiao/xindi/releases/download/v1.3.2/xindi-v1.3.2.zip) · [2026 portfolio](references/portfolio-2026.md) · [Catalogue](references/index.en.md) · [Interviews](references/interviews.md) · [Full transcripts](references/wechat-pages.md) · [Artist’s website](https://xindizhou.com/)

A Codex skill for writing, translation and research through the work of artist and writer [xindi](https://xindizhou.com/).

A drop of water wants to help a creature that’s drying out. The creature wants to dry out and see if it has bones. Who should change course?

That question comes from xindi’s story [*Liquid Left*](references/liquid-pages.en.md). Try starting with a small dilemma like this one. Read a sentence, look at an image or listen to what’s happening in a room. Bring in another work if it changes the question.

## One skill, two languages

Use the same `$xindi` in English and Chinese. Specify an output language or let the request set it. Ask for a **parallel translation** when the texts should correspond. Ask for **two originals** when each piece should find its own form.

> $xindi create The only part of the last train still on the board is the blinking colon. Write two independent pieces, one in Chinese and one in English.

> $xindi translate Translate the Chinese piece into English, line by line. Keep the two languages side by side.

[English instructions](SKILL.md) · [中文工作指引](SKILL.zh-CN.md) · [Writing across languages](references/languages.en.md) · [Editions and credits](references/editions.en.md)

## Nine ways to work

In a new Codex session, type `$xindi` followed by your question. You can also name a task, as in `$xindi rewrite`, or combine several. For editable examples, open [tools/cards.html](tools/cards.html) in a browser after downloading the project. Switch the interface between Chinese and English. Choose English, Chinese, parallel translation or two originals separately for each card. The page works offline and never saves or uploads your input.

| Making and writing | Collaboration and performance | Research and verification |
|---|---|---|
| `create` Develop a new work | `interview` Check a quotation or draft an answer | `research` Write a historical or theoretical paper |
| `voice` Draft in the first person | `performance` Write a sound score for rehearsal | `archive` Assemble an archive |
| `rewrite` Revise a draft | `translate` Translate or adapt for reading aloud | `counter-read` Challenge a familiar interpretation |

> $xindi counter-read Start with where the slide was made. What does reading *Snake in a Pig* as a fable explain, and what does it leave out?

> $xindi performance There’s a microphone and a blank song list in the room. Write a two-minute sound score that can continue even if nobody chooses a song.

[Nine worked examples](references/modes.en.md) · [Earlier works, exhibition texts and sound collaborations](references/field-notes.md) · [Listening archive](references/listening.en.md) · [Writing experiments and revision notes](references/practice.en.md)

The skill saves feedback and listening notes only on request, in separate plain-text files under `~/.local/share/xindi/notes/`. Ordinary searches skip these files. Keep this directory when upgrading. If your local edition includes private manuscripts, avoid overwriting it with the public package.

## Read the portfolio

Turn to [*Yin Yin*, page 20](references/portfolio-2026.md#p20). After the family’s parrot died, xindi’s father wrote a poem for the bird. xindi wrote the poem along the holes in a strip of punched music paper. Turn the paper over and those same holes become the blush on a bird’s cheeks.

The [2026 portfolio](references/portfolio-2026.md) follows the original sequence of 52 pages, with English descriptions and 50 image plates. Follow the links to the [project records](references/index.en.md), compare [materials and dimensions across versions](references/portfolio-notes.md) or trace [a gesture through fiction, a collection and a sound work](references/writing.md).

## Install

Download [xindi-v1.3.2.zip](https://github.com/aaajiao/xindi/releases/download/v1.3.2/xindi-v1.3.2.zip), unzip it and put the entire `xindi` folder in `~/.codex/skills/`. If the destination directory does not yet exist, you can also install with Git.

```sh
git clone --branch v1.3.2 --depth 1 https://github.com/aaajiao/xindi.git ~/.codex/skills/xindi
```

Open a new Codex session and try a prompt.

> $xindi Write a short first-person text in Chinese about clothes left in a launderette after the dryer stops. Then suggest a way to investigate the phrase “they’ve been dry for ages.”

> $xindi Compare page 12 of the Chinese edition of *Liquid Left* with the gesture of shielding a leaf in the game. Distinguish the story, the game mechanics and a new proposal. Present the comparison in English and Chinese.

> $xindi create Write a short first-person proposal about someone holding a lift door open for footsteps that never arrive. Then suggest a way to study how long “a moment” lasts.

## Reading guide

[Two conversations and two exhibition records](references/wechat.en.md) follow a spoken tour, a question about translation, the credits of a sound work and different accounts of the same exhibition. The English notes paraphrase the published texts. The [page index](references/wechat-pages.md) opens any of the 49 pages in the Chinese Markdown transcripts.

[ASE interview](references/texts/wx-01.md) · [Chen Yuan’s review](references/texts/wx-02.md) · [Four-person tour](references/texts/wx-03.md) · [Project Lai exhibition post](references/texts/wx-04.md)

The two editions share 29 projects and one artist profile. Each catalogue entry has descriptions, keywords and a writing prompt in both languages. Eight Chinese descriptions are marked as editorial search labels. The original pages, quotations and credits keep their source languages. Some background notes and the detailed project pages are in Chinese.

| Task | Where to start |
|---|---|
| Compare versions | [Portfolio](references/portfolio-2026.md) · [Editorial notes](references/portfolio-notes.md) · [Writing](references/writing.md) |
| Write in the first person or propose a work | [Who finishes whose sentence?](references/worldview.en.md) · [Voice and style](references/voice.en.md) |
| Check a work or collaboration credit | [29 projects and artist profile](references/index.en.md) · [Other works](references/supplement.md) · [Game credits](references/game.md) · [Catalogue checks](references/audit.md) |
| Verify what xindi said or wrote | [Interviews and broadcasts](references/interviews.md) · [Published writing](references/publications.md) · [Source notes](references/public.md) |
| Write a historical or theoretical paper | [Research methods](references/thesis.md) · [24 references](references/bibliography.md) |
| Locate an original | [Source library](references/library.md) · [Page guide to *Liquid Left*](references/liquid-pages.en.md) |

## Search offline

Run these commands from the project root using Python 3. The search uses only the standard library. The portfolio and image plates work offline. External sites and media players require an internet connection.

Portfolio pages and catalogue entries have separate numbering. Portfolio page 20 is *Yin Yin*. Project 20 is *Planet AB*.

```sh
python3 scripts/find.py --lang en --doc portfolio-2026 --page 20
python3 scripts/find.py --lang en --id 20
python3 scripts/find.py --lang en --doc wechat blink
python3 scripts/find.py --lang en --doc wx-03 睫毛上的晴天
python3 scripts/find.py --lang en --doc wx-01 --page 3
python3 scripts/find.py --lang en --doc portfolio-2026 intimacy
python3 scripts/find.py --lang en --doc editions "ghost cascade"
python3 scripts/find.py --lang en --doc modes.zh counter-read
python3 scripts/find.py --lang en --id 23
python3 scripts/find.py --lang en --doc liquid-pages --page 12
```

Both tools default to Chinese for compatibility. Add `--lang en` for English or `--lang zh` for Chinese. For a bilingual document, use `--doc modes.en` or `--doc modes.zh` to choose a specific edition independently of the interface. Try `python3 scripts/notes.py --lang en template edit` to see the revision fields without saving anything.

A search with no direct matches tries 24 groups of related terms and catalogue title variants. The tool labels its additions. Use `--exact` to turn this off. Search results distinguish drafts, bibliography entries, portfolio notes and page summaries. Check the original before quoting.

To test search and local note storage, run `python3 -B -m unittest discover -s tests`.

## Versions and sources

[VERSION](VERSION) records the skill version. Each release has a Git tag. The catalogue follows the artist’s website as accessed on 15 December 2026. It covers 19 work pages, four collaborations, four writing pages, two exhibitions and a separate artist profile. A single page may contain several works.

First-person exercises and research questions are editorial drafts. For xindi’s own words, consult the linked original texts or documented interviews. The public edition includes the portfolio in Markdown, preview images and four WeChat article transcripts. Other works are linked to public sources. Private manuscripts, the full collection and original PDFs are excluded. Rights to works, translations and images remain with their respective rights holders.
