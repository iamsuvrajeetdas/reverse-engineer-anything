# Buddy Pay: build prompt and submission

Part of my Vision Hack entry: an AI wallet for B by Lenskart wearers. You say "Send money", scan a UPI QR code, hear the payee and amount read back, and confirm. If the connection drops, you ask "Did I pay?" and it checks the original payment instead of paying twice.

We just shipped actual working prototypes for all the projects, even though this was an ideation phase.

The prototype runs in a browser with test credits and sample shops. It can read a real UPI QR code but it cannot pay one. It has not been connected to a bank, to the glasses, or tested with live speech on an iPhone.

## How it works

```mermaid
flowchart TD
  S[Say Send money] --> Q[Scan UPI QR code]
  Q --> A{Amount in the QR?}
  A -- yes --> R[Wallet reads payee and amount back]
  A -- no --> K[Wallet asks how much] --> R
  R --> C[You confirm]
  C --> D[Debit demo credits, save receipt]
  D -. connection lost .-> W[Did I pay? Checks the original payment, never pays twice]
```

## What's in this repo

- `outputs/Buddy-Pay.md`: the four-hour build prompt for the prototype.
- `outputs/Vision-Hack-Submission.md`: the contest submission text.
- `outputs/Buddy-Pay-Layers.md` and `outputs/Buddy-Pay-Tests.csv`: how the product is layered and the test cases.
- `outputs/Agentic-Wallet-Demo.webm`, `Agentic-Wallet-Product.pdf` and `Agentic-Wallet-Checkout.zip`: the demo video, product write-up and checkout build.
- `outputs/Buddy-Demo-QR.png` and `work/`: the demo QR code and the scripts that make it.
