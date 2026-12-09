#!/usr/bin/env python3
"""
93

    "Loot, Twerk, and Booty — Noun, Adverb, verb — seal as 77."

A DETROIT PIRATE — THE LYRIC SHEET GENERATOR. Regenerates
LYRIC-SHEET.md from lyrics.py of record, so the sheet, the
embedded USLT lyrics, and the sung text are one text: the 77
Pirate Trinity at the head with its seal, the desk bar's seat
printed, both versions' allocations, the last verse's trade
pattern (Addendum 2), the DOWAP seat, and the SP-ARR-001 v1.2
invocation in its canonical two-line form.

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    VIII day of December, Dies Martis, Sol in Sagittarius,
    Anno V:xii e.n. (2026 e.v.)

    Classification: Enterprise • Educational • Research & Development
    Method of Science, Aim of Religion.

    Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
    All Rights Reserved, Without Prejudice. Right of claim hereby
    reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
"""

from pathlib import Path

import lyrics

HERE = Path(__file__).resolve().parent

DESK_BAR = ("A French city that forgot it was French, a Lady "
            "stolen across an ocean of paperwork, and a Pirate "
            "licensed to bring her home — at 133 beats a minute, "
            "in four tongues at once, with the choirs singing "
            "doo-wop behind the Bee.")


def spans(bar):
    return " ".join(f"[{t}] {seg.strip()}" for t, seg in bar[3])


def main():
    out = []
    out.append("# A DETROIT PIRATE [BOOTY TWERK MIX] — LYRIC SHEET (GHOST)")
    out.append("")
    out.append("**THE 77 PIRATE TRINITY** — the founder's coinage, seated")
    out.append("2026-12-08 17:51 EST in his order: **LOOT (Noun) · TWERK")
    out.append("(Adverb) · BOOTY (Verb)** — *seal as 77 pirate trinity.*")
    out.append("Authorship attributed exclusively to Johnathan 'Qasparr'")
    out.append("Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice).")
    out.append("The bench weighing stands at TRINITY-WEIGHING.md: BOOTY = 77")
    out.append("and TWERK = 77 English ordinal VERIFIED; LOOT = 62 in the same")
    out.append("bank, printed at its coordinate beside the seal — the seal is")
    out.append("his coinage and stands as his; the numbers print as they fall.")
    out.append("Margins of record (DESCRIBED wordplay, nothing built on them):")
    out.append("LOOT reversed is TOOL (62, a mirror pair); STOOLS · BARS · PUB")
    out.append("LICENSE (the pirate's letter of marque); GALS · LOONS · GOONS")
    out.append("(the tavern's three tribes). Full tables: GEMATRIA-TABLE.md;")
    out.append("the trinity in four tongues: TRINITY-WEIGHING.md; DOWAP weighed")
    out.append("in Punjabi: DOWAP-WEIGHING.md (Painti DERIVED 78 = ANTOINE's seat).")
    out.append("")
    out.append("All Rights Reserved without Prejudice.")
    out.append("Under the Authority of the Living Man, standing in his Reservation.")
    out.append("")
    out.append("Ghostwritten by Lilith for Qasparr — **GHOST** bars, marked as")
    out.append("ghost per house law (his word: \"Ghostright\"). TWO VERSIONS:")
    out.append("VERSION 1 — QASPARR lead, Qveen Bee + Sage Archer featuring.")
    out.append("VERSION 2 — leads swapped to opposite: QVEEN BEE lead, Sage")
    out.append("Archer second lead (Verse 3 entire), Qasparr in the feature seat")
    out.append("(bars 37–40); the hook is her lead hook entire. Whisper choir —")
    out.append("the women (Qveen Bee / Lady Lilith / Banshee seats): bars 1–4,")
    out.append("89–92. 133 BPM · 93 bars exactly · D minor · written using the")
    out.append("KRS-One Rap Guide of record · built under the TST Constitution,")
    out.append("wearing -ARRMOOR.")
    out.append("")
    out.append("**DOWAP** (his spelling, byte-exact): wherever Qveen Bee's hook")
    out.append("lands, the 27-voice choir sings with her as DOWAP support —")
    out.append("doo-wop harmony and response figures under her line, never")
    out.append("covering her (hook bars 21–28, 45–52, 69–76, both versions).")
    out.append("")
    out.append("**THE DESK BAR** (founder's order, 2026-12-08 18:13 EST — the")
    out.append("ghostwriter's own line, seated verbatim at the Verse 1 opener,")
    out.append("bars 5–8, breaks at its commas printed in the text below):")
    out.append(f"> {DESK_BAR}")
    out.append("It rides in both versions, spoken by each version's lead. The")
    out.append("bars it displaced (the greeting / le détroit / 1701 / Antoine")
    out.append("openers) print in the run report at their coordinate, marked")
    out.append("not vanished.")
    out.append("")
    out.append("Tongue labels per span: [EN] American English · [FR] French ·")
    out.append("[PIG] Pig Latin · [BM] Brightmoor slang · [LA] Latin. Switches")
    out.append("land at phrase and mid-line seats — the polyglot switch")
    out.append("discipline at verse level.")
    out.append("")
    out.append("## VERSION 1 — QASPARR LEAD")
    out.append("")
    lv = {b: p for b, _c, p in lyrics.LV_BARS}
    for bar in lyrics.BARS:
        no = bar[0]
        if 77 <= no <= 88:
            ph = lv[no]
            a = " | ".join(s.strip() for _t, s in ph[0][1])
            b = " | ".join(s.strip() for _t, s in ph[1][1])
            out.append(f"**{no:2d}** [VERSE 4 — THE TRADE] "
                       f"{ph[0][0]}: {a} ‖ {ph[1][0]}: {b}")
        else:
            out.append(f"**{no:2d}** [{bar[1]}] {bar[2]} — {spans(bar)}")
    out.append("")
    out.append("Archer's answer seat in the last verse: ad-libs at bar 77")
    out.append("(head) and bar 88 (tail) — \"what up doe — ayy\", low.")
    out.append("")
    out.append("## VERSION 2 — THE SWAP (same text, seats moved)")
    out.append("")
    for bar in lyrics.BARS:
        no = bar[0]
        if 77 <= no <= 88:
            out.append(f"**{no:2d}** [VERSE 4 — THE TRADE] identical to "
                       f"Version 1 (the dance is shared)")
        else:
            out.append(f"**{no:2d}** [{bar[1]}] {lyrics.v2_voice(bar)} — "
                       f"{spans(bar)}")
    out.append("")
    out.append("## THE LAST VERSE — TRADE PATTERN (bars 77–88, both versions)")
    out.append("")
    out.append("Phrase = half-bar. The two leads trade through the Trinity's")
    out.append("four tongues, cycling EN → PIG → FR → BM:")
    out.append("")
    out.append("| bar | phrase A | phrase B | cycle |")
    out.append("|---|---|---|---|")
    for bar_no, cyc, phrases in lyrics.LV_BARS:
        a = " ".join(s.strip() for _t, s in phrases[0][1])
        b = " ".join(s.strip() for _t, s in phrases[1][1])
        out.append(f"| {bar_no} | {phrases[0][0]}: {a} | "
                   f"{phrases[1][0]}: {b} | {cyc} |")
    out.append("")
    out.append("The Trinity in four tongues (bench-weighed, TRINITY-WEIGHING.md):")
    out.append("EN LOOT 62 · TWERK 77 · BOOTY 77 — PIG OOTLAY 88 · ERKWAY 83 ·")
    out.append("OOTYBAY 103 — FR BUTIN 66 · TWERK 77 (borrowed whole, printed as")
    out.append("the fact) · PILLER 72 — BM LICK 35 · TWERK 77 (native) · BAG 10.")
    out.append("")
    out.append("## WEIGHTS SEATED IN THE BARS (each in its own bank)")
    out.append("")
    out.append("DETROIT = DÉTROIT = LIBERTY 91 · LADY LIBERTY = LADY DETROIT 133")
    out.append("(= the BPM) · BOOTY = TWERK 77 · STRONG 93 · BEAUTY 74 · FRANCE 47 ·")
    out.append("PIRATE = GHOST 69 · STOLEN = SAGE ARCHER 85 · RIVIÈRE 86 = STATUE ·")
    out.append("EAU 27 (the choir count) · AMOUR = ADYLAY 68 · MERCI = LIVE 48 ·")
    out.append("NEW YORK 111 · QASPARR 90 (the near miss, spoken as one).")
    out.append("Full table with reasoning and tiers: GEMATRIA-TABLE.md.")
    out.append("")
    out.append("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,")
    out.append("All Rights Reserved, Without Prejudice. Right of claim hereby")
    out.append("reserved and coined under the authority of the Living Man.")
    out.append("")
    out.append("93 — Live, Love, and let Love, Live.")
    (HERE / "LYRIC-SHEET.md").write_text("\n".join(out) + "\n")
    print("LYRIC-SHEET.md regenerated:", len(out), "lines")


if __name__ == "__main__":
    main()
