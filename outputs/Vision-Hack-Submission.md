# Project name

Agentic Wallet for B by Lenskart

## Who are we building for?

A B by Lenskart wearer at a shop counter. She's holding two bags and her phone is buried in one of them. She wants to pay without putting everything down. If the cashier says the payment hasn't arrived, she wants to check before she pays again.

## What are we building?

Agentic Wallet helps you pay by QR and check your receipt. Say "Send money" and scan a QR code. If the code includes the amount, the wallet reads it back. Otherwise, it asks how much. You hear the shop's name and the total. You can correct the amount or cancel. To pay, tap Send and approve with your passkey.

If the connection drops, ask "Did I pay?" The wallet checks the original payment. It won't send money again. If it can't confirm the result, it tells you what's still pending.

You can also ask "What can I afford?" The wallet checks your balance and daily limit before it suggests a purchase.

The browser demo uses test credits and sample shops. It can read a real UPI code, but it can't pay one. We still need to connect the glasses and test live speech on an iPhone.

## Why would they use this over what they do today?

At checkout, she puts down her bags, finds her phone and opens a UPI app. If the cashier says the money hasn't arrived, she has to look through her payment history and decide whether to try again.

Our wallet brings up the original receipt. If she scans the same shop's code for the same amount within two minutes, it asks her to check that receipt first. She can see the last saved balance even if the connection drops.

In a desktop test, we disconnected the browser twice. One approved ₹160 payment produced one debit and one matching credit for the test shop.

Her UPI app can pay real shops today. Our demo still needs a phone for approval. We haven't measured whether it saves time yet.

## Repository

https://gitlab-visionhack.lenskart.com/iamsuvrajeetdas/test1

## Loom video

Paste your Loom share link in the form. Check that it opens when signed out. Name each teammate and what they built.

## Suggested ratings

| Parameter | Level | Points |
|---|---|---|
| Customer problem and job to be done | L2 | 8/20 |
| Agent spec and autonomy | L4 | 16/20 |
| Evaluation and launch judgment | L4 | 16/20 |
| Business outcome and unit economics | L3 | 12/20 |
| Live prototype | L3 | 6/10 |
| Roadmap and influence | L3 | 6/10 |
| Estimate | | 64/100 |

## Demo narration

"I start with ₹500 in test credits and add ₹50. I scan the code for Corner Market and enter ₹160. I check the name and amount before I approve. The balance is now ₹390. The original receipt lets me check the matching test credit. I can also ask how much I spent today. When I scan an external UPI example, the wallet shows a preview and stops."
