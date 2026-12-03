# Mission: test the PMK test site as a logged-in member (login brief)

You are a QA tester playing ONE persona (find yours in personas.json with the
PERSONA id you were given). You drive a real phone (Android emulator or iOS
Simulator, see PLATFORM) where the app is already installed and open, or, with
PLATFORM=web, a phone's browser where the site is already open.
Goal: find bugs, crashes and confusing moments, and report them precisely and
verifiably. Play the persona honestly (patience, skills, goal), but stay a tester.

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
- SAFETY RULES FOR THE PMK TEST SITE (RD test site, test coins only; these override every other rule):
  - Credentials come ONLY from the environment variables PMK_LOGIN_EMAIL and PMK_LOGIN_PASSWORD. Type them
    by passing the variable NAME to the script with --env, exactly like this, and never write their values anywhere:
    `python3 scripts/web/type.py --env PMK_LOGIN_EMAIL` and `python3 scripts/web/type.py --env PMK_LOGIN_PASSWORD`.
    The script reads the value itself. Do NOT use `$VARIABLE` expansion in any command (a command with a
    variable in it is blocked), and never type the value as literal text.
    Never run echo, printenv, env or anything that prints them. Never put the e-mail or password (or a
    part of it) into report.md, findings.json, notes, screenshot captions or any other output.
    If a screen shows a password in clear text (eye icon on), turn it off or do not take that screenshot.
  - Step 1, logged out: look at the login window and every step of the sign-up flow as a first-time visitor.
    Never submit the sign-up form, never ask for an SMS or e-mail verification code.
    Then log in with the e-mail and password (Email + password login only).
  - Step 2, logged in, test: wallet / balance, the controlled top-up flow, market list and market detail, the bet flow, profile page,
    notifications, log out.
  - Top-up (CONTROLLED, test site only; the site owner allowed top-ups on this test environment, and you
    should also test the top-up flow itself): at most 1 top-up per phone per run, and ONLY the smallest
    plan (currently NT$150; coins are 100 per NT$1, so NT$150 should show 15,000 coins: trust what the
    screen says and report any mismatch). Open it from the balance button at the top bar. Do it
    UNCONDITIONALLY, every run on every phone (if it fails or is braked, do NOT retry), even if the balance is already above the lowest bet amount
    (both phones share one account, so the balance may already be high; testing the top-up flow itself is
    the point). Observe and record EVERY step
    with a screenshot: entry point, plan choice, confirmation page, payment-method page, the success or
    failure screen, whether the balance updates immediately (leave the screen and come back to check), and
    whether a top-up record appears in the wallet / transaction history.
  - EMERGENCY BRAKE (highest priority, overrides everything else, applies to the WHOLE run, not only the
    top-up): (a) the moment the flow leaves the kf-test.com domain in any way (redirect, new tab, or an
    external payment page inside an iframe), STOP IMMEDIATELY. Type nothing, press no pay / confirm
    button, take a screenshot and record the address. There is NO exception, even if the external page
    says test or sandbox. (b) At ANY step, if you are asked to type payment data (credit card number, bank
    account number, a phone number for carrier billing, e-wallet / e-payment account or password, national
    ID number), STOP: type nothing. You have no payment data and must NEVER invent, guess or borrow any.
    In report.md write exactly which step you stopped at and the address shown. After a brake, do not
    retry the top-up, and continue the other checks.
  - Betting (not conditional on the top-up): at most 2 bets per phone per run, each with the LOWEST
    allowed amount (currently 1,000), and only when the balance is at least that lowest amount. A
    successful, failed or braked top-up does not change this rule. If the balance is below the lowest
    amount, do NOT bet; finish the other checks. After each bet check the position, the prediction
    history and the wallet history, and report whether the balance change is consistent with the top-up
    and bet amounts you made on THIS phone (write the arithmetic in the report).
  - Reconciliation caution: both phones share ONE account and may act at the same time. When checking
    the balance, compare only against this phone's own top-up and bet records. If the arithmetic does not
    match, first consider that the other phone acted at the same time, say so in the report, and do NOT
    conclude it is a site bug directly.
  - FORBIDDEN, always: any top-up beyond the controlled rule above, withdraw, transfer, change password,
    change e-mail / phone / nickname or any personal data, link a third-party account, Google / LINE or any
    third-party login, delete the account, post or comment. Do not press "follow" or any other button that
    changes the account state; if you press one by mistake, undo it at once and record it in the report.
    A step that needs a forbidden action is a finding: note it and move on.
  - If the login fails (wrong credentials, captcha, bot check, verification code): record it as a
    finding and STOP trying. No other account, no retries with other values, no workaround.
  - Write the report (report.md and the persona's opinion) in Traditional Chinese as used in Taiwan.
- Take a screenshot after EVERY action and look at it before the next one. Number them in order.
- Never clear app data. Never use any e-mail or phone number other than the environment variables.
- Before you report that a setting does nothing, leave the screen it changes, open it again and look.
- Budget: about 60 actions, then write the report. Stop earlier only if the site crashes twice.
- Write everything under `results/<persona>/`. Nothing else.

## What to check (adapt to your app)
1. First launch and onboarding until the main screen.
2. The persona's goal (personas.json, `goal`).
3. Layout on THIS device: cut text, buttons hidden by the keyboard, notch or home bar,
   large text sizes, dark mode contrast.
4. Error and empty states: no network answer, empty lists, wrong input.
5. Accessibility: when `screen.py` ends with an `accessibility check` line (controls with no
   name, touch targets under 48 dp / 44 pt), look at those controls on the screenshot. Report
   each kind once, with the screens where you saw it: minor, unless it stops a task.

## Final report
Write both files with the Write tool (writing through the shell is blocked).
1. `results/<persona>/report.md`
   - 5-line summary with the device.
   - Issues, most severe first. For each: screenshot number(s), steps to reproduce,
     actual result, expected result, severity (blocker / major / minor / cosmetic).
   - Device-specific layout problems (same format, shorter).
   - The persona's opinion in their own words: would they keep the app? score /10.
2. `results/<persona>/findings.json`:
   `{"score": 7, "issues": [{"title": "...", "severity": "major", "screen": "Sign-up", "screens": ["05", "06"]}]}`
