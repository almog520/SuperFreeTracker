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
  if (!res.ok) throw new Error(path + ' → HTTP ' + res.status + ' ' + text.slice(0, 300));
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
<h1 data-t="title"></h1><p data-t="why"></p>
<button id="google" class="primary" hidden><span aria-hidden="true">G</span>
<span data-t="google"></span></button>
<p id="wait" class="spin" data-t="wait"></p>
<div id="err" role="alert"></div>
</main><script>%(common)s
async function session() {
  const q = verifier ? '?neon_auth_session_verifier=' + encodeURIComponent(verifier) : '';
  try { const s = await call('/get-session' + q); return s && s.user ? s : null; }
  catch (e) { if (verifier) fail('get-session', e.message); return null; }
}
async function resume() {
  go(await call('/oauth2/continue', {selected: true, oauth_query: raw}), '/oauth2/continue');
}
document.getElementById('google').onclick = async (ev) => {
  ev.currentTarget.disabled = true;
  try {
    const back = location.origin + location.pathname + '?' + raw;
    const data = await call('/sign-in/social', {
      provider: 'google', callbackURL: back, oauth_query: raw, disableRedirect: true});
    go(data, '/sign-in/social');
  } catch (e) { fail('Google', e.message); }
};
(async () => {
  if (!raw) { fail('Open sign-in from the app.'); document.getElementById('wait').hidden = true;
    return; }
  if (await session()) { try { await resume(); } catch (e) { fail('continue', e.message); } }
  else { document.getElementById('wait').hidden = true;
    document.getElementById('google').hidden = false; }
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
