---
name: Cureocity Fitness Hub
description: Kochi's assessment-first fitness hub. A Kochi night outside, a measured white room inside.
colors:
  night: "#0E0E10"
  night-2: "#18181B"
  paper: "#FFFFFF"
  stone: "#F4F4F3"
  stone-2: "#EAEAE8"
  ink: "#141416"
  ink-2: "#2B2B30"
  grey: "#5E5E66"
  grey-2: "#8B8B93"
  line: "rgba(20, 20, 22, .10)"
  line-2: "rgba(20, 20, 22, .18)"
  line-d: "rgba(255, 255, 255, .14)"
  on-d: "rgba(255, 255, 255, .92)"
  on-d-2: "rgba(255, 255, 255, .66)"
  rose: "#E0505A"
  rose-fill: "#C7414C"
  rose-ink: "#B9333F"
  rose-soft: "#FCEBEC"
typography:
  display:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "clamp(46px, 6.6vw, 96px)"
    fontWeight: 500
    lineHeight: 0.98
    letterSpacing: "-0.038em"
  headline:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "clamp(34px, 4.4vw, 62px)"
    fontWeight: 500
    lineHeight: 1.02
    letterSpacing: "-0.034em"
  title:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "clamp(24px, 2.2vw, 30px)"
    fontWeight: 500
    lineHeight: 1.12
    letterSpacing: "-0.024em"
  title-sm:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "20px"
    fontWeight: 500
    lineHeight: 1.2
    letterSpacing: "-0.016em"
  reading:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "26px"
    fontWeight: 500
    lineHeight: 1
    letterSpacing: "-0.02em"
    fontFeature: "tnum"
  lead:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "clamp(18px, 1.45vw, 21px)"
    fontWeight: 400
    lineHeight: 1.5
  body:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.6
  small:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: "0.005em"
rounded:
  field: "12px"
  tile: "16px"
  panel: "18px"
  plate: "20px"
  stage: "24px"
  pill: "999px"
spacing:
  xs: "8px"
  sm: "12px"
  md: "16px"
  grid: "20px"
  lg: "28px"
  xl: "48px"
  gutter: "clamp(20px, 5vw, 64px)"
  section: "clamp(88px, 10vw, 152px)"
components:
  button-ink:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    rounded: "{rounded.pill}"
    padding: "0 24px"
    height: "52px"
  button-ink-hover:
    backgroundColor: "#34343A"
  button-white:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0 24px"
    height: "52px"
  button-line:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0 24px"
    height: "52px"
  button-sm:
    rounded: "{rounded.pill}"
    padding: "0 18px"
    height: "40px"
  tag:
    backgroundColor: "{colors.stone}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.pill}"
    padding: "0 12px"
    height: "28px"
  tag-rose:
    backgroundColor: "{colors.rose-soft}"
    textColor: "{colors.rose-ink}"
    rounded: "{rounded.pill}"
    padding: "0 12px"
    height: "28px"
  chip:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.pill}"
    padding: "9px 14px"
  card-price:
    backgroundColor: "#FCFCFC"
    textColor: "{colors.ink}"
    rounded: "28px"
    padding: "clamp(24px, 2.2vw, 32px)"
  card-price-highlight:
    backgroundColor: "#FCFCFC, with a soft blue, amber and rose glow behind its top half"
    textColor: "{colors.ink}"
    rounded: "28px"
    padding: "clamp(24px, 2.2vw, 32px)"
  billing-switch:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.grey}"
    rounded: "{rounded.pill}"
    height: "48px"
  team-pill:
    backgroundColor: "rgba(255, 255, 255, .14) glass over the photo"
    textColor: "{colors.paper}"
    rounded: "{rounded.pill}"
    height: "36px"
  input:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.field}"
    padding: "0 16px"
    height: "52px"
  report-card:
    backgroundColor: "rgba(22, 22, 25, .46)"
    textColor: "{colors.paper}"
    rounded: "{rounded.panel}"
    padding: "18px 18px 8px"
  compare-card:
    backgroundColor: "rgba(255, 255, 255, .86)"
    textColor: "{colors.ink}"
    rounded: "1.2em (16px at a 1227px box)"
    padding: ".95em 1.1em"
  compare-popup:
    backgroundColor: "rgba(255, 255, 255, .78)"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0 1.05em 0 .55em"
    height: "2.6em"
  doctor-glass-card:
    backgroundColor: "white glass over the photo, rgba(255, 255, 255, .28) fading to .1, 22px blur"
    textColor: "{colors.paper}, the highlighted words #FFC6CC"
    rounded: "4.6cqw (about 25px at a 552px photo)"
    padding: "4.6cqw"
  pill-on-film:
    backgroundColor: "rgba(14, 14, 16, .3)"
    textColor: "{colors.paper}"
    rounded: "{rounded.pill}"
    padding: "0 14px 0 12px"
    height: "36px"
  rating-badge:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0 16px 0 14px"
    height: "44px"
  segment-selected:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0 18px"
    height: "42px"
  story-card:
    backgroundColor: "{colors.night-2}"
    textColor: "{colors.paper}"
    rounded: "{rounded.plate}"
    width: "clamp(224px, 21vw, 292px)"
  film-stage:
    backgroundColor: "{colors.night}"
    rounded: "{rounded.stage}"
    width: "min(100%, 440px, calc(84svh * 9 / 16))"
---

# Design System: Cureocity Fitness Hub

## Overview

**Creative North Star: "The Measured Room at Night"**

The site is a Kochi night outside and a measured white room inside. Real footage and photographs of the hub open and close each page (on Home, a muted film of the floor that shrinks into one card in the centre), and between them the content sits on paper-white and pale stone grounds, ruled by 1px hairlines like a lab report. Every interaction acts out the assessment. The visitor sees what the hub measures before they read about it: the film folding into one card between the hub's paragraph and its logo, a baseline story where the member stands in the middle while small cards collect, a scan and a glow pass over them and they shrink into one plan, the hub floor by floor, the team named on a photo of them watching a member run, the hub drawn in white clay in a model of its street, a real Fitness Assessment played chapter by chapter, and one box that sets a regular gym, in black and white, beside a Cureocity member and lets the visitor drag between them.

The tone is calm, clinical-quality and photo-led, after the Biograph mood the user pinned, but the structure belongs to Cureocity. Density is low and the rhythm is generous: sections breathe at up to 152px, display type is large and set tight, and body copy stays in plain grey at a readable measure. Colour comes almost entirely from the photographs. The interface itself is ink, white and stone, with one rose accent.

The build refuses the category default: a dark hero of a sweaty lifter over a stats band, and rows of same-size icon cards for "features".

**Key Characteristics:**
- Night film and photo bands (hero film, member stories, the floors, final call) alternate with white content sections. No section sits on grey (the user, 8 Dec, twelfth pass: "no grey as a background"); two white sections that meet share one gap (`.sec:not(.night) + .sec:not(.night)` drops the second one's top padding).
- One accent, Cureocity rose. It marks readings and the honesty layer ("Sample", "To confirm"), and nothing decorative.
- Manrope 500 display, tightly tracked. Inter body. Tabular numerals for every number a visitor might compare.
- 20px-radius photo plates, pill buttons, and hairline rules instead of boxes.
- Signature interactions (7 Dec night, the user's drawings): the film that shrinks into one card between the hub's paragraph and its logo, the baseline story (three cards collect, an AI pill connects, one list prioritises, the member shrinks into Your plan), and the floors rising one over another. (The team ring after skydive.com gave way to the user's team photo on 8 Dec.) Secondary: member-story rail and player, the hub in numbers, the team photo's glass cards tilting toward the pointer, the near-you map (the town rises round the hub, drawn in clay), the chaptered assessment film, the regular-gym compare box, the progress chart toggle, booking and join sheets, the Monthly / Yearly pricing switch, and the plan finder. (The measure section was removed at the user's request on 7 Dec, and the Health Blueprint body section on 7 Dec night.)
- Every photo and film is Cureocity's own: real hub footage, footage stills, member-video posters. The only generated images are Cureocity's own brand creatives.

## Colors

A near-black and near-white world with warm photographs doing the colour work, and one rose kept for measurement.

### Primary
- **Cureocity Rose** (rose): the measured-thing colour. It appears on the Google rating stars (a reading of 25 reviews) beside the member stories, the live dot on the film card, the rating icon in the footer, the map pin, the end point of progress charts, the compare box cards' check and team icons, the plan-finder meter, the 24px tick above each metric in "What we track", the assessment film's chapter progress and now-playing dot, the glow at the edge of the highlighted price card, the hub's dot and ripple on the near-you map, and the focus ring. It never carries text. In the baseline rose-fill carries the white Now tags and rose ink the plan's team icons and the list's target icon; the scan is white light and the glow a rose, peach and lilac band. A cool blue (#9CC4FF lines, a #0A2463 to #5D95F5 field) is kept to the Orb card.
- **Rose Fill** (rose-fill): rose as a surface under white text (4.9:1). It is used for the baseline's Now tags and text selection.
- **Rose Ink** (rose-ink): rose as text on light grounds. It is used for "To confirm" notes, field error messages and borders, comparison-table "to confirm" cells, and the time of the playing assessment chapter.
- **Rose Mist** (rose-soft): the pale ground behind rose-ink tags and "To confirm" notes on light sections. On night grounds the note becomes rose at 16% with #FFB9BE text.

### Neutral
- **Kochi Night** (night): hero film, member stories, photo bands, the final call, the footer, the mobile menu, the team photo's box and the highlighted path or assessment card. Night-2 sits behind plates, story cards and floor films while their media loads.
- **Paper** (paper): the default page and card ground.
- **Stone** (stone): no longer a section ground (twelfth pass, 8 Dec: the `.stone` class, Home's hero, the member wall and table heads are white). It stays only in small fills: tags, the baseline plan rows, the contact sheet rows, the light term switch. Stone-2 is for quiet fills.
- **Ink** (ink): text, primary buttons, selected states (chosen option, active tab, open FAQ marker) and the ink switch thumb. Ink-2 is for chips, labels and list text that sits one step quieter.
- **Report Grey** (grey): body copy, leads, meta lines and captions on light grounds. It reads 6.4:1 on paper.
- **Soft Grey** (grey-2): icons and arrows only. At 3.4:1 it is not a text colour.
- **Hairlines** (line, line-2, line-d): 10% ink for rules and card outlines, 18% ink for button and field strokes, and 14% white for rules on night.
- **On-night text** (on-d, on-d-2): 92% white for primary text and 66% white for secondary text on night grounds.

### Named Rules
**The Measured Rose Rule.** Rose appears only where something is measured (readings, ratings, assessment progress) or where the site is being honest about what isn't confirmed yet (Sample, To confirm). It is never a button colour, a link colour, a background wash or an ornament.

**The Three Roses Rule.** Use rose for marks, rose-fill wherever white text sits on rose, and rose-ink for rose text on light grounds. Never put white text on rose (#E0505A), and never use rose itself as text.

## Typography

**Display Font:** Manrope (with system-ui, sans-serif), weights 500 and 600 self-hosted
**Body Font:** Inter (with system-ui, sans-serif), weights 400, 500 and 600 self-hosted

**Character:** Manrope at 500, tracked tight, gives the headlines a calm, engineered presence without shouting. Inter carries everything practical. Both faces are pinned by the brand across Cureocity's Orb material, so they are not open for substitution.

### Hierarchy
- **Hero line** (Manrope 700, clamp 34–84px at 3.27vw, 0.95, -0.045em, all caps): Home's hero only, "Know your body. / Then train it." on two lines, white, both lines on the logo's 7.4vw margin (the user's third drawing, 7 Dec night); 5.4vw (max 64px) below 1100px and 8.2vw on phones. The baseline's heads are Manrope 500 in sentence case (38–58px for its heading, 30–44px for each phase).
- **Display** (500, clamp 46–96px, 0.98, -0.038em): one per page, in the final call and inner-page heroes, balanced and capped near 11–16ch.
- **Headline** (500, clamp 34–62px, 1.02, -0.034em): section heads.
- **Title** (500, clamp 24–30px, 1.12, -0.024em): card and sub-section heads. **Title-sm** (500, 20px) is for smaller card heads.
- **Reading** (Manrope 500, 22–64px, tabular): every number a visitor reads as a measurement or price, including report values, chart totals and the hub in numbers (plan prices are set at 600, see below). Units drop to Inter 500 at about half size in grey.
- **Lead** (Inter 400, clamp 18–21px, 1.5, max 60ch): the one paragraph under a headline.
- **Body** (Inter 400, 17px, 1.6, max 62ch): running copy in grey.
- **Small / Label** (Inter 400–500, 13–14px): meta lines, captions, field labels and tags. Labels are sentence case with no uppercase tracking.

### Named Rules
**The Tabular Reading Rule.** Every reading, price, step number and term button sets `font-variant-numeric: tabular-nums`, so numbers align and hold still when they change.

**The Single Weight Rule.** Display type is Manrope 500 at every size. Emphasis comes from size and tracking, not from bolder weights. The exceptions, each at the user's ask: "Your best starts here" (600 and 700, to their own design), the regular-gym heading (SemiBold, 600) and the price cards (names and prices at 600, after their reference).

## Layout

Content keeps the header's margins (the user, 7 Dec night): every section's left edge is the logo's and its right edge the Get in touch pill's (7.4vw, 20–180px; 20px on phones), with no fixed-width column. Sections use a fluid vertical rhythm (clamp 88–152px), or 56–88px for tight ones. Section heads are either centred or split into two columns, with the headline on the left and the lead aligned to its baseline on the right. Content grids use 20px gaps. Two-column compositions are deliberately unequal (7/5, 5/7, 6/5), with photo plates opposite text. Lists of facts, steps and FAQs are ruled rows separated by hairlines rather than boxes.

Breakpoints observed: 1100px (the centred hero drops to the bottom left, above the facts, which move left; the film card drops to 48svh, the text beside it to 18px and the logo to 180–240px; the baseline stops pinning and stacks, centred and complete), 1080px (the glass capsule gives way to the burger, and the bar frosts off the film), 960/900/860px (grids fall to one column and the highlighted card moves first; role columns go two-up at 960px; the assessment film stacks head, stage, chapters at 900px; below 761px the baseline's plan card puts its photo on top and the number tiles go two-up, and "Your best starts here" stacks at 860px; the floors pin at 900px and up on screens at least 600px tall, and the team ring at 1100px and up on screens at least 620px tall; below 900px the near-you map keeps a 900px model and scrolls sideways, starting on the hub), 760px (the film-card stage stops pinning and its paragraph and logo stack, and the mobile action bar appears), 640px (rail arrows hide, story cards widen to 68vw) and 560px (hero pills go full width; the facts go one over two).

Horizontal media lives in an edge-bleed rail: the story rail scroll-snaps with inline padding that aligns the first card to the header's margin, hides its scrollbar, and runs past the viewport edge. Rails take native swipe on touch and drag-to-scroll with a mouse; a drag suspends snapping and swallows the click that ends it.

The header is fixed and has no bar behind it (after the Orb site, 7 Dec): 72px, growing to 96px on wide screens (4.6vw). Each part takes the tone of what is under it: the capsule reads the middle, the logo and the right pill read their own spot, so a dark card under the logo turns it white. Below 1080px the bar frosts (white 90% or night 86%, blur 14px) once you leave the film. On phones a pill action bar holding "Book your first session" and WhatsApp slides up from the bottom.

## Elevation & Depth

The system is flat by default. Depth comes from tonal layering (paper, stone, night), 1px ring outlines (`0 0 0 1px` hairline) and the photographs themselves. Shadows are long, soft and pulled upward with negative spread, so they read as lift rather than outline. They appear only on hover, on floating UI over photos, and on overlays. Frosted glass (backdrop blur) is reserved for UI that floats over a photograph.

### Shadow Vocabulary
- **Ring** (`box-shadow: 0 0 0 1px rgba(20,20,22,.10)`): the resting outline of every paper card. It replaces borders.
- **Hover lift** (`0 0 0 1px rgba(20,20,22,.18), 0 26px 50px -30px rgba(14,14,16,.35)` plus a -3px translate): "ways in" cards on hover.
- **Floating card** (`0 30px 60px -30px rgba(0,0,0,.7)`): the frosted Fitness Report card over a photo.
- **Menu** (`0 24px 60px -20px rgba(14,14,16,.35), 0 0 0 1px line`): the programmes dropdown.
- **Popover** (`0 20px 40px -16px rgba(0,0,0,.5)`): toast, map pin, mobile action bar and the assessment Play pill (a lighter `0 10px 24px -12px`).
- **Form card** (`0 0 0 1px line, 0 30px 60px -40px rgba(14,14,16,.4)`): inline forms.

Photo captions that sit inside the frame use a bottom gradient (night at 86–90% fading to clear by about half height) rather than a panel: story cards, the stacked floors and the hero film all darken from the bottom edge.

### Named Rules
**The Glass Over Photos Rule.** Backdrop blur is used only when UI floats over a photograph or film (the report card, story duration pills, the assessment now-playing chip, the building caption, the action bar). It never appears on flat content grounds.

## Shapes

Corners are soft and consistent. Photo plates and cards are 20px; the film card 18–26px (1.4vw); the "Your best starts here" cards 20px (scaled with the group below 972px); the baseline's glass cards 18px, its list 22px and the plan card 30px; the doctors' photo 20–32px (2vw) (the team photo is full screen, square), the regular-gym compare box 16–24px (1vw), its cards 1.2em and its pop-ups full pills, the doctors' glass cards 4.6cqw; the price cards 28px; the number tiles 22px. Space and video stages (including the 9:16 assessment film) are 24px, story cards, the building photo and the story player are 20px, team and zone portraits are 16px, report cards and the dropdown are 18px, and form fields are 12px. Every button, tag, chip, switch, tab and term toggle is a full pill (999px). Round icon buttons (burger, go, FAQ plus, rail prev/next) are perfect circles with a hairline stroke. Portrait media is fixed at 9:16, for member stories and the assessment film. Rules are 1px, or 1.5px where a line carries progress (step bars); playback progress (assessment chapters) is 2px. Dashed 1.5px outlines mean "not real yet": "to confirm" chips.

## Components

### Buttons
Quiet, solid pills.
- **Shape:** full pill (999px), 52px tall with 24px side padding. The small size is 40px with 18px padding.
- **Primary:** ink with white Inter 500 at 15.5px on light grounds, and white with ink text on night grounds and photos.
- **Hover / Focus:** ink lightens to #34343A and white dims to #E9E9E7. Trailing arrows slide 3px. Press scales to 0.98. Focus is a 2px rose outline offset 3px.
- **Hero pills** (Home hero only, drawn by the user): full pills 44–60px tall (2.75vw), Manrope 500 at 15–20px (0.95vw), no arrow. A white one, "Book your first session", and a black one with a 16% white hairline, "Watch hub tour" (back to white and black after a glass try, at the user's ask, 7 Dec night), which opens the film full size with controls in the player dialog. Full width and 52px on phones.
- **Call-to-action words:** the booking button reads "Book your first session" everywhere (header, hero, menus, action bar, final calls). The ₹500 price lives in the booking sheet's intro, the membership page and the FAQ, never on the button.
- **Ghost:** transparent with an 18% ink hairline (white at 34% on night) that firms to full ink or white on hover.
- **Text link:** Inter 500 with a 1px currentColor underline set as a bottom border. The quiet variant uses a hairline underline.

### Chips and tags
- **Tag:** a 28px stone pill in Inter 500 at 12.5px. It is white at 10% on night. The rose variant (rose-soft ground with rose-ink text) is only for Sample and To confirm.
- **Chip list:** pills with a hairline outline on paper. A dashed outline marks a "to confirm" item.
- **Header pill:** the header's "Get in touch" is solid (the user, 7 Dec night: the outlined one didn't sit well): white with ink text over dark, ink with white text over light, greying a step on hover. The capsule's height, Inter 500 at the nav size, a chat icon plus the words. It opens the Get in touch sheet: WhatsApp, call and visit rows on stone, the hours, then "Book your first session". Below 1080px the burger beside it is a 44px circle of the capsule's glass. The story player's 44px Close pill keeps an outline. There is no pause control on the hero film any more (the user asked for none); reduced motion keeps it on its poster.
- **Media chip:** a 32px frosted pill (night at 55–58%, blur 10px) in Inter 500 at 13px, pinned to a media corner: story duration, the assessment's now-playing chapter (with a 7px rose dot) and the building caption.
- **Rating badge:** a 44px hairline pill holding five rose stars, the score in Manrope 500 at 18px tabular, "on Google · N reviews" and a trailing arrow. On film or night the hairline turns 14% white and text white.
- **Role pill:** a 34px hairline pill on paper with the role in Inter 500 at 13.5px (Trainer, Dietitian, Doctor, Health coach, Orb). It replaces avatars in the 90-day crew.

### Cards / Containers
- **Corner Style:** 20px.
- **Background:** paper with a ring outline, stone for charts, or night for the one highlighted card in a set (the path or assessment we recommend). Price cards are near-white on stone, the highlighted one marked by a soft glow and an ink button instead of night.
- **Shadow Strategy:** ring at rest and hover lift only on linked cards (see Elevation).
- **Internal Padding:** 26–40px, fluid.

### Inputs / Fields
- **Style:** 52px tall, 12px radius, an 18% ink hairline on white, and Inter 400 at 16px. Labels sit above in Inter 500 at 14px, ink-2.
- **Focus:** the border turns ink and gains a soft 4px ink halo at 8%.
- **Error:** a rose-ink border, a 4px rose-ink halo at 10% and a 13px rose-ink message below.
- **Options:** radio pills, 42px tall, that fill with ink when chosen.

### Footer
Night, with a hairline-topped social row: Instagram (@cureocityfitness, @cureocity.in) and the Google rating, each an 18px icon plus its visible handle or label in white at 14.5px. Icons are 66% white; the rating star is rose.

### Navigation
The header shows the one-line lockup from the user's drawing: the Cureocity logo (mark and wordmark, from the official kit `Cureocity Logo/svg/cureocity-logo-white.svg`) then "fitness hub" in Manrope Light at 88% of the wordmark's cap height (`assets/img/logo-hub-line.svg`, a symbol drawn with currentColor so it takes the header's tone). It is 12.2vw wide (150px floor, 300px cap), on a 7.4vw side margin. In the middle a glass capsule (Orb's): 5px padding, white 15% on dark or 60% on light with a matching inset hairline, blur 20px; three links only, "Orb", "Programmes" and "Prices & plans" (to /membership/; the user, 8 Dec, twelfth pass; How it works, Assessments, The Hub, Visit and Questions live in the footer and the pages), Inter 500 at 0.8vw (14–17px) in 2.5vw pills; a soft indicator pill follows the pointer and rests on the current page. "Programmes" opens an 18px-radius two-column dropdown of titled links. On Home at the top the bar is 10vw tall, so the row's centre sits 5vw down as drawn. Below 1080px a circular glass burger opens a full-screen night menu set in Manrope at 28px. The footer keeps the stacked Fitness Hub lockup (`logo-hub-white.png`). Ad landing pages keep a plain frosted bar with a single CTA.

### Secondary interactions
- **Regular-gym compare box** (8 Dec): (Removed from Home on 8 Dec at the user's ask; the code stays in `build.py`, unused.) When the box comes into view the gym's pop-ups pop in one by one with a small overshoot, then the Cureocity cards rise 12px into place either side of the member. A moment later the handle glides once, to 40%, to 58% and back to 50%, to show it moves; it stops for good as soon as the visitor touches it. Dragging is direct (no easing). With reduced motion everything stands still and complete; without JavaScript the box rests at half and half.
- **Progress chart:** pill tabs swap a stone chart well with a big tabular reading, an ink or rose line and a rose end point.
- **Built by doctors** (8 Dec): as the portraits come into view each opens upwards (clip-path from 22% down to none, 1.3s) while its photo settles from 1.14 to 1 (1.6s), the second .14s later; as the page scrolls they drift a little apart (up to 18px and 28px, in opposite directions); on hover a portrait zooms to 1.035. With reduced motion they stand still and open. Without JavaScript they show open.
- **Team photo** (8 Dec): when the photo comes into view the four pills rise 10px onto the people, one by one (.16s apart). With reduced motion they stand still.
- **Billing switch** (8 Dec): an ink thumb slides between Monthly and Yearly (.55s); in each card the old price drops 10px and fades as the new one rises into its place. Choosing a term also sets the join sheet's term (1 or 12 months).
- **Plans and prices** (8 Dec, the user, after a reference of soft pricing cards; the head "Choose how much support you want." is set small at the user's ask, the size of the regular-gym head: Manrope 600, 2.35vw, 26–56px, its line 1.17vw; the dark highlighted tier with its 1/3/6/12-month toggle read as amateur): a centred Monthly / Yearly switch (a white pill with an ink thumb; Yearly first, the value story) over three near-white cards (28px corners, ring outline, long soft shadow): the name (Manrope 600, 21px), one grey line, the price (Manrope 600, 38–48px, tabular) with two short grey lines beside it, one full-width 50px button, then the inclusions, each with a 20px line icon, and a quiet "Not sure yet? Book your first session" at the foot. The highlighted card (Membership on the Home and Membership pages, the recommended plan on programme pages) has a soft glow behind its top half (Orb blue at the top, warm amber behind the price and button, Cureocity rose at the right edge), a small "The easiest way in" glass tag and an ink button; the others a light grey button over a full-width hairline. Yearly: Membership ₹35,000 a year (about ₹2,917 a month); Personal Training from ₹82,500 and Comprehensive from ₹85,000 a year, incl. GST. Monthly: Membership ₹7,000 for one month; Personal Training and Comprehensive show "To confirm: monthly price" with their yearly price under it until real monthly prices come. "Best for" shows on the Membership page only. Below 960px the cards stack at up to 480px. Ninth pass on Home (8 Dec, the user: the type still big, the boxes far too wide): the head drops to 1.85vw (22–40px) and its line to 14–19px, balanced; the row narrows to 62% of the screen (860px at least) with more room either side, and the cards shrink (22px corners, 20–28px padding, name 18px, price 30–40px, 44px button, inclusions 13.5px with 18px icons). "Compare memberships" stays. The "To confirm" chips in the cards are gone (the user wants no visible notes): "One-to-one training sessions" and "Nutrition plan and dietitian follow-ups" stand without a count, and on Monthly, Personal Training and Comprehensive keep showing their yearly price until real monthly prices come.
- **Booking / join sheets:** a right-hand panel (520px max) over a 50% night scrim, which becomes a bottom sheet with a 22px top radius below 640px. Prices show in 44px Manrope tabular.
- **Plan finder:** paper fieldsets of pill options beside a sticky night result card with a three-segment meter that fills rose.

### Real media
- **Hero film:** the user's refined 37-second hub film (7 Dec evening, `Heor sectus.mp4`), muted, 30fps, in three cuts: 1080p, 720p and a 720×1280 phone cut cropped shot by shot so the person stays in frame (`film-*.mp4`). Poster first (2.6s exposure), the cut chosen by viewport, fading in on `playing`, playing only on screen in a visible tab; the last 0.8s fades to night before the loop. The layout follows the user's sixth drawing (`source-images/hero-reference-6.webp`, 7 Dec night): everything centred. The two-line hero line sits in the middle of the screen, the two pills under it, and three facts near the foot (14.5svh up, 150px at most) (a 1.5vw outline icon, a 12–14px label at 78% white over a 15–19px Inter 500 value): "Annual fitness membership ₹28,000" with ₹35,000 struck through (links to Membership), "Monday to Saturday 6 am – 9 pm", and "Find the hub Panampilly Nagar" (opens Google Maps). A light night wash in the centre holds the type. Below 1100px the line and pills go back to the bottom left over the facts, which move to the left. The lines rise out of their masks, then the pills, then the facts.
- **Film to the card** (after the user's shrink reference, 7 Dec night; simplified the same night at the user's request: one rectangle in the centre, the old line on one side, the hub's logo on the other): Home's first section is 300vh with a pinned 100svh stage on stone. In the first 38% of the scroll the film shrinks, scaled and clipped (never re-cropped by layout), into one portrait card in the centre (60svh tall and 0.76 as wide; 48svh at 1100px and below), its corners rounding to 18–26px, while the hero copy fades in the first 12%. Then the old said line, “Kochi’s assessment-first fitness hub. We measure how you move, what you’re built of and how you live. Then we build your training and nutrition around it.” (Manrope 500, 23–36px), comes in on the left of the card and lights word by word from 16% ink, and on the right the hub's one-line logo (the mark, “Cureocity” and “fitness hub”, `logo-hub-line.svg`, 200–330px) sits level with it, both on the card's centre line, rising in once the paragraph is half lit. It replaced, at the user's request (7 Dec night), a black logo over a short spec list, which had itself replaced four icon rows. The card shows only the middle 43–47% of the wide film, so as it shrinks each shot slides sideways until its subject sits in the card: site.js keeps a table of the film's cuts and where each shot's subject stands, and moves the picture on every frame (the suited man on the lounge sofa, the man at the laptop and the treadmill foot were the ones cut off). The tall phone cut is framed already and stays put. The paragraph starts at the logo margin and fills its column; the logo starts as far from the card as the paragraph ends. Once landed, the film card shows “Inside the hub · Panampilly Nagar” with a live rose dot and a white “Watch hub tour” pill. Below 761px wide, under 560px tall, with reduced motion or without JS nothing pins: the hero is a normal film screen, and the paragraph and the logo follow, side by side from 761px and stacked below. Tabbing to the card's tour pill jumps to where the stage stands complete. The five-card bento (rating, team, 8 stations, Orb wave, leg press) and its faded “Assessment first” title were removed the same night as congested.
- **Your best starts here** (7 Dec night, fourth pass: the user's own design, `source-images/start-mock-supplied.webp`, built to it with the user's gradients and cutouts): on white, the heading centred (Manrope 600, 30–46px), then one centred group 972px wide at most, laid out in the design's own pixels so it scales as one below that (a container unit, `--u`): two portrait cards (478 × 618) over one wide card (972 × 291), 16px apart across and 14px down, 20px corners, each on the user's pale pink gradient (`bs-card-pink.webp`, `bs-wide-pink.webp`). The portrait cards centre a Manrope 700 title (27px on 36px; "Start your / weight loss journey", "One Membership for / your fitness") over a light pill (Inter 600 20px, 46px tall, #F4F4F4 to #F9F9F9 with a soft shadow), and the member stands cut out at the bottom (`bs-woman.webp`, `bs-stretch.webp`). The wide card sets "What works for / your health? / Orb tells you first." (Manrope 700, 26px on 30px) at the left, the member reading his phone in the middle (`bs-phone-man.webp`, cut by the card's top) and the pill at the right. The pills name where each card goes: Explore weight loss, Explore membership, Explore Orb (the design said "Explore Orb" on all three); the Orb card opens the Orb website. On the weight loss card "↓ 32 lbs*" (Manrope 500, 52px) sits low on the left in a warm amber gradient (#F2A143 to #FFD29A) under a small amber line that runs level, drops and levels again, ending in a hollow white ring, exactly as the user's reference (8 Dec; the earlier dashed level, nine dots and "Example" chip were removed at their request). The asterisk and its footnote ("An example, not a member’s result") were removed at the user's ask (8 Dec), so the figure now stands alone; it is still a sample, not a member's result. When the card is well in view the line draws over 1.4s, the ring pops at its end, and the figure counts up from 0. On the Orb card a conversation with Orb rises out of the member's phone, as on the Orb website's hero (the user, same night; the same script): each message leaves the phone as it lights up, the member's own in Orb blue, Orb's in white glass with the Orb sphere, Orb typing first; the thread climbs and older messages shrink, dim and blur away, two at most on wide screens. It runs only while the card is on screen. On phones (700px and under) the cards stack at up to 520px, the wide one turning portrait (title and pill centred over the member). Each card is one link; on hover the pill darkens and the member grows 2.5% from the bottom. With reduced motion the graph and figure show complete and the last exchange stands still; without JavaScript the same, with no messages.
- **Start with a clear baseline** (the user's brief, 7 Dec night, second pass, after small glass cards on a photo, a “Thinking…” orb and an “Ask” glass pill): a scroll story on the user's white-to-pink ground (`baseline-pink.webp`, white above, pink rising from the lower corners; replaced 8 Dec) with the user's photo of a member in a red tee, arms crossed, fading out below the arms (`baseline-member.webp`, replaced 8 Dec; Posture, Body composition and Strength sit on his collar, chest and upper arm) standing exactly in the middle of the page the whole way (the figure is placed by its body's centre, 50.7% across the photo; it had sat at 52%, off to the right). Above 1100px on screens at least 640px tall it pins for 7.2 screens and one eased scroll value drives it; one heading at a time comes in on the left (Manrope 500, sentence case, no numbers): “Start with a clear baseline” with one line, “Before you train, we collect what shapes your food and your plan.”, then “Collecting your health information”, “Connecting all this data”, “Prioritising your health needs” and “Preparing your plan”. Collecting: three small white glass cards arrive one by one on the right, each an icon tile, a name and one line, Diet consultation (Collecting your meals and habits), Fitness assessment (Scanning your posture and strength) and Doctor consultation (Reviewing your history and sleep); the one at work has a turning spinner and its line shimmers, then it takes an ink check. While the fitness card works a scan passes down the member: a fine dot grid and a band of white light inside the silhouette, a hairline across it, and three tiny labels (Posture, Body composition, Strength) appearing as it passes. Connecting: a glass pill at the member's waist names Cureocity Intelligence (an iridescent orb inside a thin ink ring that fills through connecting, prioritising and preparing; a small grey “Cureocity Intelligence” over a shimmering “Connecting your data”, which becomes “Prioritising your needs” and “Preparing your plan”; then, after a hairline, three overlapping white slots with the diet, scan and doctor icons); the three cards shrink and fly each into its slot, which pops in as it lands, a soft white halo rises behind the member and a band of rose, peach and lilac light sweeps up the silhouette. Prioritising: one glass card, “What comes first” over “Sorted from your consultations”, four 56px rows, each an icon tile, the need and the consultation it came from (lower-body strength · fitness assessment, protein at every meal · diet consultation, sleep and recovery · doctor consultation, fewer meals out · diet consultation); the rows first stand in the order they were collected with blank grey tags, then slide into priority order and take their Now, Next and Later tags one by one. Preparing: a second sweep, then the member flies into the photo panel of “Your plan” while the card gathers round them (the member who flew in is the plan's photo, with corners that round as it lands; there is no swap, which had made the photo blink as it settled): “From your Baseline Assessment”, the same four rows with who helps (trainer, dietitian, health coach), the team (Trainer, Dietitian, Doctor, Health coach), “Book a Baseline Assessment” and “View sample report”, and one fine line: every membership includes the Fitness Assessment; the diet and doctor consultations come with the Baseline Assessment. No numbers, no step badges, no capsule and no Sample note (the user asked for them gone); the rows are examples of what a plan holds. Below that size, with reduced motion and without JavaScript, it stacks, centred and complete (the plan card puts its photo on top below 761px). Focus inside the plan jumps to where it stands complete. This replaced the numbered four-step story with its data-filled cards, step capsule and tablet report.
- **Member stories** ("Real members. In their own words.", reworked at the user's request, 7 Dec night): a night section with a smaller head (Manrope 500, 32–52px, 13ch) top-aligned with its line, then one edge-bleed rail of 9:16 story cards with creators and members in turn, a creator first (the Members / Creators tabs and the "Individual experiences" line were removed). Under the rail, "Follow us" and three named pills, Instagram, YouTube and LinkedIn (40px, a hairline, the mark and the name; a pill whose address is not confirmed yet is dashed and not a link), and 44px "Previous" / "Next" pills with an arrow, dimmed to 32% at the ends (hidden below 640px). Each card has a duration chip top left (it turns white with ink text on hover and focus), a name in Manrope 500 at 21px and role in 78% white at the bottom, and a 1.05 image zoom over 1.2s on hover. Focus is a 2px white outline.
- **Story player:** a modal built on demand: a scrim of night at 88%, a 9:16 Vimeo frame capped at 80svh (860px), and a bar with the story title in Manrope 500 at 16px and a labelled Close pill. It opens with a fade and an 18px rise from 0.98 scale.
- **Not the regular gym you expect** (Removed from Home on 8 Dec at the user's ask; the code stays in `build.py`, unused.) (8 Dec, the user's brief: only the same-90-days comparison, a smaller head, one rounded box with a drag; second pass the same day: a SemiBold head, straight pop-ups, the member in the centre, no lines): the heading (Manrope 600, 28–42px) and one grey line, "The same 90 days, two ways.", centred over one box, 16:9 on wide screens (88svh at most) and 4:5 below 900px, 20–32px corners. Two photos share the box: on the left a regular gym in black and white (the user's photo of a crowd of men straining, `vs-gym.webp`, greyed by the site), on the right a Cureocity member in maroon doing a calm lunge (`vs-cureocity.webp`, the user's photo as framed, the member in the centre of the box; on phones too). A 2px white line with a round glass handle (double chevron) divides them; dragging anywhere in the box moves it (touch starts once the drag is clearly sideways, so the page still scrolls), and the arrow keys move it through a hidden range input labelled for screen readers. The gym side carries small straight glass pills, each with a dark × (No assessment, Random workouts, Guesswork diet, Crowded floor, Nobody tracks progress, Same plan for everyone; three on phones). The Cureocity side carries five white cards standing either side of the member, with no lines (Your team and Body composition on his left, the rest on his right; on phones Baseline and Orb top and bottom right, team and body composition top and bottom left): Baseline Assessment · Done (rose check), Body composition with Fat ↘ and Muscle ↗ tags (green arrow badges), Your team (Trainer, Dietitian, Doctor), Your plan · Week 6 of 12 with a progress bar (hidden at 1100px and under), and Orb's "Today’s session is ready". Each side is named by a pill in its top corner: "A regular gym" (dark) and the Cureocity mark with "Cureocity" (white glass). No more text than that. This replaced the 90-day switch with its journey line and step text. Third pass (8 Dec, to the user's own mock, which also asked for it to look less amateur): the section is on white; the heading is set for this section only at 2.35vw (47px at 2000px, 34px at 1440px, 26px at least; Manrope 600, the grey line at 1.17vw); the box is about 63% of the screen wide (63.15vw, 780px at least, the full margins below that), centred, 16:9, 16–24px corners and a wide soft shadow, 2.5vw under the line. Everything inside the box is sized in em off one container-unit font size, so the pills and cards scale with the box; the plan card leaves when the box is under 1000px. The pop-ups sit in two tidy rows, above the heads and below the feet (No assessment, Random workouts, Nobody tracks progress; Guesswork diet, Crowded floor, Same plan for everyone), and the crowd's white studio is multiplied onto the same soft grey as the member's, so the two photos meet without a seam.
- **Assessment film:** (Removed from Home on 8 Dec at the user's ask; the code stays in `build.py`, unused.) A 7/5 grid with the head and a ruled chapter list on the left and a sticky 9:16 film stage (max 440px) on the right. Each chapter row shows time (14px grey tabular, rose-ink while playing), a 19px Manrope name and a 14.5px grey line, with a 2px rose bar along its bottom rule that fills with playback. A white Play / Pause pill sits bottom left; the now-playing chip names the chapter. It auto-plays muted when half visible, pauses off screen, respects a user pause, and chapter clicks seek.
- **Team roles** (How it works): four or five ruled columns (role head and line, 24px gutters, hairline dividers) instead of portraits; two-up at 960px, one column at 520px.
- **The hub, floor by floor** (the user's brief and reference frame, 7 Dec night; it replaced "A space built for serious training" and the space tour): five full-bleed loops of real hub footage, the lounge, the assessment floor, the cardio floor, the strength floor and the functional floor (the user's "CrossFit", renamed because CrossFit is a registered brand). Above 900px on screens at least 600px tall it pins for 5.2 screens and each floor rises over the last like a lift: a clip that opens upward while its picture settles from 24vh below and 1.12 scale, and the floor beneath dims to 62% and drifts up. A heads-up at the bottom left says "You are now witnessing", rolls the floor's name (Manrope 700, 44–100px) on to the next, and cross-fades its one line and a side note on the right ("Equipped with" and the Technogym logo; "It ends in · Your Fitness Report"; "Made for · Consultations"; "Built for · Conditioning"). Nothing else sits on the films: the head ("The hub, floor by floor", now for screen readers only), the floor index and the "Pause films" pill were taken off at the user's request (7 Dec night, third pass), and the side note's label sits 5px over its value. Only the floor on screen and the one rising play, and the next loads just before it is needed (1920 or 1280 wide, by screen). Otherwise the floors stack as full-bleed frames 86svh tall with the caption at the bottom left, each playing while half of it is on screen (on phones, 760px and under, they are one swipe row of cards instead: see “Phones: the calm layout”); with reduced motion no film loads and the stills stay.
- **The hub in numbers** (the user, 7 Dec night, third pass: no boxes and no note, “make it suit the design”): on white, no visible head (an sr-only “The hub in numbers”), one quiet row of six figures across the header's margins (three a row below 1280px, two on phones), each under a hairline of its own: the figure (Manrope 500, 34–60px) over a grey label (Inter 15px): 2,400+ members onboarded, 3,100+ assessments completed, 1,800+ reached their first goal, 48,000+ sessions coached, 92% stay on after their first plan, 14 experts on one team. When the row comes into view each hairline draws in from the left and its figure rises and counts up once, one after another (90ms apart). They are samples: the user asked for the “Sample figures” line to go, so they must be replaced with Cureocity's own before the page goes live. Without JavaScript or with reduced motion the final figures show. Fourth pass (8 Dec, the user: too amateur; smaller, far less space, two lines): three a row in a block as wide as the team photo (63% of the screen, 780px at least), so six figures make two lines; the figure 26–44px (2.1vw), the label 13.5–17px, the section 28–56px top and bottom. Two a row on phones. Fifth pass (8 Dec, the user, after a strip of fitness-tracker logos with WHOOP dark in the middle: "like this, fading out"): one centred line, "The hub in numbers." (Inter 15–22px, ink), then a single row of the six figures, each over its label (figure Manrope 600, 30–54px; label Inter 12.5–16px, both centred, no hairlines), that drifts slowly left (about 32px a second, three copies so it loops without a seam) with both ends fading to nothing; the figure nearest the middle is ink and the rest pale grey (#CDCED2), the colour easing across as each passes the middle. It runs only on screen and holds still under a mouse. With reduced motion it stands still and centred, the middle figure in ink; without JavaScript, still, centred and all in ink. The count-up is gone.
- **Built by doctors.** (the user, 8 Dec, after a membership-block reference; it replaced "Doctor-led. Coach-delivered.", which had too much text; second pass the same day: the Orb site's portraits, no footnote, no To-confirm note): on white, a 5/7 grid. Left: "Built by doctors. Delivered by coaches." (Manrope 500, 32–60px, two lines), three short checks, each a 1.3em rose disc with a white tick (Doctor consultation and report review, Training intensity set to your health, One team working from one plan) and one ink "Book a consultation" button. Right: the Orb site's design for our two medical directors, two 4:5 black-and-white portraits side by side (22px corners, 16px on phones), the second set 48–104px lower, each with a dark fade at its foot carrying the name in white (Manrope 600, 18–24px) over "Medical Director" (Inter 13.5px, white at 82%): Dr. Lubna Ali and Dr. Vijesh Vijayan (`doctor-lubna.webp`, `doctor-vijesh.webp`). Below 960px the block stacks, the portraits still side by side.
- **One team. One picture of you.** (the user, 8 Dec, with their photo; it replaced the skydive-style ring of five): on stone, one rounded box (20–32px corners) holding the user's photo of a member running on a treadmill on a plinth in a dark concrete hall while her trainer, dietitian, health coach and doctor watch (`team-photo.webp`). The photo sits on a stage that covers the box, so on wide, short screens a little of the dark ceiling is cropped, never the people. The head ("One team. One picture of you.", Manrope 500, 30–50px) and one line ("Your doctor, dietitian, trainer, health coach and psychologist work from one assessment and one plan.", white at 74%) sit centred in white over the dark above them, on a soft dark fade. Each professional carries a small glass pill over their head: a white disc with an ink icon and a white name (Trainer, Dietitian, Health coach, Doctor). On phones the words sit above the whole photo, on the same dark, and the pills keep only their names. Second pass (8 Dec, the user: a good bit smaller, less space): the box is as wide as the numbers block (63% of the screen, 780px at least) and centred, 16–28px corners, the section 40–88px top and bottom; the head is 2.35vw (24–56px) and the line 13.5–19px; the pills are sized off the box (container units). **Third pass, now "One health ecosystem, personal to every person"** (8 Dec, the user's own mock over the same photo; it moved up to sit right above "Built by doctors."): the photo full screen, edge to edge and square-cornered, as tall as the screen but held between 62% and 69.4% of the width (the mock's frame), so wide, short screens never crop into the people. The user's head sits top left on the header's margin (Manrope 500, 3.45vw, 32–76px, three lines: One health / ecosystem, personal to / every person) and their paragraph top right (Inter 12.5–21px, white at 84%, 24.5% of the width): "Orb connects your assessment, workout plan and meal plan with what you share each day. It logs, adapts and follows up — across the app and WhatsApp." The four pills stay on the people (the health coach's now left of his head and the doctor's left of his face, clear of the paragraph). Three glass cards of the member's numbers float round her and drift gently: Heart rate (a pulsing red dot, 142 bpm ticking between 138 and 148 while on screen, a red trace that sweeps across, "Zone 3 · steady"), Treadmill (pace 8.4 km/h, distance 2.1 km, time 18:40) and a glass chip with the Orb sphere, "Orb · Logged to today’s plan" and a green tick. The figures are samples and the cards are pictures, hidden from screen readers. From 961 to 1180px the treadmill card goes and the heart-rate card loses its last line; at 960px and below the words sit above the photo on the same dark and only the heart-rate card stays; on phones the pills keep only their names. Tenth pass (8 Dec, the user: the head felt very big; and some animation on hover): the head is 2.5vw (26–54px; 26–36px on tablets, 26–32px on phones), still in the mock's three lines. With a mouse, each glass card lifts (1.045), tilts up to about 8° toward the pointer and catches a soft white light where the pointer is, its rim brightening; each pill lifts (1.07), brightens and turns its icon a little; the heart-rate dot beats faster under the pointer. With reduced motion only the light and rim change.
- **The hub closes at 9. Your plan doesn’t.** (the user, 8 Dec, after a three-card "why choose us" reference; the old Orb block, a long paragraph, five uses and two phones, read as congested): on white, a small white pill with the Orb sphere and "Orb, your AI coach", the small head (Manrope 600, 2.35vw) and one short line ("Orb carries it home, to work and on every trip."), then three cards of one size (958:1240, 20–34px corners) in a row up to 78vw wide. Centre: the user's Orb phone on its white-to-blue gradient (`orb-card-phone.webp`, flattened onto #F3F4F6 with the phone set 240px lower so the title fits above it), "On WhatsApp and the app" / "Talk to Orb wherever you are." Either side, a #F3F4F6 card with an Orb-blue line icon (#4A78E0), a title (Manrope 500, 6.4cqw) and one grey line over a small white UI panel: "Today’s workout" (Today · Lower body, four exercise rows with green ticks on the two done, a grey "Log workout" pill) and "Snap your meal" (a green tick in a soft ring, "Lunch logged", "Orb read your meal photo", a summary of meal, time and "Sent on WhatsApp", a grey "See today’s meals" pill). The panels are pictures, hidden from screen readers. Then "Meet Orb" and "Visit the Orb website" centred. The cards rise one by one as they come into view. Below 1000px they become a swipeable row, the phone first. Second pass (8 Dec, the user: not the Orb globe in the phone, a workout plan): the phone's screen was cleared in the picture and the week's plan is drawn over it in card units, so it stays inside the glass and fades out with the phone: a back button, "Workout plan" over "Week 6 of 12" and the Orb sphere; a strip of seven days (Monday done with a green dot, Tuesday today in an ink pill); a white "Today · Lower body · 4 exercises · 40 min" card with a round Orb-blue play button; then "Coming up": Zone 2 walk, Upper body, Mobility, each with an icon and its day and length, fading away. The centre card now reads "Your week, planned" / "Your coach’s plan, in the Orb app." with a calendar icon.
- **Progress you can measure, not just weigh.** left Home at the user's ask (8 Dec, tenth pass); after the Orb cards comes the goals section. The block stays in build.py, unused.
- **Working towards something specific?** (eleventh pass, 8 Dec, the user's two-card design and its parts): the head as small as the Orb head (`head c sm`, 2.35vw) and centred; two pink cards side by side (the user's gradients `goal-bg-1/2.webp`, 972:292, 216px tall at least, 16–26px corners), each with its name (Manrope 600, 5.2% of the card), one grey line and a white "Explore" pill on the left, and the user's cut-out person on the right standing on the bottom edge (`goal-weight-loss.webp`, `goal-lifestyle.webp`). Weight loss: "Lose fat, keep muscle, with a dietitian and a trainer on one plan." Lifestyle conditions: "PCOS / PCOD, thyroid, diabetes, BP, cholesterol and fatty liver." The whole card links; on hover the pill turns ink and the person grows 3.5%. The mock's pill said "Explore Orb"; these cards open the programmes, so it says "Explore". One column from 1100px down (760px wide at most); on phones the cards are 1.42:1.
- **Join Kochi’s top 1%.** (eleventh pass, 8 Dec, after a wall of rounded photos with big words, "give love get love"; it replaced the photo band, its dashed chips and its To-confirm note): on stone, four rows of rounded photos (row height 9.6vw, 76–184px; 0.7vw gaps; 10–20px corners), one word of the line in each row in rose caps (Manrope 700 at 1.2× the row height, −0.055em), zigzagging: JOIN at 36% across, KOCHI’S at 60%, TOP at 30%, 1% at 64% (40/50/36/60% on phones, where the row is 21vw). The photos are the member and creator story posters already on Home, cropped to faces, each a button that opens its film, and stills of members at the hub (four new frames of the hub film, `wall-*.webp`, and the assessment stills). The clearest faces take the places nearest the words; a photo repeats only past the screen's edge. As the page scrolls the rows drift sideways (up to 5.4% of the width, alternate rows opposite, eased); the words hold their places. Hovering a story lifts a white pill with a play disc, the name and the length, zooms the photo 7% and greys the rest of the wall. First time in view, the photos open from the words outward. Under it, the line on the left and "Become a member" (ink) with "Watch a visit · 1:20" on the right. Reduced motion: placed, still, no zoom. The heading is said once for screen readers; the words are hidden from them.
- **We’re near you.**, eleventh pass (8 Dec, the user: a smaller head and the alignment fixed): the head is the small section head (2.35vw), and the model is framed so the hub stands on the page's centre line under it (tools/nearby.py, the stage moved 126 left; Gokul's label opens to the left). Under the model, after a hairline, one quiet row of four facts (Door 56, RCC Building; Monday to Saturday, 6 am – 9 pm, closed on Sunday; the phone, call or WhatsApp; 4.8 on Google, 25 reviews) spread across the margins, then "Get directions" (ink, Google Maps directions) and "Open in Maps" (line) centred. Two columns on tablets, one on phones. "Come and see it for yourself." left Home (its facts are here now; `visit_block` stays for the Visit page). A stray closing brace after the team photo's phone rules had been dropping the `.nb` rule since the ninth pass (no top or bottom padding); it is gone.
- **Questions** (eleventh pass, 8 Dec, after a centred FAQ reference; tighter than a usual section, 72–136px): a small white "FAQ" label, the head "What people ask before they start." (Manrope 600, 3vw, 30–64px), one line, then a 780px column of white question cards (14px corners, hairline border, a thin plus that turns to a minus) and "Got more questions?" with "Get in touch" (opens the contact sheet) and "All questions". Seven doubts, answered only with what the site states: years without training, what happens when you join, what a membership includes and costs, trying a session (₹500), giving up food you like, PCOS / PCOD, thyroid or diabetes, and travelling. Answers open smoothly where the browser can animate `details`.
- **Start by knowing where you stand.** (eleventh pass, 8 Dec, the user's design and its parts; it replaced Home's dark closing band): on the user's white-to-pink ground (`final-bg.webp`), the head top left on the header's margin (Manrope 600, 4vw, 34–84px, three lines) and one white pill, "Book your first session" (the mock said "Explore Orb"; Home's last ask is the site's one action). The user's cut-out person training with a dumbbell stands on the bottom edge just right of centre at 89% of the height (`final-person.webp`). The section is as tall as the screen up to 64% of the width (600px at least). Words, then the person, rise in once. At 960px and below it stacks: the words, then the person cropped by the sides. Other pages keep the dark closing band.
- **The hub, floor by floor**, eleventh pass (8 Dec, the user): the lounge's side line reads "This is · Your first experience point" (it said "Made for · Consultations"). The assessment floor's loop is three shots of the hub film joined with half-second cross-fades: a watch strapped on, running on the treadmill, the doctor (pink shirt) in consultation, 9.5s, seamless.
- **Twelfth pass** (8 Dec, the user): every grey ground is white (Home's hero round the film card, pricing, the goals, the member wall, the questions, and the inner pages' stone sections); photos and night sections stay. The goals head is the pricing head's size (`head c sm xs`, 1.85vw, 22–40px) and the cards' type steps down so the head leads: the name Manrope 600 at 3.5% of the card (19–32px; 18–21px when the cards stack), the line Inter 13–15.5px, the pill 32–42px tall at 13–15px; on phones the cards are 1.5:1 and the lifestyle line keeps clear of the photo. The last section's head is 3vw (30–64px; 28–44px stacked). The assessment floor's side line reads "It ends in · Your Baseline Report". The header and the phone menu carry only Orb, Programmes and Prices & plans.
- **Mobile pass** (8 Dec, the user: "make the mobile version as good as the desktop"): on phones and tablets (≤1080) the header takes its white bar as soon as the page moves, over the film too, so hero words never slide under a bare logo; the hero's shrink-to-card film runs only at ≥1024 and ≥560 tall (tablets get the plain film). The bottom bar and the footer clear the home indicator (`env(safe-area-inset-bottom)`), and /thanks/ has no bottom bar. Home's plans become a swipe row at ≤960 (one card at `min(84vw, 360px)`, the next one peeking, snap, the term switch 42px), the grid column pinned with `minmax(0, 1fr)` so the row never widens the page. The plan's team chips go 2×2. Comparison tables keep the feature column pinned at 148px and scroll the plans beside it, with a "Swipe sideways to compare" line above (≤760). Programmes are one card a row at ≤860, the hub's zones at ≤560; the assessments pair keeps inside its column and its buttons wrap at ≤420; Visit puts the heading and address before the photo and map; a page hero and the white section under it share one gap; the thanks steps put the number on its own line. Touch (`pointer: coarse`): text links, price-card links, the footer and the near-you facts get finger-sized hit areas through an invisible inset, so nothing moves; option pills and the term switch are 44px. Hyphenated headings and buttons ("one-to-one", "weight-loss", "health-first") hold together with a word joiner. An inline form drops its intro line when the section beside it already says it. Checked: no overflow or console error on all 14 pages at 360/390/768/1024/1440, and on Home at eight sizes and reduced motion.
- **Phones: the calm layout** (14 Dec, second pass, the user after the first phone pass: on phones it felt like a shock, nothing settled and people would not understand it; make it restful and clear, with three references as the guide: a long watch page, a clinic roll-up and a headphone mail; tuned for Samsung S26, S26+ and S26 Ultra and iPhone 15, 15 Pro, 16 Pro, 16 Plus, 17, Air and 17 Pro Max, 360–440px wide). Everything below is at 760px and under; tablets and desktop are unchanged. *One system:* every section title is Manrope 600 at 28–32px, centred, with its one line under it (16px grey, about 32 characters wide); 88px between sections and 24px at the sides; one main action per section, centred and only as wide as its words, with any second action as a quiet link or under it; no small label over a title (the FAQ one is hidden). Page heroes on the inner pages are centred the same way (title 36–44px), with Visit's facts list kept left-aligned for reading. *Hero:* one centred title, the white pill, “Watch hub tour” as an underlined link under it, and only the year's price at the foot (hours and location are further down the page). *Baseline:* no pinning. It stacks: title and line, the member with its three labels, the cards, the Cureocity Intelligence pill, then the plan card (the “What comes first” list and the extra small headings are hidden). It plays once as each part comes into view: a scan passes down the member and the labels appear as it reaches them, the cards come in and take their checks one after another, the ring fills. *Stories, ecosystem, doctors, member wall, near you, final:* centred heads and actions; the ecosystem photo keeps its people pills but drops the number cards; the follow row shows only the live Instagram chip. *The floors* are one swipe row of cards (80% of the width, 22px corners) under a visible title, “The hub, floor by floor”, with no eyebrow over the floor names; only the card in view plays. *Questions* are a quiet list with hairlines, no boxes. *Motion that stays:* the header slides away as you read down and comes back on a short scroll up; the hero film rounds into a card as it leaves and the said line lights word by word; swipe rows (stories, plans, Orb, floors) hold the neighbour card at 95%; pressed cards settle to 97%; the near-you map glides once. Section titles and their line now arrive with the scroll (see “Phones: Orb app and scroll arrivals”). With reduced motion all of it is off and everything is in place. Checked: no sideways scroll or console error on Home at all eight phone sizes, every inner page at 360 and 440, reduced motion, and desktop 1440 and tablet 820 unchanged. A review recording: `exports/phone-calm-review.mp4` (402×874 at 2×, 77s). The first phone pass (pinned phone baseline, stacked floors, word-by-word headings) was removed in this one.
- **Phones: Orb app and scroll arrivals** (16 Dec, the user: on phones the Orb card should show a mobile app mockup instead of the member with his phone, desktop unchanged; and the calm phone site scrolled past like a still page, with no interaction or animation, so make scrolling exciting). Phones only (the Orb card at 700px and under, the rest at 760px and under); tablets and desktop unchanged; nothing pins. *Orb card:* the card grows to 478 × 720 and an Orb app phone rises out of it under the pill: orange titanium edge, black bezel, a white-to-pink screen, its top fading into the card. The screen follows the real Orb app chat (`phone-app-chat` from the Orb website): a question on grey, Orb's sphere with what it connected in rose (“Connected 7 health signals”, “Worked across your health data”), the answer on white, and “Ask anything…” at the foot. While the card is on screen, each next question is typed into the bar (caret, the wave turning into a send arrow), sent up into the thread, Orb shows “Connecting your health signals” with a shimmer, then names what it connected and answers; three exchanges (tiredness, what to do today, a 15-minute workout), then the screen clears and it begins again. The first exchange is in the page, so without JavaScript or with reduced motion the phone shows it complete. *Scroll arrivals:* each part is tied to the scroll, settling as it comes up the screen (its value runs from its top entering the screen to about 40% up) and going back if you scroll back. Titles rise 44px and fade in with their line a beat behind; the start and goal cards rise 80px and grow from 88% while the member or the Orb phone in them lifts further (depth); the swipe rows (stories, plans, floors) grow in card after card from their left edge; the ecosystem photo settles from 120%; FAQ rows, the near-you facts, the doctors' points, the plan toggle and the section actions come in row by row. The Orb cards, member wall, doctors' portraits, the final photo and the baseline keep their own entrances. *Numbers:* the hub in numbers count up from zero the first time the row comes into view (1.7s), each figure holding its width. *Swiping:* inside the floor and story cards the photo drifts against the swipe (up to 8%), a window onto a deeper room. Checked: no sideways scroll or console error on Home at all eight phone sizes and on every inner page at 360 and 440; reduced motion (none of it runs); tablet 820 and desktop 1440 unchanged (the desktop Orb card keeps the member and the rising thread). Review: `exports/phone-orb-app-motion-review.mp4` (804 × 1748, 95s).
- **We’re near you.** (the user, 7 Dec 2026, after a white clay isometric reference): on white, between the community band and “Come and see it for yourself.” The head is centred (“On St A, just off Panampilly Nagar Avenue. If you know Fabindia, you’ve found us: we’re next door.” and a line “Get directions” pill), then a wide stage (1360:500, up to 1440px) holding a white clay model of the hub's corner of Panampilly Nagar, drawn as SVG by `tools/nearby.py` (elevation 20°, azimuth 40°). The hub is a plain clay block a little larger than its neighbours (about Happy Cup's footprint, and taller than any building near it): a glass shopfront along its two visible faces, ribbon windows up the west face, a small plant room on the roof, and the Cureocity Fitness Hub logo (`logo-hub-ink.png`, the ink tile lockup) laid in perspective on its south face below the roof, with a soft rose glow on the ground around it. The shape estimated from the user's render was dropped on their third pass (7 Dec night); the render itself and every tree had already been taken off at their request; gardens are low lawns, the park a lawn with its name, the avenue's median a low kerb, and the ground across St A in front of the hub is kept open. The town is white boxes with faint floor bands, lit from the west (west faces light, south faces grey, soft shadows falling east), pale road strips with dashed centre lines and kerb hairlines, a faint 48-unit grid, and the road names set upright along their roads, with the ground in front of each kept open. Roads and landmarks follow Google Maps, simplified to a grid; the other buildings are generic and seeded, so every build draws the same town. The edges fade out (12% at the sides, the lower third). Pins are white labels (Manrope 500 15px name, Inter 12.5px where it is from the hub) on a hairline stem to a dot in a flat halo: Fabindia (next door), Happy Cup Cafe (across the avenue) and Gokul Oottupura (down the avenue); the hub's own label is ink with a rose dot and a slow rose ripple, on its roof. Pawkin was taken off at the user's request (7 Dec). When the map is 30% in view the town rises outward from the hub (each building scales up from its base, 1s, delayed by its distance from the hub), the shadows fade in and the pins drop in last. Nothing sits under it on wide screens (“An illustration, not to scale.” was taken off at the user's request); narrow screens, where the map starts on the hub and scrolls sideways, show “Swipe to look around.” Without JavaScript or with reduced motion it stands complete.
- **Visit:** a 16:10 building photo with a frosted caption pill sits above the map.
- **Final call loop** (other pages; Home now ends with the user's pink design): the closing band's poster is replaced by a muted loop at 82% opacity that loads and plays only within 120px of the viewport and fades in over 1.2s.

## Do's and Don'ts

### Do:
- **Do** keep rose to readings, measurement marks and the honesty layer (Sample, To confirm). Use rose-fill under white text and rose-ink for rose text on light grounds.
- **Do** set every reading, price and step number in tabular numerals. Readings use Manrope 500 with units in smaller Inter grey.
- **Do** give every icon and marker a visible text label: the hero facts, the film card's "Watch hub tour", the team photo's pills (each a name beside its icon), the price cards' inclusions, the near-you map's pins (each named, with where it is from the hub) and its road names, the "Follow us" pills (Instagram, YouTube, LinkedIn), the baseline's cards, scan labels, AI pill and plan rows, crew role pills, "Get in touch", the player's "Close", the rating badge (score plus "on Google · N reviews") and footer social links. Icons are 1.6px-stroke inline SVG.
- **Do** use only Cureocity's own imagery: real hub footage, stills from it, and posters from member videos, each with a provenance sidecar (`*.webp.json`). The only generated images allowed are Cureocity's own brand creatives (the Orb hero; the measure portrait and hologram left the site with the measure), labelled as such in their sidecar. Keep unknown facts as visible "To confirm" notes on the inner pages only; Home carries none (the user, 8 Dec: no footnotes, Example notes or To-confirm chips), and unknowns there are raised with the user instead. The photos in the baseline, "Your best starts here", the regular-gym compare box and "One team. One picture of you." are the exception, at the user's request (7–8 Dec), each labelled in its sidecar as supplied by the user, origin not stated. The doctors' portraits in "Built by doctors." are real photos of Cureocity's medical directors, reused from the Orb site and the Cureocity deck at the user's ask (8 Dec), with copies in `source-images/`. The hub on the near-you map is drawn in clay by the site's own code, its shape read from the user's render.
- **Do** load film poster-first: the still paints, the video fades in on `playing`, and it plays only while on screen.
- **Do** separate lists and facts with 1px hairline rules, and reserve night for the one highlighted card in a set.
- **Do** honour reduced motion: every animation and transition collapses to instant, the film stage does not pin (the hero film stays on its poster, and the paragraph and the logo sit side by side, fully lit), the baseline does not pin (it stacks, centred and complete; the orb, spinner and shimmer stand still), the assessment film and closing loop do not autoplay (posters stay), the floors do not pin and load no film (their stills stay), the numbers stand still and centred, the team photo's pills and data cards stand still (no drift, pulse or trace), and the near-you map stands complete (no rise, no ripple); on phones the header does not hide, the film does not draw in, nothing arrives with the scroll (titles, cards, rows and photos are in place), the numbers do not count, the Orb app phone shows its first exchange still, the baseline does not play its scan, cards and ring (it is complete), swipe rows do not scale and their photos do not drift, cards give no press and the map does not glide.

### Don't:
- **Don't** use rose for buttons, links, section backgrounds, headings or decoration.
- **Don't** replace Manrope or Inter, or set display type heavier than 500.
- **Don't** build feature rows of same-size icon cards, or open on a dark hero of a sweaty lifter over a stats band.
- **Don't** put kickers or eyebrow labels above headlines. Headlines stand alone with a lead beneath.
- **Don't** use hard offset shadows or visible borders on cards. Use a ring outline and soft negative-spread lift.
- **Don't** use generated people, places or stock imagery, and don't present a sample report as real.
- **Don't** reintroduce a moving ticker or marquee; proof is a static, labelled strip.
- **Don't** write "premium", "luxury" or "gym" for Cureocity. Write "Cureocity Intelligence", never "core". State no health claim the hub can't stand behind.
