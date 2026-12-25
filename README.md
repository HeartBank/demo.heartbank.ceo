# demo.heartbank.ceo

> ⚠️ **2026-11-11: these drawings are a dated record, not a source.** Once a surface is live, the live site is the record of what exists; no live site is generated from these files or checked against them any more (founder: *"deprecate all source drawings everywhere; keeping the demo in sync is unrealistic"*; `/build` Default 18). A redesign starts from the live code.

Design source for **HeartBank Shops** — a storefront platform on `heartbank.ceo`, drawn
2026-08-31 → 09-03. **31 artboards across five surfaces**, plus a clickable walkthrough.

**Live:** <https://demo.heartbank.ceo> · **GitHub Pages**, `main` branch root (the
`brand.333.eco` pattern, not Firebase).

**The editable canvas** — all 31 artboards on one pan/zoom surface, five pages:
<https://claude.ai/code/artifact/56af2e2b-c4fc-4f52-a859-61c19da27fe8>
⚠️ **It is a SEPARATE copy, and editing an artboard here does not update it.** Re-seed and
republish to that URL after any artboard change (see *Rebuilding the canvas* below), or the canvas
quietly serves the older screens. ⭐ **Extract it first and diff against these files** — 30
identical and 1 differing is what a clean re-seed looks like; anything else means someone saved in
the GUI and you are about to discard their work.

**The published walkthrough** — the same `home-coffee-walkthrough.html`, as an Artifact:
<https://claude.ai/code/artifact/44bf0941-28cd-433e-b997-8b6009ed68bd>
⛔ **Republish to that URL, never without it** — publishing without the `url` mints a NEW artifact,
and a duplicate is indistinguishable from the original in any listing (title, icon, date and
artboard count all match). One such twin was created and deleted, 2026-09-08. ⭐ **These two URLs
are recorded HERE because this file is the only git-tracked place either of them exists.**
⚠️ **Neither artifact is itself in git, and that is deliberate:** the payload is *generated* from
these artboards and `canvas.json`, so committing it would be a second copy of a live surface —
it would drift the moment anyone saved in the GUI. **What must never be lost is the source and the
identifier, and both are here.**

⭐ **The founder hands out `https://demo.heartbank.ceo`** (2026-09-08) — not an artifact URL. The
site is the environment that DELIVERS; the artifacts are where the artboards are authored.

⚠️ **Not searchable, but fully shareable — and there is deliberately NO `robots.txt`.**
⛔⛔ **Do not add one.** Its only possible effect is to *subtract* permission, and every failure mode
here is expensive: a `Disallow` breaks link previews outright (Messenger, WhatsApp and Telegram
crawlers all respect robots.txt, so the card loses its title and image), it *also* hides the page's
own `noindex` from the crawler that would have obeyed it, and **Facebook caches the file per host
for about a day** — so a wrong one costs 24 hours on the exact channel a demo travels through.
⭐ Absence means allow, universally, with no parser to disagree with. **The sibling GitHub Pages
site `brand.333.eco` has no robots.txt and its preview card built on the first attempt**, which is
what settled it.

**Search exclusion lives in the pages instead, by named crawler** — `googlebot`, `bingbot`, `slurp`,
`yandex` each `noindex,nofollow`, and ⛔ **no blanket `<meta name="robots">`**, because that form
addresses *every* robot and a preview crawler can read it as "do not process this page".

**Link previews** come from `og.png` / `og-walkthrough.png`, rendered by `build-og.py` from the
site's own tokens and fonts via headless Chrome — 1200×630, regenerate after a copy change.
⛔ `og:image` must stay an **absolute** URL; a relative one silently yields a card with no image.

**Mobile.** Every page declares a viewport. The artboards declare **their own design width**
(`width=390` / `1280` / `1440`, from `canvas.json`) because they are fixed-width frames, not
responsive pages — a phone then scales the whole frame to fit instead of laying it out at ~980px.
The walkthrough goes **full-bleed below 430px**: no frame, `100dvh`, the app is the page.

⛔⛔ **A page served from here needs its own `<head>` — it does NOT get the Artifact skeleton's.**
That skeleton supplies a charset, a viewport *and* `[hidden]{display:none!important}`. Without that
last rule the UA's `[hidden]` is a type selector, so any class setting `display` beats it: the
walkthrough's owner tab bar showed to customers and its cart footer sat over an empty cart, and
every check had passed because they were all run inside the artifact. **Verify with
`python3 -m http.server`, not only in the artifact.**

⛔ **Nothing here is the shop.** No order is taken, no money moves, nobody is charged. Every price,
name and order on these screens exists to draw the design.

## What is in here

| | |
|---|---|
| `index.html` | the front door — **generated**, see below |
| `home-coffee-walkthrough.html` | the clickable walkthrough |
| `treasury-gift-walkthrough.html` | the Treasury gift walkthrough — banker, giver, receiver on one shared state |
| `*.dc.html` | one artboard each — a self-contained page with inline styles |
| `canvas.json` | layout: positions, the pages (one per surface), the sticky notes |
| `build-index.py` | regenerates `index.html` from `canvas.json` |
| `build-wall.py` | regenerates `wall.html` — every artboard on one pan/zoom surface, grouped by page |
| `build-og.py` | renders the 1200×630 link-preview cards with headless Chrome (`python3 build-og.py og-treasury.png` for one) |
| `og*.png` | the preview cards themselves — **generated**, do not hand-edit |
| `support.js` | a no-op; the canvas editor injects the real one at render time |

⭐ **`wall.html` is what the published canvas was FOR** — seeing all of it at once — without being a
second *editable* copy: it is generated from `canvas.json`, read-only, and free to regenerate. Pan by
dragging, zoom by scroll or pinch, tap a screen to open it on its own.

⛔ **Do not hand-edit `index.html`.** It is generated from `canvas.json`, so an artboard added to
the canvas cannot end up missing from the front door and the two cannot drift. Change the canvas,
then `python3 build-index.py`.

## The walkthrough

`home-coffee-walkthrough.html` — built for Kanghna, who runs Home Coffee.

⭐ **The menu is HERS**, given 2026-09-03: 20 items in three categories, at her prices. ⛔ **Where she
wrote English, it says English** — most items have no Khmer name yet, and none was invented to fill
the gap. Her Khmer appears exactly where she wrote it (the two category headers, and four items).
⚠️ **Preparation minutes are the only invented field**, placeholders for her to set.

⭐ **Unlike the artboards, this one just works.** Open it — no build step, no placeholder script.
**Three roles share one order**: an order placed as **អតិថិជន** appears in the **អ្នក** queue, and a
delivery then appears to **អ្នកដឹក**. The choice of *pickup · delivery · gift code* changes what
checkout asks for, when payment happens, what the counter's button says, and whether a rider is
involved at all.

| Path | Pay | Counter | Ends |
|---|---|---|---|
| **Pickup** | after, at the counter | *Start making it* → *Handed over — settle up* | *"The coffee was theirs before the money was yours."* |
| **Delivery** | before anyone rides out | *Start making it* → *Hand it to a rider* | rider enters the door code — *"You carried coffee, not money."* |
| **Gift code** | up front | *Release the code* | a code for **a coffee, not an amount** |

⭐ **A gift code can carry a CHAIN.** One person pays, another chooses who receives it — the
Re-Thank Foundation℠ in physical form. When the payer is anonymous the **name** is withheld and the **chain
is not**: the recipient is told someone asked the re-giver to pass it on, because thanking a person
you have not been told exists is routing, not thanks. ⛔ **Anonymity here is a gift of credit, not
privacy** — it exists so the re-giver is the one who appears generous. On redemption **both** are
told, and **both can be thanked, the unnamed payer included.** ⛔ Never report a code that has *not*
been redeemed.

⭐ **Redeeming a gift code deducts nothing.** The item joins the order at 0៛ and the line reads
**`gift`**, never `−4,000៛`. A code that reduced a bill by riel would be a **stored-value
instrument** — a prepaid monetary liability, and a launch blocker — and it would quietly lose value
every time she reprices. The recipient's link opens a page with the item, the code, a **copy
button** and a **QR** the counter can scan; ⚠️ the QR is a convenience only, and if its library
fails to load the code is still there in large type.

The owner also **runs the shop**: an owner-only tab bar opens *Shop* (price, prep minutes, sold-out
toggle, add an item) and *People* (staff, approving riders). Mark the pizza sold out and it says so
on the customer's menu; change the minutes and the customer's wait estimate moves.

## Reading the artboards

Open any `.dc.html` in a browser — each is a complete page.

⚠️ **`<x-dc>` is not a real element.** It wraps the body for the canvas runtime; a browser ignores
it and renders the contents. Strip it and the `<helmet>` wrapper to lift a screen into real code —
the styles inside `<helmet><style>` are ordinary CSS.

## What the screens are arguing

Design decisions here are load-bearing, not decorative:

- ⭐⭐ **THE ASK COMES AFTER THE GOODS.** A B-Tag is not a zero price: the item costs what it
  costs, and the thank is asked **once the coffee is in your hand and the bill is settled**. That
  ordering is the whole difference from every other flow, which asks while you are still waiting
  and the screen stands between you and what you came for. **Before the goods a tip is part of the
  price; after them nothing is owed and anything given is a gift.** ⛔ Never move it earlier, never
  pre-select an amount, never style declining as refusal.
- **Goods first, payment after** — the Cambodian order. Gift codes are the paid-up-front exception,
  because there is nobody standing there to hand it to.
- **Checking in is how you take your place in the line** — two queues, arrival order.
- **Guest checkout is the compliance architecture**, not a convenience. The customers are students.
- **The pickup label is public; the delivery code is secret.** Conflating them breaks the proof.
- **Sales and thanks are two figures, never one.**
- **The platform records; people settle.** No custody, no payroll, no cut of anything.
- **No reviews, no ratings, no scores** — on shops, on riders, on anyone. A rider queue offers
  *whose turn it is*, never *who is best*, and nothing compares a shop's wait estimate to what
  really happened.
- **Every refusal is printed on the surface where it would be violated** — see `Admin*.dc.html`,
  where most of the argument is about what the screen must never contain.

## Design system

`brand.333.eco` v1.3.0 governs: the role tokens, the type scale, `IBM Plex` and `Noto Sans Khmer`,
and the **B-Emblem™** — a heart rotated 45° into a bistable capital B, inline SVG with
`fill="currentColor"`, rotation baked into the path. The `.ceo` accent is a pinned green.

## The gift instrument — seven screens (added 2026-09-08, roadmap A76)

`Reminter` · `ReGift` · `GiftAnon` · `GiftClaim` · `Lapsed` on `<tag>.heartbank.ceo`;
`SettingsGiftPayout` on `counter.`; `AdminCalling` on `admin.`

**What they argue**, in the order they are walked:

- **The payer cannot use what they paid for.** The Re-minter issues; it never redeems.
- **Neither can the person who carries it.** `ReGift` has **no redeem control at all** — absent, not
  disabled. That single absence is the whole claim of the instrument, and it is one line of interface.
- **Only the person it is finally given to can use it**, and their claim carries no clock: *yours for
  as long as Home Coffee is open* — a fact about the shop, not a deadline.
- **Nothing counts down anywhere**, at any stage. The lapse is stated once, after the fact: *that one
  lapsed; here is a new one in its memory* — never *your gift flowed onward*.
- **Anonymous keeps the chain and drops the name** — the empty seat reads *someone*, never *unknown*.
- **The owner has two settings, not three**, and consenting to a Pool gift IS entering the rotation.
- **A gift from the Pool is drawn as indistinguishable from a neighbour's**, side by side, because
  that is the design.

⚠️ **No Khmer yet on these seven.** The rest of the customer-facing set carries it; these were drawn
in English rather than inventing translations nobody has read. Khmer for them is owed before anything
is shown to a customer.

⚠️ `HC-7K2M` is a legible placeholder. A bearer code needs real entropy and rate limiting in the same
commit that makes it redeemable.

## Gift codes in Treasury — fifteen screens (added 2026-10-05, roadmap A312)

The sixth page, `thank.heartbank.org · gift codes`: a gift code from a shop attached to a thank in
HeartBank® Treasury. Every `Treasury*.dc.html` file. **T1–T10** are Treasury screens, drawn in
**Treasury's own design** (Tailwind's default palette, white cards on grey, yellow actions, Noto Sans
Khmer) because that is the app they will be built in. **The gift itself** — the shop rows, the menu, the
code — is drawn **in the shop's design and theme**, because those pieces are the shop's components,
shared into Treasury. **S1–S2** are the two places it lands on `<tag>.heartbank.ceo`.

**What they argue:**

- **The gift is a thing, not an amount.** Everyone who can see the thank sees *what* and *where*
  (*Iced Americano · Home Coffee*), on a row of its own. **Only the person it is for sees the code.**
- **The price is the payer's alone.** It shows on their own screen before they press Send and in their
  own account history afterwards — never on the thank, never added to a tip, never beside a Kiitos.
- **Refusals are facts, said once.** Nothing is charged, nothing is sent, and the sentence names the
  shop or the account, never the person.
- **The banker's switch is a human check, not decoration.** A shop names its family itself, so the
  list shows who each shop is *paid to*. Off by default.
- **The thank that comes back carries no tip** — a tip to the person who paid for your coffee would
  pay them back for it. Words, video, and a donation to their Re-Thank Foundation℠ stay.
- **An anonymous giver is thanked through a fixed mask, `@******`**, and nothing on the gift ever says
  whether it was thanked.
- **When nothing qualifies, the door is simply absent** — never a line about why.

⚠️ **Dara, Sophea, Bopha and Vanna are invented, and so are `Mango & Me`, `Sovann Noodles`, `@srey`
and `@sovann`.** Home Coffee and her menu are hers. ⚠️ **The B-QRs are real** — drawn by the
`brand.333.eco` recipe and decoded before commit — and point at gift pages for placeholder codes.
⚠️ **No Khmer on these screens yet** beyond her shop's name, for the same reason as the seven above.

**The walkthrough, `treasury-gift-walkthrough.html`** (phase 3) — three people on one state: **Bopha** switches a shop
on, **Dara** thanks Sophea with a gift instead of a tip, **Sophea** opens the code and thanks Dara back. Also: a
refusal when the Personal Account is short, a gift *to give* passed on, several held gifts listed A to Z, and the
re-tip sheet sending once per person. The front door links it from the Treasury section (`WALK` in `build-index.py`).
⚠️ Every gift shows the same placeholder code and its real B-QR. ⚠️ The page is generated: its template, the item art
and the B-QR are spliced together by a script kept outside this repo, so **edit the HTML here** if you change it, and
run `node --check` on its `<script>` before every push.

## Rebuilding the canvas

The artboards seed into a copy of the Claude Design payload and publish as an Artifact:

```
node <skill>/seed-canvas.mjs --template <skill>/payload.template.html \
  --out heartbank-shops.html --title "HeartBank Shops" \
  --artboard Main.dc.html --artboard Find.dc.html ... \
  --canvas canvas.json
```

⚠️ **Verify div balance and attribute integrity across every artboard as part of any rebuild** — a
patch script that dies between building its replacement and writing it leaves a half-applied edit,
and div balance alone will not catch a splice that lands inside an attribute.

⚠️ **For any file with a `<script>`, also `node --check` the extracted script and then run it.**
Structural checks cannot see a syntax error; that shipped here once, and the page rendered perfectly
while doing nothing at all.

## The front page and the wall (2026-12-25)

They come from the template every demo site shares: `kit/` is a copy of `brand.333.eco/demo/`, never edited here. This site's own words, colors and groups are in `demo.json`. After any change: `node kit/shots.mjs`, then `python3 kit/check.py`. The drawings themselves are not touched by it: they are dated records.
