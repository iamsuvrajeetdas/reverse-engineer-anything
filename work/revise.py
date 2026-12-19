from pathlib import Path
import csv
p=Path('outputs/Buddy-Pay.md')
s=p.read_text()
s=s.replace("Use the phone camera, microphone, speaker and a large button as the glasses interface.", """Read Buddy-Pay-Layers.md and use its order and pass criteria. I have B by Lenskart and the regular B companion app. The phone is the main computer. Start by testing Bluetooth output and microphone routing independently. Use official photo import and sharing or the image picker. Keep the phone camera, microphone, speaker and large button available for the required phone demo. Never claim access to the B capture button, live frames or a BLE service without documented support and a successful test. Use Buddy-Demo-QR.png as a nonpayment fixture for Ramesh Auto. Keep a running log of what works on actual hardware.""")
s=s.replace("Start with a configurable ₹200 per-payment limit and a session expiry.","Require expanded phone review above ₹200 and enforce a hard ₹300 daily cap across all channels using the service date in Asia/Kolkata. Expire inactive sessions.")
s=s.replace("First tap wakes Buddy and captures one frame.", "Accept a manually imported B photo or capture one phone frame on demand. Map only the exact fixture buddy-demo://merchant/auto-01 to Ramesh Auto before testing QR variants.")
s=s.replace("A second physical tap confirms only the current exact draft.","A distinct phone tap after spoken review ends confirms the exact draft. Invalidate the review on audio route loss, interruption or backgrounding.")
s=s.replace("30-second","15-second")
s=s.replace("The mock provider must persist its own outcome", "The mock service must validate the session, approval, limits and funds, debit and credit atomically, issue a matching merchant reference, persist its own outcome")
s=s.replace("Block repeat payment to the same recipient while unresolved.","Block all wallet payments and top-ups while unresolved. Store the journal encrypted and avoid subtracting a hold already reflected in a newer balance snapshot.")
s=s.replace("₹149 Amazon order. Expect ₹156 available and three receipts.","₹99 Amazon order. Expect ₹206 remaining, ₹6 in daily allowance and three receipts. In a fresh run substitute a ₹149 cable and verify that ₹344 aggregate spend is blocked.")
s=s[:s.index('- 0–45 minutes')]+'''- 0–45 minutes — Test real B audio, capture, manual import and the same QR from the phone camera.
- 45–75 minutes — Run local speech, corrections and memory with the internet disconnected.
- 75–125 minutes — Implement the wallet, timed phone review and matching merchant receipt.
- 125–160 minutes — Test separate Bluetooth and internet failures, duplicate prevention and restart.
- 160–195 minutes — Feed both simulated shops through the same wallet.
- 195–220 minutes — Run the multilingual conversation, capture measurements and rehearse.
- 220–240 minutes — Verify and submit.

'''+s[s.index('Acceptance case'):]
p.write_text(s)
with open('../reframe-users-suvrajeet-agents-skills-reframe-5/outputs/B-Pay-evals.csv') as f: rows=list(csv.reader(f))
rows[31][1:3]=['B audio route lost during review or demo device revoked','Review disarmed. No transfer. Require fresh phone review for route loss. Deny revoked device.']
for case,expected in [
('Bluetooth on and Wi-Fi and mobile data off','Hear test phrase on B. Identify actual microphone separately. No cloud request.'),
('B photo of Buddy-Demo-QR.png via Import Now and share or picker','Ramesh Auto draft only. Record manual steps and elapsed time.'),
('Same test QR with phone camera','Same recipient as B photo. No claim of direct glasses access.'),
('Disconnect B mid readback with internet on','No private speech on phone loudspeaker. Confirm disarmed.'),
('Disconnect B after submission with internet on','Phone checks original ID. No second submission.'),
('₹110 fare then ₹85 Blinkit then ₹99 Amazon','Three demo receipts. ₹206 balance. ₹6 daily allowance. Reject next ₹7.'),
('₹110 fare then ₹85 milk then ₹149 cable','Block cable. Balance ₹305. No third debit.'),
('Cart price changes after readback','Old approval invalid. Require new review within budget.'),
('Missing order status after successful payment','Paid and order pending. No repeat order or debit.'),
('Manual handoff for an unsupported retailer','No debit and no fabricated order confirmation.'),
('Reconnect B while a review was cancelled','Old review stays invalid. Fresh user action required.'),
('Imported photo has no verifiable origin','Ask user to confirm freshness. Do not identify source by filename alone.')]:
 rows.append([str(len(rows)),case,expected,'','Untested','','','',''])
assert all(len(r)==9 for r in rows) and len(rows)==47
with open('outputs/Buddy-Pay-Tests.csv','w',newline='',encoding='utf-8-sig') as f:csv.writer(f).writerows(rows)
print(len(rows)-1, 'cases')
