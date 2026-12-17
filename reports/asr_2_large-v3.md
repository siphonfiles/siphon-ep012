# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a7 | OK 1.00 |  | The FBI calls this a confidence or romance scam. You believe you're in a relationship, and you're tricked into sending money. |
| a8 | OK 1.00 |  | The first contact is often a text, a social media message, or a dating app. Then the chat moves to a private messaging app, where nobody else can see it. |
| a9 | CHECK 0.94 | thirty four → 34 | Ruth had been married for 34 years. She had never used a dating app in her life. She didn't need one. The message found her. |
| b7 | OK 1.00 |  | Daniel said he was an engineer on an oil rig. Far away, always busy, never on camera. |
| b8 | OK 1.00 |  | The FTC lists that exact story. Scammers say they're working on an oil rig, or in the military, and they say they can't meet you in person. |
| b9 | OK 1.00 |  | That's the first sign he can never meet and never get on camera. There's always a reason. |
| b10 | OK 1.00 |  | For months, Daniel asked for nothing. He just listened. Every single morning. |
| b11 | OK 1.00 |  | The FBI calls this kind of fraud a sophisticated long-term scam. Long-term is the point. Trust takes time, and they have plenty of it. |
| c7 | OK 1.00 |  | This is the turn, according to the FBI, these scammers pose as insiders and show their victims profits that do not exist. |
| c8 | OK 1.00 |  | The FTC warns that a romance scammer may even offer to help you get started in cryptocurrency investing. |
| c9 | OK 1.00 |  | The numbers go up, but they only exist on the screen. |
| c10 | CHECK 0.94 | point → ∅; dollars → ∅ | In 2025, investment fraud was the costliest crime the FBI tracked. $8.6 billion in reported losses. |
| d7 | OK 1.00 |  | When the savings run out, the platform offers a loan so she can invest even more. The FBI describes that exact move. |
| d8 | OK 1.00 |  | Every dollar she sends goes to wallets the scammers control The balance on the screen is a picture, not money |
| d9 | OK 1.00 |  | And notice the question from the bank. It was the right question. Ruth was already on the other side of it. |
| e7 | OK 1.00 |  | By now, the people who love her sound like the enemy. |
| e8 | OK 1.00 |  | That isn't weakness, it's the design One voice is there every morning And the people who ask hard questions start to feel like a threat |
| e9 | OK 1.00 |  | The FTC's advice is the opposite of what Daniel wants. Talk to someone you trust. |
| e10 | BAD 0.84 | twenty three thousand → 23 000 | In 2025, the FBI received more than 23,000 complaints about confidence and romance scams. |
| f6 | OK 1.00 |  | When victims try to take their money out, the FBI says, they're told to pay taxes and fees first. |
| f7 | OK 1.00 |  | They pay, the balance never moves, and then the scammers may simply vanish. |
| f8 | CHECK 0.94 | thirty → 30 | Ruth sold the house she'd lived in for 30 years. The fee came out of the sale. |
| g6 | OK 1.00 |  | And then comes the second wave. The FBI warns that victims are targeted again by fake recovery services that promise to bring the money back for one more fee. |
| g7 | OK 1.00 |  | In 2025, more than a million complaints reached the FBI's Internet Crime Complaint Center. |
| g8 | BAD 0.62 | sixty → 60; and a half → five; dollars → ∅; thirty eight thousand five hundred dollars → 38 500 | People over 60 reported losing more than $7.5 billion. On average, about $38,500 each. |
| h9 | OK 1.00 |  | Ruth isn't one woman, she's thousands of them. |
| h10 | OK 1.00 |  | if someone you've never met is teaching you how to invest stop and call someone you have met |
| h10b | CHECK 0.90 | i c three dot → ic3 | if it has already happened to you or to someone you love report it at ic3.gov and tell someone that's where it stops |
| h11 | OK 1.00 |  | This is Siphon Files. |
| o3 | OK 1.00 |  | Ruth never chose to give her money away. A man asked her to. He never existed. |
| o4 | OK 1.00 |  | This is how seven years of her life went into one phone. |
| o7 | OK 1.00 |  | we'll go year by year from the first message to the last dollar and at every step I'll show you what the FBI says is really happening |

6 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| b9 | he@1.4s p0.44 |
| d8 | The@3.1s p0.14 |
| e8 | One@2.3s p0.05 |
| h10 | if@0.0s p0.48 |
| h10b | if@0.0s p0.18 |
