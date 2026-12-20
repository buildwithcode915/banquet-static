# Shyama Utsav Hall

A server-capable Next.js 16 / React 19 / TypeScript banquet website, hosted on the Windows laptop through its existing Apache and Cloudflare Tunnel infrastructure.

## Local development

Requires Node.js 20.19+ (Node.js 22 LTS recommended).

```sh
npm ci
npm run dev
```

Open http://127.0.0.1:3004. The production service uses port 3003.

## Validate and build

```sh
npm test
npm run build
npm run typecheck
npm audit --audit-level=high
npm start
```

The build creates `.next/standalone` with the public files and Next.js static assets. `npm start` serves it on `127.0.0.1:3003`; stop any running hosted instance before using that command on the production port.

See [deployment instructions](deploy/README.md) for scheduled startup, releases, logging, DNS, backups, and rollback. The App Router supports server components, route handlers under `app/api/`, server actions, and future protected admin routes. Keep database credentials and private server code on the server. There is no database or admin panel required for the current enquiry website.

## GitHub Pages

GitHub Pages publishes only `pages-redirect/index.html` for the printed QR URL `https://buildwithcode915.github.io/banquet-static/`. Its custom-domain field must be empty, Pages must remain enabled with GitHub Actions as the source, and the redirect points to `https://shyamautsavhall.navdeepraushan.in/`. The separate CI workflow validates the server application on pushes and pull requests. Deployments to the laptop use `deploy/release.ps1`.

## Features

- Hero and gallery image sliders with optional play/pause, keyboard arrows, image selectors and touch swipe.
- Rotation pauses on keyboard focus and mouse hover; hidden-page and offscreen behavior avoids unnecessary work.
- 3D gallery tilt, animated highlights, entrance animations and reduced-motion support.
- Planning steps, native FAQ disclosures, phone/WhatsApp contact and map directions.
- Four local WebP inspiration images, clearly labelled as AI-generated rather than actual venue photos.

## Editing

- `app/page.tsx`: page sections and public business information.
- `components/image-slider.tsx`: hero/gallery slides and controls.
- `components/celebration-gallery.tsx`: 3D image cards and captions.
- `components/planning-guide.tsx`: planning steps and FAQ answers.
- `app/globals.css`: responsive layout and animations.
- `public/assets/images/`: images and generation provenance.
- `RESEARCH.md`: reference sites, design decisions and validation notes.

To add real venue photos, put them in `public/assets/images/` and update the slider and gallery entries, captions and alt text. Remove the inspiration label only for verified venue photos. The optional invitation component and `content/photos.ts` remain available for the alternate invitation design.

Business information and branding originally came from the Business OS public website. No unverified prices, capacity, reviews or amenities were added. The website is an enquiry experience, not an online booking or payment system.

The GitHub repository contains this companion website. Publishing code to GitHub runs CI and, for redirect changes, the Pages workflow. Deploy the production application separately on the laptop. All business materials and their generation scripts are tracked in `output/`.
