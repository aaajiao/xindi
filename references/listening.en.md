# Listening archive · Who changed what, and at which second?

**English** · [中文](listening.md) · [Catalogue](index.en.md) · [Working methods](modes.en.md)

## Three clocks for one title

Take [*We Still Need to Talk*](projects/13.md). The advertised duration of a performance, a track uploaded by the artist and the full length of a group broadcast each have their own starting point. The table records the versions we can identify. The listening work remains to be done.

| Version | Timing on record | What remains to be checked |
|---|---|---|
| [Live work](https://xindizhou.com/We-Still-Need-to-Talk) and [portfolio P38](portfolio-2026.md#p38) | The artist’s website gives 14 minutes. The [Weißensee exhibition record](field-notes.md) includes photographs. | How long did each performance last? How did the pauses coincide with shifts of gaze? The photographs carry no soundtrack. |
| [Radio version uploaded by xindi](https://soundcloud.com/lowercasedxindi/we-still-need-to-talk-refuge-worldwide-version) | 12:44. The [broadcast index](interviews.md) distinguishes the upload date from the broadcast date. | Awaiting listening. The difference in running times cannot tell us whether or where a passage was cut. |
| [Refuge Worldwide programme](https://refugeworldwide.com/radio/listening-into-hope-spatial-strategies-09-jul-2024) and [full recording](https://soundcloud.com/refugeworldwide/listening-into-hope-spatial) | Group broadcast on 9 July 2024. The full recording runs 2:58:20. | The relationship between the two recordings is still unclear. We have yet to locate the beginning and end of any corresponding passage within the full programme. |

To compare a broadcast with a live recording, find a turn you can recognise in both. Mark the time separately in each version. Listen to what happens immediately before and after the turn. If all you have from the live event is a photograph, compare the placement of the microphone and the direction of the performer’s gaze. Leave the field for audio edits blank. Keep private voices out of a public archive unless you have permission to include them.

## Two openings still to hear

[*Puzzle* and *Garden of Nowhere*](field-notes.md#sound-design) have shared sound design credits. The narration in *Puzzle* has a separate credit. The running times of the film and the soundtrack for *Garden of Nowhere* differ by one second.

First mark the opening sound and the first visible movement separately. Then put them together. Does the movement seem to end at a different moment? All we have checked so far are the published records. If a player asks for a login, stays muted or fails to play, mark the passage “awaiting listening”. A signal you could not access tells you nothing about silence in the work.

## Record a passage

Use one entry for one continuous passage from a version you can replay. Read the player’s clock and write the times as `HH:MM:SS`. First describe actions and changes you can hear again. Then give the role of each voice and your grounds for identifying it. Mark the span of anything indistinct. Put conjectures under interpretation. If two hearings disagree, keep both accounts and the conditions of each.

A [rehearsal score](modes.en.md) for a new work starts its own clock when the performance begins. Keep that score with the proposal, separate from observations of an actual recording.

| Fields | What to enter |
|---|---|
| `version`, `source`, `listening_date` | Name the work and track, the publisher, and a URL or verifiable local identifier. Use `YYYY-MM-DD` for the date. Specify a live recording, individual track, broadcast or edit. |
| `start`, `end`, `audible_event` | Take both times from the same player. Describe entrances, overlaps, stops and returns in sequence. Stay within the passage you heard. |
| `attribution_and_evidence`, `uncertainties`, `interpretation` | Who can be identified from the credits or from evidence within the piece? Distinguish the character from the person producing the voice. Leave unresolved identities among the uncertainties. |
| Second check | Replay the passage to check the times and speakers. Before quoting publicly, check what may be quoted and cite the track, version and time range. |

The [local notes tool](../scripts/notes.py) saves observations only when requested. Without a playable passage, record only the version information and leave the timecodes unknown. [Private record practices](practice.en.md) apply to listening notes, which are local by default.

Run these commands from the skill folder. Fill in the template using a passage you have heard and supply the resulting JSON file to `add`. Replace the sample path and key with your own.

```sh
python3 scripts/notes.py template listening --lang en
python3 scripts/notes.py add listening --lang en --key track-01 < /path/to/listened-segment.json
python3 scripts/notes.py show listening --lang en --key track-01
```

[WeChat source notes](wechat.en.md)　Use WX-03 pp. 3 and 18–21 to distinguish capturing a sound, amplifying it and hearing it in an occupied room. A published conversation supplies no recording timecodes.
