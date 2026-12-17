"""Ep. 012 — "The Man Who Never Existed" (romance scam, life-lapse format). Single source of truth for the script.

Writes:
  sound/ep012/ep012_vo.json     Thomas (narration, off screen) -> tts-lines.yml
  sound/ep012/ep012_cast.json   family voices (ZONOS3 base voices) -> tts-cast.yml
  sound/ep012/ep012_beats.json  the full order: every beat with its kind, scene, on-screen text, duration
  episodes/012-the-man-who-never-existed.md   readable script

Beat kinds: vo (Thomas), cast (a family line), silent (a shot with no voice, fixed duration), card (title / text on
black), year (year card with whoosh). Every shot <= 5 s; longer voice lines get extra drawings in the montage.
Facts: research/ep012-facts.md (S1 FBI IC3 2025 report, S2 FTC romance scams page).
"""
import json, os

B = []


def vo(i, text):
    B.append(dict(id=i, kind="vo", text=text))


def cast(i, voice, text, ctl=None, seed=11):
    d = dict(id=i, kind="cast", voice=voice, text=text, seed=seed)
    if ctl:
        d["ctl"] = ctl
    B.append(d)


def silent(i, dur, note):
    B.append(dict(id=i, kind="silent", dur=dur, note=note))


def card(i, dur, text):
    B.append(dict(id=i, kind="card", dur=dur, text=text))


def year(y, title):
    B.append(dict(id=f"y{y}", kind="year", dur=1.8, year=y, title=title))


SAD = {"emotions.sad": 1.5}
PHONE = {"room.clean": -3}

# ---------------------------------------------------------------- cold open (2026)
cast("o1", "claire", "Mom? Mom, it's me.", PHONE | {"emotions.sad": 1})
silent("o2", 2.6, "nobody answers; the phone on the armrest glows $0.00, then goes dark")
vo("o3", "Ruth never chose to give her money away. A man asked her to. He never existed.")
vo("o4", "This is how seven years of her life went into one phone.")
card("o5", 3.2, "THE MAN WHO NEVER EXISTED")
card("o6", 4.2, "A composite story. Every step follows scams reported to the FBI and the FTC.")
vo("o7", "We'll go year by year, from the first message to the last dollar. And at every step, I'll show you what the FBI says is really happening.")

# ---------------------------------------------------------------- 2019
year(2019, "ALONE")
cast("a1", "claire", "You're not alone, Mom. Call me anytime.", SAD)
silent("a2", 3.6, "Ruth in black looks at the empty second armchair and the wedding photo")
cast("a3", "joan", "Come to book club on Thursday, Ruth. Please.")
silent("a4", 4.2, "phone screen: unknown number 'Hi Linda! Still on for Sunday?'")
silent("a5", 4.6, "screen: Ruth 'Wrong number, dear.' / 'So sorry! You sound lovely though. I'm Daniel.'")
silent("a6", 3.4, "night, 1:14 AM on the clock, Ruth smiling at the glowing phone")
vo("a7", "The FBI calls this a confidence or romance scam. You believe you're in a relationship, and you're tricked into sending money.")
vo("a8", "The first contact is often a text, a social media message, or a dating app. Then the chat moves to a private messaging app, where nobody else can see it.")
vo("a9", "Ruth had been married for thirty-four years. She had never used a dating app in her life. She didn't need one. The message found her.")

# ---------------------------------------------------------------- 2020
year(2020, "GOOD MORNING")
cast("b1", "joan", "Who's making you smile like that?")
cast("b2", "ruth", "Just a friend.")
cast("b3", "claire", "Have you actually met him, Mom?")
silent("b4", 4.2, "screen: video call 'Camera's broken. Bad signal out here on the rig.'")
silent("b5", 4.4, "screen: photo of 'Daniel' in a hard hat + 'Two more months on the rig, then I'm yours.'")
cast("b6", "claire", "We're doing Christmas on video this year, Mom.", PHONE)
cast("b6b", "claire", "It's a boy, Mom! You're going to be a grandma!", PHONE | {"emotions.happy": 1.5})
silent("b6c", 3.4, "Ruth smiles at the news for a second, then the chat pings and she looks back at it")
vo("b7", "Daniel said he was an engineer on an oil rig. Far away, always busy, never on camera.")
vo("b8", "The FTC lists that exact story. Scammers say they're working on an oil rig, or in the military. And they say they can't meet you in person.")
vo("b9", "That's the first sign. He can never meet, and never get on camera. There's always a reason.")
vo("b10", "For months, Daniel asked for nothing. He just listened. Every single morning.")
vo("b11", "The FBI calls this kind of fraud a sophisticated, long-term scam. Long-term is the point. Trust takes time, and they have plenty of it.")

# ---------------------------------------------------------------- 2021
year(2021, "THE APP")
cast("c1", "claire", "Mom, meet Leo.")
silent("c2", 3.2, "Ruth holds the baby; the phone buzzes in her other hand")
silent("c3", 4.4, "screen: 'My uncle runs a trading app. I made forty percent this month.'")
silent("c4", 4.0, "screen: 'Want me to show you? Start with a thousand.'")
silent("c5", 4.2, "screen: VaultEdge chart going up, 'Balance $1,412'")
cast("c6", "joan", "Forty percent? Ruth, nothing pays forty percent.")
cast("c6b", "claire", "Leo said his first word today. You should have heard it.", PHONE | {"emotions.happy": 1})
vo("c7", "This is the turn. According to the FBI, these scammers pose as insiders, and show their victims profits that do not exist.")
vo("c8", "The FTC warns that a romance scammer may even offer to help you get started in cryptocurrency investing.")
vo("c9", "The numbers go up. But they only exist on the screen.")
vo("c10", "In 2025, investment fraud was the costliest crime the FBI tracked. Eight point six billion dollars in reported losses.")

# ---------------------------------------------------------------- 2022
year(2022, "MORE")
cast("d1", "banker", "Mrs. Hale, is anyone asking you to move this money?")
cast("d2", "ruth", "No. It's mine.")
cast("d3", "claire", "Mom, Leo wants to play with you!")
silent("d4", 4.4, "screen: 'Balance $186,000' + 'Loan available: $50,000'")
silent("d5", 4.0, "screen: 'We're so close, my love. Our house by the sea.'")
cast("d6", "claire", "You've cancelled on us three Sundays in a row.")
cast("d6b", "claire", "Happy birthday, Mom. We waited for you.", SAD)
silent("d6c", 3.6, "a birthday cake with candles burning down; Ruth's face lit by the phone, not the candles")
vo("d7", "When the savings run out, the platform offers a loan, so she can invest even more. The FBI describes that exact move.")
vo("d8", "Every dollar she sends goes to wallets the scammers control. The balance on the screen is a picture, not money.")
vo("d9", "And notice the question from the bank. It was the right question. Ruth was already on the other side of it.")

# ---------------------------------------------------------------- 2023
year(2023, "STOP")
cast("e1", "claire", "Mom, he's not real. That photo belongs to someone else.", {"emotions.angry": 1})
silent("e2", 4.4, "Ruth turns the phone away; screen: 'They don't want you to be happy. Only I see you.'")
cast("e3", "joan", "Ruth, I'm calling the police.")
cast("e4", "ruth", "Please leave.")
silent("e5", 3.2, "Joan goes; the door closes; the sofa is empty")
cast("e6", "claire", "Mom, pick up. Please pick up.", PHONE | {"emotions.sad": 1})
cast("e6b", "claire", "Leo's party is on Saturday. He keeps asking for you.", PHONE | SAD)
vo("e7", "By now, the people who love her sound like the enemy.")
vo("e8", "That isn't weakness. It's the design. One voice is there every morning, and the people who ask hard questions start to feel like a threat.")
vo("e9", "The FTC's advice is the opposite of what Daniel wants. Talk to someone you trust.")
vo("e10", "In 2025, the FBI received more than twenty-three thousand complaints about confidence and romance scams.")

# ---------------------------------------------------------------- 2024
year(2024, "THE HOUSE")
silent("f1", 4.6, "screen: 'Last step, my love. Pay the release fee and the two million is yours. Then I come home.'")
silent("f2", 3.6, "a SOLD sign outside the window; boxes around the armchair")
silent("f3", 4.6, "screen: Withdraw -> 'Withdrawal pending. Pay 20% tax first: $96,000.'")
cast("f4", "claire", "Leo keeps asking why we can't visit Grandma's house.", PHONE)
cast("f4b", "joan", "Ruth, it's Joan. I'm still here. Call me.", PHONE)
silent("f4c", 3.4, "Ruth signs the sale papers on her knee; the pen stops for a moment, then signs")
silent("f5", 4.0, "movers carry the sofa out; only the armchair is left")
vo("f6", "When victims try to take their money out, the FBI says, they're told to pay taxes and fees first.")
vo("f7", "They pay. The balance never moves. And then the scammers may simply vanish.")
vo("f8", "Ruth sold the house she'd lived in for thirty years. The fee came out of the sale.")

# ---------------------------------------------------------------- 2025
year(2025, "SILENCE")
silent("g1", 4.0, "a small rented flat, the same armchair, the window faces a brick wall; a 'Happy 67th' card, nobody")
silent("g2", 4.0, "screen: 'Message not delivered. This account no longer exists.'")
silent("g3", 3.2, "Ruth stares at the phone; rain on the window")
silent("g4", 4.6, "screen: 'Funds Recovery Unit: we can get your money back. Small fee.'")
cast("g5", "claire", "Mom, please. Don't send anything else.", PHONE | SAD)
cast("g5b", "claire", "Leo starts school on Monday. He made you a card.", PHONE)
vo("g6", "And then comes the second wave. The FBI warns that victims are targeted again, by fake recovery services that promise to bring the money back, for one more fee.")
vo("g7", "In 2025, more than a million complaints reached the FBI's Internet Crime Complaint Center.")
vo("g8", "People over sixty reported losing more than seven and a half billion dollars. On average, about thirty-eight thousand five hundred dollars each.")

# ---------------------------------------------------------------- 2026
year(2026, "TODAY")
cast("h1", "claire", "We found you, Mom.", {"emotions.sad": 1})
silent("h2", 3.4, "Leo (5) climbs onto the armrest")
cast("h3", "ruth", "I'm sorry.", {"emotions.sad": 2})
cast("h4", "claire", "Don't be. You're coming home with us.")
silent("h5", 4.0, "Ruth turns the phone face down; Leo takes her hand")
silent("h6", 3.6, "close-up of the phone: 'VaultEdge · Account balance: $0.00'")
card("h7", 5.0, "In 2025, Americans reported losing $929,287,469 to romance scams.")
card("h8", 4.6, "$584 million of it was lost by people over 60.")
vo("h9", "Ruth isn't one woman. She's thousands of them.")
vo("h10", "If someone you've never met is teaching you how to invest, stop. And call someone you have met.")
vo("h10b", "If it has already happened to you, or to someone you love, report it at I C three dot gov. And tell someone. That's where it stops.")
vo("h11", "This is Siphon Files.")
card("h12", 20.0, "END SCREEN")

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..")
    os.makedirs(f"{root}/sound/ep012", exist_ok=True)
    json.dump([dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"],
              open(f"{root}/sound/ep012/ep012_vo.json", "w"), indent=1)
    json.dump([{k: b[k] for k in ("id", "voice", "text", "seed", "ctl") if k in b} for b in B if b["kind"] == "cast"],
              open(f"{root}/sound/ep012/ep012_cast.json", "w"), indent=1)
    json.dump(B, open(f"{root}/sound/ep012/ep012_beats.json", "w"), indent=1)
    md = ["# Ep. 012 — The Man Who Never Existed (script)", "",
          "Composite story. Thomas narrates off screen; the family speaks in the room. Facts: research/ep012-facts.md.", ""]
    for b in B:
        if b["kind"] == "year":
            md += ["", f"## {b['year']} — {b['title']}", ""]
        elif b["kind"] == "vo":
            md.append(f"- **{b['id']} · Thomas:** {b['text']}")
        elif b["kind"] == "cast":
            md.append(f"- **{b['id']} · {b['voice'].title()}:** \"{b['text']}\"")
        elif b["kind"] == "silent":
            md.append(f"- {b['id']} · ({b['dur']} s) {b['note']}")
        else:
            md.append(f"- {b['id']} · CARD ({b['dur']} s): {b['text']}")
    os.makedirs(f"{root}/episodes", exist_ok=True)
    open(f"{root}/episodes/012-the-man-who-never-existed.md", "w").write("\n".join(md) + "\n")
    nvo = sum(len(b["text"].split()) for b in B if b["kind"] == "vo")
    ncast = sum(len(b["text"].split()) for b in B if b["kind"] == "cast")
    fixed = sum(b.get("dur", 0) for b in B if b["kind"] in ("silent", "card", "year"))
    print(f"beats {len(B)}  vo words {nvo} (~{nvo / 3.1:.0f}s)  cast words {ncast}  fixed {fixed:.0f}s")
    print(f"estimate ~{(nvo / 3.1 + ncast / 2.4 + fixed + 0.6 * len(B)) / 60:.1f} min")
