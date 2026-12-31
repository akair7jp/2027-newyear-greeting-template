# New Year Greeting Site Template

[日本語](README.md) | English

A template for a New Year greeting website built around 47 photos.
All images and text have been replaced with placeholders (empty data).

Live preview: https://akair7jp.github.io/2027-newyear-greeting-template/?preview=1

## How to use

0. Place the Shippori Mincho and Zen Kaku Gothic New woff2 fonts in `assets/fonts/` (the site still renders with system fonts if they are missing)
1. Replace the 47 images in `assets/photos/` (placeholder SVGs) with your own photos (keep the file names, or edit the `PHOTOS` array in `index.html`)
2. Replace `assets/collage-only.svg` (the assembled final image), `assets/newyear-2027.svg`, and `assets/og-2027.svg`
3. Edit the greeting text, name, year, links (𝕏 / GitHub), and footer in `index.html`
4. Change the countdown target date/time (`2027-01-01T00:00:00+09:00`) if needed
5. Deploy as a static site to any hosting service

## Features

- Countdown screen until New Year (share preview is also masked)
- Photo wall hero and two-row marquee (scroll-linked)
- GSAP ScrollTrigger animation where 47 photos flutter and assemble
- Vertical Japanese greeting text
- Motion-sickness prevention (fixed double lines on all four sides + reduce animation)
- Right-click image saving disabled

## About the credit

If you use this template, please keep the "Created by akai_r7jp." credit in the footer, including its hyperlink. Do not change the link destination or remove the link.

## License

- Code: MIT License
- Fonts "Shippori Mincho" and "Zen Kaku Gothic New": SIL Open Font License 1.1
- GSAP: subject to GreenSock's license
