"""Sign-in (milestone 10): Neon Auth as the OAuth server, this API as the protected resource.

The Android app runs the authorization-code flow with PKCE against Neon Auth. Neon Auth sends
the browser to the login and consent pages served here (they must be on a trusted domain), and
finally back to /auth/callback, which Android hands to the app (an App Link). The app then
calls this API with the access token: a JWT signed by Neon Auth (EdDSA), whose issuer is the
branch's Auth URL and whose audience is this API.

Nothing here is secret: the issuer, the API identifier and the app's public client id are all
public. They can be changed with environment variables.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Annotated, Literal

import jwt
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel, Field

ISSUER = os.environ.get(
    "AUTH_ISSUER",
    "https://ep-red-cake-bg9e3o5e.neonauth.c-9.eu-central-1.aws.neon.tech/neondb/auth",
)
RESOURCE = os.environ.get("API_RESOURCE", "https://superfreetracker-api.onrender.com")
APP_PACKAGE = os.environ.get("APP_PACKAGE", "il.superfreetracker.superfreetracker")
# The release key's SHA-256 (public): lets Android open /auth/callback in the app.
APP_SHA256 = os.environ.get(
    "APP_SHA256",
    "29:C2:E5:98:A7:01:BD:18:BB:D2:26:22:02:4A:49:F1:72:D5:A7:D5:36:3A:7A:BC:75:09:4A:C4:C9:0E:F5:C7",
)


@dataclass(frozen=True)
class User:
    id: str
    email: str | None = None
    name: str | None = None


class TokenVerifier:
    """Checks the signature (Neon Auth's published keys), the issuer, the audience and expiry."""

    def __init__(self, issuer: str = ISSUER, audience: str = RESOURCE, jwk_client=None):
        self.issuer = issuer
        self.audience = audience
        self.jwks = jwk_client or jwt.PyJWKClient(
            f"{issuer}/.well-known/jwks.json", cache_keys=True, lifespan=3600
        )

    def verify(self, token: str) -> User:
        try:
            key = self.jwks.get_signing_key_from_jwt(token).key
            claims = jwt.decode(
                token,
                key,
                algorithms=["EdDSA"],
                issuer=self.issuer,
                audience=self.audience,
                options={"require": ["exp", "iss", "aud", "sub"]},
                leeway=30,
            )
        except (jwt.PyJWTError, jwt.PyJWKClientError) as exc:
            raise HTTPException(401, "invalid or expired sign-in") from exc
        return User(id=str(claims["sub"]), email=claims.get("email"), name=claims.get("name"))


def get_verifier(request: Request) -> TokenVerifier:
    v = getattr(request.app.state, "verifier", None)
    if v is None:
        v = request.app.state.verifier = TokenVerifier()
    return v


def current_user(
    request: Request, verifier: Annotated[TokenVerifier, Depends(get_verifier)]
) -> User:
    header = request.headers.get("authorization", "")
    scheme, _, token = header.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise HTTPException(401, "sign in first", headers={"WWW-Authenticate": "Bearer"})
    return verifier.verify(token.strip())


CurrentUser = Annotated[User, Depends(current_user)]


class ListEntry(BaseModel):
    product_id: int
    name_he: str = Field(max_length=200)
    qty: int = Field(ge=1, le=99)


class SavedSettings(BaseModel):
    """What follows the user to another phone. Location stays on the phone."""

    language: Literal["", "he", "en"] = ""
    theme: Literal["system", "light", "dark"] = "system"
    radius_km: float = Field(default=5, ge=1, le=25)
    clubs: list[int] = Field(default_factory=list, max_length=50)
    include_drugstores: bool = True  # Super-Pharm in comparisons and deals
    items: list[ListEntry] = Field(default_factory=list, max_length=200)


# --- pages ----------------------------------------------------------------------------------

router = APIRouter()

_STYLE = """
:root{color-scheme:light dark;--brand:#0E7C5A}
body{font-family:system-ui,sans-serif;margin:0;min-height:100vh;display:grid;place-items:center;
background:Canvas;color:CanvasText}
main{max-width:420px;width:100%;padding:24px;box-sizing:border-box}
h1{font-size:1.5rem;margin:0 0 8px}p{line-height:1.5;opacity:.85}
button,a.btn{display:flex;gap:10px;align-items:center;justify-content:center;width:100%;
min-height:52px;border-radius:14px;font-size:1.05rem;border:0;cursor:pointer;margin-top:12px;
text-decoration:none;box-sizing:border-box}
.primary{background:var(--brand);color:#fff}.secondary{background:transparent;color:inherit;
border:1px solid #8888}
ul{padding-inline-start:20px;line-height:1.7}
#err{display:none;margin-top:16px;padding:12px;border-radius:12px;background:#b3261e22;
white-space:pre-wrap;font-size:.85rem}
.spin{opacity:.7}
form{margin:0}label{display:block;margin-top:12px;font-size:.9rem}
input{display:block;width:100%;min-height:48px;margin-top:4px;padding:0 12px;font-size:1rem;
border-radius:12px;border:1px solid #8888;background:transparent;color:inherit;
box-sizing:border-box}
.or{display:flex;align-items:center;gap:12px;margin:20px 0 4px;opacity:.7}
.or::before,.or::after{content:"";flex:1;border-top:1px solid #8888}
.link{background:none;border:0;color:var(--brand);min-height:44px;margin-top:4px;font-size:1rem}
#note{display:none;margin-top:16px;padding:12px;border-radius:12px;background:#0E7C5A22}
"""

_TEXT = {
    "en": {
        "title": "Sign in to SuperFreeTracker",
        "why": "Keep your list, clubs and settings when you change phones.",
        "google": "Continue with Google",
        "wait": "Just a moment…",
        "consent_title": "Allow SuperFreeTracker?",
        "consent_body": "The app will be able to:",
        "c1": "see your name and email",
        "c2": "save your list, clubs and settings",
        "allow": "Allow",
        "cancel": "Cancel",
        "back_title": "Signed in",
        "back_body": "If the app did not open by itself, tap below.",
        "open": "Open SuperFreeTracker",
        "failed": "Sign-in did not work. Details for support:",
        "or": "or",
        "email": "Email",
        "password": "Password",
        "name": "Your name",
        "sign_in": "Sign in with email",
        "sign_up": "Create account",
        "to_sign_up": "New here? Create an account with email",
        "to_sign_in": "Already have an account? Sign in",
        "code_title": "Check your email",
        "code_body": "We sent a code to {email}. Enter it here to finish.",
        "code": "Code",
        "verify": "Continue",
        "resend": "Send a new code",
        "resent": "A new code is on its way.",
        "back": "Back",
        "e_wrong": "Wrong email or password.",
        "e_exists": "This email already has an account. Sign in instead.",
        "e_short": "The password needs at least 8 characters.",
        "e_long": "The password is too long.",
        "e_code": "That code is wrong. Check the email and try again.",
        "e_expired": "That code has expired. Send a new one.",
        "e_email": "Enter a valid email address.",
        "e_many": "Too many tries. Wait a minute and try again.",
    },
    "he": {
        "title": "כניסה ל-SuperFreeTracker",
        "why": "הרשימה, המועדונים וההגדרות יישמרו גם כשתחליפו טלפון.",
        "google": "המשך עם Google",
        "wait": "רק רגע…",
        "consent_title": "לאשר ל-SuperFreeTracker?",
        "consent_body": "האפליקציה תוכל:",
        "c1": "לראות את השם והאימייל שלכם",
        "c2": "לשמור את הרשימה, המועדונים וההגדרות",
        "allow": "אישור",
        "cancel": "ביטול",
        "back_title": "נכנסתם",
        "back_body": "אם האפליקציה לא נפתחה מעצמה, הקישו כאן.",
        "open": "פתיחת SuperFreeTracker",
        "failed": "הכניסה לא הצליחה. פרטים לתמיכה:",
        "or": "או",
        "email": "אימייל",
        "password": "סיסמה",
        "name": "השם שלכם",
        "sign_in": "כניסה עם אימייל",
        "sign_up": "יצירת חשבון",
        "to_sign_up": "חדשים כאן? יצירת חשבון עם אימייל",
        "to_sign_in": "כבר יש לכם חשבון? כניסה",
        "code_title": "בדקו את האימייל",
        "code_body": "שלחנו קוד אל {email}. הזינו אותו כאן כדי לסיים.",
        "code": "קוד",
        "verify": "המשך",
        "resend": "שליחת קוד חדש",
        "resent": "קוד חדש בדרך אליכם.",
        "back": "חזרה",
        "e_wrong": "האימייל או הסיסמה שגויים.",
        "e_exists": "לאימייל הזה כבר יש חשבון. היכנסו במקום זאת.",
        "e_short": "הסיסמה צריכה לפחות 8 תווים.",
        "e_long": "הסיסמה ארוכה מדי.",
        "e_code": "הקוד שגוי. בדקו את האימייל ונסו שוב.",
        "e_expired": "תוקף הקוד פג. שלחו קוד חדש.",
        "e_email": "הזינו כתובת אימייל תקינה.",
        "e_many": "יותר מדי ניסיונות. חכו דקה ונסו שוב.",
    },
}

_SCRIPT_COMMON = """
const ISSUER = %(issuer)s;
const T = %(text)s;
const lang = (navigator.language || 'en').toLowerCase().startsWith('he') ? 'he' : 'en';
const t = T[lang];
document.documentElement.lang = lang;
document.documentElement.dir = lang === 'he' ? 'rtl' : 'ltr';
for (const el of document.querySelectorAll('[data-t]')) el.textContent = t[el.dataset.t];
// The signed authorization request, exactly as received, minus the session hand-over value.
const raw = location.search.slice(1).split('&')
  .filter(p => p && !p.startsWith('neon_auth_session_verifier=')).join('&');
const verifier = new URLSearchParams(location.search).get('neon_auth_session_verifier');
function fail(what, detail) {
  const box = document.getElementById('err');
  box.style.display = 'block';
  box.textContent = t.failed + '\\n' + what + (detail ? '\\n' + detail : '');
  for (const b of document.querySelectorAll('button')) b.disabled = false;
}
async function call(path, body) {
  const res = await fetch(ISSUER + path, {
    method: body ? 'POST' : 'GET', credentials: 'include',
    headers: body ? {'content-type': 'application/json'} : {},
    body: body ? JSON.stringify(body) : undefined,
  });
  const text = await res.text();
  let data = null; try { data = JSON.parse(text); } catch (e) {}
  if (!res.ok) {
    const err = new Error(path + ' → HTTP ' + res.status + ' ' + text.slice(0, 300));
    err.status = res.status;
    err.code = (data && data.code) || '';
    throw err;
  }
  return data;
}
function go(data, path) {
  const url = data && (data.url || data.redirect_uri || data.redirectTo);
  if (!url) throw new Error(path + ' gave no address: ' + JSON.stringify(data).slice(0, 300));
  location.assign(url);
}
"""

_LOGIN = """<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>SuperFreeTracker</title>
<style>%(style)s</style></head><body><main>
<section id="start">
<h1 data-t="title"></h1><p data-t="why"></p>
<p id="wait" class="spin" data-t="wait"></p>
<div id="choices" hidden>
<button id="google" type="button" class="primary"><span aria-hidden="true">G</span>
<span data-t="google"></span></button>
<div class="or" data-t="or"></div>
<form id="form" novalidate>
<div id="name-row" hidden><label for="name" data-t="name"></label>
<input id="name" name="name" autocomplete="name" maxlength="100"></div>
<label for="email" data-t="email"></label>
<input id="email" name="email" type="email" autocomplete="email" required>
<label for="password" data-t="password"></label>
<input id="password" name="password" type="password" autocomplete="current-password"
minlength="8" maxlength="128" required>
<button id="submit" type="submit" class="primary" data-t="sign_in"></button>
</form>
<button id="switch" type="button" class="link" data-t="to_sign_up"></button>
</div>
</section>
<section id="verify" hidden>
<h1 data-t="code_title"></h1><p id="code-body"></p>
<form id="code-form" novalidate>
<label for="code" data-t="code"></label>
<input id="code" name="code" inputmode="numeric" autocomplete="one-time-code" maxlength="10"
required>
<button id="code-submit" type="submit" class="primary" data-t="verify"></button>
</form>
<button id="resend" type="button" class="link" data-t="resend"></button>
<button id="back" type="button" class="link" data-t="back"></button>
</section>
<div id="note" role="status"></div>
<div id="err" role="alert"></div>
</main><script>%(common)s
const $ = (id) => document.getElementById(id);
let signUp = false;
const FRIENDLY = {
  INVALID_EMAIL_OR_PASSWORD: 'e_wrong', INVALID_PASSWORD: 'e_wrong', USER_NOT_FOUND: 'e_wrong',
  USER_ALREADY_EXISTS: 'e_exists', USER_ALREADY_EXISTS_USE_ANOTHER_EMAIL: 'e_exists',
  PASSWORD_TOO_SHORT: 'e_short', PASSWORD_TOO_LONG: 'e_long', INVALID_EMAIL: 'e_email',
  INVALID_OTP: 'e_code', OTP_EXPIRED: 'e_expired', TOO_MANY_ATTEMPTS: 'e_expired',
};
function clear() { $('err').style.display = 'none'; $('note').style.display = 'none'; }
function note(text) { const n = $('note'); n.textContent = text; n.style.display = 'block'; }
// A known problem gets a plain sentence; anything else the details for support.
function problem(what, e) {
  const key = FRIENDLY[e.code] || (e.status === 429 ? 'e_many' : null);
  if (key) {
    const box = $('err'); box.textContent = t[key]; box.style.display = 'block';
    for (const b of document.querySelectorAll('button')) b.disabled = false;
  } else fail(what, e.message);
}
function busy(on) { for (const b of document.querySelectorAll('button')) b.disabled = on; }
async function session() {
  const q = verifier ? '?neon_auth_session_verifier=' + encodeURIComponent(verifier) : '';
  try { const s = await call('/get-session' + q); return s && s.user ? s : null; }
  catch (e) { if (verifier) fail('get-session', e.message); return null; }
}
async function resume() {
  go(await call('/oauth2/continue', {selected: true, oauth_query: raw}), '/oauth2/continue');
}
// Signed in: follow the address the service gave, or ask it to carry on with the request.
async function signedIn(data) {
  if (data && (data.url || data.redirect_uri || data.redirectTo)) go(data, 'sign-in');
  else await resume();
}
function setMode(up) {
  signUp = up;
  $('name-row').hidden = !up;
  $('submit').textContent = up ? t.sign_up : t.sign_in;
  $('switch').textContent = up ? t.to_sign_in : t.to_sign_up;
  $('password').autocomplete = up ? 'new-password' : 'current-password';
  clear();
}
async function askForCode(email) {
  await call('/email-otp/send-verification-otp', {email, type: 'email-verification'});
  $('start').hidden = true; $('verify').hidden = false;
  $('code-body').textContent = t.code_body.replace('{email}', email);
  $('code').value = ''; $('code').focus();
}
$('switch').onclick = () => setMode(!signUp);
$('google').onclick = async () => {
  clear(); busy(true);
  try {
    const back = location.origin + location.pathname + '?' + raw;
    const data = await call('/sign-in/social', {
      provider: 'google', callbackURL: back, oauth_query: raw, disableRedirect: true});
    go(data, '/sign-in/social');
  } catch (e) { fail('Google', e.message); }
};
$('form').onsubmit = async (ev) => {
  ev.preventDefault(); clear();
  const email = $('email').value.trim();
  const password = $('password').value;
  if (!$('email').checkValidity() || !email) { problem('', {code: 'INVALID_EMAIL'}); return; }
  if (password.length < 8) { problem('', {code: 'PASSWORD_TOO_SHORT'}); return; }
  busy(true);
  try {
    if (signUp) {
      const name = $('name').value.trim() || email.split('@')[0];
      const data = await call('/sign-up/email', {name, email, password, oauth_query: raw});
      if (data && data.user && !data.user.emailVerified) await askForCode(email);
      else await signedIn(data);
    } else {
      await signedIn(await call('/sign-in/email', {email, password, oauth_query: raw}));
    }
  } catch (e) {
    if (e.code === 'EMAIL_NOT_VERIFIED') {
      try { await askForCode(email); busy(false); } catch (e2) { problem('email code', e2); }
    } else problem(signUp ? 'sign-up' : 'sign-in', e);
    return;
  }
  busy(false);
};
$('code-form').onsubmit = async (ev) => {
  ev.preventDefault(); clear();
  const otp = $('code').value.trim();
  if (!otp) { problem('', {code: 'INVALID_OTP'}); return; }
  busy(true);
  try {
    const email = $('email').value.trim();
    await call('/email-otp/verify-email', {email, otp, oauth_query: raw});
    // Verified: sign in with the password just typed if the service did not do it already.
    if (!(await session())) {
      await signedIn(await call('/sign-in/email', {
        email, password: $('password').value, oauth_query: raw}));
    } else await resume();
  } catch (e) { problem('verify', e); }
};
$('resend').onclick = async () => {
  clear(); busy(true);
  try {
    await call('/email-otp/send-verification-otp', {
      email: $('email').value.trim(), type: 'email-verification'});
    note(t.resent);
  } catch (e) { problem('resend', e); }
  busy(false);
};
$('back').onclick = () => { $('verify').hidden = true; $('start').hidden = false; clear(); };
(async () => {
  if (!raw) { fail('Open sign-in from the app.'); $('wait').hidden = true; return; }
  if (await session()) { try { await resume(); } catch (e) { fail('continue', e.message); } }
  else { $('wait').hidden = true; $('choices').hidden = false; }
})();
</script></body></html>"""

_CONSENT = """<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>SuperFreeTracker</title>
<style>%(style)s</style></head><body><main>
<h1 data-t="consent_title"></h1><p data-t="consent_body"></p>
<ul><li data-t="c1"></li><li data-t="c2"></li></ul>
<button id="allow" class="primary" data-t="allow"></button>
<button id="deny" class="secondary" data-t="cancel"></button>
<div id="err" role="alert"></div>
</main><script>%(common)s
async function respond(accept) {
  for (const b of document.querySelectorAll('button')) b.disabled = true;
  try { go(await call('/oauth2/consent', {accept, oauth_query: raw}), '/oauth2/consent'); }
  catch (e) { fail('consent', e.message); }
}
document.getElementById('allow').onclick = () => respond(true);
document.getElementById('deny').onclick = () => respond(false);
</script></body></html>"""

_CALLBACK = """<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>SuperFreeTracker</title>
<style>%(style)s</style></head><body><main>
<h1 data-t="back_title"></h1><p data-t="back_body"></p>
<a id="open" class="btn primary" data-t="open"></a>
<div id="err"></div>
</main><script>%(common)s
// Android did not hand this address to the app (App Link not verified yet): ask it explicitly.
const here = location.host + location.pathname + location.search;
const link = 'intent://' + here + '#Intent;scheme=https;package=%(package)s;end';
document.getElementById('open').href = link;
location.replace(link);
</script></body></html>"""


def _page(template: str) -> HTMLResponse:
    common = _SCRIPT_COMMON % {
        "issuer": json.dumps(ISSUER),
        "text": json.dumps(_TEXT, ensure_ascii=False),
    }
    html = template % {"style": _STYLE, "common": common, "package": APP_PACKAGE}
    return HTMLResponse(
        html, headers={"Cache-Control": "no-store", "Referrer-Policy": "no-referrer"}
    )


@router.get("/auth/login", include_in_schema=False)
def login_page() -> HTMLResponse:
    return _page(_LOGIN)


@router.get("/auth/consent", include_in_schema=False)
def consent_page() -> HTMLResponse:
    return _page(_CONSENT)


@router.get("/auth/callback", include_in_schema=False)
def callback_page() -> HTMLResponse:
    return _page(_CALLBACK)


@router.get("/.well-known/assetlinks.json", include_in_schema=False)
def asset_links() -> JSONResponse:
    """Lets Android verify that /auth/callback belongs to the app (App Links)."""
    return JSONResponse(
        [
            {
                "relation": ["delegate_permission/common.handle_all_urls"],
                "target": {
                    "namespace": "android_app",
                    "package_name": APP_PACKAGE,
                    "sha256_cert_fingerprints": [APP_SHA256],
                },
            }
        ]
    )
