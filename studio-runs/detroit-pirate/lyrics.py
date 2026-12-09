#!/usr/bin/env python3
"""
93

    "Detroit ninety-one — Liberty ninety-one — same lady."

A DETROIT PIRATE [BOOTY TWERK MIX] — THE LYRIC SHEET AS DATA
(2026-12-08). GHOST bars, written by Lilith for Qasparr —
marked GHOST per house law; the byte-identical rule does not
apply, because these are ghost bars FOR him, not his filed
verses. Lead: QASPARR (imagined synthetic voice of record,
2Pac register seat — never a recording or clone of his voice).
Features: QVEEN BEE (alto seat, the -5 lesson of record) and
SAGE ARCHER.

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    VIII day of December, Dies Martis, Sol in Sagittarius,
    Anno V:xii e.n. (2026 e.v.)

    Classification: Enterprise • Educational • Research & Development
    Method of Science, Aim of Religion.

    Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
    All Rights Reserved, Without Prejudice. Right of claim hereby
    reserved and coined under the authority of the Living Man.
    Built under the TST Constitution, wearing -ARRMOOR.

MECHANISM — each bar is a list of (tongue, text) segments; the
tongue labels are the switch sheet's own: EN American English,
FR French, PIG Pig Latin, BM Brightmoor slang seat, LA Latin.
WORDS maps every word to its morae (syllables as phoneme lists,
bank 'en' names). French and Latin words are phonemized
through the bank's 'en' phoneme road — an approximation seat,
printed as one: no French or Latin bank is seated in the
house, and no bar claims one. The builder refuses any word
missing from WORDS, by name.

KRS BLUEPRINT (the guide of record, docs/KRS-BLUEPRINT-
MASTERING-PROCESS.md): first 16 vocal bars = the battle verse
(teaching, entendre ladder); claim/proof, punch on every
verse; bar 93 carries the KRS-One credit, one of the five
attribution seats the founder's session applied.

GEMATRIA — only battery-verified seats are spoken as numbers
(GEMATRIA-TABLE.md): DETROIT=LIBERTY=91, LADY LIBERTY=
LADY DETROIT=133 (the BPM), BOOTY=TWERK=77, STRONG=93,
BEAUTY=74, FRANCE=47, PIRATE=GHOST=69, STOLEN=SAGE ARCHER=85,
RIVIERE=86, EAU=27, AMOUR=ADYLAY=68, MERCI=LIVE=48,
QASPARR=90 (spoken as ninety — the near miss is the bar's
honesty, not its error).

93 — Live, Love, and let Love, Live.
"""

# ----------------------------------------------------------------
# WORDS — word -> morae; each mora = phoneme list (bank 'en').
# ----------------------------------------------------------------
W = {
 # function words & glue
 "the": [["dh", "ax"]], "a": [["ax"]], "an": [["ae", "n"]],
 "to": [["t", "uw"]], "of": [["ah", "v"]], "in": [["ih", "n"]],
 "on": [["aa", "n"]], "at": [["ae", "t"]], "is": [["ih", "z"]],
 "was": [["w", "aa", "z"]], "it": [["ih", "t"]], "its": [["ih", "t", "s"]],
 "and": [["ae", "n", "d"]], "or": [["ao", "r"]], "but": [["b", "ah", "t"]],
 "so": [["s", "ow"]], "no": [["n", "ow"]], "not": [["n", "aa", "t"]],
 "don't": [["d", "ow", "n", "t"]], "gon'": [["g", "aa", "n"]],
 "for": [["f", "ao", "r"]], "from": [["f", "r", "ah", "m"]],
 "with": [["w", "ih", "dh"]], "over": [["ow"], ["v", "er"]],
 "under": [["ah", "n"], ["d", "er"]], "every": [["eh", "v"], ["r", "iy"]],
 "one": [["w", "ah", "n"]], "four": [["f", "ao", "r"]], "two": [["t", "uw"]],
 "she": [["sh", "iy"]], "her": [["hh", "er"]], "he": [["hh", "iy"]],
 "they": [["dh", "ey"]], "we": [["w", "iy"]], "i": [["ay"]],
 "you": [["y", "uw"]], "that": [["dh", "ae", "t"]],
 "this": [["dh", "ih", "s"]], "what": [["w", "ah", "t"]],
 "when": [["w", "eh", "n"]], "who": [["hh", "uw"]],
 "got": [["g", "aa", "t"]], "get": [["g", "eh", "t"]],
 "came": [["k", "ey", "m"]], "come": [["k", "ah", "m"]],
 "comes": [["k", "ah", "m", "z"]], "back": [["b", "ae", "k"]],
 "left": [["l", "eh", "f", "t"]], "kept": [["k", "eh", "p", "t"]],
 "read": [["r", "iy", "d"]], "write": [["r", "ay", "t"]],
 "count": [["k", "aw", "n", "t"]], "weigh": [["w", "ey"]],
 "sails": [["s", "ey", "l", "z"]], "sail": [["s", "ey", "l"]],
 "took": [["t", "uh", "k"]], "take": [["t", "ey", "k"]],
 "raised": [["r", "ey", "z", "d"]], "raise": [["r", "ey", "z"]],
 "standin'": [["s", "t", "ae", "n"], ["d", "ih", "n"]],
 "waitin'": [["w", "ey"], ["t", "ih", "n"]],
 "holdin'": [["hh", "ow", "l"], ["d", "ih", "n"]],
 "faced": [["f", "ey", "s", "t"]], "sing": [["s", "ih", "ng"]],
 "sings": [["s", "ih", "ng", "z"]], "make": [["m", "ey", "k"]],
 "makes": [["m", "ey", "k", "s"]], "dance": [["d", "ae", "n", "s"]],
 "beg": [["b", "eh", "g"]], "serve": [["s", "er", "v"]],
 "pay": [["p", "ey"]], "pays": [["p", "ey", "z"]],
 "belong": [["b", "ih"], ["l", "ao", "ng"]],
 "closed": [["k", "l", "ow", "z", "d"]],
 "relit": [["r", "iy"], ["l", "ih", "t"]],
 "draw": [["d", "r", "ao"]], "guard": [["g", "aa", "r", "d"]],
 "stands": [["s", "t", "ae", "n", "d", "z"]],
 "rides": [["r", "ay", "d", "z"]], "ride": [["r", "ay", "d"]],
 # the field
 "detroit": [["d", "ih"], ["t", "r", "oy", "t"]],
 "liberty": [["l", "ih"], ["b", "er"], ["t", "iy"]],
 "lady": [["l", "ey"], ["d", "iy"]],
 "statue": [["s", "t", "ae"], ["ch", "uw"]],
 "torch": [["t", "ao", "r", "ch"]],
 "booty": [["b", "uw"], ["t", "iy"]],
 "twerk": [["t", "w", "er", "k"]],
 "pirate": [["p", "ay"], ["r", "ax", "t"]],
 "pirates": [["p", "ay"], ["r", "ax", "t", "s"]],
 "ghost": [["g", "ow", "s", "t"]],
 "ghostright": [["g", "ow", "s", "t"], ["r", "ay", "t"]],
 "stolen": [["s", "t", "ow"], ["l", "ax", "n"]],
 "strong": [["s", "t", "r", "ao", "ng"]],
 "beauty": [["b", "y", "uw"], ["t", "iy"]],
 "france": [["f", "r", "ae", "n", "s"]],
 "cadillac": [["k", "ae"], ["d", "ax"], ["l", "ae", "k"]],
 "antoine": [["ae", "n"], ["t", "w", "aa", "n"]],
 "river": [["r", "ih"], ["v", "er"]],
 "strait": [["s", "t", "r", "ey", "t"]],
 "narrows": [["n", "ae"], ["r", "ow", "z"]],
 "fort": [["f", "ao", "r", "t"]],
 "flag": [["f", "l", "ae", "g"]],
 "harbour": [["hh", "aa", "r"], ["b", "er"]],
 "harbor": [["hh", "aa", "r"], ["b", "er"]],
 "ocean": [["ow"], ["sh", "ax", "n"]],
 "ship": [["sh", "ih", "p"]],
 "water": [["w", "ao"], ["t", "er"]],
 "copper": [["k", "aa"], ["p", "er"]],
 "skin": [["s", "k", "ih", "n"]], "gift": [["g", "ih", "f", "t"]],
 "midnight": [["m", "ih", "d"], ["n", "ay", "t"]],
 "pedestal": [["p", "eh"], ["d", "ax"], ["s", "t", "ax", "l"]],
 "empty": [["eh", "m", "p"], ["t", "iy"]],
 "manifest": [["m", "ae"], ["n", "ax"], ["f", "eh", "s", "t"]],
 "priceless": [["p", "r", "ay", "s"], ["l", "ax", "s"]],
 "joke": [["jh", "ow", "k"]],
 "warning": [["w", "ao", "r"], ["n", "ih", "ng"]],
 "charge": [["ch", "aa", "r", "jh"]],
 "sheet": [["sh", "iy", "t"]],
 "thief": [["th", "iy", "f"]],
 "number": [["n", "ah", "m"], ["b", "er"]],
 "numbers": [["n", "ah", "m"], ["b", "er", "z"]],
 "name": [["n", "ey", "m"]], "names": [["n", "ey", "m", "z"]],
 "named": [["n", "ey", "m", "d"]],
 "receipt": [["r", "ih"], ["s", "iy", "t"]],
 "record": [["r", "eh"], ["k", "er", "d"]],
 "claim": [["k", "l", "ey", "m"]], "claims": [["k", "l", "ey", "m", "z"]],
 "proof": [["p", "r", "uw", "f"]],
 "plaintiff": [["p", "l", "ey", "n"], ["t", "ih", "f"]],
 "notice": [["n", "ow"], ["t", "ih", "s"]],
 "court": [["k", "ao", "r", "t"]], "case": [["k", "ey", "s"]],
 "law": [["l", "ao"]], "light": [["l", "ay", "t"]],
 "gold": [["g", "ow", "l", "d"]],
 "home": [["hh", "ow", "m"]], "homecoming": [["hh", "ow", "m"], ["k", "ah"], ["m", "ih", "ng"]],
 "key": [["k", "iy"]], "tongue": [["t", "ah", "ng"]],
 "tongues": [["t", "ah", "ng", "z"]],
 "french": [["f", "r", "eh", "n", "ch"]],
 "english": [["ih", "ng"], ["g", "l", "ih", "sh"]],
 "pig": [["p", "ih", "g"]], "latin": [["l", "ae"], ["t", "ih", "n"]],
 "scale": [["s", "k", "ey", "l"]], "lie": [["l", "ay"]],
 "bridge": [["b", "r", "ih", "jh"]],
 "border": [["b", "ao", "r"], ["d", "er"]],
 "equal": [["iy"], ["k", "w", "ax", "l"]],
 "same": [["s", "ey", "m"]], "whole": [["hh", "ow", "l"]],
 "time": [["t", "ay", "m"]], "first": [["f", "er", "s", "t"]],
 "sixteen": [["s", "ih", "k", "s"], ["t", "iy", "n"]],
 "battle": [["b", "ae"], ["t", "ax", "l"]],
 "hook": [["hh", "uh", "k"]], "verse": [["v", "er", "s"]],
 "lesson": [["l", "eh"], ["s", "ax", "n"]],
 "teacher": [["t", "iy"], ["ch", "er"]],
 "class": [["k", "l", "ae", "s"]],
 "session": [["s", "eh"], ["sh", "ax", "n"]],
 "listen": [["l", "ih"], ["s", "ax", "n"]],
 "welcome": [["w", "eh", "l"], ["k", "ax", "m"]],
 "understand": [["ah", "n"], ["d", "er"], ["s", "t", "ae", "n", "d"]],
 "memorize": [["m", "eh"], ["m", "er"], ["ay", "z"]],
 "will": [["w", "ih", "l"]], "bend": [["b", "eh", "n", "d"]],
 "air": [["eh", "r"]], "people": [["p", "iy"], ["p", "ax", "l"]],
 "future": [["f", "y", "uw"], ["ch", "er"]],
 "choir": [["k", "w", "ay", "r"]],
 "thirteen": [["th", "er"], ["t", "iy", "n"]],
 "fourteen": [["f", "ao", "r"], ["t", "iy", "n"]],
 "men": [["m", "eh", "n"]], "women": [["w", "ih"], ["m", "ax", "n"]],
 "balance": [["b", "ae"], ["l", "ax", "n", "s"]],
 "orchestra": [["ao", "r"], ["k", "ax"], ["s", "t", "r", "ax"]],
 "piano": [["p", "iy"], ["ae"], ["n", "ow"]],
 "violin": [["v", "ay"], ["ax"], ["l", "ih", "n"]],
 "harp": [["hh", "aa", "r", "p"]],
 "heart": [["hh", "aa", "r", "t"]],
 "floor": [["f", "l", "ao", "r"]],
 "bow": [["b", "ow"]], "arrow": [["ae"], ["r", "ow"]],
 "syllable": [["s", "ih"], ["l", "ax"], ["b", "ax", "l"]],
 "syllables": [["s", "ih"], ["l", "ax"], ["b", "ax", "l", "z"]],
 "qasparr": [["k", "ae"], ["s", "p", "aa", "r"]],
 "sage": [["s", "ey", "jh"]],
 "archer": [["aa", "r"], ["ch", "er"]],
 "merci": [["m", "eh", "r"], ["s", "iy"]],
 "live": [["l", "ih", "v"]], "love": [["l", "ah", "v"]],
 "thank": [["th", "ae", "ng", "k"]],
 "eighty-six": [["ey"], ["t", "iy"], ["s", "ih", "k", "s"]],
 "eighty-five": [["ey"], ["t", "iy"], ["f", "ay", "v"]],
 "ninety-one": [["n", "ay", "n"], ["t", "iy"], ["w", "ah", "n"]],
 "ninety-three": [["n", "ay", "n"], ["t", "iy"], ["th", "r", "iy"]],
 "ninety": [["n", "ay", "n"], ["t", "iy"]],
 "seventy-seven": [["s", "eh"], ["v", "ax", "n"], ["t", "iy"], ["s", "eh"], ["v", "ax", "n"]],
 "seventy-four": [["s", "eh"], ["v", "ax", "n"], ["t", "iy"], ["f", "ao", "r"]],
 "forty-seven": [["f", "ao", "r"], ["t", "iy"], ["s", "eh"], ["v", "ax", "n"]],
 "forty-eight": [["f", "ao", "r"], ["t", "iy"], ["ey", "t"]],
 "sixty-nine": [["s", "ih", "k", "s"], ["t", "iy"], ["n", "ay", "n"]],
 "sixty-eight": [["s", "ih", "k", "s"], ["t", "iy"], ["ey", "t"]],
 "twenty-seven": [["t", "w", "eh", "n"], ["t", "iy"], ["s", "eh"], ["v", "ax", "n"]],
 "one-eleven": [["w", "ah", "n"], ["ih"], ["l", "eh"], ["v", "ax", "n"]],
 "one": [["w", "ah", "n"]], "four": [["f", "ao", "r"]],
 "seventeen": [["s", "eh"], ["v", "ax", "n"], ["t", "iy", "n"]],
 "eighteen": [["ey"], ["t", "iy", "n"]],
 "eighty": [["ey"], ["t", "iy"]],
 "oh": [["ow"]],
 "hundred": [["hh", "ah", "n"], ["d", "r", "ax", "d"]],
 "thirty-three": [["th", "er"], ["t", "iy"], ["th", "r", "iy"]],
 "short": [["sh", "ao", "r", "t"]], "cut": [["k", "ah", "t"]],
 "full": [["f", "uh", "l"]], "again": [["ax"], ["g", "eh", "n"]],
 "daily": [["d", "ey"], ["l", "iy"]],
 "sits": [["s", "ih", "t", "s"]],
 "beginning": [["b", "ih"], ["g", "ih"], ["n", "ih", "ng"]],
 "ours": [["aw", "r", "z"]], "ours,": [["aw", "r", "z"]],
 "baby": [["b", "ey"], ["b", "iy"]],
 "twice": [["t", "w", "ay", "s"]],
 "credit": [["k", "r", "eh"], ["d", "ih", "t"]],
 "bars": [["b", "aa", "r", "z"]], "bar": [["b", "aa", "r"]],
 "blueprint": [["b", "l", "uw"], ["p", "r", "ih", "n", "t"]],
 "krs-one": [["k", "ey"], ["aa", "r"], ["eh", "s"], ["w", "ah", "n"]],
 "built": [["b", "ih", "l", "t"]],
 "house": [["hh", "aw", "s"]],
 # Brightmoor slang seats
 "ayy": [["ey"]], "doe": [["d", "ow"]],
 "moor": [["m", "ao", "r"]], "ratchet": [["r", "ae"], ["ch", "ax", "t"]],
 "yeah": [["y", "eh"]],
 # French (en-road approximation, printed as one)
 "le": [["l", "ax"]], "la": [["l", "aa"]], "les": [["l", "ey"]],
 "est": [["eh"]], "elle": [["eh", "l"]],
 "nous": [["n", "uw"]], "mais": [["m", "eh"]],
 "oui": [["w", "iy"]], "non": [["n", "ao", "n"]],
 "ils": [["iy", "l"]], "ont": [["ao", "n"]],
 "volé": [["v", "ow"], ["l", "ey"]],
 "dame": [["d", "aa", "m"]],
 "revient": [["r", "ax"], ["v", "y", "eh", "n"]],
 "torche": [["t", "ao", "r", "sh"]],
 "morte": [["m", "ao", "r", "t"]],
 "rivière": [["r", "iy"], ["v", "y", "eh", "r"]],
 "égalité": [["ey"], ["g", "ae"], ["l", "iy"], ["t", "ey"]],
 "nombres": [["n", "ao", "m"], ["b", "r", "ax"]],
 "cent": [["s", "aa", "n"]],
 "trente-trois": [["t", "r", "aa", "n", "t"], ["t", "r", "w", "aa"]],
 "amour": [["aa"], ["m", "uw", "r"]],
 "eau": [["ow"]],
 "ville": [["v", "iy", "l"]],
 "d'etroit": [["d", "ey"], ["t", "r", "w", "aa"]],
 "détroit": [["d", "ey"], ["t", "r", "w", "aa"]],
 "liberté": [["l", "iy"], ["b", "eh", "r"], ["t", "ey"]],
 # Latin (en-road approximation, printed as one)
 "vive": [["v", "iy"], ["v", "ey"]],
 "ama": [["aa"], ["m", "aa"]],
 "et": [["eh", "t"]],
 "sine": [["s", "ay"], ["n", "iy"]],
 "amorem": [["aa"], ["m", "ow"], ["r", "eh", "m"]],
 "vivere": [["v", "iy"], ["v", "eh"], ["r", "ey"]],
 "ab": [["ae", "b"]],
 "initio": [["ih"], ["n", "ih"], ["sh", "iy"], ["ow"]],
 "die": [["d", "ay"], ["iy"]],
 # Pig Latin (phonemized as spoken)
 "etroitday": [["eh"], ["t", "r", "oy", "t"], ["d", "ey"]],
 "iratepay": [["ay"], ["r", "ey", "t"], ["p", "ey"]],
 "adylay": [["ae"], ["d", "iy"], ["l", "ey"]],
 "ootyday": [["uw"], ["t", "iy"], ["d", "ey"]],
 "erkway": [["er", "k"], ["w", "ey"]],
 "ovelay": [["ow"], ["v", "ax"], ["l", "ey"]],
 "up": [["ah", "p"]], "mix": [["m", "ih", "k", "s"]], "fistful": [["f", "ih", "s", "t"], ["f", "uh", "l"]],
 "des": [["d", "ey"]], "clear": [["k", "l", "ih", "r"]],
 "tempo": [["t", "eh", "m"], ["p", "ow"]], "word": [["w", "er", "d"]],
 "prove": [["p", "r", "uw", "v"]], "new": [["n", "uw"]],
 "york": [["y", "ao", "r", "k"]], "like": [["l", "ay", "k"]],
 "then": [["dh", "eh", "n"]], "stole": [["s", "t", "ow", "l"]],
 "alto": [["ae", "l"], ["t", "ow"]], "weight": [["w", "ey", "t"]],
 "belongs": [["b", "ih"], ["l", "ao", "ng", "z"]],
 "beat": [["b", "iy", "t"]], "now": [["n", "aw"]],
 "other": [["ah"], ["dh", "er"]], "bank": [["b", "ae", "ng", "k"]],
 "once": [["w", "ah", "n", "s"]], "let": [["l", "eh", "t"]],
 # whisper-source lines' extra words
 "still": [["s", "t", "ih", "l"]],
 "supplies": [["s", "ax"], ["p", "l", "ay", "z"]],
 "formidable": [["f", "ao", "r"], ["m", "ih"], ["d", "ax"], ["b", "ax", "l"]],
 "stock": [["s", "t", "aa", "k"]],
 "legal": [["l", "iy"], ["g", "ax", "l"]],
 "terms": [["t", "er", "m", "z"]],
 "phrases": [["f", "r", "ey"], ["z", "ax", "z"]],
 "pronunciations": [["p", "r", "ow"], ["n", "ah", "n"], ["s", "iy"], ["ey"], ["sh", "ax", "n", "z"]],
 "follow": [["f", "aa"], ["l", "ow"]],
 "descriptive": [["d", "ih"], ["s", "k", "r", "ih", "p"], ["t", "ih", "v"]],
 "scheme": [["s", "k", "iy", "m"]],
 "are": [["aa", "r"]], "based": [["b", "ey", "s", "t"]],
 "actual": [["ae", "k"], ["ch", "uw"], ["ax", "l"]],
 "usage": [["y", "uw"], ["s", "ih", "jh"]],
 "three": [["th", "r", "iy"]], "major": [["m", "ey"], ["jh", "er"]],
 "systems": [["s", "ih"], ["s", "t", "ax", "m", "z"]],
 "coexist": [["k", "ow"], ["ih", "g"], ["z", "ih", "s", "t"]],
 "world": [["w", "er", "l", "d"]],
 "speaking": [["s", "p", "iy"], ["k", "ih", "ng"]],
 "each": [["iy", "ch"]],
 "pronunciation": [["p", "r", "ow"], ["n", "ah", "n"], ["s", "iy"], ["ey"], ["sh", "ax", "n"]],
 "correct": [["k", "er"], ["eh", "k", "t"]],
 "own": [["ow", "n"]], "context": [["k", "aa", "n"], ["t", "eh", "k", "s", "t"]],
}

# ----------------------------------------------------------------
# BARS — (number, section, voice, [(tongue, segment), ...])
# Voices: QASPARR / QVEEN / ARCHER / WHISPER
# ----------------------------------------------------------------
BARS = [
 (1, "INTRO", "WHISPER", [("LA", "vive ama et sine amorem vivere")]),
 (2, "INTRO", "WHISPER", [("EN", "latin still supplies a formidable stock of legal terms and phrases")]),
 (3, "INTRO", "WHISPER", [("EN", "the pronunciations follow a descriptive scheme and are based on actual usage")]),
 (4, "INTRO", "WHISPER", [("EN", "three major systems of latin pronunciation coexist in the english speaking world")]),
 # THE DESK BAR (founder's order, 18:13 EST — the ghostwriter's own
 # line from the chat, seated verbatim at the Verse 1 opener, the
 # thesis seat; breaks fall at its commas where the grid needs them,
 # printed here; the words are not rewritten). The bars it displaced
 # (the greeting / le detroit / 1701 / antoine openers) print in the
 # run report at their coordinate, marked not vanished.
 (5, "VERSE 1", "QASPARR", [("EN", "a french city that forgot it was french a lady")]),
 (6, "VERSE 1", "QASPARR", [("EN", "stolen across an ocean of paperwork and a pirate")]),
 (7, "VERSE 1", "QASPARR", [("EN", "licensed to bring her home at one three three beats a minute")]),
 (8, "VERSE 1", "QASPARR", [("EN", "in four tongues at once with the choirs singing doo wop behind the bee")]),
 (9, "VERSE 1", "QASPARR", [("EN", "count it with the teacher detroit weigh ninety-one")]),
 (10, "VERSE 1", "QASPARR", [("EN", "liberty weigh ninety-one the same the scale don't lie")]),
 (11, "VERSE 1", "QASPARR", [("FR", "égalité des nombres"), ("EN", " equal numbers equal claim")]),
 (12, "VERSE 1", "QASPARR", [("EN", "two tongues one number that is a bridge not a border")]),
 (13, "VERSE 1", "QASPARR", [("PIG", "etroitday"), ("EN", " in pig latin ninety-one in the clear")]),
 (14, "VERSE 1", "QASPARR", [("EN", "the lady name in english lady liberty count her")]),
 (15, "VERSE 1", "QASPARR", [("EN", "one thirty-three lady liberty one thirty-three")]),
 (16, "VERSE 1", "QASPARR", [("EN", "one thirty-three lady detroit the tempo is her name")]),
 (17, "VERSE 1", "QASPARR", [("EN", "france weigh forty-seven the trinity rides in the word")]),
 (18, "VERSE 1", "QASPARR", [("EN", "strong weigh ninety-three the will is the lesson")]),
 (19, "VERSE 1", "QASPARR", [("BM", "ayy"), ("EN", " the moor don't memorize the moor understand")]),
 (20, "VERSE 1", "QASPARR", [("EN", "first sixteen for the battle the hook gon' prove the claim")]),
 (21, "HOOK", "QASPARR", [("EN", "detroit ninety-one liberty ninety-one the same lady")]),
 (22, "HOOK", "QVEEN", [("FR", "elle est à nous"), ("EN", " the lady belongs to detroit")]),
 (23, "HOOK", "QASPARR", [("EN", "booty seventy-seven twerk seventy-seven oz")]),
 (24, "HOOK", "QVEEN", [("FR", "cent trente-trois"), ("EN", " her name rides the beat")]),
 (25, "HOOK", "QASPARR", [("EN", "pirates took the torch left the harbour holdin' air")]),
 (26, "HOOK", "QVEEN", [("FR", "mais la dame revient"), ("EN", " the lady sails home")]),
 (27, "HOOK", "QASPARR", [("PIG", "etroitday iratepay"), ("EN", " pig latin on the pirate ship")]),
 (28, "HOOK", "QASPARR", [("EN", "strong ninety-three the will don't bend for no flag")]),
 (29, "VERSE 2", "QASPARR", [("EN", "eighteen eighty-six they raised her in the harbour")]),
 (30, "VERSE 2", "QASPARR", [("EN", "copper skin french gift standin' over new york water")]),
 (31, "VERSE 2", "QASPARR", [("EN", "new york weigh one-eleven a harbour not a home")]),
 (32, "VERSE 2", "QASPARR", [("EN", "she faced the ocean like she waitin' on a ship to come")]),
 (33, "VERSE 2", "QASPARR", [("EN", "then the pirates read the manifest one lady priceless")]),
 (34, "VERSE 2", "QASPARR", [("EN", "pirate weigh sixty-nine and ghost weigh sixty-nine")]),
 (35, "VERSE 2", "QASPARR", [("EN", "the ghostright pirate that is the joke and the warning")]),
 (36, "VERSE 2", "QASPARR", [("EN", "they took the torch at midnight left the pedestal empty")]),
 (37, "VERSE 2", "QVEEN", [("FR", "ils ont volé la dame"), ("EN", " they stole the lady oui")]),
 (38, "VERSE 2", "QVEEN", [("FR", "la torche est morte mais la dame revient")]),
 (39, "VERSE 2", "QVEEN", [("EN", "i sing the strait at alto the home key the home tongue")]),
 (40, "VERSE 2", "QVEEN", [("FR", "amour"), ("EN", " sixty-eight "), ("PIG", "adylay"), ("EN", " sixty-eight one weight")]),
 (41, "VERSE 2", "QASPARR", [("EN", "stolen weigh eighty-five write it on the charge sheet")]),
 (42, "VERSE 2", "QASPARR", [("EN", "every thief got a number every number got a name")]),
 (43, "VERSE 2", "QASPARR", [("EN", "the harbour kept the receipt the river kept the record")]),
 (44, "VERSE 2", "QASPARR", [("EN", "and the strait kept the lady name in french the whole time")]),
 (45, "HOOK", "QASPARR", [("EN", "detroit ninety-one liberty ninety-one the same lady")]),
 (46, "HOOK", "QVEEN", [("FR", "elle est à nous"), ("EN", " the lady belongs to detroit")]),
 (47, "HOOK", "QASPARR", [("EN", "booty seventy-seven twerk seventy-seven oz")]),
 (48, "HOOK", "QVEEN", [("FR", "cent trente-trois"), ("EN", " her name rides the beat")]),
 (49, "HOOK", "QASPARR", [("EN", "pirates took the torch left the harbour holdin' air")]),
 (50, "HOOK", "QVEEN", [("FR", "mais la dame revient"), ("EN", " the lady sails home")]),
 (51, "HOOK", "QASPARR", [("PIG", "etroitday iratepay"), ("EN", " pig latin on the pirate ship")]),
 (52, "HOOK", "QASPARR", [("EN", "strong ninety-three the will don't bend for no flag")]),
 (53, "VERSE 3", "QASPARR", [("EN", "so the detroit pirate sails not for gold for the lady")]),
 (54, "VERSE 3", "QASPARR", [("EN", "booty seventy-seven oz on manifest baby")]),
 (55, "VERSE 3", "QASPARR", [("EN", "twerk seventy-seven the mix makes the number dance")]),
 (56, "VERSE 3", "QASPARR", [("PIG", "ootyday erkway"), ("EN", " pig latin booty count it twice")]),
 (57, "VERSE 3", "QASPARR", [("EN", "a pirate with a claim is a plaintiff with a flag")]),
 (58, "VERSE 3", "QASPARR", [("LA", "ab initio"), ("EN", " the claim was ours from the beginning")]),
 (59, "VERSE 3", "QASPARR", [("EN", "we don't beg the harbour we serve the harbour notice")]),
 (60, "VERSE 3", "QASPARR", [("LA", "sine die"), ("EN", " no the court of the strait sits daily")]),
 (61, "VERSE 3", "ARCHER", [("EN", "sage archer eighty-five same weight the word stolen")]),
 (62, "VERSE 3", "ARCHER", [("EN", "i draw the bow on the "), ("FR", "rivière"), ("EN", " eighty-six the river")]),
 (63, "VERSE 3", "ARCHER", [("EN", "each arrow a syllable each syllable a claim")]),
 (64, "VERSE 3", "ARCHER", [("BM", "what up doe"), ("EN", " the moor stands guard at the narrows")]),
 (65, "VERSE 3", "QASPARR", [("EN", "the choir count twenty-seven "), ("FR", "eau"), ("EN", " twenty-seven")]),
 (66, "VERSE 3", "QASPARR", [("EN", "thirteen men fourteen women the balance is the law")]),
 (67, "VERSE 3", "QASPARR", [("EN", "full orchestra on the water piano and harp")]),
 (68, "VERSE 3", "QASPARR", [("EN", "the 808 under the strait a heart under the floor")]),
 (69, "HOOK", "QASPARR", [("EN", "detroit ninety-one liberty ninety-one the same lady")]),
 (70, "HOOK", "QVEEN", [("FR", "elle est à nous"), ("EN", " the lady belongs to detroit")]),
 (71, "HOOK", "QASPARR", [("EN", "booty seventy-seven twerk seventy-seven oz")]),
 (72, "HOOK", "QVEEN", [("FR", "cent trente-trois"), ("EN", " her name rides the beat")]),
 (73, "HOOK", "QASPARR", [("EN", "pirates took the torch left the harbour holdin' air")]),
 (74, "HOOK", "QVEEN", [("FR", "mais la dame revient"), ("EN", " the lady sails home")]),
 (75, "HOOK", "QASPARR", [("PIG", "etroitday iratepay"), ("EN", " pig latin on the pirate ship")]),
 (76, "HOOK", "QASPARR", [("EN", "strong ninety-three the will don't bend for no flag")]),
 (77, "VERSE 4", "QASPARR", [("EN", "now the lady rides the river home torch relit")]),
 (78, "VERSE 4", "QASPARR", [("FR", "la liberté revient"), ("EN", " liberty comes back to the strait")]),
 (79, "VERSE 4", "QASPARR", [("EN", "she don't belong to a harbour she belongs to people")]),
 (80, "VERSE 4", "QASPARR", [("EN", "detroit ninety-one liberty ninety-one read again")]),
 (81, "VERSE 4", "QASPARR", [("EN", "qasparr ninety one short of the strait i pay the one")]),
 (82, "VERSE 4", "QASPARR", [("EN", "the one is the pirate cut the ghost pays in full")]),
 (83, "VERSE 4", "QASPARR", [("EN", "beauty seventy-four the lady in the other bank")]),
 (84, "VERSE 4", "QASPARR", [("EN", "merci forty-eight and live forty-eight same weight")]),
 (85, "VERSE 4", "QASPARR", [("EN", "so merci lady thank you for the light and the law")]),
 (86, "VERSE 4", "QASPARR", [("EN", "from the fort to the future "), ("FR", "ville d'etroit"), ("EN", " to the d")]),
 (87, "VERSE 4", "QASPARR", [("PIG", "ovelay"), ("FR", " amour"), ("EN", " love in two tongues at once")]),
 (88, "VERSE 4", "QASPARR", [("EN", "the strait is ours the lady is home case closed ayy")]),
 (89, "OUTRO", "WHISPER", [("LA", "vive ama et sine amorem vivere")]),
 (90, "OUTRO", "WHISPER", [("EN", "latin still supplies a formidable stock of legal terms and phrases")]),
 (91, "OUTRO", "WHISPER", [("EN", "each pronunciation is correct in its own context")]),
 (92, "OUTRO", "WHISPER", [("LA", "vive ama et sine amorem vivere"), ("EN", " live love and let love live")]),
 (93, "OUTRO", "QASPARR", [("EN", "ninety-three bars credit krs-one the battle blueprint")]),
]

# words used in bars but spelled with punctuation/apostrophes in text
EXTRA_TOKENS = {"808": [["ey", "t"], ["ow"], ["ey", "t"]],
                "d": [["d", "iy"]],
                "à": [["aa"]],
                "trinity": [["t", "r", "ih"], ["n", "ax"], ["t", "iy"]],
                "oz": [["aa", "z"]]}
W.update(EXTRA_TOKENS)

# ----------------------------------------------------------------
# BUILDER — bars -> per-line render specs + sheet data.
# ----------------------------------------------------------------
import re

BPM = 133.0
BEAT = 60.0 / BPM
BAR_S = 4 * BEAT

VOICES = {
    # voice -> (speaker, base_midi, contour steps, fill beats)
    "QASPARR": ("Civet", 45, [3, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, -2], 3.5),
    "QVEEN": ("Quoll", 57, [0, 2, 4, 2, 0, 2, 4, 7, 4, 2, 0, -2, 0, 2], 4.0),
    "ARCHER": ("Phascogale", 55, [2, 0, 0, 3, 0, 0, 0, 0, 2, -2], 3.5),
    "WHISPER": ("Quoll", 50, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 4.0),
}

PITCH_PATHS = {
    "QASPARR": {"vibrato_depth_cents": 10, "vibrato_rate_hz": 5.0,
                "scoop_cents": 40, "overshoot_frac": 0.03},
    "QVEEN": {"vibrato_depth_cents": 35, "vibrato_rate_hz": 5.5,
              "scoop_cents": 70, "overshoot_frac": 0.06},
    "ARCHER": {"vibrato_depth_cents": 15, "vibrato_rate_hz": 5.0,
               "scoop_cents": 50, "overshoot_frac": 0.04},
    "WHISPER": {"vibrato_depth_cents": 5, "vibrato_rate_hz": 4.0,
                "scoop_cents": 15, "overshoot_frac": 0.01},
}


def tokenize(text):
    text = text.replace("—", " ").replace("–", " ")
    toks = []
    for raw in text.split():
        t = raw.strip(",.!?;:\"'()").lower()
        t = raw.strip(",.!?;:\"()").lower()
        if t in ("—", "-", ""):
            continue
        toks.append(t)
    return [t for t in toks if t]


def bar_words(bar):
    words = []
    for tongue, seg in bar[3]:
        for t in tokenize(seg):
            words.append((t, tongue))
    return words


def bar_morae(bar):
    morae, missing = [], []
    for w, _tongue in bar_words(bar):
        if w in W:
            morae.extend(W[w])
        else:
            missing.append(w)
    return morae, missing


def durations(n, fill_beats, unit=0.25):
    """Bounce distribution: unit-beat cells over fill_beats."""
    units = int(round(fill_beats / unit))
    if n > units:
        raise ValueError(f"{n} syllables > {units} units")
    alloc = [1] * n
    extra = units - n
    i = 0
    while extra > 0:
        alloc[i % n] += 1
        extra -= 1
        i += 2  # stressed positions first: the bounce
    return [a * unit * BEAT for a in alloc]


def bar_spec(bar):
    no, section, voice, _segs = bar
    speaker, base, steps, _fill = VOICES[voice]
    fill = 4.0 if (section in ("HOOK", "OUTRO")
                   or voice in ("QVEEN", "WHISPER")) else 3.5
    unit = 0.125 if voice == "WHISPER" else 0.25
    if no in (5, 6, 7, 8):
        # the desk bar's own density (59 syllables over 4 bars):
        # the thesis bars ride a tighter cell, 0.175 beats —
        # printed, not smoothed (founder's order, 18:13 EST)
        unit = 0.175
    morae, missing = bar_morae(bar)
    if missing:
        raise ValueError(f"bar {no}: missing words {missing}")
    durs = durations(len(morae), fill, unit)
    notes = []
    for i, d in enumerate(durs):
        step = steps[i % len(steps)]
        if i == len(durs) - 1 and voice in ("QASPARR", "ARCHER"):
            step = -2
        notes.append({"midi": base + step, "dur": round(d, 4)})
    text = " ".join(seg.strip() for _t, seg in bar[3])
    return {"id": f"bar{no:02d}", "lang": "en", "speaker": speaker,
            "text": text, "morae": morae, "notes": notes, "offset": 0.0}


def bar_text(bar):
    return " ".join(seg.strip() for _t, seg in bar[3])


# ----------------------------------------------------------------
# VERSION 2 — LEADS SWAPPED TO OPPOSITE (founder's addendum,
# 2026-12-08 18:07 EST). The same 93 bars, the same text; the
# seats move: QVEEN BEE leads (the verses are hers, sung at
# her alto seat), ARCHER carries the second lead/feature
# weight (the hook's chant bars), QASPARR takes the feature
# seat (the spans Qveen Bee sang in Version 1). The whisper
# choir is the women's in both versions. Bar 93's credit rides
# with the lead. The allocation prints in the run report so
# the swap is auditable line by line.
# ----------------------------------------------------------------
def v2_voice(bar):
    """Version 2 seats (addendum 18:07 + the DOWAP order's
    clarification, 18:10: in V2 the hook is HER lead hook):
    Qveen Bee leads — the verses and the entire hook; Archer
    carries the second lead (Verse 3 entire, bars 53-64);
    Qasparr takes the feature seat (the Verse 2 feature block,
    bars 37-40, Qveen Bee's spans of Version 1)."""
    no, section, voice = bar[0], bar[1], bar[2]
    if voice == "WHISPER":
        return "WHISPER"
    if no == 93:
        return "QVEEN"
    if section == "HOOK":
        return "QVEEN"
    if voice == "QVEEN":
        return "QASPARR"
    if voice == "ARCHER" or 53 <= no <= 60:
        return "ARCHER"
    return "QVEEN"


def bar_spec_v(bar, voice):
    """bar_spec with an explicit voice seat (Version 2)."""
    import copy
    b2 = (bar[0], bar[1], voice, bar[3])
    return bar_spec(b2)


# ----------------------------------------------------------------
# ADDENDUM 2 (founder, 2026-12-08 18:08 EST) — THE LAST VERSE
# RE-SEATED: bars 77-88, in BOTH versions, Qasparr and Qveen
# Bee TOGETHER, trading phrase-by-phrase through the
# multilingual versions of the 77 Pirate Trinity:
#   EN   LOOT · TWERK · BOOTY        (62 · 77 · 77)
#   PIG  OOTLAY · ERKWAY · OOTYBAY   (88 · 83 · 103)
#   FR   BUTIN · TWERK · PILLER      (66 · 77 borrowed · 72)
#   BM   LICK · TWERK · BAG          (35 · 77 native · 10)
# BUTIN is French's own word for loot; TWERK stands in French
# borrowed whole (the borrowing printed as the fact); PILLER
# (to plunder) carries BOOTY's verb seat in French. BUTIN=66
# (the 66 Tongues count — a find), OOTLAY=88 (= PIRATES),
# PILLER=72 (= RIVER): verified by the bench before writing;
# no line claims a value that did not verify. Archer holds
# the answer/ad-lib seat (bars 77 head, 88 tail) — printed in
# the run report; the two leads' trade is the verse's law.
# The Version-1/2 whole-bar renders of 77-88 stand in their
# folders as the pre-addendum seats, marked, never vanished.
# ----------------------------------------------------------------
W.update({
 "loot": [["l", "uw", "t"]], "noun": [["n", "aw", "n"]],
 "verb": [["v", "er", "b"]],
 "adverb": [["ae", "d"], ["v", "er", "b"]],
 "seal": [["s", "iy", "l"]], "deck": [["d", "eh", "k"]],
 "butin": [["b", "y", "uw"], ["t", "ae", "n"]],
 "piller": [["p", "iy"], ["y", "eh", "r"]],
 "ootlay": [["uw"], ["t", "iy"], ["l", "ey"]],
 "ootybay": [["uw"], ["t", "iy"], ["b", "ey"]],
 "lick": [["l", "ih", "k"]], "bag": [["b", "ae", "g"]],
 "say": [["s", "ey"]], "plain": [["p", "l", "ey", "n"]],
 "ashore": [["ax"], ["sh", "ao", "r"]],
 "framed": [["f", "r", "ey", "m", "d"]],
 "license": [["l", "ay"], ["s", "ax", "n", "s"]],
 "wall": [["w", "ao", "l"]],
 "gals": [["g", "ae", "l", "z"]],
 "loons": [["l", "uw", "n", "z"]],
 "stools": [["s", "t", "uw", "l", "z"]],
 "goons": [["g", "uw", "n", "z"]],
 "door": [["d", "ao", "r"]], "room": [["r", "uw", "m"]],
 "sixty-six": [["s", "ih", "k", "s"], ["t", "iy"], ["s", "ih", "k", "s"]],
 "eighty-eight": [["ey"], ["t", "iy"], ["ey", "t"]],
 "paris": [["p", "ae"], ["r", "ih", "s"]], "way": [["w", "ey"]], "forgot": [["f", "er"], ["g", "aa", "t"]], "was": [["w", "aa", "z"]],
 "stolen": [["s", "t", "ow"], ["l", "ah", "n"]], "across": [["ah"], ["k", "r", "ao", "s"]],
 "ocean": [["ow"], ["sh", "ah", "n"]], "paperwork": [["p", "ey"], ["p", "er"], ["w", "er", "k"]],
 "licensed": [["l", "ay"], ["s", "ah", "n", "s", "t"]], "bring": [["b", "r", "ih", "ng"]],
 "beats": [["b", "iy", "t", "s"]], "minute": [["m", "ih"], ["n", "ih", "t"]],
 "tongues": [["t", "ah", "ng", "z"]], "once": [["w", "ah", "n", "s"]],
 "choirs": [["k", "w", "ay"], ["er", "z"]], "singing": [["s", "ih"], ["ng", "ih", "ng"]],
 "doo": [["d", "uw"]], "wop": [["w", "aa", "p"]], "behind": [["b", "ih"], ["hh", "ay", "n", "d"]],
 "bee": [["b", "iy"]], "three": [["th", "r", "iy"]], "city": [["s", "ih"], ["t", "iy"]],
 "that": [["dh", "ae", "t"]], "it": [["ih", "t"]], "an": [["ae", "n"]],
 "her": [["hh", "er"]], "at": [["ae", "t"]], "with": [["w", "ih", "th"]],
 "home": [["hh", "ow", "m"]], "one": [["w", "ah", "n"]], "four": [["f", "ao", "r"]],

 "between": [["b", "ih"], ["t", "w", "iy", "n"]],
})

# (bar, tongue-cycle, [(voice, [(tongue, text), ...]), ...]) —
# phrase A then phrase B; the leads alternate who opens.
LV_BARS = [
 (77, "EN", [("QASPARR", [("EN", "loot twerk booty count the seal")]),
             ("QVEEN", [("EN", "the seal is seventy-seven")])]),
 (78, "PIG", [("QVEEN", [("PIG", "ootlay erkway ootybay")]),
              ("QASPARR", [("EN", "pig latin on the pirate deck")])]),
 (79, "FR", [("QASPARR", [("FR", "butin twerk piller oui")]),
             ("QVEEN", [("FR", "butin"), ("EN", " weigh sixty-six")])]),
 (80, "BM", [("QVEEN", [("BM", "lick twerk the bag the moor way")]),
             ("QASPARR", [("EN", "pirate ashore license framed")])]),
 (81, "EN", [("QASPARR", [("EN", "loot the noun booty the verb")]),
             ("QVEEN", [("EN", "twerk the adverb dance between")])]),
 (82, "PIG", [("QVEEN", [("PIG", "ootlay erkway ootybay")]),
              ("QASPARR", [("EN", "eighty-eight the pirates own weight")])]),
 (83, "FR", [("QASPARR", [("FR", "piller"), ("EN", " the verb in french")]),
             ("QVEEN", [("FR", "butin twerk"), ("EN", " paris in the strait")])]),
 (84, "BM", [("QVEEN", [("BM", "gals at the bar loons on the stools")]),
             ("QASPARR", [("BM", "goons at the door"), ("EN", " the room is ours")])]),
 (85, "EN", [("QASPARR", [("EN", "loot twerk booty say it back")]),
             ("QVEEN", [("EN", "loot twerk booty the lady back")])]),
 (86, "PIG", [("QVEEN", [("PIG", "ootybay"), ("EN", " booty in the clear")]),
              ("QASPARR", [("PIG", "erkway"), ("EN", " the adverb dance")])]),
 (87, "FR", [("QASPARR", [("FR", "le butin revient"), ("EN", " loot comes home")]),
             ("QVEEN", [("FR", "la dame revient à détroit")])]),
 (88, "BM", [("QVEEN", [("EN", "strait is ours the lady is home")]),
             ("QASPARR", [("EN", "case closed ayy ninety-three")])]),
]


def lv_phrase_spec(bar_no, idx, voice, segs):
    """A half-bar phrase spec: fills 2 beats, the trade's tile."""
    speaker, base, steps, _f = VOICES[voice]
    morae, missing = [], []
    for _t, seg in segs:
        for w in tokenize(seg):
            if w in W:
                morae.extend(W[w])
            else:
                missing.append(w)
    if missing:
        raise ValueError(f"LV bar {bar_no}{idx}: missing {missing}")
    durs = durations(len(morae), 2.0, 0.25)
    notes = []
    for i, d in enumerate(durs):
        step = steps[i % len(steps)]
        notes.append({"midi": base + step, "dur": round(d, 4)})
    text = " ".join(s.strip() for _t, s in segs)
    return {"id": f"lv{bar_no}{'AB'[idx]}", "lang": "en",
            "speaker": speaker, "text": text, "morae": morae,
            "notes": notes, "offset": 0.0}


if __name__ == "__main__":
    for bar_no, cyc, phrases in LV_BARS:
        for idx, (voice, segs) in enumerate(phrases):
            spec = lv_phrase_spec(bar_no, idx, voice, segs)
            n = len(spec["morae"])
            print(f"LV {bar_no}{'AB'[idx]} [{cyc}] {voice:8} "
                  f"syllables={n} {'OK' if n <= 8 else 'TOO MANY'}")

if __name__ == "__main__":
    assert len(BARS) == 93, len(BARS)
    assert [b[0] for b in BARS] == list(range(1, 94))
    bad = 0
    for bar in BARS:
        morae, missing = bar_morae(bar)
        if missing:
            print(f"bar {bar[0]:2d} MISSING {missing}")
            bad += 1
        else:
            fill = 4.0 if (bar[1] in ("HOOK", "OUTRO")
                           or bar[2] in ("QVEEN", "WHISPER")) else 3.5
            unit = 0.125 if bar[2] == "WHISPER" else 0.25
            if bar[0] in (5, 6, 7, 8):
                unit = 0.175  # the desk bar's dense cell, as bar_spec
            units = int(round(fill / unit))
            flag = "" if len(morae) <= units else "  <-- TOO MANY"
            if flag:
                bad += 1
            print(f"bar {bar[0]:2d} [{bar[1]:7}] {bar[2]:8} "
                  f"syllables={len(morae):2d}/{units}{flag}")
    print("PROBLEMS:", bad)


