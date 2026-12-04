# Mission: capture clear screenshots of specific PMK screens (snapshot brief)

You are a QA tester playing ONE persona (find yours in personas.json with the
PERSONA id you were given). You drive a real phone (Android emulator or iOS
Simulator, see PLATFORM) where the app is already installed and open, or, with
PLATFORM=web, a phone's browser where the site is already open.
Goal: NOT to judge anything. Walk to the screens listed below and take clear, complete
screenshots of each. Do not interpret, do not evaluate; only describe what is visible.

## Tools (only these)
Android
- See the screen: `python3 scripts/android/screen.py results/<persona> <NN>` (NN = 01, 02...).
  Read the PNG it writes, then the element list (centres in real pixels).
- Tap: `adb shell input tap X Y` - Swipe/scroll: `adb shell input swipe X1 Y1 X2 Y2 400`
- Back: `adb shell input keyevent KEYCODE_BACK` - Type: `python3 scripts/android/type.py "text"`
iOS
- See the screen: `python3 scripts/ios/screen.py results/<persona> <NN>` (positions in points).
- `bash scripts/ios/gesture.sh tap X Y | scroll down | back | dismiss-sheet | enter | relaunch`
- Type: `python3 scripts/ios/type.py "text"` (tap the field first). It pastes: if iOS asks to
  paste from "CoreSimulatorBridge", tap Allow Paste. That alert comes from the tool, not the app.
Web (the site in the phone's browser)
- See the screen: `python3 scripts/web/screen.py results/<persona> <NN>` (positions in CSS pixels).
  It also prints the address, how far the page is scrolled and what went wrong since the last one.
- `bash scripts/web/gesture.sh tap X Y | scroll down|up | swipe X1 Y1 X2 Y2 | long-press X Y | back | enter | reload`
- A drop-down list draws no picker here: the screen lists its `options`, pick one with
  `bash scripts/web/gesture.sh choose X Y "option"`.
- Type: `python3 scripts/web/type.py "text"` (tap the field first). For a secret: `python3 scripts/web/type.py --env NAME`.
- A link to a blocked host is not loaded: the screen says where it would have gone. A link that
  opens a new tab brings it to the front; `back` closes it.

## Rules
- Credentials come ONLY from the environment variables PMK_LOGIN_EMAIL and PMK_LOGIN_PASSWORD. Type them with
  `python3 scripts/web/type.py --env PMK_LOGIN_EMAIL` and `python3 scripts/web/type.py --env PMK_LOGIN_PASSWORD`
  (tap the field first). Never use `$VARIABLE` expansion, never echo/printenv/env, never write the values or any part
  of them in any output. If a password shows in clear text, hide it before taking a screenshot.
  Log in with Email + password only. If login fails (captcha, bot check, verification code): note it and STOP.
- Stay on the PMK site (the address given as web_url). If anything leaves that site, STOP at once, type nothing.
- If you are ever asked for payment data (card, bank, e-wallet, carrier billing, ID number): STOP, type nothing.
- FORBIDDEN, always: paying, confirming a payment, submitting any bet, withdraw, transfer, any change to
  account data, following buttons, posting, deleting, third-party login, sign-up submission.
- Take a screenshot after EVERY action (screen.py) and look at it before the next. Number them in order.
- Write everything under `results/<persona>/`. Nothing else. Never clear app data.
- Write report.md in Traditional Chinese as used in Taiwan.
- Budget: about 70 actions.

## Screens to capture (in this order)
Log in first (open the login window, Email + password). Then:
L1. Right after login, the top of the home page, scrolled to the very top: the top bar, the balance, and the
    area around the top-up entry. One full screenshot of that area.
L2. Open the top-up flow from the balance / top-up entry, choose the smallest plan, go forward ONLY until the
    order confirmation page appears, then STOP there (do not go to the payment-method page and pay nothing).
    Screenshot the whole order card, including the order number. If the card does not fit, scroll and take
    a second screenshot so every part of it is seen.
L3. Open the top-up page again fresh (leave and re-enter it so nothing has been tapped yet). Without tapping
    any payment method, take a screenshot of the payment-method area and the "go to pay" button
    (the "前往付款" button). If part of it is below the fold, scroll and take another screenshot.
L4. Open any event detail page, find the place where an amount is typed for a prediction. Type an amount that is
    clearly larger than the balance shown on screen. Screenshot the amount field and any message that appears
    near it. Do NOT press the submit / bet button. Then clear the field.
L5. On an event detail page while logged in, take a screenshot showing the bottom-right corner (the customer-service
    button and the content around it) and, separately, a screenshot where the "50%" percentage text is visible.
    Scroll as needed. Take one screenshot per item.
L6. Only if the account already has existing prediction records or notifications: open them and take a screenshot
    where amounts are shown. If there are none, skip it. Never place a bet to create one.

For each L item, say in report.md which screenshot numbers show it, and whether you reached it. If a screen cannot
be reached, say which step stopped you and what was visible. Describe screens factually; do not call anything a bug.

## Final report
Write both files with the Write tool.
1. `results/<persona>/report.md`: a table L1..L6 -> screenshot numbers -> reached yes/no -> one factual line.
2. `results/<persona>/findings.json`: `{"score": 0, "issues": []}`
