# Frontend — Next.js App

This app hosts the AR/VR viewer pages. Generated pages created by the backend are placed in `pages/` and components live in `components/`.

Development:
- `npm install`
- `npm run dev`

Important:
- Place generated components in `components/generated/` (Phase 3 builder writes files there).
- Ensure 3D models are available under `public/models/` so viewer can load them.
- Interaction engine modules (Phase 4) should be copied into `components/` or imported and bundled with your frontend.
