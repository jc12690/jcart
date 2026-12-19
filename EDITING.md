# Editing Jarredmcarter.com

Plain HTML, CSS, and JavaScript. **No React, no npm, no `node_modules`.**
The only "build" is one small Python script that stamps your content into `index.html`.

The rule to remember:

> **Never edit `index.html` by hand.** It gets overwritten.
> Edit `content/site.json`, then run the build.

```bash
python3 tools/build.py
```

---

## The 30-Second Version

| I want to… | Edit this | Then |
|---|---|---|
| Change any words on the page | `content/site.json` | run the build |
| Add a project or job | `content/site.json` → `entries` | run the build |
| Log a Hack The Box machine or module | `content/htb.json` | run the build |
| Add a photo | `python3 tools/dither.py <photo> <name>` | reference `<name>`, run the build |
| Change colors, spacing, fonts | `assets/css/site.css` | nothing — refresh |
| Add a font or weight | `tools/fonts.py` → `FAMILIES`, then `python3 tools/fonts.py` | refresh |
| Change how something behaves | `assets/js/site.js` | nothing — refresh |
| Update the link-preview picture | `python3 tools/share_cards.py` | run the build (Recipe 11) |
| Renew security.txt (once a year) | `.well-known/security.txt` → `Expires` | commit (Recipe 11) |
| Publish | `git add -A && git commit && git push` | GitHub Pages does the rest |

---

## Where Everything Lives

```
~/Websites/jcart/
├── index.html              ← GENERATED. Do not edit.
├── 404.html                ← the page for addresses that don't exist (Recipe 11)
├── favicon.svg / .ico      ← tab icons, plus apple-touch-icon.png (Recipe 11)
├── .well-known/security.txt ← how to report a security problem (Recipe 11)
├── _config.yml             ← publishes .well-known/, keeps repo docs off the site
├── sitemap.xml robots.txt  ← what search engines should find
├── content/
│   └── site.json           ← ★ every word, link, and image choice
├── assets/
│   ├── css/site.css        ← all styling
│   ├── js/site.js          ← all behaviour
│   ├── js/duo.js           ← every page: the iPhone Duo fixes (Design Notes)
│   ├── fonts/              ← every page's fonts, served from this site (tools/fonts.py)
│   ├── img/                ← .png = dithered, .jpg = colour (pairs!)
│   └── share.jpg           ← the homepage's link-preview picture
├── tools/
│   ├── build.py            ← content/site.json → index.html
│   ├── dither.py           ← photo → the .png/.jpg pair
│   ├── icons.py            ← the favicon and home-screen icon
│   ├── share_cards.py      ← the homepage and quickbio link-preview pictures
│   ├── fonts.py            ← copies the Google Fonts into assets/fonts/
│   └── modeling_media.py   ← photo or clip → the modeling page's web copies
├── media/                  ← your original photo library (untouched)
├── files/                  ← résumé + PDFs
├── legacy-index.html       ← the previous homepage, kept for reference
├── fitness/                ← the fitness site (edited by hand; see Recipe 7)
├── pilates/                ← jarredmcarter.com/pilates, forwards to fitness/
├── modeling/               ← the modeling page, linked only from quickbio (Recipe 10)
├── dot-quickbio/           ← the page the Dot card and band open; unlisted (Recipe 12)
└── experience/ projects/ quickbio/
                            ← redirect stubs, plus the link-in-bio page
```

### Why Images Come in Pairs

Every image is **two files with the same name**:

* `assets/img/bobst.png` — the 1-bit Atkinson dither. What you see first.
* `assets/img/bobst.jpg` — full colour, high-res. What it develops into.

In `site.json` you only ever write the shared name: `"image": "bobst"`.
The build finds both. If one is missing, the build **stops and tells you** — it
won't ship a broken image.

---

## Recipe 1: Change Some Words

Open `content/site.json`, find the text, change it, save, build.

```json
"resume": {
  "headline": "Secure systems that protect what matters.",
  "lede": "Penetration testing, vulnerability management, ... **translate it into risk language executives can act on**."
}
```

Four bits of formatting work inside any text:

* `**bold**` → **bold**
* `_italic_` → *italic*
* `` `code` `` → `code`, for commands, flags, and file names
* `[a link](https://...)` → a link (a full `https://` address, or one that starts with `/` or `#`)

Everything else is literal. You do **not** need to escape `&`, `<`, quotes, or
accented characters — the build handles that.

---

## Recipe 2: Add a Project

In `content/site.json`, find `"entries"` and copy an existing block. Order in
the file is the order on the page.

```json
{
  "slug": "my-new-project",
  "kind": "project",
  "title": "My New Project",
  "org": "Client or School",
  "when": "2026",
  "summary": "One or two sentences. This shows on the list AND at the top of the detail page.",
  "tags": ["Threat Intelligence", "Bot Detection"],
  "image": "my-new-project",
  "image_caption": "WHAT THE PICTURE SHOWS",
  "problem":  ["A paragraph.", "Another paragraph."],
  "included": ["A bullet.", "Another bullet."],
  "impact":   ["What changed because of the work."],
  "stack":    ["Python: what you used it for", "Burp Suite: what you used it for"],
  "link": "https://github.com/jc12690/thing",
  "link_label": "View project"
}
```

Field notes:

* **`slug`** — the URL. This becomes `jarredmcarter.com/#/my-new-project`.
  Lowercase, hyphens, no spaces. Once you share a link, don't change it.
* **`kind`** — `"project"` puts it under *Selected Work*; `"role"` puts it under
  *Experience* on the résumé.
* **`when`** — free text. Roles use things like `"Jun–Sep 2024 · Internship"`.
* **`image`** — optional. Leave it out and the detail page simply has no photo.
* **`link` / `link_label`** — optional, both or neither. External links open in
  a new tab automatically.
* **`image2` / `image2_caption`** — optional second photo (see
  `offensive-security` for an example).
* **`draft`** — optional. `"draft": true` keeps the entry off the site
  entirely: no row, no detail page, no palette entry. Preview it locally with
  `python3 tools/build.py --drafts`. The pre-commit hook always rebuilds
  without drafts, so a draft can't go live by accident. Delete the line (or set
  it to `false`) to publish.
* **`headings`** — optional. Renames the section headings on the detail page,
  for entries where "The Problem" or "Impact" doesn't fit:
  `"headings": {"problem": "Why", "included": "Approach"}`. The keys are
  `problem`, `included`, `impact`, `machines`, and `modules`.
* **`lab_log`** — optional. Points at a log file such as `content/htb.json`;
  see Recipe 9.

Prev/next navigation, the command palette, and the list row are all generated.
You don't touch them.

---

## Recipe 3: Add a Photo

```bash
python3 tools/dither.py media/whatever.jpg my-new-project
```

That writes both files into `assets/img/`. Then set
`"image": "my-new-project"` and build.

Useful flags:

```bash
# Crop First: Left,top,right,bottom as Fractions of the Original
python3 tools/dither.py media/photo.jpg headshot --crop 0.2,0.22,1,1

# Screenshots Want Less Contrast Than Photos
python3 tools/dither.py media/terminal.png term --contrast 1.05
```

**Tuning tip.** If the dither looks like mud, raise `--contrast`. If it looks
like a photocopy with no midtones, lower it. Photos usually land around `1.3`,
screenshots around `1.05`. Just re-run — it overwrites.

---

## Recipe 4: Publishing the IEEE / NASA / CNCF Work

The **Published work** section is built and wired, but it stays hidden until you
fill it in. In `content/site.json` under `"publications"` there are three
entries, each marked `"draft": true`. The build skips drafts and tells you:

```
NOTE: 3 publication(s) still marked "draft": true and were skipped
```

Fill in the real values and flip the flag:

```json
{
  "draft": false,
  "title": "The actual title of the paper",
  "venue": "IEEE Transactions on ...",
  "year": "2020",
  "role": "Co-author",
  "summary": "One or two sentences on what it argues or demonstrates.",
  "link": "https://doi.org/...",
  "link_label": "Read the paper"
}
```

The moment at least one entry is not a draft, the section appears, a
**Published** link is added to the menu bar, and the Pilates section renumbers
itself from 03 to 04. Delete any entry you don't need.

Notes on what I could and couldn't find in the repo:

* **IEEE** — `files/ieee-paper.pdf` is already here (431 KB, October 2020), so
  `"link": "/files/ieee-paper.pdf"` works today. The PDF carries no title or
  author metadata, so you'll need to supply the title, venue, and your role —
  plus an IEEE Xplore DOI if it has one, which is a stronger link than the PDF.
* **NASA** — nothing in the repo. The only trace is a commented-out experience
  row in your old homepage (`Propulsion Systems Analyst, 05/2021–09/2021`),
  which is a job rather than a publication. Send the title and link.
* **CNCF** — nothing at all in the repo. Send the title and link.

The `"_note"` field in each draft is a reminder to you; the build ignores it,
so delete it once you've filled the entry in.

**A free copy under a paper.** Each paper's card is one big link (usually to
the publisher), so a second link goes in its own fields and shows on a line
under the card:

```json
"pdf": "/files/ieee-paper.pdf",
"pdf_label": "Free PDF, author's version",
"pdf_note": "© 2020 IEEE. Personal use of this material is permitted; ..."
```

IEEE lets authors post their accepted manuscript (never IEEE's formatted
final version) on a personal site, as long as IEEE's copyright notice and the
DOI come with it. `files/ieee-paper.pdf` has the full notice and the DOI
stamped at the foot of its first page.

**Education, credentials, and the roles you want** live under `"resume"`:
`"education"` (with `"when"`, plus `"more"` for further degrees),
`"credentials"` (one line each, shown under Certifications & Honors), and
`"seeking"` (the line with the green dot under the headline). Leave any of
them out and its piece disappears.

**Extra sections on a project or job page.** Besides `problem`, `included`,
`impact`, and `stack`, an entry can carry `"sections"`: a list of blocks, each
with a `"heading"` and any of `"paragraphs"`, `"items"` (a bulleted list),
`"code"` (shown verbatim in a terminal box), and `"after"` (paragraphs below
the code). The Retrac Labs entry uses them for the codesign proof and Amparo's
threat model.

---

## Recipe 5: The Pilates Door on the Homepage

The **Pilates Instructor** card on the opening screen links to `fitness/`. It is
set in `content/site.json` under `roles`.

The **Learn More** button in the homepage's Pilates section still goes to your
SLT instructor page (`pilates.button_href`). Point it at `fitness/` if you would
rather it lead to your own site.

---

## Recipe 6: Analytics

The site uses **Cloudflare Web Analytics**. It sets no cookies and stores
nothing on the visitor's device, so there is **no consent banner** and nothing
for anyone to click. Cloudflare's own documentation is the basis for that:
it "does not use any client-side state, such as cookies or localStorage, to
collect usage metrics," and it does not fingerprint people by IP or User Agent.
No storage on the device means ePrivacy Art. 5(3) is never triggered.

Google Analytics was removed in September 2026. It needed a consent gate
precisely because it wrote a persistent `_ga` identifier, so swapping the tool
deleted the problem rather than managing it.

The token lives in `content/site.json`:

```json
"site": { "analytics_token": "baeb040b9418422b9a4543f89163988a" }
```

Change it there and rebuild. Five pages are not generated
(`quickbio/index.html`, `fitness/index.html`, `modeling/index.html`,
`dot-quickbio/index.html`, and `404.html`), so the same token is pasted into
each and has to be changed by hand.

Two deliberate details in the snippet:

* **It only runs on `jarredmcarter.com`.** Local development, previews, and
  forks never reach the real dashboard, so your own testing does not pollute
  the numbers.
* **It deletes leftover `_ga` cookies and the old `jc-consent` record** on every
  load, because returning visitors still carry them. That block can be deleted
  after the end of 2028, when those cookies would have expired on their own.

The token is public by design and visible in the page source. It identifies the
site; it is not a secret.

---

## Recipe 7: The Fitness Site

It lives in `fitness/`: `index.html`, `fitness.css`, `fitness.js`, `weekly.js`,
and `media/`. Unlike the homepage it is **not generated**. You edit these files
directly, and the two lists you touch every week are the only things in
`weekly.js`. Quickbio reads its playlists from the same file.

**Add this week's playlist.** Append to `JC_PLAYLISTS`, newest last, move
`latest: true` onto it, and delete it from last week's entry:

```js
{w:27, name:"SLT #27", url:"https://music.apple.com/us/playlist/...", latest:true},
```

The rail, the hero's Latest Playlist button, and quickbio all read from this list.
`fav: true` marks a clients' favorite. Skipped weeks show as gaps on the rail.

**Dates are automatic.** Week 15 was the week of Monday 07/13/26 and each number
after it is one week later, so the rail labels itself in MM/DD/YY. If a
playlist lands on a different week than its number says, give that entry its
own `date: "2026-07-20"`. The starting point is `JC_PLAYLIST_WEEK_ONE`, just
above the list.

**The player is automatic too.** Each week's Apple Music player is built from
its `url`, so there is no embed code to paste, and it follows the site's theme:
dark in dark mode, light in light mode. It loads as visitors scroll to it.
Apple's player sets its own cookie and analytics ID when it loads.

**Add a Mega Move Monday.** Append to `JC_MEGA_MOVES`, newest last:

```js
{ date: "2026-10-05", move: "Spider Kick", url: "https://www.instagram.com/reel/..." },
```

Placeholders date themselves with the coming Mondays and give way as entries
arrive, and one "Coming Monday" card always stays at the end. An entry with a
`move` and `date` but no `url` shows as a named teaser.

**Let visitors see you doing the move.** Add `clip` to the entry and the card
autoplays a short, silent loop of you, the way the modeling page does;
tapping it opens the full post on Instagram:

```js
{ date: "2026-10-05", move: "Spider Kick", url: "https://www.instagram.com/reel/...",
  clip: "media/mmm-2026-10-05.mp4" },
```

Keep your original export (a 4K ProRes `.mov` is fine) in
`media/fitness-media/`. Git ignores `.mov` files, because GitHub refuses any
file over 100 MB, and Chrome and Firefox can't play ProRes anyway. Make the
small copy the card plays from it, trimmed the way you want it to loop:

```bash
ffmpeg -i media/fitness-media/YOUR_EXPORT.mov -an -vf "scale=540:-2,format=yuv420p" -c:v libx264 -crf 28 -movflags +faststart fitness/media/mmm-2026-10-05.mp4
```

Then its poster, with the same name ending in `.jpg`. The card finds it on its
own, and it is what visitors see if their phone blocks autoplay (an iPhone in
Low Power Mode does):

```bash
ffmpeg -ss 0.5 -i media/fitness-media/YOUR_EXPORT.mov -frames:v 1 -vf "scale=540:-2" -q:v 4 fitness/media/mmm-2026-10-05.jpg
```

Point `clip` at the `.mp4` copy, never the original. A clip and its poster come
to well under half a megabyte, so a year of Mondays stays under 25 MB, well
inside what GitHub Pages allows. If you ever clear out old clips,
delete the entry's `clip` line too, and the card falls back to plain type.
For a still instead of a clip, use `img: "media/your-cover.jpg"`.

Every video on the page loads only as a visitor scrolls near it, plays only
while it is on screen, and none play for visitors who have asked their device
to reduce motion. The shelf's posters wait until the shelf is near too, so a
new clip each Monday doesn't make the page any slower to open. Apple's player
waits the same way, until Playlists is near.

The row links to Instagram instead of embedding posts, on purpose: an embedded
post loads Meta's tracking scripts, which would put a consent banner back on
the site.

**Swap in your own hero video.** Replace `media/hero.mp4` and
`media/hero-poster.jpg`, keeping the names. Convert it first: iPhone video is
HEVC, which Firefox cannot play and Chrome plays only on some hardware.

```bash
ffmpeg -i YOUR_CLIP.mov -an -t 6 -vf "scale=720:-2,format=yuv420p" -c:v libx264 -crf 27 -movflags +faststart fitness/media/hero.mp4
```

```bash
ffmpeg -ss 0.4 -i YOUR_CLIP.mov -frames:v 1 -vf "scale=720:-2" -q:v 4 fitness/media/hero-poster.jpg
```

That makes a silent six-second loop of roughly 1 MB. Aim for a strong
silhouette: the hero plays it through a coarse mosaic first, and shape reads
through the pixels better than detail does.

**Add a photo or clip to In Motion.** Every photo and clip on the page opens
large in the viewer when clicked: the hero monitor and each In Motion tile.
Visitors step through them with the arrows (or a swipe), and Esc closes it.
Each tile shows a small copy and opens a larger `-lg` file, so make both from
the original. These commands also turn phone photos upright and strip their
location data:

```bash
ffmpeg -i PHOTO.jpg -vf "scale='min(1200,iw)':'min(1200,ih)':force_original_aspect_ratio=decrease" -q:v 3 -map_metadata -1 fitness/media/NAME.jpg
```

```bash
ffmpeg -i PHOTO.jpg -vf "scale='min(2000,iw)':'min(2000,ih)':force_original_aspect_ratio=decrease" -q:v 3 -map_metadata -1 fitness/media/NAME-lg.jpg
```

Then copy a tile in the In Motion section of `fitness/index.html` and change
its `href` to the `-lg` file, its `data-size` to that file's width and height
(`sips -g pixelWidth -g pixelHeight fitness/media/NAME-lg.jpg` prints them),
and the image's `src`, `width`, `height`, `alt`, and caption. For a clip, the
tile plays a 540-wide copy and the viewer a 720-wide `-lg.mp4`, with
`data-lb="video"` and a `data-poster`; the Class tile shows the pattern. Give a
clip `preload="none"` and no `autoplay`: the page starts it when it's near, and
`autoplay` would make every visitor download it the moment the page opens. Tiles
are placed by class (`t1` through `t5` in `fitness.css`), so a sixth one needs
a spot there too.

Mega Move Monday is the first section after the hero, so the first scroll shows
you moving.

**Quickbio keeps itself in step.** `quickbio/` is the Instagram link page,
dressed to match. It loads `fitness/weekly.js` too, so Recent Playlists always
shows the four newest weeks (Latest goes wherever `latest: true` is) and
Clients' Favorites shows every `fav: true` week. There is nothing to edit
there. Its headshot is `fitness/media/headshot.jpg`. Quickbio is also the only
page that links to the modeling page (`modeling/`); keep it off the homepage
and the fitness site.

**Also shared with the homepage:** the cursors in `assets/img/cursors/`, the
`jc-theme` light/dark preference, and the Cloudflare analytics token, which is
pasted by hand into `fitness/index.html` (see Recipe 6).

`media/share.jpg` is the preview card that appears when the link is shared.
The old address, `fitness/fitness-index.html`, redirects here, and so does
`jarredmcarter.com/pilates` (the `pilates/` folder), the address people
naturally type or say out loud.

---

## Recipe 8: Preview Before You Publish

```bash
python3 -m http.server 8900
```

Then open <http://localhost:8900>. Ctrl-C to stop.

Open it this way rather than double-clicking `index.html` — some things
(hash links, fonts) behave differently over `file://`.

---

## Recipe 9: The Hack The Box Log

The **Offensive Security Lab Practice** entry (`hack-the-box` in
`content/site.json`) builds its page from `content/htb.json`. You never type a
count: the progress tiles, the machine and module lists, and the tools in
`stack.txt` are all worked out from the log at build time.

**The entry starts as a draft.** It stays off the site until you publish it.
Before you do:

1. Rewrite the copy in your own voice and keep only the tags you've earned.
2. Set `"link"` to your HTB profile URL and `"link_label"` to `"View HTB profile"`,
   so anyone can check the numbers.
3. Delete the `"draft": true` line and the `"_note"` line, then build.

To see it before it's live:

```bash
python3 tools/build.py --drafts
python3 -m http.server 8900
```

Then open <http://localhost:8900/#/hack-the-box>.

**Log a machine** when you own it. Add a block to `"machines"`:

```json
{
  "name": "MachineName",
  "os": "Linux",
  "difficulty": "Easy",
  "date": "2026-10-15",
  "owned": "root",
  "retired": true,
  "technique": "One line: how you got in and how you escalated",
  "tools": ["Nmap", "Burp Suite"],
  "writeup": "https://..."
}
```

* **`owned`**: `"user"` for the user flag only, `"root"` once you have root
  or SYSTEM. Only `"root"` counts toward *Machines rooted*. Upgrade the same
  block when you finish the box rather than adding a second one.
* **`retired`**: set it to `true` once Hack The Box retires the machine.
  Their rules forbid publishing solutions to active machines, so until a box
  is retired its `technique` and `writeup` stay off the page and the build
  prints a warning saying so. Name, OS, difficulty, and date still show.
* **`tools`**: optional. Every tool you list here shows up in `stack.txt`,
  most-used first. That keeps the stack honest: it's only what you've logged.
* **`technique`** and **`writeup`**: optional.

**Log a module** when it hits 100%. Add a block to `"modules"`:

```json
{ "name": "Module name exactly as HTB Academy shows it", "date": "2026-10-15" }
```

Order doesn't matter in either list; the page sorts newest first. Both
example blocks also live at the top of `content/htb.json` (the keys starting
with `_`, which the build ignores), so you can copy from there.

**If the build stops** with `LAB LOG PROBLEMS`, it names the block and the
field. Dates must look like `2026-10-04`, and `owned` must be `user` or `root`.
The log is checked even while the entry is a draft, so a typo shows up the
day you log the box, not the day you publish.

---

## Recipe 10: The Modeling Page

It lives in `modeling/`: `index.html`, `modeling.css`, `modeling.js`, and
`media/`. Like the fitness site it is **not generated**, and quickbio is the
only page that links to it; keep it off the homepage and the fitness site.

Every photo shows on the page as people scroll, in full color, with no hover
or click needed to see it. Clicking one opens it full size at once (no mosaic
here, unlike the fitness site), and the behind-the-scenes clips play on their
own, silently, while they're on screen.

**Add a photo or clip.** Put the original in `media/modeling-media/`, then
make the web copies from it:

```bash
python3 tools/modeling_media.py media/modeling-media/YOUR_PHOTO.jpg
```

That writes a 900-wide copy for the page and a 2000-pixel one for the viewer
into `modeling/media/`, turned upright and stripped of camera and location
data. A clip gets a silent 540-wide copy every browser plays, plus a poster.
The command prints a line like this:

```js
{ src: "media/YOUR_PHOTO.jpg", full: "media/YOUR_PHOTO-lg.jpg", w: 900, h: 1350 },
```

Paste it into the right collection's `items` in `JC_MODELING`, at the top of
`modeling/modeling.js`. The order there is the order on the page. A new brand
or collection follows the shape of the ones already in the list, with its
photographers under `photography`.

The originals in `media/modeling-media/` can be any size; only the copies are
loaded by visitors. The page's own preview card is `modeling/media/share.jpg`.

---

## Recipe 11: Icons, Link Previews, the 404 Page, and security.txt

These are the files that make the site look finished outside the page itself.
None of them change often.

### The Tab and Home-Screen Icons

`favicon.svg`, `favicon.ico`, and `apple-touch-icon.png` sit at the root, and
every page links them as `/favicon.svg` and so on, so the same three files
serve the homepage, fitness, quickbio, modeling, and the 404 page. They're the
hair mark from the top bar, in the site's green on its dark panel color, so
they read in a light tab bar and a dark one. The fitness site and quickbio
use their own set in `fitness/`, the same mark with the hair in the Pilates
blue. To change either, edit the colors or `SETS` at the top of
`tools/icons.py`, run the command below, and then bump the `?v=` number on
the icon links (in `tools/build.py`, `404.html`, `modeling/`, `fitness/`,
`quickbio/`, and `dot-quickbio/`). Browsers hold on to favicons, and a new number makes them fetch
the new one:

```bash
python3 tools/icons.py
```

A new page needs the same three `<link rel="icon">` lines its neighbors have.

### Link Previews

When someone pastes an address into iMessage, LinkedIn, or Slack, the preview
picture comes from that page's `og:image` tag:

| Page | Picture | Made by |
|---|---|---|
| Homepage | `assets/share.jpg` | `tools/share_cards.py home` |
| quickbio | `quickbio/share.jpg` | `tools/share_cards.py quickbio` |
| Fitness | `fitness/media/share.jpg` | by hand |
| Modeling | `modeling/media/share.jpg` | by hand |

The homepage card takes its words and photo from `content/site.json` (the
hero, the two roles, and the résumé photo), so after changing those:

```bash
python3 tools/share_cards.py home
python3 tools/build.py
```

The quickbio card's words are in `tools/share_cards.py`, since quickbio itself
is edited by hand. The script needs Google Chrome and an internet connection.
Apps cache previews for days or weeks; LinkedIn's Post Inspector
(linkedin.com/post-inspector) refreshes LinkedIn's right away.

`site.profiles` in `content/site.json` lists the accounts search engines
should tie to your name. Add or remove one there and rebuild.

### The 404 Page

`404.html` is a System 7 bomb alert. GitHub Pages shows it for any address
that doesn't exist, at that address, so everything in it links from the root
(`/assets/...`), never relative to the page. **Restart** goes home and
**Resume** goes to the résumé. It's edited by hand. The local preview server
doesn't use it for missing pages, so open `localhost:8900/404.html` directly.

### security.txt

`.well-known/security.txt` tells anyone who finds a security problem how to
reach you (it's the RFC 9116 standard, and security people check for it). It
has to carry an expiry date under a year out, and an expired one doesn't
count. **Once a year, move its `Expires` line ahead**, keeping it under a
year from that day. The build warns you on every commit starting 45 days
before it runs out.

GitHub Pages skips folders whose names start with a dot, so `_config.yml`
tells it to publish `.well-known/`. It also keeps this guide, the README,
`content/`, and `tools/` off the live site, since none of them is part of a
page. Don't delete that file.

`sitemap.xml` lists the pages worth finding in search (the homepage, the
fitness site, and quickbio), and `robots.txt` points crawlers to it. The
modeling page is left out of the sitemap on purpose.

---

## Publishing

```bash
git add -A
git commit -m "Describe what changed"
git push
```

GitHub Pages rebuilds in a minute or two. `CNAME` points the repo at
`jarredmcarter.com` — don't delete that file.

⚠️ **Your SSH private key (`jc12690`) lives in this folder** and is listed in
`.gitignore` so it never gets committed. Don't remove those lines.

---

## Design Notes (for When You Tweak CSS)

Everything is driven by variables at the top of `assets/css/site.css`:

```css
--sec:  #83fa40;   /* security green — CRT phosphor */
--slt:  #00a7d3;   /* SLT's real brand teal */
--ink:  #f4f4f2;   /* text */
--void: #080809;   /* background */
```

Change `--sec` in one place and every eyebrow, pill, hover, button, and metric
across the whole site follows. Each section sets `--accent` to one of these,
which is how the Pilates section goes teal without any duplicated rules.

The site has **a dark and a light mode, and follows the device** (since December
2026; it used to be dark unless you picked light). Dark is what a CRT is; light
is what a System 7 desktop and a MacPaint canvas actually were, so both are
honest to the homage.

Light mode lives in the `:root[data-theme="light"]` block directly under the dark
tokens. A small inline script at the top of every page's `<head>` (emitted by
`tools/build.py` for the homepage, pasted by hand on the others, so keep them
identical) decides before the page paints, so there is no flash of the wrong
theme:

* If the visitor picked a theme with the THEME switch, that pick, saved in
  `localStorage` under `jc-theme`.
* Otherwise the device's setting (`prefers-color-scheme`), and the page follows
  it live: a phone that goes dark at sunset takes the site with it.
* Picking the theme the device already uses deletes the saved pick, so the site
  goes back to following the device.
* Without JavaScript, or on a browser with no light or dark setting, it's dark.

Each page's THEME switch calls `jcTheme.toggle()` and redraws itself on the
`jc-theme` event, which also fires when the device switches.

Three things to know if you edit colours:

* **Never hardcode a colour.** Add a token to `:root`, give it a light value in
  the light block, and use `var(--your-token)`. A raw hex will look correct in
  dark and wrong in light.
* **`--accent` vs `--accent-ink`.** `--accent` is the neon itself and is for
  FILLS (the buttons keep their phosphor green on both themes, which is why the
  button label stays near-black). `--accent-ink` is the text/border-safe version,
  which darkens on paper so it can clear AA. Use `--accent-ink` for anything you
  read; use `--accent` only for something you fill.
* **A section that repoints `--accent` must repoint `--accent-ink` too**, the way
  `.pilates` does. Custom properties resolve where they are *defined*, so
  overriding `--accent` alone does not reach `--accent-ink`.

Two surfaces stay dark in both themes on purpose: the image **lightbox** (a
developed photograph needs a dark surround, and the dither-to-colour animation
reads on nothing else) and the **plate captions**. Photo plates get a hard black
frame and an offset shadow in light mode, which also stops the near-white
screenshots dissolving into the paper.

### Phones and the iPhone Duo

The narrowest screens to check are 360px (many Android phones), 375px (the
smallest iPhones), and 382px (the iPhone Duo folded; 594px when it's folded and
turned sideways). Checked on the iOS 27.1 simulator on November 6, 2026:

* **Nothing may be wider than the screen.** One line that's too wide lets
  Safari slide the whole page sideways. Long strings with no spaces, like a DOI
  or a URL, need `overflow-wrap:anywhere`, the way `.linknote` has it.
* **The homepage's menu bar** shows every link only from 641px up. At 640px and
  below it drops Connect; at 540px and below, Published and the ⌘K key; and
  below 380px, the clock. Before that, THEME ran off the right edge of every
  phone. If you add a link to the bar, give it `class="hide-xs"` or check that
  the bar still fits at 382px.
* **The Duo's side toolbar takes its color from the page.** Folded, Safari puts
  its controls in a rail down the right side of the screen and colors that rail
  (and the strip under the address bar) from a fixed layer touching the
  screen's edge, or else the page background. It also remembers each page's
  color between visits. Two things keep it matching:
  * A fixed, solid layer in the page's ground color, `.backdrop`, first thing
    in `<body>`. Without it, quickbio and the Dot page came back after a theme
    switch with a dark rail beside a light page. The homepage, the Dot page,
    404, quickbio, and the Pilates site have one (the rule for the first three
    is in `site.css`). Give any new page one too.
  * `duo.js` (below) briefly hides the scanlines and vignette (`.crt` and
    `.vig`) after a theme switch. With them on top, Safari didn't notice the
    switch at all: tap THEME on the homepage and the page went light beside a
    dark rail.
* **The top strip belongs to iOS.** Folded, a tap in the top 17px or so of the
  screen (21px sideways) scrolls the page to the top instead of pressing what's
  there. On the folded Duo, `duo.js` sets `--duo-top` to 20px (it's 0
  everywhere else), and every top bar adds that much room above its buttons:
  `site.css` adds it to `.menubar` and the pages under it, and quickbio, the
  Pilates site, and the modeling page fold it into `--top-inset`. Anything new
  that's fixed to the top of the screen should add `var(--duo-top,0px)` too.
* **`assets/js/duo.js`** sets `--duo-top`, does the overlay trick above, and
  undoes a Safari bug: turn the folded Duo sideways and the rail moves to the
  left, leaving the page slid 84px sideways with its left edge cut off. Every
  page loads it in `<head>`, right after the theme script, so a new page should
  too. Its comments say which part to delete once Safari fixes each bug.
* **One thing a page can't change.** Nothing can show under the rail: Safari
  gives the page only the space beside it, even with `viewport-fit=cover`, and
  WebKit says it is still researching that.

---

## Recipe 12: The Dot Card Page

`dot-quickbio/` is the page your Dot card and band open: your phone number,
LinkedIn, this site, Retrac Labs, and the résumé. Program the card with:

```
https://jarredmcarter.com/dot-quickbio/
```

It is **unlisted**. Nothing on the site links to it, the sitemap leaves it out,
and `<meta name="robots" content="noindex">` asks search engines to skip it.
Keep it that way, and don't list it in `robots.txt` either: that file is public,
so it would point straight at the page.

Like quickbio, it's edited by hand (`index.html`, `dot.css`, `dot.js`). It loads
the homepage's own stylesheet, `/assets/css/site.css`, so it follows any change
to the homepage's colors, type, and buttons; `dot.css` only adds the narrow
column, the phone block, and the résumé window. Before giving something a new
class there, check that `site.css` doesn't already use the name, because the
homepage's styles would land on it too (`.role` did, while this page was built).

**The phone number** is in `index.html` as three parts on `#phoneNum`
(`data-a`, `data-b`, and `data-c`), and `dot.js` joins them into the number on
screen, the Call and Text links, and the contact card below. That keeps it out
of the page source, and out of this public repo, as one string a scraper could
match. To change it, change the three parts.

**Save Contact**, above the number, hands people a contact card (a vCard) that
`dot.js` builds as the page loads: your number, your NYU email, the links and
their names from Elsewhere and the résumé window, the "Open to..." line as the note, and the
color headshot (`dot-headshot.jpg`) as the photo. Your name, title ("Security
Engineer · Founder"), company, email, and city are in `CARD` in `dot.js`; the
email is in two parts there, the way `content/site.json` keeps it for the
homepage. On an iPhone,
tapping it opens the card with Create New Contact, which fills in iOS's New
Contact form; on Android it downloads `Jarred Carter.vcf`, which opens in
Contacts. There is deliberately no `.vcf` file in the repo, because it would
hold the number as one string.

**The photo** is the pair `assets/img/dot-headshot.png` and `dot-headshot.jpg`,
made at the size the page shows it, 168 pixels square, so each dot is one pixel:

```bash
python3 tools/dither.py YOUR_PHOTO.jpg dot-headshot --crop L,T,R,B --dither-width 168 --color-width 504
```

Crop to a square around your face. `--crop` takes fractions of the original (0
to 1), so on a portrait photo the left-to-right span has to be wider than the
top-to-bottom span for the result to come out square; the command should print
`(168, 168)`. The page shows the 1-bit version first and develops it into color
once the hello has written itself.

**The résumé** link opens `/files/jarred-carter-resume.pdf`, the same file the
homepage links, so replacing that file updates both. The window's
"128K · 2 pages" line is typed into `index.html`; change it if the size or page
count does.

---

## If Something Breaks

**The build refuses to run and lists missing images.** That's on purpose — a
name in `site.json` has no matching pair in `assets/img/`. Either run
`dither.py` for it or fix the spelling.

**A change didn't appear.** You almost certainly edited `index.html` instead of
`content/site.json`, or forgot to run the build. Re-run it — your edit to
`index.html` is already gone, so redo it in `site.json`.

**`json.decoder.JSONDecodeError`.** A typo in `site.json` — usually a missing
comma between blocks, or a trailing comma after the last one. The error message
gives a line number. Paste the file into <https://jsonlint.com> if you get stuck.

**The playlists or Mega Moves vanished after an edit.** A typo in
`fitness/weekly.js`, almost always a missing comma between entries or a
missing quote. The same typo empties quickbio's playlists, since it reads the
same file. Preview the page (Recipe 8) with the browser's console open and it
names the line.

**Everything looks unstyled.** You opened `index.html` from the file system
instead of through `python3 -m http.server`.
