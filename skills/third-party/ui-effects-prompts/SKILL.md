---
name: ui-effects-prompts
description: 39 ready-to-paste UI effect prompts for AI builders - 20 micro-interactions (buttons, forms, loading) and 19 landing-page effects - with a universal motion-safety line.
author: Mark Fulton (Reinventing.AI)
authorship: third-party
source: https://www.canva.com/design/DAHduUh3xas/7Z0HegkpBI7vLqDHTWEErA/view
license: Not stated - all rights remain with the author
category: design
tags:
  - ui
  - motion
  - animation
  - prompts
  - landing-page
  - microinteractions
---

# 39 UI Effects Prompts

> **Attribution:** this prompt catalog is by **Mark Fulton** ([Reinventing.AI](https://club.reinventing.ai/)).
> It was shared publicly in a Canva design; no license is stated, so all rights
> stay with the author. This copy is stored for personal reference only.

**"39 UI Effects Your AI Builder Won't Add Unless You Ask"** - Lovable, Bolt,
Cursor and Claude can build every effect below, but almost never add one on their
own. Name the effect, give the numbers, and you get it. Copy one prompt at a time
into your builder.

## Universal closing line

Add this line to the end of every prompt:

> Use only transform and opacity for the animation, keep it smooth at 60fps,
> cause no layout shift, and turn it off when the user has
> `prefers-reduced-motion` set.

---

## 20 small transitions (buttons, forms, loading)

1. **3D tilt** - Make this card tilt toward the cursor on hover, at most 8
   degrees on each axis, with 1000px perspective and a soft highlight that
   follows the pointer. Ease back to flat over 300ms when the cursor leaves. No
   tilt on touch screens.

2. **Number pop-in** - When this stat scrolls into view, count it up from 0 to its
   final value over 1 second with an ease-out curve. Use tabular numbers so the
   width does not jump. Run it once.

3. **Text state swaps** - When this button changes label (Save, Saving, Saved),
   slide the old text up and out while the new text slides in from below over
   200ms. Animate the button width so it never snaps.

4. **Confetti burst** - When the user completes this action, fire one short
   confetti burst from the button, under 1 second, then clean it up. Only on real
   wins, never on every click.

5. **Gooey plus reveal** - Turn this plus button into a menu: on click the plus
   rotates into an X and three action buttons blob out of it using an SVG gooey
   filter, staggered by 50ms. Reverse it on close.

6. **Icon swap** - When this icon changes (copy to check, menu to close),
   crossfade the two icons with a slight scale and blur over 150ms instead of an
   instant swap.

7. **Success check** - After a successful save, scale in a circle and draw a
   checkmark stroke inside it with `stroke-dashoffset` over 400ms.

8. **Avatar group hover** - In this row of overlapping avatars, spread them apart
   on hover, lift the hovered one by 4px and show its name in a small tooltip.

9. **Card stack hover** - Show these cards as a tidy stack. On hover, fan them out
   with a small rotation and offset on each card, using a spring ease.

10. **Error state shake** - When this field fails validation, shake it left and
    right three times over 300ms, turn the border red and fade in the error
    message below. Keep focus in the field.

11. **Input clear with dissolve** - When the user clears this input, make the
    characters fade and blur out one by one from right to left over 250ms instead
    of vanishing.

12. **Skeleton loader and reveal** - While this content loads, show gray skeleton
    shapes that match the final layout, with a soft shimmer. When the data
    arrives, crossfade to the real content with zero layout shift.

13. **Text reveal** - On first view, reveal this headline word by word: each word
    slides up 12px and fades in, 40ms apart.

14. **Shimmer text** - Give this loading label a light sweep that passes across
    the text every 2 seconds, using an animated gradient clipped to the text.

15. **Organic shimmer** - Make this loading shimmer feel organic: several soft
    blurred highlights drifting at different speeds and angles, instead of one
    straight sweep.

16. **Dropdown menu morph** - Make this dropdown grow out of its trigger button
    (transform-origin on the trigger). When the user moves to the next nav item,
    resize and slide the open panel to the new content instead of closing and
    reopening it.

17. **Toast open and close** - Slide toasts in from the bottom right with a
    spring. Stack older toasts behind, slightly smaller. Let the user swipe one
    away, and animate the stack height so nothing jumps.

18. **Like button** - On press, shrink the heart slightly. On like, pop it to
    1.2x with a small particle burst and roll the like count up by one digit.

19. **Learn more hover** - On hover of this "Learn more" link, slide the arrow
    4px to the right and draw the underline from left to right over 200ms.

20. **Checkbox check** - When this box is checked, fill it with a small bounce
    and draw the checkmark stroke in. For to-do items, draw a strikethrough
    across the label too.

---

## 19 landing page effects

1. **Holographic card** - Give this card a holographic foil look: a rainbow
   gradient and a glare spot that shift with the cursor position, plus a slight
   tilt. Keep the text readable on top.

2. **Image trail** - As the cursor moves over the hero, drop a trail of images
   from this set at the cursor. Each one shrinks and fades out within 800ms.
   Desktop only.

3. **Text roll on hover** - On hover of each nav link, roll the text up and bring
   a copy of the same text in from below, letter by letter with a 15ms stagger.

4. **Stacking cards** - As the user scrolls, pin each card at the top and stack
   the next one over it. Scale earlier cards down to 95 percent so they sit
   behind like a deck.

5. **Liquid metal** - Give this logo a liquid chrome surface: a moving reflective
   gradient with a gentle wobble from an SVG turbulence displacement filter.
   Subtle, not distracting.

6. **Scrollytelling** - Build this section with a sticky visual on the right and
   text steps on the left. As each step scrolls into the middle of the screen,
   swap the visual to match it with a crossfade.

7. **Magnetic button** - When the cursor comes within 80px of this button, pull
   the button toward it by up to 10px. Snap back with a spring when the cursor
   leaves.

8. **Image sequence on scroll** - Pin this section and play these product frames
   on a canvas tied to scroll position, so scrolling turns the product like a
   video scrub. Preload the frames first.

9. **Split-flap display** - Show this headline like an airport departures board:
   each character flips through random letters before landing on the right one,
   staggered left to right.

10. **Scroll text reveal** - In this paragraph, start every word at 20 percent
    opacity and bring each one to full opacity as the user scrolls through it.

11. **Cover Flow** - Make this carousel a Cover Flow: the center item faces
    forward, the items on each side rotate away in 3D and step back. Swipe or
    arrow keys move it.

12. **Dock magnification** - Make this row of icons magnify like the Mac dock:
    the icon under the cursor grows to 1.6x and its neighbors grow less with
    distance.

13. **Pinning** - Pin this section in place while its content animates through
    its steps, then release it and let the page keep scrolling.

14. **Hover image reveal** - When the user hovers a row in this list, show its
    image floating next to the cursor. It follows the cursor with a slight lag
    and fades out on leave.

15. **FLIP animation** - When this grid filters or a card expands, animate each
    element from its old position to its new one with the FLIP technique instead
    of letting it jump.

16. **Reveal footer** - Fix the footer behind the page so the main content
    scrolls up and reveals it, like lifting a curtain.

17. **CRT effect** - Give this section an old CRT monitor look: faint scanlines,
    a slight screen curve, a light flicker and a small red and blue color split
    on the text.

18. **Horizontal scroll** - Pin this section and let vertical scrolling move a
    row of panels sideways. Release the pin after the last panel.

19. **Curved wipe transition** - Between pages, sweep a full screen panel with a
    curved leading edge across the screen to cover it, then sweep it off to
    reveal the new page.

---

## Usage tips

- Pick one effect, paste its prompt, check it on your phone, then do the next one.
  Asking for all 39 at once gives you a page that never stops moving.
- Always append the universal closing line (transform/opacity only, 60fps, no
  layout shift, respect `prefers-reduced-motion`).
- Replace "this card", "this button" etc. with the real element or selector.
