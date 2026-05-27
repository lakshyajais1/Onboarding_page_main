# New-User Onboarding Flow — NYX.Today

> A new-user activation experience designed to reduce drop-off and guide users to their first value moment faster.

**Role:** Product Development Associate at NYX.Today
**Ownership:** End-to-end — user research, flow design, frontend development
**Status:** Built, ready to deploy

---

## The Problem

NYX.Today's existing signup-to-activation path was fragmented — new users landed without clear next steps, scattered across multiple unconnected screens, and dropped off before connecting their first data source. The product's value (unified marketing analytics) was 4+ steps deep, and most users never got there.

## What I Built

A guided onboarding flow that maps the activation journey from signup to first meaningful interaction, with three core design principles:

| Principle | What it means |
|---|---|
| **Progressive disclosure** | Show only what the user needs at each step — no overwhelming forms |
| **Fast time-to-value** | Get users to a working dashboard within [X] steps, not a config marathon |
| **Reduce decision friction** | Smart defaults + clear primary actions on every screen |

---






# NYX Onboarding (React + TS)

Vite + React + TypeScript port of `nyx-onboarding-2.html`.

## Setup

```bash
npm install
npm run dev
```

Then open http://localhost:5173.

## Project layout

```
src/
  App.tsx                          # routes + provider
  main.tsx                         # entry point
  index.css                        # full stylesheet (verbatim from the original HTML)
  types.ts                         # OnboardingState shape + initial state
  api/
    onboarding.ts                  # ★ backend stubs — replace TODOs with real fetch calls
  state/
    OnboardingContext.tsx          # central state + actions + autosave
  components/
    Sidebar.tsx                    # stepper, progress bar, save pill
    ChipInput.tsx                  # reusable chip field (regions, competitors, keywords, interests)
    DualRangeSlider.tsx            # custom dual-handle slider for age range
    ActionsBar.tsx                 # back / save&exit / continue footer
    PageHeader.tsx                 # crumb + title + description block
    TargetGroupCard.tsx            # collapsible TG card
    ProductModal.tsx               # add-product dialog
  pages/
    WorkspacePage.tsx              # step 0
    BrandPage.tsx                  # step 1A — brand basics + regions + regulated
    MarketingPage.tsx              # step 1B — ads, spend, competitors
    TargetGroupPage.tsx            # step 2
    CreativePage.tsx               # step 3 — guide, colors, logo, fonts, keywords, products
    DonePage.tsx                   # success page
```

## Wiring up your backend

All API calls live in [src/api/onboarding.ts](src/api/onboarding.ts). Each
function is currently a stub that logs and resolves with mock data. Replace
the `TODO` block in each function with a real `fetch()` call.

The base URL comes from the env var `VITE_API_BASE_URL`. Copy `.env.example`
to `.env` and set it:

```bash
cp .env.example .env
# edit .env → VITE_API_BASE_URL=https://api.your-domain.com
```

The functions you need to implement:

| Function | When it's called | Suggested endpoint |
|---|---|---|
| `fetchBrandDetails(url)` | User clicks "Fetch details" on the brand page | `POST /onboarding/scrape` |
| `autosave(partial)` | Debounced after every state change (700ms) | `PATCH /onboarding/autosave` |
| `loadSavedOnboarding()` | Currently unused — wire into provider on mount to resume | `GET /onboarding/me` |
| `submitOnboarding(state)` | User clicks "Finish setup" | `POST /onboarding/submit` |
| `uploadFile(kind, file)` | Brand guide / logo upload on the creative page | `POST /uploads` (multipart) |

## Notes

- All styling comes from a single global `index.css` with CSS variables —
  no Tailwind, no CSS modules. Class names match the original HTML exactly.
- Field-level validation is local to each page; cross-page validation runs
  on "Continue".
- The autosave indicator in the sidebar reflects the `state.saving` flag
  from `OnboardingContext`.
# latest-onboarding-
