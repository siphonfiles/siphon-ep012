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
WARM = {"emotions.serene": 1}
HAPPY = {"emotions.happy": 1.5}

# ---------------------------------------------------------------- cold open (2026)
# v2 (18 Dec 2026, owner): no long silences; every shot is narrated or spoken; Daniel's messages are read in his voice.
cast("o1", "claire", "Mom? Mom, it's me.", PHONE | {"emotions.sad": 1})
cast("o1b", "claire", "Mom, please. Open the door.", {"emotions.sad": 1.5})
vo("o2", "Inside, the phone on the armrest is still glowing. The account balance reads zero.")
vo("o3", "Ruth never chose to give her money away. A man asked her to. He never existed.")
vo("o4", "This is how seven years of her life went into one phone.")
card("o5", 2.2, "THE MAN WHO NEVER EXISTED")
vo("o6", "This is a composite story. Every step of it follows scams reported to the FBI and the FTC.")
vo("o7", "We'll go year by year, from the first message to the last dollar. And at every step, I'll show you what the FBI says is really happening.")

# ---------------------------------------------------------------- 2019
year(2019, "ALONE")
cast("a1", "claire", "You're not alone, Mom. Call me anytime.", SAD)
cast("a1r", "ruth", "I know, sweetheart. I'm fine. Really.", SAD)
cast("a2", "ruth", "Thirty-four years, George. And I still make two cups of tea.", {"emotions.sad": 2})
cast("a3", "joan", "Come to book club on Thursday, Ruth. Please.")
cast("a3r", "ruth", "Maybe next week, Joan.", SAD)
vo("a4", "Then, one Tuesday night, a message arrives from a number she doesn't know.")
cast("a4d", "daniel", "Hi Linda! Still on for Sunday?", WARM)
cast("a5", "ruth", "Wrong number, dear.", WARM)
cast("a5d", "daniel", "So sorry! You sound lovely, though. I'm Daniel.", WARM)
vo("a6", "She answers. He answers back. At fourteen minutes past one in the morning, Ruth is still smiling at her phone.")
vo("a7", "The FBI calls this a confidence or romance scam. You believe you're in a relationship, and you're tricked into sending money.")
vo("a8", "The first contact is often a text, a social media message, or a dating app. Then the chat moves to a private messaging app, where nobody else can see it.")
vo("a9", "Ruth had been married for thirty-four years. She had never used a dating app in her life. She didn't need one. The message found her.")

# ---------------------------------------------------------------- 2020
year(2020, "GOOD MORNING")
cast("b1", "joan", "Who's making you smile like that?")
cast("b2", "ruth", "Just a friend.")
cast("b3", "claire", "Have you actually met him, Mom?")
cast("b3r", "ruth", "Not yet. He works so far away.")
vo("b4", "Every time she asks to see his face, something goes wrong.")
cast("b4d", "daniel", "The camera's broken, sweetheart. The signal out here on the rig is terrible.", WARM)
vo("b5", "Instead, he sends photos.")
cast("b5d", "daniel", "Two more months on the rig, Ruth. Then I'm yours.", WARM)
cast("b6", "claire", "We're doing Christmas on video this year, Mom.", PHONE)
cast("b6b", "claire", "It's a boy, Mom! You're going to be a grandma!", PHONE | {"emotions.happy": 1.5})
cast("b6r", "ruth", "A grandson! Oh, Claire, that's wonderful!", HAPPY)
vo("b6c", "For one second, she is only a grandmother. Then the phone pings, and her eyes go back to the screen.")
vo("b7", "Daniel said he was an engineer on an oil rig. Far away, always busy, never on camera.")
vo("b8", "The FTC lists that exact story. Scammers say they're working on an oil rig, or in the military. And they say they can't meet you in person.")
vo("b9", "That's the first sign. He can never meet, and never get on camera. There's always a reason.")
vo("b10", "For months, Daniel asked for nothing. He just listened. Every single morning.")
cast("b10d", "daniel", "Good morning, beautiful. Did you sleep well?", WARM)
vo("b11", "The FBI calls this kind of fraud a sophisticated, long-term scam. Long-term is the point. Trust takes time, and they have plenty of it.")

# ---------------------------------------------------------------- 2021
year(2021, "THE APP")
cast("c1", "claire", "Mom, meet Leo.")
cast("c1r", "ruth", "Oh, look at him. Hello, Leo. Hello, my darling.", HAPPY)
vo("c2", "She holds her grandson for the very first time. And in her other hand, the phone is buzzing.")
cast("c3", "daniel", "My uncle runs a trading app. I made forty percent this month.", WARM)
cast("c4", "daniel", "Want me to show you? Start with a thousand.", WARM)
cast("c4r", "ruth", "Just a thousand. Just to see.")
vo("c5", "A week later, the app shows one thousand, four hundred and twelve dollars. It works. Or so it seems.")
cast("c6", "joan", "Forty percent? Ruth, nothing pays forty percent.")
cast("c6r", "ruth", "It's real, Joan. I can see it right there on the screen.")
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
cast("d3r", "ruth", "Not today, honey. I'm busy.")
vo("d4", "The balance reaches one hundred and eighty-six thousand dollars. Then the app offers her a loan.")
cast("d5", "daniel", "We're so close, my love. Our house by the sea.", WARM)
cast("d6", "claire", "You've cancelled on us three Sundays in a row.")
cast("d6b", "claire", "Happy birthday, Mom. We waited for you.", SAD)
vo("d6c", "The candles burn down on the cake. Ruth's face is lit by her phone, not by the candles.")
vo("d7", "When the savings run out, the platform offers a loan, so she can invest even more. The FBI describes that exact move.")
vo("d8", "Every dollar she sends goes to wallets the scammers control. The balance on the screen is a picture, not money.")
vo("d9", "And notice the question from the bank. It was the right question. Ruth was already on the other side of it.")

# ---------------------------------------------------------------- 2023
year(2023, "STOP")
cast("e1", "claire", "Mom, he's not real. That photo belongs to someone else.", {"emotions.angry": 1})
cast("e1r", "ruth", "You don't know him like I do.", {"emotions.angry": 1})
cast("e2", "daniel", "They don't want you to be happy, Ruth. Only I see you.", WARM)
cast("e3", "joan", "Ruth, I'm calling the police.")
cast("e4", "ruth", "Please leave.")
vo("e5", "Joan leaves. The door closes. And a friendship of a lifetime goes quiet.")
cast("e6", "claire", "Mom, pick up. Please pick up.", PHONE | {"emotions.sad": 1})
cast("e6b", "claire", "Leo's party is on Saturday. He keeps asking for you.", PHONE | SAD)
vo("e7", "By now, the people who love her sound like the enemy.")
vo("e8", "That isn't weakness. It's the design. One voice is there every morning, and the people who ask hard questions start to feel like a threat.")
vo("e9", "The FTC's advice is the opposite of what Daniel wants. Talk to someone you trust.")
vo("e10", "In 2025, the FBI received more than twenty-three thousand complaints about confidence and romance scams.")

# ---------------------------------------------------------------- 2024
year(2024, "THE HOUSE")
cast("f1", "daniel", "Last step, my love. Pay the release fee, and the two million is yours. Then I come home.", WARM)
vo("f2", "To pay it, Ruth puts her house up for sale.")
vo("f3", "She tries to withdraw her money. The app wants twenty percent in tax first. Ninety-six thousand dollars.")
cast("f4", "claire", "Leo keeps asking why we can't visit Grandma's house.", PHONE)
cast("f4b", "joan", "Ruth, it's Joan. I'm still here. Call me.", PHONE)
vo("f4c", "She signs the papers on her knee. The pen stops, just for a moment. Then she signs.")
vo("f5", "The movers carry everything out. Only her armchair is left.")
vo("f6", "When victims try to take their money out, the FBI says, they're told to pay taxes and fees first.")
vo("f7", "They pay. The balance never moves. And then the scammers may simply vanish.")
vo("f8", "Ruth sold the house she'd lived in for thirty years. The fee came out of the sale.")

# ---------------------------------------------------------------- 2025
year(2025, "SILENCE")
vo("g1", "A small rented flat. The same armchair. On her sixty-seventh birthday, the window looks out on a brick wall.")
vo("g2", "She writes to Daniel. The message doesn't go through. The account no longer exists.")
cast("g3", "ruth", "Daniel? Daniel, please. Please answer me.", {"emotions.sad": 2})
vo("g4", "Three days later, a new message. A recovery unit says it can get her money back. For a small fee.")
cast("g5", "claire", "Mom, please. Don't send anything else.", PHONE | SAD)
cast("g5r", "ruth", "I'm so ashamed, Claire.", {"emotions.sad": 2})
cast("g5b", "claire", "Leo starts school on Monday. He made you a card.", PHONE)
vo("g6", "And then comes the second wave. The FBI warns that victims are targeted again, by fake recovery services that promise to bring the money back, for one more fee.")
vo("g7", "In 2025, more than a million complaints reached the FBI's Internet Crime Complaint Center.")
vo("g8", "People over sixty reported losing more than seven and a half billion dollars. On average, about thirty-eight thousand five hundred dollars each.")

# ---------------------------------------------------------------- 2026
year(2026, "TODAY")
cast("h1", "claire", "We found you, Mom.", {"emotions.sad": 1})
vo("h2", "Leo climbs up onto the arm of her chair, the way he used to.")
cast("h3", "ruth", "I'm sorry.", {"emotions.sad": 2})
cast("h4", "claire", "Don't be. You're coming home with us.")
cast("h4r", "ruth", "I lost everything, Claire.", {"emotions.sad": 2})
cast("h4c", "claire", "You didn't lose us, Mom.", SAD)
vo("h5", "Ruth turns the phone face down. Leo takes her hand.")
vo("h6", "On the screen, the number is the same as it always was. Zero.")
vo("h7", "In 2025, Americans reported losing nine hundred and twenty-nine million dollars to romance scams. And those are only the losses that were reported.")
vo("h8", "Five hundred and eighty-four million of it was lost by people over sixty.")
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
