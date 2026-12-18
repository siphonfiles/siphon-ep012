# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a1 | OK 1.00 |  | You're not alone, Mom. Call me anytime. |
| a1r | OK 1.00 |  | I know, sweetheart. I'm fine. Really. |
| a2 | BAD 0.87 | thirty four → 34 | 34 years, George, and I still make two cups of tea. |
| a3 | OK 1.00 |  | Come to Book Club on Thursday, Ruth, please. |
| a3r | OK 1.00 |  | Maybe next week, Joan. |
| a4 | OK 1.00 |  | Then, one Tuesday night, a message arrives from a number she doesn't know. |
| a4d | OK 1.00 |  | Hi Linda. Still on for Sunday. |
| a5 | OK 1.00 |  | Wrong number, dear. |
| a5d | OK 1.00 |  | So sorry you sound lovely though. I'm Daniel |
| a6 | CHECK 0.95 | fourteen → 14 | She answers. He answers back. At 14 minutes past 1 in the morning, Ruth is still smiling at her phone. |
| a7 | OK 1.00 |  | The FBI calls this a confidence or romance scam. You believe you're in a relationship, and you're tricked into sending money. |
| a8 | OK 1.00 |  | The first contact is often a text, a social media message, or a dating app. Then the chat moves to a private messaging app, where nobody else can see it. |
| a9 | CHECK 0.94 | thirty four → 34 | Ruth had been married for 34 years. She had never used a dating app in her life. She didn't need one. The message found her. |
| b1 | OK 1.00 |  | Who's making you smile like that? |
| b2 | OK 1.00 |  | Just a friend. |
| b3 | OK 1.00 |  | Have you actually met him, Mom? |
| b3r | OK 1.00 |  | Not yet. He works so far away. |
| b4 | OK 1.00 |  | Every time she asks to see his face, something goes wrong. |
| b4d | OK 1.00 |  | The camera's broken sweetheart. The signal out here on the rig is terrible. |
| b5 | OK 1.00 |  | Instead, he sends photos. |
| b5d | OK 1.00 |  | Two more months on the rig, Ruth. Then I'm yours. |
| b6 | OK 1.00 |  | We're doing Christmas on video this year, Mom. |
| b6b | OK 1.00 |  | It's a boy mom! You're going to be a grandma! |
| b6c | OK 1.00 |  | For one second, she is only a grandmother. Then the phone pings, and her eyes go back to the screen. |
| b6r | OK 1.00 |  | A grandson. Oh, Claire, that's wonderful. |
| b7 | OK 1.00 |  | Daniel said he was an engineer on an oil rig. Far away, always busy, never on camera. |
| b8 | OK 1.00 |  | The FTC lists that exact story. Scammers say they're working on an oil rig, or in the military, and they say they can't meet you in person. |
| b9 | OK 1.00 |  | That's the first sign, he can never meet, and never get on camera. There's always a reason. |
| b10 | OK 1.00 |  | For months, Daniel asked for nothing. He just listened. Every single morning. |
| b10d | OK 1.00 |  | Good morning, beautiful. Did you sleep well? |
| b11 | OK 1.00 |  | The FBI calls this kind of fraud a sophisticated long-term scam. Long-term is the point. Trust takes time, and they have plenty of it. |
| c1 | OK 1.00 |  | Mom, meet Leo. |
| c1r | OK 1.00 |  | Oh, look at him! Hello, Leo! Hello, my darling! |
| c2 | OK 1.00 |  | She holds her grandson for the very first time. And in her other hand, the phone is buzzing. |
| c3 | BAD 0.87 | forty percent → 40 | My uncle runs a trading app. I made 40% this month. |
| c4 | OK 1.00 |  | Want me to show you? Start with a thousand. |
| c4r | OK 1.00 |  | Just a thousand just to see. |
| c5 | BAD 0.79 | thousand four hundred and twelve dollars → 412 | A week later the app shows $1,412. It works. Or so it seems. |
| c6 | BAD 0.50 | forty percent → 40; forty percent → 40 | 40% Ruth. Nothing pays 40%. |
| c6b | OK 1.00 |  | Leo said his first word today. You should have heard it. |
| c6r | OK 1.00 |  | It's real, Joan. I can see it right there on the screen. |
| c7 | OK 1.00 |  | This is the turn. According to the FBI, these scammers pose as insiders and show their victims profits that do not exist. |
| c8 | OK 1.00 |  | The FTC warns that a romance scammer may even offer to help you get started in cryptocurrency investing. |
| c9 | OK 1.00 |  | The numbers go up, but they only exist on the screen. |
| c10 | CHECK 0.94 | point → ∅; dollars → ∅ | In 2025 investment fraud was the costliest crime the FBI tracked, $8.6 billion in reported losses. |
| d1 | OK 1.00 |  | Mrs. Hale, is anyone asking you to move this money? |
| d2 | OK 1.00 |  | No, it's mine. |
| d3 | OK 1.00 |  | Mom, Leo wants to play with you. |
| d3r | OK 1.00 |  | Not today, honey. I'm busy. |
| d4 | BAD 0.69 | one hundred and eighty six thousand dollars → 186 000 | The balance reaches $186,000. Then the app offers her a loan. |
| d5 | OK 1.00 |  | We're so close, my love. Our house by the sea. |
| d6 | BAD 0.89 | cancelled → canceled | You've canceled on us three Sundays in a row. |
| d6b | OK 1.00 |  | Happy birthday, Mom. We waited for you. |
| d6c | OK 1.00 |  | The candles burn down on the cake. Ruth's face is lit by her phone, not by the candles. |
| d7 | OK 1.00 |  | When the savings run out the platform offers a loan so she can invest even more. The FBI describes that exact move. |
| d8 | OK 1.00 |  | Every dollar she sends goes to wallets the scammers control. The balance on the screen is a picture, not money. |
| d9 | OK 1.00 |  | And notice the question from the bank. It was the right question. Ruth was already on the other side of it. |
| e1 | OK 1.00 |  | Mom, he's not real. That photo belongs to someone else. |
| e1r | OK 1.00 |  | You don't know him like I do. |
| e2 | OK 1.00 |  | They don't want you to be happy, Ruth. Only I see you. |
| e3 | OK 1.00 |  | Ruth, I'm calling the police. |
| e4 | OK 1.00 |  | Please leave. |
| e5 | OK 1.00 |  | Joan leaves, the door closes, and a friendship of a lifetime goes quiet. |
| e6 | OK 1.00 |  | Mom, pick up. Please pick up. |
| e6b | OK 1.00 |  | Leo's party is on Saturday. He keeps asking for you. |
| e7 | OK 1.00 |  | By now, the people who love her sound like the enemy. |
| e8 | OK 1.00 |  | That isn't weakness, it's the design, one voice is there every morning, and the people who ask hard questions, start to feel like a threat. |
| e9 | OK 1.00 |  | The FTC's advice is the opposite of what Daniel wants. Talk to someone you trust. |
| e10 | BAD 0.84 | twenty three thousand → 23 000 | In 2025, the FBI received more than 23,000 complaints about confidence and romance scams. |
| f1 | OK 1.00 |  | Last step, my love. Pay the release fee, and the two million is yours. Then I come home. |
| f2 | OK 1.00 |  | To pay it, Ruth puts her house up for sale. |
| f3 | BAD 0.73 | twenty percent → 20; ninety six thousand dollars → 96 000 | She tries to withdraw her money. The app wants 20% in tax first. $96,000. |
| f4 | OK 1.00 |  | Leo keeps asking why we can't visit Grandma's house. |
| f4b | OK 1.00 |  | Ruth, it's Joan. I'm still here. Call me. |
| f4c | OK 1.00 |  | She signs the papers on her knee. The pen stops, just for a moment. Then she signs, |
| f5 | OK 1.00 |  | The movers carry everything out, only her armchair is left. |
| f6 | OK 1.00 |  | When victims try to take their money out, the FBI says, they're told to pay taxes and fees first. |
| f7 | OK 1.00 |  | They pay, the balance never moves, and then the scammers may simply vanish. |
| f8 | CHECK 0.94 | thirty → 30 | Ruth sold the house she'd lived in for 30 years. The fee came out of the sale. |
| g1 | CHECK 0.92 | sixty seventh → 67th | A small rented flat, the same armchair, on her 67th birthday, the window looks out on a brick wall. |
| g2 | OK 1.00 |  | She writes to Daniel. The message doesn't go through. The account no longer exists. |
| g3 | OK 1.00 |  | Daniel, Daniel, please, please answer me. |
| g4 | OK 1.00 |  | three days later a new message a recovery unit says it can get her money back for a small fee |
| g5 | OK 1.00 |  | Mom, please, don't send anything else. |
| g5b | OK 1.00 |  | Leo starts school on Monday. He made you a card. |
| g5r | OK 1.00 |  | I'm so ashamed, Claire. |
| g6 | OK 1.00 |  | And then comes the second wave. The FBI warns that victims are targeted again by fake recovery services that promise to bring the money back for one more fee. |
| g7 | OK 1.00 |  | In 2025, more than a million complaints reached the FBI's Internet Crime Complaint Center. |
| g8 | BAD 0.62 | sixty → 60; and a half → five; dollars → ∅; thirty eight thousand five hundred dollars → 38 500 | People over 60 reported losing more than $7.5 billion, on average, about $38,500 each. |
| h1 | OK 1.00 |  | We found you, mom. |
| h2 | OK 1.00 |  | Leo climbs up onto the arm of her chair, the way he used to. |
| h3 | OK 1.00 |  | I'm sorry. |
| h4 | OK 1.00 |  | Don't be, you're coming home with us. |
| h4c | OK 1.00 |  | You didn't lose us, Mom. |
| h4r | OK 1.00 |  | I lost everything, Claire. |
| h5 | OK 1.00 |  | Ruth turns the phone face down. Leo takes her hand. |
| h6 | OK 1.00 |  | On the screen, the number is the same as it always was. Zero. |
| h7 | BAD 0.84 | nine hundred and twenty nine → 929; dollars → ∅ | In 2025, Americans reported losing $929 million to romance scams, and those are only the losses that were reported. |
| h8 | BAD 0.67 | five hundred and eighty four → 584; sixty → 60 | 584 million of it was lost by people over 60. |
| h9 | OK 1.00 |  | Ruth isn't one woman, she's thousands of them. |
| h10 | OK 1.00 |  | If someone you've never met is teaching you how to invest, stop. And call someone you have met. |
| h10b | CHECK 0.90 | i c three dot → ic3 | If it has already happened to you, or to someone you love, report it at ic3.gov, and tell someone. That's where it stops. |
| h11 | OK 1.00 |  | This is Siphon Files. |
| o1 | OK 1.00 |  | Mom, Mom, it's me. |
| o1b | OK 1.00 |  | Mom, please, open the door. |
| o2 | OK 1.00 |  | Inside, the phone on the armrest is still glowing, the account balance reads zero. |
| o3 | OK 1.00 |  | Ruth never chose to give her money away. A man asked her to. He never existed. |
| o4 | OK 1.00 |  | This is how seven years of her life went into one phone. |
| o6 | OK 1.00 |  | This is a composite story. Every step of it follows scams reported to the FBI and the FTC. |
| o7 | OK 1.00 |  | We'll go year by year, from the first message to the last dollar, and at every step I'll show you what the FBI says is really happening. |

17 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| a2 | 34@0.0s p0.59 |
| a3 | Book@0.5s p0.47 |
| a5d | sorry@0.4s p0.25, you@1.6s p0.46 |
| a6 | 1@3.4s p0.60 |
| a7 | confidence@1.3s p0.51 |
| b4d | sweetheart.@1.1s p0.08 |
| b6r | Claire,@1.6s p0.57 |
| c2 | She@0.0s p0.59 |
| c4r | Just@0.0s p0.57 |
| c5 | A@0.0s p0.59, $1@1.3s p0.58 |
| c6 | Ruth.@0.7s p0.57 |
| d6b | Mom.@0.7s p0.56 |
| g4 | three@0.0s p0.21 |
| g6 | by@4.8s p0.55 |
| h1 | mom.@0.8s p0.32 |
| o1 | Mom,@0.4s p0.43 |
