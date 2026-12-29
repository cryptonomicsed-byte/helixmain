# GitHub SignWise inspection — cryptonomicsed-byte — 2026-12-23

Read-only via GitHub connector. No modifications, push, or spending.

## Exact match

### cryptonomicsed-byte/Sign-wise
- URL: https://github.com/cryptonomicsed-byte/Sign-wise
- Description: "Migrated from Bino-Elgua/Sign-wise"
- Language: TypeScript
- Created (this account): 2026-07-16T05:48:07Z; search index updated_at 2026-07-16T05:48:17Z
- Latest commit: `73463a1b165b36d3812611e030a652ff6c83535b` — "security: remove firebase configuration from git tracking and move to src" — 2026-04-03T00:06:36Z
- Public, not fork/archived, default branch `main`, 0 stars/forks, open issues count in search metadata 1 but issue list returned 0
- License: README says **MIT**, but **no LICENSE file in root** — add LICENSE file before relying on MIT grant publicly.

Variants searched: `SignWise` / `signwise` exact under account = 0; `sign` / `wise` found `Sign-wise`.

## What it actually is

**SignWise AI — contract analysis before signing, not an e-signature execution platform.**

README: "Your AI-powered legal bodyguard. Analyze contracts for red flags, hidden terms, and predatory language — before you sign."

Features:
- Document upload: drag-drop PDF/DOCX/PNG/JPG, 10MB, Firebase Storage
- AI analysis: Gemini 2.5 Flash (also Ollama engine per later commits) — red flags, hidden terms, risk rating
- Dashboard: real-time document history, risk stats, pagination
- Plan gating: Free 3/month, Pro $9/month unlimited, server-enforced
- Stripe billing: hosted Checkout, webhook plan management
- Auth: email/password + Google OAuth, protected routes
- PWA: installable, offline page, static caching
- Security: CSP, UID-scoped Firestore/Storage rules, rate limiting 10/hour, no client API keys, Stripe webhook signature validation

Cloud Functions: `analyzeDocument`, `analyzeWithOllama`, `createCheckoutSession`, `stripeWebhook`, `getUploadToken` (signed Storage URL), `deleteUserAccount`.

## Structure

- `src/components/` — AnalysisPage, ContractCreator, Dashboard, DocumentCard, DocumentUpload, EngineSelector, HomeDashboard, Layout, PlanGate, RedFlagCard, Settings/SettingsPage, **SignaturePad**, UpgradePrompt, UploadArea, auth/
- `src/context/AuthContext.tsx`, `src/hooks/` (useAnalysisLimit, usePlan), `src/services/` (documentService, firebase, geminiService, uploadService), `src/types/types.ts`, `src/App.tsx`, `src/index.tsx`
- `functions/src/index.ts` (23,220 B) — all Cloud Functions
- `public/` — PWA manifest, icons, service worker, offline page
- Root: README, package.json/lock, firebase.json, firestore.rules/indexes, storage.rules, .env.example, vite/tsconfig, migrated_prompt_history/

Note: README project structure lags code — ContractCreator, SignaturePad, EngineSelector, RedFlagCard, UploadArea, Dashboard exist but aren't all listed.

## E-signature-relevant code

### SignaturePad.tsx (4,089 B) — reusable UI, not legal e-sign
- Canvas signature capture, mouse + touch, 800×300, clear button
- Returns PNG data URL via `onSign(dataUrl)` on stroke end; `onClear` callback
- Copy: "Acknowledge Terms & Sign Here"; "By signing above, you confirm that you have reviewed the AI-generated audit trail and understand the identified risks."
- **Limits:** no document-hash binding, no signer identity proofing beyond app auth, no consent/ESIGN disclosure flow, no timestamp/audit trail, no tamper-evident seal, no PDF embedding. UI claims "Encrypted Signature Trace Active" but code shows no encryption — do not reuse that claim.
- Value: drop-in human signature capture component for the internal e-sign step, once wired to hash + identity + audit record.

### ContractCreator.tsx (5,358 B) — drafting/refinement UI
- Text editor with AI refine actions: standardize terms, simplify language, add 30-day termination clause (via `refineContract` in geminiService)
- "Prepare for E-Sign" button calls `onConfirm(content)` — hand-off point only; no signing backend behind it in inspected code.
- Value: assignment/authorization document drafting + refinement surface; agent could pre-fill, human edits, then SignaturePad.

### Other reusable pieces
- Auth (email/Google) + UID-scoped Firestore/Storage rules — signer identity + document isolation base
- Upload pipeline with validation, signed URL token function, document status lifecycle (pending → analyzing → complete/failed)
- AI clause/risk analysis — pre-sign review of assignment/authorization/DAO operating agreement; red-flag check before human signs
- Rate limiting, server-side plan gating, structured logging, Stripe webhook signature verification pattern
- Report download, dashboard/history, delete-account wipe

### Not present
- No ESIGN/UETA consent flow, identity proofing/KBA, passkey/MFA signing gate
- No document hash, audit certificate, tamper-evident PDF seal, or signature verification
- No multi-party signing order, reminders, or countersignature workflow
- No Nostr/SID/npub, IP assignment templates, USPTO packet, or DAO binding
- Code search for signature/e-sign/hash/audit/test returned 0 (index incomplete; SignaturePad/ContractCreator found by tree walk, so search index is unreliable here)

## Dependencies

Frontend: react ^19.2.3, react-dom, react-router-dom ^7.13.2, firebase ^12.11.0, @google/genai ^1.34.0, jszip 3.10.1; dev: vite ^6.2.0, typescript ~5.8.2, @vitejs/plugin-react.
Functions (Node 20): firebase-admin ^13, firebase-functions ^6.3, @google/genai, mammoth (DOCX), pdf-parse, stripe ^17.5.

## Completeness / tests

- Vertical slices committed Apr 2026: upload, AI analysis, dashboard/history, settings/profile, Stripe monetization, production hardening/Firebase deploy, Ollama engine.
- Scripts: dev/build/preview/lint (`tsc --noEmit`) only. **No test script, no test files found in tree walk.**
- Completeness: functional contract-review SaaS slice; e-sign is UI fragments (pad + prepare button), not a signing system. Deployment state not verified in this read-only pass.

## Reuse fit: ip-layer + SID/npub + Wyoming DAO

| Need | Sign-wise provides | Still build |
|---|---|---|
| Human internal e-sign (conception/assignment/authorization) | SignaturePad UI, auth, upload, document record | Hash binding, ESIGN consent, identity proofing, audit trail, timestamp |
| Agent countersignature | Nothing | SID/npub signing via ip-layer kind-1902 Attestation |
| Provenance | Document history/status in Firestore | ip-layer Creation Receipt kind-1901, hash-only private mode |
| Pre-sign risk review | AI red-flag/hidden-terms analysis, ContractCreator refine | Assignment/DAO/USPTO-specific templates + prompts |
| Legal owner wrapper | Stripe/billing, user accounts | Wyoming DAO LLC assignment record; human/attorney USPTO gate |

**Recommendation:** reuse Sign-wise as the human-facing signing/review front door — SignaturePad + ContractCreator + auth/upload/analysis — and wire its `onSign`/`onConfirm` outputs into ip-layer attestation events (human e-sign record hash + agent npub countersignature). Do not present Sign-wise alone as legally compliant e-signature; add ESIGN consent, document-hash binding, identity proofing, and audit certificate first. Add LICENSE file to match README MIT. Firebase dependency is the main portability cost if the stack moves off Firebase.
