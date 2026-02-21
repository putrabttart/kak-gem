"""
============================================================
  google_auth.py – Google OAuth Automation Module
  Handles: open popup → email → password → speedbump
           → consent → challenge detection → post-login
  Requires: playwright.async_api (async only)
============================================================
"""

from __future__ import annotations

import asyncio
import logging
import re
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum, auto
from pathlib import Path
from typing import Any, Optional

from playwright.async_api import BrowserContext, Page, TimeoutError as PlaywrightTimeout

log = logging.getLogger(__name__)


# ==============================================================
#  STATUS ENUM + CONFIG DATACLASS
# ==============================================================

class AuthStatus(Enum):
    """Result of a google_login() or resolve_google_post_login() call."""
    SUCCESS            = auto()   # Login complete, redirected away from Google
    CHALLENGE_REQUIRED = auto()   # 2FA / passkey / phone verify — needs human
    ACCOUNT_LOCKED     = auto()   # Account disabled / access blocked
    WRONG_PASSWORD     = auto()   # Bad credentials
    TIMEOUT            = auto()   # max_steps exhausted without resolution
    UNKNOWN_ERROR      = auto()   # Unexpected exception


@dataclass
class GoogleAuthConfig:
    """
    Tuneable parameters passed to every google_auth function.
    Override per-call to customise timeouts, screenshot paths, etc.
    """
    max_steps:         int  = 25          # state-machine iteration limit
    step_timeout_ms:   int  = 8_000       # per-element wait (ms)
    nav_timeout_ms:    int  = 20_000      # page navigation wait (ms)
    screenshot_dir:    str  = "."         # where oauth_*.png files are saved
    enable_tracing:    bool = False        # Playwright trace recording
    trace_dir:         str  = "traces"    # trace output dir
    session_state_dir: str  = "sessions"  # storage_state JSON dir


# ==============================================================
#  SELECTOR CONSTANTS  (strings | ("role", {kwargs}) tuples)
# ==============================================================

# Texts / URL fragments that indicate a challenge is needed
_CHALLENGE_TEXTS = [
    "verify it's you", "2-step verification", "2fa", "passkey",
    "enter code", "verification code", "get a verification code",
    "confirm it's you", "check your phone", "tap yes",
    "approve sign-in", "approve your sign-in",
    "konfirmasi identitas", "verifikasi 2 langkah", "masukkan kode",
]

_WRONG_PASSWORD_TEXTS = [
    "wrong password", "incorrect password", "sandi salah",
    "that password is incorrect", "password yang anda masukkan salah",
]

_LOCKED_TEXTS = [
    "account has been disabled", "account suspended",
    "couldn't sign you in", "access blocked",
]

# URL + body-text signals for interstitials/speedbumps
_SPEEDBUMP_URL_KEYS  = ["speedbump", "gaplustos", "interstitial"]
_SPEEDBUMP_BODY_KEYS = [
    "selamat datang di akun baru", "welcome to your new account",
    "workspace for education", "dikelola oleh sekolah",
    "school manages this account", "managed by your school",
    "kebijakan internal sekolah", "google workspace for education",
]

_CONSENT_URL_KEYS = ["signin/oauth", "/consent", "accountchooser"]

# Speedbump confirm buttons — tried in order
_SPEEDBUMP_BTNS: list[tuple[str, Any]] = [
    ("role", dict(role="button", name=re.compile(
        r"saya mengerti|i understand|got it|accept|agree|lanjutkan|continue|setuju|ok",
        re.I,
    ))),
    ("css", "[jsname='LgbsSe']"),
    ("css", "[jsname='j6LnEc']"),
    ("css", "button.VfPpkd-LgbsSe"),
]

# OAuth consent screen "Allow" buttons — tried in order
_CONSENT_BTNS: list[tuple[str, Any]] = [
    ("role", dict(role="button", name=re.compile(r"allow|izinkan|continue|lanjutkan", re.I))),
    ("css", "button[jsname='LgbsSe']"),
    ("css", "#confirm"),
    ("css", "div.JYXaTc div.VfPpkd-RLmnJb"),
]


# ==============================================================
#  INTERNAL HELPERS
# ==============================================================

def _ts() -> str:
    """Return a compact timestamp string for filenames."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


async def _safe_body_text(page: Page) -> str:
    """Read document.body.innerText, return '' on any error."""
    try:
        return (await page.evaluate("document.body?.innerText ?? ''")).lower()
    except Exception:
        return ""


async def _try_click(
    page: Page,
    spec: tuple[str, Any] | str,
    timeout_ms: int,
) -> bool:
    """
    Click a locator identified by `spec`.
    spec can be:
      ("role", {role=..., name=...})  – get_by_role
      ("css", "selector")             – locator(selector)
      "selector"                      – locator(selector)  (shorthand)
    Returns True on success, False on any exception.
    """
    try:
        if isinstance(spec, tuple):
            kind, kwargs_or_sel = spec[0], spec[1]
            if kind == "role":
                loc = page.get_by_role(**kwargs_or_sel)
            else:
                loc = page.locator(kwargs_or_sel)
        else:
            loc = page.locator(spec)

        el = loc.first
        await el.wait_for(state="visible", timeout=timeout_ms)
        await el.scroll_into_view_if_needed()
        await el.click()
        return True
    except Exception:
        return False


async def _screenshot(page: Page, tag: str, cfg: GoogleAuthConfig) -> None:
    """Save a full-page screenshot to cfg.screenshot_dir (never raises)."""
    path = Path(cfg.screenshot_dir) / f"oauth_{tag}_{_ts()}.png"
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        await page.screenshot(path=str(path), full_page=True)
        log.warning("[OAuth] Screenshot saved: %s", path)
    except Exception as exc:
        log.debug("[OAuth] Screenshot failed: %s", exc)


# ==============================================================
#  PUBLIC API — STEP 1: open_google_oauth
# ==============================================================

async def open_google_oauth(
    page: Page,
    context: BrowserContext,
    cfg: Optional[GoogleAuthConfig] = None,
) -> Page:
    """
    Click 'Continue with Google' on the current page and return the
    Google login Page object (popup tab or same-tab redirect).

    Strategy:
      A) Wrap click inside context.expect_page() — catches popup windows.
      B) If no popup within timeout, wait for same-tab URL to reach
         accounts.google.com (redirect flow).
      C) Scan all existing tabs as final fallback.

    The returned page has set_default_timeout(cfg.step_timeout_ms) applied.
    """
    cfg = cfg or GoogleAuthConfig()

    # Locators for the "Continue with Google" button (priority order)
    google_btns = [
        page.get_by_role("button", name=re.compile(
            r"continue with google|lanjutkan dengan google", re.I
        )),
        page.get_by_text(re.compile(
            r"continue with google|lanjutkan dengan google", re.I
        )),
        page.locator("button:has-text('Google')"),
        page.locator("[data-testid='scroll-container'] button:nth-of-type(1)"),
    ]

    google_page: Optional[Page] = None

    # ── Strategy A: popup ──────────────────────────────────────────────────
    try:
        async with context.expect_page(timeout=12_000) as page_info:
            # Perform the actual click *inside* the context manager
            clicked = False
            for loc in google_btns:
                try:
                    await loc.first.wait_for(state="visible", timeout=5_000)
                    await loc.first.click()
                    clicked = True
                    break
                except Exception:
                    continue
            if not clicked:
                raise RuntimeError("No 'Continue with Google' button found.")

        google_page = await page_info.value
        await google_page.wait_for_load_state("domcontentloaded", timeout=cfg.nav_timeout_ms)
        log.info("[OAuth] Popup detected: %s", google_page.url[:80])

    except Exception as exc:
        log.info("[OAuth] No popup (%s). Checking for same-tab redirect …", exc)

    # ── Strategy B: same-tab redirect ─────────────────────────────────────
    if not google_page or "accounts.google.com" not in (google_page.url or ""):
        # Button may not have been clicked yet in the fallback path
        for loc in google_btns:
            try:
                await loc.first.wait_for(state="visible", timeout=4_000)
                await loc.first.click()
                break
            except Exception:
                continue
        try:
            await page.wait_for_url("**/accounts.google.com/**", timeout=cfg.nav_timeout_ms)
            google_page = page
            log.info("[OAuth] Same-tab redirect: %s", page.url[:80])
        except Exception:
            pass

    # ── Strategy C: scan open tabs ─────────────────────────────────────────
    if not google_page or "accounts.google.com" not in (google_page.url or ""):
        await asyncio.sleep(1.5)
        for p in context.pages:
            if "accounts.google.com" in (p.url or ""):
                google_page = p
                log.info("[OAuth] Found Google tab: %s", p.url[:80])
                break

    if not google_page:
        log.warning("[OAuth] Could not isolate Google page — using main page as fallback.")
        google_page = page

    google_page.set_default_timeout(cfg.step_timeout_ms)
    return google_page


# ==============================================================
#  PUBLIC API — STEP 2: google_login (state machine)
# ==============================================================

async def google_login(
    google_page: Page,
    email: str,
    password: str,
    cfg: Optional[GoogleAuthConfig] = None,
) -> AuthStatus:
    """
    Deterministic state-machine login loop.

    Iterates up to cfg.max_steps times. Each iteration identifies the
    current state from the page URL + body text and takes one action:

      account_chooser  → click 'Use another account'
      email_form       → fill email + Next
      password_form    → fill password + Next
      speedbump        → scroll + click confirm button
      consent          → click Allow / Continue
      challenge        → screenshot + return CHALLENGE_REQUIRED   (no bypass)
      locked           → screenshot + return ACCOUNT_LOCKED
      wrong_password   → screenshot + return WRONG_PASSWORD
      redirected_away  → return SUCCESS

    Credentials are never written to log output.
    """
    cfg = cfg or GoogleAuthConfig()
    T   = cfg.step_timeout_ms

    if cfg.enable_tracing:
        Path(cfg.trace_dir).mkdir(parents=True, exist_ok=True)
        try:
            await google_page.context.tracing.start(
                screenshots=True, snapshots=True, sources=True
            )
            log.info("[Login] Tracing started.")
        except Exception:
            pass

    try:
        for step in range(cfg.max_steps):
            await asyncio.sleep(0.4)           # brief settle between steps
            url  = google_page.url or ""
            body = await _safe_body_text(google_page)

            log.info("[Login step %02d] url=%s", step, url[:80])

            # ── Left Google already → success ─────────────────────────────
            if "accounts.google.com" not in url:
                log.info("[Login] Not on Google → SUCCESS")
                return AuthStatus.SUCCESS

            # ── Challenge / 2FA (no automation) ───────────────────────────
            if any(k in body for k in _CHALLENGE_TEXTS):
                log.warning("[Login] Challenge detected — manual action required. url=%s", url[:80])
                await _screenshot(google_page, "challenge", cfg)
                return AuthStatus.CHALLENGE_REQUIRED

            # ── Wrong password ─────────────────────────────────────────────
            if any(k in body for k in _WRONG_PASSWORD_TEXTS):
                log.error("[Login] Wrong password. url=%s", url[:80])
                await _screenshot(google_page, "wrong_password", cfg)
                return AuthStatus.WRONG_PASSWORD

            # ── Account locked / blocked ───────────────────────────────────
            if any(k in body for k in _LOCKED_TEXTS):
                log.error("[Login] Account locked. url=%s", url[:80])
                await _screenshot(google_page, "account_locked", cfg)
                return AuthStatus.ACCOUNT_LOCKED

            # ── Speedbump / interstitial ───────────────────────────────────
            is_speedbump = (
                any(k in url  for k in _SPEEDBUMP_URL_KEYS)
                or any(k in body for k in _SPEEDBUMP_BODY_KEYS)
            )
            if is_speedbump:
                log.info("[Login] Speedbump at step %d. url=%s", step, url[:80])
                try:
                    await google_page.evaluate(
                        "window.scrollTo(0, document.body.scrollHeight)"
                    )
                except Exception:
                    pass
                for spec in _SPEEDBUMP_BTNS:
                    if await _try_click(google_page, spec, T):
                        log.info("[Login]   Speedbump confirmed.")
                        try:
                            await google_page.wait_for_load_state(
                                "domcontentloaded", timeout=cfg.nav_timeout_ms
                            )
                        except Exception:
                            pass
                        break
                continue

            # ── Account chooser ─────────────────────────────────────────────
            try:
                chooser = google_page.get_by_text(
                    re.compile(r"use another account|gunakan akun lain", re.I)
                )
                await chooser.first.wait_for(state="visible", timeout=2_500)
                await chooser.first.click()
                log.info("[Login]   Account chooser: 'Use another account' clicked.")
                await google_page.wait_for_load_state(
                    "domcontentloaded", timeout=cfg.nav_timeout_ms
                )
                continue
            except Exception:
                pass

            # ── Email form ──────────────────────────────────────────────────
            try:
                email_loc = google_page.get_by_label(
                    re.compile(r"email|email or phone|email atau (nomor )?telepon", re.I)
                )
                await email_loc.first.wait_for(state="visible", timeout=2_500)
                await email_loc.first.fill(email)
                log.info("[Login]   Email field filled.")
                next_btn = google_page.get_by_role(
                    "button", name=re.compile(r"next|berikutnya", re.I)
                )
                await next_btn.first.click()
                await google_page.wait_for_load_state(
                    "domcontentloaded", timeout=cfg.nav_timeout_ms
                )
                continue
            except Exception:
                pass

            # ── Password form ───────────────────────────────────────────────
            try:
                pw_loc = google_page.get_by_label(
                    re.compile(r"^(enter your )?password|sandi|kata sandi", re.I)
                )
                await pw_loc.first.wait_for(state="visible", timeout=2_500)
                await pw_loc.first.fill(password)
                log.info("[Login]   Password field filled.")
                next_btn = google_page.get_by_role(
                    "button", name=re.compile(r"next|berikutnya", re.I)
                )
                await next_btn.first.click()
                await google_page.wait_for_load_state(
                    "domcontentloaded", timeout=cfg.nav_timeout_ms
                )
                continue
            except Exception:
                pass

            # ── Consent / OAuth scope screen ────────────────────────────────
            if any(k in url for k in _CONSENT_URL_KEYS):
                log.info("[Login] Consent screen at step %d.", step)
                for spec in _CONSENT_BTNS:
                    if await _try_click(google_page, spec, T):
                        log.info("[Login]   Consent confirmed.")
                        try:
                            await google_page.wait_for_load_state(
                                "domcontentloaded", timeout=cfg.nav_timeout_ms
                            )
                        except Exception:
                            pass
                        break
                continue

            # ── Unknown state — wait, then retry ───────────────────────────
            log.debug("[Login] No state matched at step %d; waiting 1.5 s.", step)
            await asyncio.sleep(1.5)

        # Exhausted all steps
        log.error("[Login] max_steps=%d reached without success.", cfg.max_steps)
        await _screenshot(google_page, "timeout", cfg)
        return AuthStatus.TIMEOUT

    finally:
        if cfg.enable_tracing:
            trace_path = Path(cfg.trace_dir) / f"trace_{_ts()}.zip"
            try:
                await google_page.context.tracing.stop(path=str(trace_path))
                log.info("[Login] Trace saved: %s", trace_path)
            except Exception:
                pass


# ==============================================================
#  PUBLIC API — STEP 3: resolve_google_post_login
# ==============================================================

async def resolve_google_post_login(
    context: BrowserContext,
    coursera_page: Page,
    cfg: Optional[GoogleAuthConfig] = None,
) -> bool:
    """
    After google_login() returns SUCCESS, some Google tabs may still show
    additional speedbumps or consent pages before the Coursera tab becomes
    active. This function polls all non-Coursera tabs and handles them until
    the Coursera tab is confirmed loaded.

    Returns True when the Coursera URL is confirmed, False on timeout.
    """
    cfg = cfg or GoogleAuthConfig()
    log.info("[PostLogin] Resolving post-login redirects (max %d rounds) …", cfg.max_steps)

    for _round in range(cfg.max_steps):
        await asyncio.sleep(1.0)
        handled = False

        for pg in list(context.pages):
            url = pg.url or ""
            if not url or url == "about:blank" or "coursera.org" in url:
                continue

            try:
                await pg.wait_for_load_state("domcontentloaded", timeout=5_000)
            except Exception:
                pass

            body = await _safe_body_text(pg)

            # ── Speedbump ────────────────────────────────────────────────
            if (
                any(k in url  for k in _SPEEDBUMP_URL_KEYS)
                or any(k in body for k in _SPEEDBUMP_BODY_KEYS)
            ):
                log.info("[PostLogin] Round %d: speedbump on %s", _round, url[:80])
                try:
                    await pg.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                except Exception:
                    pass
                for spec in _SPEEDBUMP_BTNS:
                    if await _try_click(pg, spec, cfg.step_timeout_ms):
                        log.info("[PostLogin]   Speedbump confirmed.")
                        try:
                            await pg.wait_for_load_state(
                                "domcontentloaded", timeout=cfg.nav_timeout_ms
                            )
                        except Exception:
                            pass
                        handled = True
                        break
                if handled:
                    break

            # ── Consent ──────────────────────────────────────────────────
            if any(k in url for k in _CONSENT_URL_KEYS):
                log.info("[PostLogin] Round %d: consent on %s", _round, url[:80])
                for spec in _CONSENT_BTNS:
                    if await _try_click(pg, spec, cfg.step_timeout_ms):
                        log.info("[PostLogin]   Consent confirmed.")
                        try:
                            await pg.wait_for_load_state(
                                "domcontentloaded", timeout=cfg.nav_timeout_ms
                            )
                        except Exception:
                            pass
                        handled = True
                        break
                if handled:
                    break

        if not handled:
            coursera_live = any("coursera.org" in (pg.url or "") for pg in context.pages)
            if coursera_live:
                log.info("[PostLogin] Coursera is live and no pending screens → done.")
                break
            log.debug("[PostLogin] Round %d: nothing handled, waiting …", _round)

    # Confirm Coursera page is loaded
    try:
        await coursera_page.wait_for_url("**/coursera.org/**", timeout=cfg.nav_timeout_ms)
        await coursera_page.wait_for_load_state("domcontentloaded", timeout=10_000)
        log.info("[PostLogin] Coursera confirmed: %s", coursera_page.url[:80])
        return True
    except Exception:
        log.warning("[PostLogin] Could not confirm Coursera URL in time.")
        return False


# ==============================================================
#  UTILITY — SESSION / STORAGE-STATE REUSE
# ==============================================================

async def load_or_create_session(
    playwright: Any,
    context_kwargs: dict,
    email: str,
    password: str,
    state_path: Optional[str] = None,
    cfg: Optional[GoogleAuthConfig] = None,
    headless: bool = False,
) -> tuple[Any, BrowserContext]:
    """
    Reuse a saved browser storage state if the file exists; otherwise run a
    headful login once, save the state, then return the context.

    The returned (browser, context) tuple must be closed by the caller.

    Example usage::

        async with async_playwright() as pw:
            browser, ctx = await load_or_create_session(
                pw,
                context_kwargs={"viewport": {"width": 1365, "height": 945}},
                email="me@gmail.com",
                password="s3cr3t",
                state_path="sessions/me.json",
            )
            page = await ctx.new_page()
            await page.goto("https://www.coursera.org/")
            # ... rest of automation ...
            await browser.close()
    """
    cfg = cfg or GoogleAuthConfig()

    if state_path is None:
        safe = re.sub(r"[^a-zA-Z0-9._-]", "_", email)
        state_path = str(Path(cfg.session_state_dir) / f"{safe}.json")

    sp = Path(state_path)

    # ── Load existing state ────────────────────────────────────────────────
    if sp.exists():
        log.info("[Session] Loading saved state: %s", sp)
        browser = await playwright.chromium.launch(headless=headless)
        ctx = await browser.new_context(storage_state=str(sp), **context_kwargs)
        return browser, ctx

    # ── No saved state: interactive headful login ──────────────────────────
    log.info("[Session] No saved state — running headful login for %s…", email.split("@")[0] + "@…")
    browser = await playwright.chromium.launch(headless=False)   # always visible
    ctx = await browser.new_context(**context_kwargs)
    page = await ctx.new_page()

    await page.goto("https://accounts.google.com/", wait_until="domcontentloaded")
    status = await google_login(page, email, password, cfg)

    if status == AuthStatus.SUCCESS:
        sp.parent.mkdir(parents=True, exist_ok=True)
        await ctx.storage_state(path=str(sp))
        log.info("[Session] State saved: %s", sp)
    else:
        log.error("[Session] Login returned %s — storage state NOT saved.", status.name)

    return browser, ctx
