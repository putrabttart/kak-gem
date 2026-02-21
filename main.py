"""
============================================================
  Bot Klaim Otomatis - Google AI Coursera Certificate
  Referensi: record claim gemini 3b.js
  Library: Playwright (Python) + Requests
  VCC: Luhn Generator dengan BIN 6224792557858
============================================================
"""

import asyncio
import logging
import os
import random
import re
from datetime import datetime
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeout
from google_auth import (
    AuthStatus,
    GoogleAuthConfig,
    google_login,
    load_or_create_session,
    open_google_oauth,
    resolve_google_post_login,
)

# ─── KONFIGURASI ──────────────────────────────────────────
COURSERA_URL = (
    "https://www.coursera.org/google-certificates/google-ai"
    "?irclickid=W7HVoJQM3xycT8uSdBVaZQHVUkux5jQK1yHpxE0&irgwc=1&af"
)
BIN           = "6224792557858"   # BIN prefix kartu VCC
ACCOUNTS_FILE = "akunt.txt"
CLAIMED_FILE  = "claimed.txt"
HEADLESS      = False             # False = tampilkan browser
DEFAULT_TIMEOUT = 30_000          # ms
SHORT_TIMEOUT   = 10_000          # ms
# ──────────────────────────────────────────────────────────

# ─── LOGGING ──────────────────────────────────────────────
logging.basicConfig(
    level=logging.WARNING,
    format="%(asctime)s  %(levelname)-7s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger(__name__)


# ==============================================================
#  UTILITAS VCC – Luhn Algorithm
# ==============================================================

def luhn_checksum(number: str) -> bool:
    """Verifikasi angka kartu dengan algoritma Luhn."""
    digits = [int(d) for d in number]
    odd_digits = digits[-1::-2]
    even_digits = digits[-2::-2]
    total = sum(odd_digits)
    for d in even_digits:
        total += sum(divmod(d * 2, 10))
    return total % 10 == 0


def luhn_check_digit(partial: str) -> int:
    """Hitung digit check Luhn untuk partial number."""
    for check in range(10):
        if luhn_checksum(partial + str(check)):
            return check
    return 0


def generate_card_number(bin_prefix: str, length: int = 16) -> str:
    """Generate nomor kartu valid berdasarkan BIN menggunakan Luhn."""
    fill_length = length - len(bin_prefix) - 1
    random_part = "".join([str(random.randint(0, 9)) for _ in range(fill_length)])
    partial = bin_prefix + random_part
    check = luhn_check_digit(partial)
    return partial + str(check)


def generate_vcc(bin_prefix: str = BIN) -> dict:
    """Generate VCC data lengkap secara lokal dengan Luhn."""
    card_number = generate_card_number(bin_prefix)
    month = str(random.randint(1, 12)).zfill(2)
    year  = str(random.randint(27, 34))
    cvv   = str(random.randint(100, 999))
    return {
        "number":  card_number,
        "expiry":  f"{month}/{year}",   # format MM/YY untuk Stripe
        "month":   month,
        "year":    year,
        "cvv":     cvv,
    }


# ==============================================================
#  BACA AKUN DARI FILE
# ==============================================================

def read_accounts(filepath: str = ACCOUNTS_FILE) -> list[tuple[str, str]]:
    """Baca akun dari file format email:password."""
    accounts = []
    if not os.path.exists(filepath):
        print(f"[ERROR] File {filepath} tidak ditemukan.")
        print("        Buat file dengan format: email@gmail.com:password")
        return accounts
    with open(filepath, "r", encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" not in line:
                print(f"[WARN] Baris {lineno} format salah (harus email:password): {line}")
                continue
            email, password = line.split(":", 1)
            accounts.append((email.strip(), password.strip()))
    return accounts


# ==============================================================
#  SIMPAN HASIL CLAIM
# ==============================================================

def save_claimed(email: str, claimed_url: str):
    """Simpan URL claim ke claimed.txt."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {email} | {claimed_url}\n"
    with open(CLAIMED_FILE, "a", encoding="utf-8") as f:
        f.write(line)
    print(f"\n{'='*60}")
    print(f"  ✅  CLAIM BERHASIL!")
    print(f"      Email : {email}")
    print(f"      URL   : {claimed_url}")
    print(f"{'='*60}\n")


# ==============================================================
#  HELPER: KLIK DENGAN BERBAGAI FALLBACK SELECTOR
# ==============================================================

async def try_click(page_or_frame, selectors: list[str],
                    timeout: int = SHORT_TIMEOUT, description: str = "elemen"):
    """Coba klik menggunakan daftar selector; gunakan yang pertama berhasil."""
    last_err = None
    for sel in selectors:
        try:
            await page_or_frame.wait_for_selector(sel, timeout=timeout, state="visible")
            await page_or_frame.click(sel, timeout=timeout)
            return True
        except Exception as e:
            last_err = e
            continue
    print(f"  [WARN] Gagal klik {description}: {last_err}")
    return False


async def try_fill(page_or_frame, selectors: list[str], value: str,
                   timeout: int = SHORT_TIMEOUT, description: str = "input"):
    """Coba isi field menggunakan daftar selector."""
    last_err = None
    for sel in selectors:
        try:
            await page_or_frame.wait_for_selector(sel, timeout=timeout, state="visible")
            await page_or_frame.fill(sel, value, timeout=timeout)
            return True
        except Exception as e:
            last_err = e
            continue
    print(f"  [WARN] Gagal mengisi {description}: {last_err}")
    return False


async def wait_for_url_pattern(page, url_pattern: str, timeout: int = DEFAULT_TIMEOUT):
    """Tunggu URL halaman berubah sesuai pola."""
    try:
        await page.wait_for_url(url_pattern, timeout=timeout)
        return True
    except PlaywrightTimeout:
        return False


# ==============================================================
#  MAIN AUTOMATION WORKFLOW
# ==============================================================

async def run_claim(playwright, email: str, password: str, vcc: dict) -> bool:
    """Jalankan satu siklus klaim untuk satu akun. Return True jika berhasil."""

    print(f"\n[{email}]")
    print(f"  VCC : {vcc['number']} {vcc['expiry']} {vcc['cvv']}")

    browser = await playwright.chromium.launch(
        headless=HEADLESS,
        args=[
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--disable-blink-features=AutomationControlled",
            "--start-maximized",
            # Nonaktifkan terjemahan otomatis Chrome agar tidak muncul
            # popup pemilihan bahasa yang memblokir alur login Google
            "--disable-features=Translate,TranslateUI",
            "--lang=en-US",
        ],
    )
    context = await browser.new_context(
        viewport={"width": 1365, "height": 945},
        user_agent=(
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        ),
    )
    page = await context.new_page()
    page.set_default_timeout(DEFAULT_TIMEOUT)

    claimed_url = None

    try:
        # ── STEP 1: Buka halaman Coursera ──────────────────────
        print("[1] Coursera...")
        await page.goto(COURSERA_URL, wait_until="domcontentloaded", timeout=45_000)
        await page.wait_for_timeout(2000)

        # ── STEP 2: Klik tombol Enroll ─────────────────────────
        print("[2] Enroll...")
        await try_click(page, [
            "section.css-oe48t8 [data-test='enroll-button-label']",
            "[data-test='enroll-button-label']",
            ":text('Enroll')",
            ":text('Daftar')",
        ], timeout=15_000, description="Enroll")
        await page.wait_for_timeout(2000)

        # ── STEP 3-8: Google OAuth (open → login → post-login) ────────────
        print("[3-8] Google login...")
        auth_cfg = GoogleAuthConfig(
            max_steps=25,
            step_timeout_ms=8_000,
            nav_timeout_ms=20_000,
            screenshot_dir=".",
            enable_tracing=False,
        )
        # Step 3: click 'Continue with Google' and capture the Google tab
        google_page = await open_google_oauth(page, context, cfg=auth_cfg)
        log.info("[main] Google page: %s", google_page.url[:80])

        # Steps 4-7: state-machine (chooser→email→password→speedbump→consent)
        status = await google_login(google_page, email, password, cfg=auth_cfg)
        if status == AuthStatus.CHALLENGE_REQUIRED:
            raise RuntimeError(
                f"2FA/passkey challenge for {email.split('@')[0]}@… — manual action required."
            )
        if status != AuthStatus.SUCCESS:
            raise RuntimeError(f"Google login failed: {status.name}")

        # Step 8: resolve any remaining speedbumps/consent until Coursera loads
        await resolve_google_post_login(context, page, cfg=auth_cfg)

        # ── STEP 9: Klik Start Free Trial (modal) ─────────────
        print("[9] Start Free Trial...")
        await try_click(page, [
            "#rc-TopLevelModal button",
            "[data-testid='subscription-enroll-modal'] button",
            ":text('Start Free Trial')",
            ":text('Mulai Uji Coba Gratis')",
            "button:has-text('Free Trial')",
        ], timeout=15_000, description="Start Free Trial (modal)")
        await page.wait_for_timeout(3000)

        # ── STEP 10: Pilih Negara Pakistan ──────────────────
        print("[10] Pakistan...")
        await page.wait_for_timeout(500)
        clicked_country = await try_click(page, [
            "div.Select-placeholder",
            "#react-select-cc-country--value",
            "[id*='react-select'][id*='country'] div",
            ":text('Select your country')",
            "[class*='Select-control']",
        ], timeout=12_000, description="dropdown negara")
        await page.wait_for_timeout(800)

        # Isi field pencarian negara
        filled_country = await try_fill(page, [
            "#cc-country",
            "[class*='Select-input'] input",
            "div.Select-input input",
            "input[id*='country']",
        ], "pakistan", description="input negara")
        await page.wait_for_timeout(1200)

        # Tunggu opsi Pakistan muncul di dropdown, lalu klik
        try:
            option_sel = (
                "[class*='Select-option']:has-text('Pakistan'), "
                ".Select-option:has-text('Pakistan'), "
                "[role='option']:has-text('Pakistan'), "
                "div[class*='option']:has-text('Pakistan')"
            )
            await page.wait_for_selector(option_sel, timeout=6000, state="visible")
            await page.click(option_sel)
            print("  [+] Pakistan dipilih via klik opsi dropdown")
        except Exception:
            # Fallback: tekan Enter untuk memilih opsi pertama
            await page.keyboard.press("Enter")
            print("  [i] Pakistan dipilih via Enter")
        await page.wait_for_timeout(2000)

        # ── STEP 11: Isi Data Kartu di Stripe iframe ──────────
        print("[11] Stripe iframe...")

        # Poll page.frames — lebih cepat dari wait_for_selector yang
        # tidak dapat melihat src cross-origin iframe secara reliable.
        stripe_frame = None
        for _poll in range(20):           # max ~10 s  (20 × 0.5 s)
            stripe_frame = _find_stripe_payment_frame(page.frames)
            if stripe_frame:
                break
            await asyncio.sleep(0.5)

        if stripe_frame:
            print(f"  [+] frame: ...{stripe_frame.url.split('?')[0][-55:]}")
            await _fill_stripe_frame(stripe_frame, vcc, page)
        else:
            print("  [i] frame_locator fallback...")
            try:
                outer_fl  = page.frame_locator("iframe[src*='stripe.com']").first
                inner_fl  = outer_fl.frame_locator("iframe[src*='elements-inner-payment']")
                target_fl = inner_fl if inner_fl else outer_fl

                await target_fl.locator("#payment-numberInput").wait_for(timeout=15_000)
                await target_fl.locator("#payment-numberInput").click()
                await target_fl.locator("#payment-numberInput").type(vcc["number"], delay=60)
                await page.keyboard.press("Tab")
                await page.wait_for_timeout(400)
                await target_fl.locator("#payment-expiryInput").type(vcc["expiry"], delay=60)
                await page.keyboard.press("Tab")
                await page.wait_for_timeout(400)
                await target_fl.locator("#payment-cvcInput").type(vcc["cvv"], delay=60)
                print("  [+] kartu diisi via frame_locator")
            except Exception as e:
                print(f"  [ERROR] Stripe: {e}")
                raise

        await page.wait_for_timeout(1000)

        # ── STEP 12: Klik Start Free Trial (konfirmasi bayar) ──
        print("[12] Start Free Trial (bayar)...")
        await try_click(page, [
            "#rendered-content div:nth-of-type(4) button",
            "[data-testid='social-proof-payments-page-container'] button",
            ":text('Start Free Trial')",
            ":text('Mulai Uji Coba Gratis')",
            "button:has-text('Start Free')",
        ], timeout=15_000, description="Start Free Trial (bayar)")
        await page.wait_for_timeout(4000)

        # ── STEP 12b: Deteksi error pembayaran → refresh + baca halaman ──
        print("[12b] Post-payment check...")
        await _handle_post_payment(page, context)

        # ── STEP 13: Klik Start the course (muncul saat sukses langsung) ──
        print("[13] Start the course...")
        await try_click(page, [
            "div.css-7gfojk button",
            "[data-testid='day-one-onboarding-modal'] button",
            ":text('Start the course')",
            ":text('Mulai kursus')",
        ], timeout=15_000, description="Start the course")
        await page.wait_for_timeout(2000)

        # ── STEP 14: Klik Continue ────────────────────────────
        print("[14] Continue...")
        await try_click(page, [
            ":text('Continue')",
            ":text('Lanjutkan')",
            "[data-testid='scroll-container'] div:nth-of-type(3) button span",
            "button:has-text('Continue')",
        ], timeout=10_000, description="Continue")
        await page.wait_for_timeout(2000)

        # ── STEP 15: Klik Accordion Week/Module 2 (index ke-2) ────────
        print("[15] Module 2 accordion...")
        # Referensi recording: accordion ke-2 berisi item Redeem.
        # page.locator().nth(1) = elemen ke-2 (index 0-based).
        accordion_found = False
        try:
            loc = page.locator("[id$='-accordion-header'] > div")
            await loc.nth(1).wait_for(state="visible", timeout=10_000)
            await loc.nth(1).click()
            accordion_found = True
            print("  [+] Accordion Module 2 diklik via nth(1)")
        except Exception:
            # Fallback: coba accordion manapun yang masih collapsed
            try:
                loc = page.locator("[id$='-accordion-header'] > div")
                await loc.first.wait_for(state="visible", timeout=5_000)
                await loc.first.click()
                accordion_found = True
                print("  [i] Accordion fallback diklik via first")
            except Exception as e:
                print(f"  [WARN] Accordion tidak ditemukan: {e}")
        await page.wait_for_timeout(1500)

        # ── STEP 16: Klik Redeem your Google ──────────────────
        print("[16] Redeem...")
        # Urutan selector sesuai referensi recording (accordion panel ke-2, list item ke-3)
        await try_click(page, [
            "div.css-7yp8ma > div > div:nth-of-type(2) li:nth-of-type(3) div.css-u7fh1q",
            ":text('Redeem your Google')",
            ":text('Redeem')",
            "div.css-u7fh1q:has-text('Redeem')",
            "[class*='css-7yp8ma'] li:nth-of-type(3) a",
            "[class*='css-7yp8ma'] li:nth-of-type(3) div[class*='css-u7fh1q']",
        ], timeout=15_000, description="Redeem your Google")
        await page.wait_for_timeout(2000)

        # ── STEP 17: Centang I agree ──────────────────────────
        print("[17] I agree...")
        await try_click(page, [
            ":text('I agree to use')",
            "[id*='base-label-text']:has-text('I agree')",
            "label:has-text('I agree')",
            "input[type='checkbox']",
        ], timeout=10_000, description="I agree checkbox")
        await page.wait_for_timeout(1000)

        # ── STEP 18: Klik Launch App → buka tab baru ──────────
        print("[18] Launch app...")
        new_tab = None
        try:
            async with context.expect_page(timeout=15_000) as new_tab_info:
                await try_click(page, [
                    "[data-testid='lti-launch-form'] button",
                    ":text('Launch app')",
                    ":text('Launch App')",
                    "button:has-text('Launch')",
                    "[data-testid='main-content-row'] button",
                ], timeout=10_000, description="Launch App")
            new_tab = await new_tab_info.value
        except Exception as e:
            print(f"  [WARN] Tidak dapat mendeteksi tab baru via expect_page: {e}")
            # Cek apakah tab baru sudah muncul
            await page.wait_for_timeout(3000)
            for p in context.pages:
                if "google-career-certificates" in p.url or "saritasa" in p.url or "ai-pro" in p.url:
                    new_tab = p
                    break

        if not new_tab:
            # Coba sekali lagi deteksi tabs
            await page.wait_for_timeout(3000)
            for p in context.pages:
                if p != page and p.url != "about:blank" and "coursera.org" not in p.url:
                    new_tab = p
                    print(f"  [i] Tab baru ditemukan: {p.url}")
                    break

        # ── STEP 19: Ambil URL dari tab baru ──────────────────
        if new_tab:
            await new_tab.wait_for_load_state("domcontentloaded", timeout=20_000)
            await new_tab.wait_for_timeout(2000)

            # URL tab baru ini sendiri mungkin sudah merupakan link yang harus disimpan
            tab_url = new_tab.url
            print(f"  [i] URL tab: {tab_url}")

            # Coba ambil link dari dalam konten halaman seperti di record
            extracted_url = None
            try:
                # Di record: klik div.content > div kemudian Ctrl+C
                # Kemungkinan ada <a> dalam div.content > div
                link_el = await new_tab.query_selector("div.content > div a")
                if link_el:
                    extracted_url = await link_el.get_attribute("href")
                    if extracted_url and not extracted_url.startswith("http"):
                        extracted_url = None

                # Jika tidak ada link, coba ambil text dari div.content > div
                if not extracted_url:
                    text_el = await new_tab.query_selector("div.content > div")
                    if text_el:
                        inner_text = await text_el.inner_text()
                        # Cari URL dalam teks
                        urls_found = re.findall(
                            r"https?://[^\s\n\r\t\"'<>]+", inner_text
                        )
                        if urls_found:
                            extracted_url = urls_found[0]

                # Jika masih kosong, gunakan URL tab itu sendiri
                if not extracted_url:
                    extracted_url = tab_url

            except Exception as e:
                print(f"  [WARN] Gagal extract URL dari konten: {e}")
                extracted_url = tab_url

            claimed_url = extracted_url
            save_claimed(email, claimed_url)
        else:
            print("  [ERROR] Tab baru tidak terdeteksi setelah Launch App.")
            return False

    except PlaywrightTimeout as e:
        print(f"\n  [ERROR] Timeout: {e}")
        return False
    except Exception as e:
        print(f"\n  [ERROR] Error tidak terduga: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        try:
            await page.wait_for_timeout(1500)
        except Exception:
            pass
        try:
            await browser.close()
        except Exception:
            pass

    return claimed_url is not None


# ==============================================================
#  HELPER: HANDLE POST-PAYMENT PAGE
# ==============================================================

async def _handle_post_payment(page, context):
    """After clicking Start Free Trial: detect error/modals and handle sequentially."""
    import asyncio as _asyncio

    ERROR_KEYS = [
        "sorry, there was a problem",
        "there was a problem processing",
        "payment could not be processed",
        "kartu Anda ditolak",
        "your card was declined",
    ]
    print("[POST-PAY] Starting post-payment handler …")

    for attempt in range(6):
        await _asyncio.sleep(2)
        try:
            body_text = (await page.evaluate("document.body.innerText")).lower()
        except Exception:
            body_text = ""
        url = page.url or ""
        print(f"[POST-PAY] Attempt {attempt}: url={url[:60]}")

        # Error detected → refresh
        if any(k in body_text for k in ERROR_KEYS):
            print("[POST-PAY]   Payment error detected → reloading page")
            try:
                await page.reload(wait_until="domcontentloaded")
            except Exception:
                pass
            await _asyncio.sleep(2)
            continue

        # "Join Course" modal
        try:
            btn = await page.wait_for_selector("button:has-text('Join Course')", timeout=2500)
            if btn:
                await btn.click()
                print("[POST-PAY]   Clicked 'Join Course'")
                await _asyncio.sleep(1.5)
                continue
        except Exception:
            pass

        # "Start Learning" button
        try:
            btn = await page.wait_for_selector("button:has-text('Start Learning')", timeout=2500)
            if btn:
                await btn.click()
                print("[POST-PAY]   Clicked 'Start Learning'")
                await _asyncio.sleep(1.5)
                continue
        except Exception:
            pass

        # "Start the course" button
        try:
            btn = await page.wait_for_selector("button:has-text('Start the course')", timeout=2500)
            if btn:
                await btn.click()
                print("[POST-PAY]   Clicked 'Start the course'")
                await _asyncio.sleep(1.5)
                continue
        except Exception:
            pass

        # Nothing more to handle
        print("[POST-PAY]   No action needed — exiting handler.")
        break

    print("[POST-PAY] Post-payment handler complete.")


# ==============================================================
#  HELPER: CARI STRIPE FRAME SECARA REKURSIF
# ==============================================================

def _find_stripe_payment_frame(frames):
    """Cari frame input kartu Stripe yang spesifik (elements-inner-payment).
    page.frames sudah flat sehingga tidak perlu rekursi.
    """
    # Pass 1: cari URL yang paling spesifik (elements-inner-payment)
    for frame in frames:
        url = frame.url or ""
        if "stripe.com" in url and "elements-inner-payment" in url:
            return frame
    # Pass 2: fallback — frame stripe.com dengan 'payment' di URL
    for frame in frames:
        url = frame.url or ""
        if "stripe.com" in url and "payment" in url and "controller" not in url:
            return frame
    return None


# ==============================================================
#  HELPER: ISI STRIPE FRAME
# ==============================================================

async def _fill_stripe_frame(frame, vcc: dict, page):
    """Isi field kartu kredit di dalam Stripe iframe.
    Gunakan page.keyboard untuk Tab karena Frame tidak punya .keyboard.
    """
    CARD_SELS   = ["#payment-numberInput", "input[autocomplete='cc-number']", "input[name='cardnumber']"]
    EXPIRY_SELS = ["#payment-expiryInput", "input[autocomplete='cc-exp']",    "input[name='exp-date']"]
    CVC_SELS    = ["#payment-cvcInput",    "input[autocomplete='cc-csc']",     "input[name='cvc']"]

    async def fill_field(selectors, value, label):
        for sel in selectors:
            try:
                el = await frame.wait_for_selector(sel, timeout=8000, state="visible")
                if el:
                    await el.click()
                    await asyncio.sleep(0.2)
                    await el.type(value, delay=60)
                    print(f"  [+] {label}: {value}")
                    return True
            except Exception:
                continue
        print(f"  [WARN] skip {label}")
        return False

    await fill_field(CARD_SELS,   vcc["number"],  "Card number")
    await page.keyboard.press("Tab")
    await asyncio.sleep(0.5)
    await fill_field(EXPIRY_SELS, vcc["expiry"],  "Expiry")
    await page.keyboard.press("Tab")
    await asyncio.sleep(0.5)
    await fill_field(CVC_SELS,    vcc["cvv"],     "CVV")


# ==============================================================
#  ENTRY POINT
# ==============================================================

async def main():
    print("=" * 60)
    print("   Bot Klaim Otomatis - Google AI Coursera Certificate")
    print("=" * 60)

    accounts = read_accounts()
    if not accounts:
        print("[STOP] Tidak ada akun yang valid di akunt.txt")
        print("       Tambahkan akun dengan format: email@gmail.com:password")
        return

    print(f"\n[i] Total akun ditemukan: {len(accounts)}")
    print(f"[i] VCC BIN: {BIN}")
    print(f"[i] Output akan disimpan ke: {CLAIMED_FILE}\n")

    success_count = 0
    fail_count    = 0

    async with async_playwright() as playwright:
        for idx, (email, password) in enumerate(accounts, 1):
            print(f"\n[{idx}/{len(accounts)}] Memproses akun: {email}")

            vcc = generate_vcc(BIN)
            print(f"  [VCC] {vcc['number']} | {vcc['expiry']} | {vcc['cvv']}")

            success = await run_claim(playwright, email, password, vcc)

            if success:
                success_count += 1
                print(f"  [✓] Berhasil! ({success_count} success, {fail_count} fail)")
            else:
                fail_count += 1
                print(f"  [✗] Gagal.   ({success_count} success, {fail_count} fail)")

            # Jeda antar akun
            if idx < len(accounts):
                delay = random.randint(5, 10)
                print(f"\n  [i] Jeda {delay} detik sebelum akun berikutnya...")
                await asyncio.sleep(delay)

    print("\n" + "=" * 60)
    print(f"  SELESAI  |  Berhasil: {success_count}  |  Gagal: {fail_count}")
    print(f"  Hasil disimpan di: {CLAIMED_FILE}")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
