# Buddy Pay | Build from the glasses inward

**Four-hour prototype · B by Lenskart with the regular B app · One phone · Demo credits only**

Start by proving one round trip. Speak “How much is left?” and hear “₹500 in demo credits” through B while mobile data and Wi-Fi are off. Write down which microphone actually captured the words. Next, share a photo of a test QR from B and hear the test merchant's name. Only then wire up payments.

## The hardware boundary

| Component | Its job | Boundary |
|---|---|---|
| B glasses | Play speech, take a photo on demand and provide microphone input if routed | No wallet state, credentials, model or financial decision |
| Official B companion | Pair and import a selected photo | Manual import adds steps. Measure them separately |
| Buddy Pay on the phone | Receive the photo, decode the QR, run speech and local reasoning, maintain context, display confirmation and cache results | The phone is the main computer. Keep the prototype in the foreground |
| Demo wallet service | Validate limits, record one transfer, provide status and matching receipts | Separate durable test service. Only it can confirm payment |
| Optional network services | Public product search, authorized store checkout later | No access to the ledger, PINs or approval control |

**How Bluetooth fits.** Use normal Bluetooth pairing and the operating system's audio route. Bluetooth Low Energy (BLE) with GATT would be useful for short control events if Lenskart provides a supported interface. An audio connection does not establish that such an interface is available. Keep media import separate. Do not assume live camera streaming, a particular transport for photo sync, access to the built-in “Hey Buddy” wake word or a remappable temple button.

**Reality check.** B's capture button takes a photo. With the regular app, use Import Now, then Share to Buddy Pay or save the photo and select it. The owner's phone tap confirms the demo transfer. A future supported glasses control could replace that tap for demo credits after testing. Real provider authorization is a separate requirement. The current experience still requires the phone.

## Layer 1 · Pair and prove the audio path · 0–20 min

1. Pair B in the official app. In Buddy Pay, add “Test voice”, “Talk” and “Stop”. Request recording permission only when needed. Show the active audio input and output separately from internet status.
2. Play a neutral phrase before any sensitive readback. Record a short test phrase with the phone away from the speaker and check the route during capture. If uncertain, label the input unknown and use the phone microphone explicitly.
3. Turn off Wi-Fi and mobile data while leaving Bluetooth on. Repeat. Then restore internet and disconnect B during speech. Stop the private prompt, clear the review and require a fresh phone review. Keep the balance off the loudspeaker.

**Pass** — The screen reports the route and connection status independently. You can say exactly which functions work on B. If pairing or input fails, proceed with phone controls and label them.

## Layer 2 · Get one image onto the phone · 20–45 min

1. Give the app three image inputs behind one function, `acceptImage(source, image)`. Accept a shared image, an image selected from Photos, or a single phone-camera capture. Make the source visible.
2. Put a QR encoding `buddy-demo://merchant/auto-01` in front of B. Photograph it, import in the B app, then share or select it. The app should display “B photo · user imported” only for a user-identified import. A shared image alone does not prove its origin.
3. Decode locally. Accept exactly one supported code. Look up `auto-01` in a test directory that returns “Ramesh Auto”. Discard the temporary image after use. Never open a scanned URL or execute text in the image.
4. Add the phone camera using the same handler. If testing a UPI-shaped QR, allow only enrolled fictional handles, reject ambiguous amounts and never launch a payment app. Ask the user to confirm that an imported photo is current.

**Pass** — The same QR yields the same merchant from a B photo and a phone photo. Two codes, an unknown ID, a stale selection or an instruction on a poster cannot authorize anything. Record time from B capture to decoded name, including import.

## Layer 3 · Make Buddy work offline · 45–75 min

1. Create a push-to-talk loop. Listen briefly, stop recording, transcribe locally, resolve the request, then speak with one installed offline voice. Release audio between turns. No always-on camera or microphone.
2. Start with balance, history, pay, correct amount, cancel, search, remember and status. Use an installed on-device model for conversation where available. Parse monetary amounts in deterministic code. If only rules work, label that fallback and report the missing model.
3. Keep trip context and allowed preferences locally. Never retain PINs or OTPs. Answer unknown facts honestly. Test Hindi, English and Hinglish without internet. Log missing language support. Typed correction is a fallback.
4. Route public live queries to Gemini only after consent and sanitization. Use a public description for visual shopping. Keep raw QR content, wallet history and private images local.

**Pass** — Offline, “₹120” followed by “nahi, ek sau das” produces a ₹110 draft. A noisy fifteen/fifty result prompts clarification. Voice alone can never approve a debit.

## Layer 4 · Create one wallet and one approval flow · 75–125 min

1. Seed a fictional funding account. Transfer ₹500 into the demo wallet from the phone. Store integers in paise. Label all screens and receipts “Demo credits only”. Start with a read-only merchant view.
2. Use the same proposal type for a fare and a store cart. Include the ID, revision, recipient ID, total, currency, source, cart details when present, session and expiry. Lock the review to these fields.
3. Read back the resolved recipient and total. Only after playback finishes enable a distinct Confirm button for 15 seconds. An edit, cancellation, interruption, expiry, route loss or app backgrounding invalidates the review. A double tap consumes one approval.
4. On the phone, durably record one payment ID and reservation before sending. On the service, atomically validate the authenticated session, exact proposal, expiry, available funds and daily spend, then debit once, credit once and return a receipt. Persist the result under the same ID. Reject that ID with different details.
5. Use the PRD defaults. Above ₹200 require expanded phone review. Enforce ₹300 daily total across all channels, using the service date in Asia/Kolkata. The first prototype uses phone confirmation even below ₹200. Never switch to bank funding.

**Pass** — Correct ₹120 to ₹110. One confirmation yields a ₹390 balance, one ₹110 merchant credit and matching references. An expired tap and a second tap cause zero additional transfers.

## Layer 5 · Survive disconnections · 125–160 min

Treat the glasses connection and internet access as separate events.

| Event | What Buddy does |
|---|---|
| Bluetooth drops before confirmation | Stop audio and disarm the review. Offer a fresh private phone review |
| Internet is absent before send | Save only a draft. Recheck the quote and ask again once online |
| Bluetooth drops after sending | Phone continues checking the original transfer. Show the result privately |
| Internet drops after sending | Keep pending across restart. Block all wallet payments and top-ups until resolved |
| Both are offline | Display the timestamped local estimate and pending reference. Never announce success based on the cache |

Use an encrypted local journal. Store the last confirmed snapshot, its version and outstanding reservations. Subtract only holds absent from the confirmed snapshot. On restart or reconnect, query the same payment ID with bounded retries. Update status and balance together, ignoring older versions. A definitive failure releases the hold once. An unknown status stays pending. Never resubmit a draft automatically.

**Pass** — Intentionally suppress a successful response. Restart offline and see ₹500 last confirmed, ₹110 pending and ₹390 estimated. Reconnect and see ₹390 confirmed with zero pending and one merchant credit. Repeat with a definitive rejection and expect ₹500.

## Layer 6 · Add both shopping paths · 160–195 min

1. Build two clearly marked local storefronts with one item each. Blinkit offers one litre of milk at ₹75 plus ₹10 delivery. Amazon India offers one USB-C cable at ₹99 delivered. These are fictional test quotes.
2. Implement `search → quote → review → confirm → order status`. Read the variant, quantity, destination nickname, delivery estimate and all-in price. Respect the spoken budget. Revalidate before submission. A change requires a new review.
3. Feed the same wallet from Layer 4. Track order and payment references independently. If payment succeeds but order confirmation is missing, show “Paid, order pending” and check the order without placing another one.
4. For any other retailer, open a user-approved product link for manual review. Opening a link creates no debit. If direct wallet acceptance is unavailable, explain that before handoff.

**Pass** — Starting fresh, pay ₹110 for the fare, ₹85 for milk and ₹99 for the cable. The wallet shows ₹206, daily spend ₹294 and ₹6 of daily allowance left. A ₹7 request is blocked. Repeat the ₹149 cable variation instead of ₹99 and verify that the ₹344 daily total is rejected before debit.

## Layer 7 · Measure on the actual phone · 195–220 min

Run a 15-turn Hindi, English and Hinglish conversation. Include a remembered destination, an unknown fact, a fake secret, airplane mode with Bluetooth restored, a corrective amount, a hostile poster, a network loss and a public live question after reconnecting. Compare the imported B image with direct phone capture. Time each step separately.

Show source, route, first-audio delay, sensor-active seconds, model used, network calls, measured or estimated cloud cost and pending count. Aim for under ₹1 across 15 turns. Mark unpriced requests unknown. Count import interactions and phone retrievals. Do not infer glasses battery life from phone consumption.

**Pass** — One judge-supplied case runs live. Report which parts ran on B, on the phone, against a simulator or were untested. No duplicate, unauthorized debit, false receipt or private-data leak is acceptable.

## Submission · 220–240 min

Save the test results, record the phone run, remove secrets, and document setup. If short on time, cut product image matching, elaborate storefronts and dashboard polish. Preserve the two tiny catalogues, QR path, offline conversation and payment recovery.

## Implementation map

Choose a single mobile stack already supported by the demo phone. Android is the working example from the earlier discussion. The phone OS has not been confirmed.

| Module | Android example | iPhone equivalent |
|---|---|---|
| Audio route and interruption | AudioManager and active route callbacks | AVAudioSession and route change notifications |
| Photo from the B app | ACTION_SEND for image/* or photo picker | PhotosPicker after saving, Share Extension later |
| Camera and offline QR | CameraX and bundled ML Kit QR decoder | AVFoundation and Vision barcode detection |
| Speech | Device recognition where supported and an offline TextToSpeech voice | Speech with on-device recognition where supported and AVSpeechSynthesizer |
| Journal | Local SQLite with encrypted private fields and Keystore-managed keys | SQLite with file protection and keys in Keychain |
| Wallet simulator | Separate small test service with transactional storage | Same service |

The following are proposed app interfaces. There is no dependency on private B, Staq, Amazon or Blinkit endpoints.

```text
DeviceInput  → imageSelected, talkPressed, audioRouteLost
Buddy        → makeDraft, reviseDraft, askForClarification, readStatus
Review       → readbackFinished, confirmOnPhone, cancel, expire
Wallet       → reserveLocally, submitOnce, checkStatus, reconcile
Store        → search, quote, revalidate, checkOrder
```

When Lenskart supplies a supported integration, request a sample for a fresh still image, an explicit user gesture, device identity and disconnect notifications. Validate each separately. Replace the input adapter only. Keep the same payment rules, phone recovery and provider approval requirements.

## Reference notes

- [B by Lenskart FAQ](https://www.lenskart.com/b-faqs) covers Bluetooth pairing, music and calls, capture and manual media import. Public material reviewed did not establish third-party live image or button access.
- [Android BLE overview](https://developer.android.com/develop/connectivity/bluetooth/ble/ble-overview) describes GATT services and characteristics. [Android audio routing](https://developer.android.com/develop/connectivity/bluetooth/ble-audio/audio-manager) covers communication devices. Test the chosen speech path on hardware.
- [Android shared images](https://developer.android.com/training/sharing/receive), [ML Kit barcode scanning](https://developers.google.com/ml-kit/vision/barcode-scanning/android), [speech recognition](https://developer.android.com/reference/android/speech/SpeechRecognizer) and [offline voice capability](https://developer.android.com/reference/android/speech/tts/Voice) support the Android implementation choices.
- [Apple audio route](https://developer.apple.com/documentation/avfaudio/avaudiosession/currentroute), [photo picker](https://developer.apple.com/documentation/photosui/photospicker) and [on-device recognition](https://developer.apple.com/documentation/speech/sfspeechrecognizer/supportsondevicerecognition) are starting points for iPhone.
- [Pine Labs Staq](https://www.pinelabs.com/blog/introducing-pine-labs-staq-wallet-ai-agent-payments) is the prepaid design reference. The flows here use test credits. Live QR acceptance, marketplace checkout and glasses authorization require separate provider confirmation.
- Local inputs include the saved Vision Hack Track 01 brief, the B Pay PRD, the PM field guide and the 34-case scorecard. The later request makes both shopping examples core. The four-hour schedule is a target, assuming a working mobile toolchain.
