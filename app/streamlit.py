"""MediCore HMS - Streamlit frontend for the FastAPI hospital backend.
Run:  pip install "streamlit>=1.36" requests pandas altair streamlit-searchbox   then   streamlit run app.py
"""
import base64
import html
import json
import os
import re
from datetime import date, datetime, time as dtime, timedelta

import altair as alt
import pandas as pd
import requests
import streamlit as st

try:
    from streamlit_searchbox import st_searchbox
except ImportError:  # fall back to a plain selectbox if the package is missing
    st_searchbox = None

st.set_page_config(page_title="MediCore HMS", page_icon="✚", layout="wide")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
html,body,[class*="css"]{font-family:'Manrope',sans-serif}
.stApp{background:radial-gradient(1100px 520px at 92% -8%,rgba(15,118,110,.14),transparent 60%),radial-gradient(900px 520px at -5% 0%,rgba(19,49,92,.12),transparent 55%),radial-gradient(rgba(19,49,92,.07) 1px,transparent 1px) 0 0/24px 24px,#D5DFEB;background-attachment:fixed;color:#1F2A37}
[data-testid="stHeaderActionElements"],[data-testid="stHeadingActionElements"],[data-testid="stHeading"] a,h1 a,h2 a,h3 a{display:none!important;pointer-events:none}
[data-testid="stHeader"],[data-testid="stMain"]{background:transparent}
.sec{font-size:1.25rem;font-weight:700;margin:1rem 0 .5rem;color:#13315C}
.sec::before{content:"";display:inline-block;width:5px;height:1.05em;background:#0F766E;border-radius:3px;margin-right:10px;vertical-align:-2px}
.pt{font-size:2rem;font-weight:800;margin:0 0 .6rem}
[data-testid="stSidebar"]{background:radial-gradient(520px 320px at 15% 0%,rgba(45,212,191,.20),transparent 60%),linear-gradient(180deg,#13315C,#0B2545)}
[data-testid="stSidebar"] *{color:#E8EEFF}
[data-testid="stSidebar"] div[role="radiogroup"]{gap:4px}
[data-testid="stSidebar"] div[role="radiogroup"] label{padding:9px 12px;border-radius:10px}
[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked){background:rgba(255,255,255,.18)}
[data-testid="stSidebar"] .stButton>button{background:#2563EB!important;border:1px solid #60A5FA!important;color:#fff!important}
[data-testid="stSidebar"] .stButton>button *{color:#fff!important}
[data-testid="stSidebar"] .stButton>button:hover{background:#1D4ED8!important;border-color:#93C5FD!important}
.who{font-size:.92rem;line-height:1.4;color:#E8EEFF}.who span{opacity:.75}
div[role="radiogroup"] label>div:first-child{display:none}
[data-testid="stMain"] div[role="radiogroup"]{gap:8px;flex-wrap:wrap}
[data-testid="stMain"] div[role="radiogroup"] label{background:#fff;border:1px solid #CBD5E1;border-radius:999px;padding:6px 16px}
[data-testid="stMain"] div[role="radiogroup"] label:has(input:checked){background:#0F766E;border-color:#0F766E}
[data-testid="stMain"] div[role="radiogroup"] label:has(input:checked) *{color:#fff}
.stButton>button,.stFormSubmitButton>button{border-radius:10px;font-weight:700}
button[kind="primary"],button[kind="primaryFormSubmit"]{background:#13315C;border-color:#13315C}
.hero{background:linear-gradient(135deg,#13315C,#0F766E);border-radius:20px;padding:28px 34px;margin-bottom:18px;color:#fff;box-shadow:0 12px 32px rgba(11,37,69,.20)}
.hero .ttl{font-size:2rem;font-weight:800;line-height:1.2}.hero p,.hero li{color:#fff}
.hero-row{display:flex;align-items:center;justify-content:space-between;gap:24px}.hero-row p{margin:.3rem 0 0}
.who-r{display:flex;align-items:center;gap:14px;text-align:right}
.who-r .nm{font-size:1.4rem;font-weight:800;line-height:1.2}.who-r .rl{opacity:.8;font-size:.9rem}
.kpi{background:#fff;border:1px solid #BFCCDC;border-left:4px solid #0F766E;border-radius:14px;padding:14px 18px;box-shadow:0 4px 16px rgba(11,37,69,.15);min-height:96px}
.kpi .kl{font-size:.88rem;color:#5B6B7C}.kpi .kv{font-size:1.75rem;font-weight:800;color:#13315C;line-height:1.25;margin-top:4px}
[data-testid="stVegaLiteChart"],[data-testid="stArrowVegaLiteChart"]{background:#fff;border:1px solid #BFCCDC;border-radius:16px;padding:14px 14px 6px;box-shadow:0 4px 16px rgba(11,37,69,.15);overflow:hidden}
[data-testid="stVegaLiteChart"] [data-testid="stElementToolbar"],[data-testid="stArrowVegaLiteChart"] [data-testid="stElementToolbar"]{display:none}
[data-testid="stDataFrame"]{border:1px solid #BFCCDC;border-radius:12px;overflow:hidden;box-shadow:0 4px 16px rgba(11,37,69,.12)}
[class*="st-key-op_"]{background:#fff;border:1px solid #BFCCDC;border-radius:16px;padding:10px;box-shadow:0 4px 16px rgba(11,37,69,.15)}
[data-testid="stMain"] [class*="st-key-op_"] div[role="radiogroup"]{flex-direction:column;flex-wrap:nowrap;gap:2px}
[data-testid="stMain"] [class*="st-key-op_"] div[role="radiogroup"] label{width:100%;background:transparent;border:0;border-radius:10px;padding:10px 12px;white-space:nowrap}
[data-testid="stMain"] [class*="st-key-op_"] div[role="radiogroup"] label:has(input:checked){background:#13315C}
.prof{position:relative}
.prof summary{list-style:none;width:52px;height:52px;border-radius:50%;background:rgba(255,255,255,.2);border:1px solid rgba(255,255,255,.5);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:1.3rem;color:#fff}
.prof summary::-webkit-details-marker{display:none}.prof summary::marker{content:""}
.prof .pc{position:absolute;right:0;top:64px;z-index:50;min-width:290px;background:#fff;color:#1F2A37;border-radius:14px;padding:12px 18px;box-shadow:0 14px 36px rgba(11,37,69,.30);text-align:left}
.pc .row{display:flex;justify-content:space-between;gap:18px;padding:9px 0;border-bottom:1px solid #D5DFEB;font-size:.92rem}
.pc .row:last-child{border:0}.pc .row span{color:#5B6B7C}.pc .row b{color:#13315C;text-align:right;word-break:break-all}
.logout-btn{color:#B91C1C;font-weight:700;text-decoration:none}
/* Stable layout: the search box keeps a fixed height and its dropdown floats over the page */
[data-testid="stElementContainer"]:has(iframe[title*="searchbox"]),.element-container:has(iframe[title*="searchbox"]){height:50px;position:relative;z-index:1000}
iframe[title*="searchbox"]{position:absolute;top:0;left:0;width:100%}
[data-testid="stColumn"]:has(iframe[title*="searchbox"]){position:relative;z-index:1000}
html,body,[data-testid="stApp"],[data-testid="stMain"],[data-testid="stAppViewContainer"]{overflow-anchor:none!important}
[data-testid="stMain"] [data-stale="true"]{opacity:1!important;transition:none!important}
/* Phone layout: columns stack, KPI cards go two per row, the action list becomes a swipeable pill row */
@media (max-width:768px){
  [data-testid="stMainBlockContainer"]{padding:1rem .7rem 4rem!important}
  [data-testid="stHorizontalBlock"]{flex-wrap:wrap!important;gap:.6rem!important}
  [data-testid="stColumn"]{min-width:100%!important;flex:1 1 100%!important;width:100%!important}
  [data-testid="stColumn"]:has(.kpi){min-width:calc(50% - .35rem)!important;flex:1 1 calc(50% - .35rem)!important;width:auto!important}
  .kpi{padding:10px 12px;min-height:78px}.kpi .kl{font-size:.72rem}.kpi .kv{font-size:1.15rem;margin-top:2px}
  .hero{padding:16px 18px;border-radius:16px}.hero .ttl{font-size:1.35rem}
  .hero-row{flex-wrap:wrap;gap:12px}
  .who-r{gap:10px}.who-r .nm{font-size:1rem}.who-r .rl{font-size:.78rem}
  .prof summary{width:42px;height:42px;font-size:1.05rem}.prof .pc{top:52px;min-width:240px}
  .pt{font-size:1.4rem}.sec{font-size:1.05rem}
  [data-testid="stMain"] [class*="st-key-op_"]{padding:6px;border-radius:14px}
  [data-testid="stMain"] [class*="st-key-op_"] div[role="radiogroup"]{flex-direction:row!important;flex-wrap:nowrap!important;overflow-x:auto;gap:6px;padding-bottom:2px;-webkit-overflow-scrolling:touch}
  [data-testid="stMain"] [class*="st-key-op_"] div[role="radiogroup"] label{width:auto!important;flex:0 0 auto;background:#EEF2F7;border:1px solid #CBD5E1;border-radius:999px;padding:8px 14px;font-size:.85rem}
  [data-testid="stMain"] [class*="st-key-op_"] div[role="radiogroup"] label:has(input:checked){background:#13315C;border-color:#13315C}
  [data-testid="stMain"] [class*="st-key-op_"] div[role="radiogroup"] label:has(input:checked) *{color:#fff}
  .stButton>button,.stFormSubmitButton>button{min-height:46px}
  input,textarea,[data-baseweb="select"] input{font-size:16px!important}
  [data-testid="stDataFrame"]{max-width:100%}
}
/* No text cursor or selection on static text */
h1,h2,h3,.hero,.pt,.sec,.who,.kpi{cursor:default;user-select:none;-webkit-user-select:none}
.stApp,.stApp *{-webkit-user-select:none;user-select:none;cursor:default}
.stApp input,.stApp textarea{-webkit-user-select:text;user-select:text;cursor:text}
.stApp pre,.stApp pre *,.stApp code{-webkit-user-select:text;user-select:text}
.stApp button,.stApp button *,.stApp label,.stApp label *,.stApp [role="radio"],.stApp [role="tab"],.stApp [role="tab"] *,.stApp summary,.stApp summary *,.stApp a,.stApp [data-baseweb="select"],.stApp [data-baseweb="select"] *,.stApp [data-testid="stFileUploaderDropzone"],.stApp [data-testid="stFileUploaderDropzone"] *{cursor:pointer}
.stApp canvas,.stApp svg{cursor:default}
</style>""", unsafe_allow_html=True)

API_URL = os.getenv("MEDICORE_API_URL", "http://127.0.0.1:8000")
st.session_state.setdefault("api_url", API_URL)
st.session_state.setdefault("token", "")
st.session_state.setdefault("user", "")


# ---------------------------------------------------------------- API layer
def http(method, path, **kw):
    base = st.session_state.api_url.rstrip("/")
    h = {"Authorization": f"Bearer {st.session_state.token}"} if st.session_state.token else {}
    try:
        r = requests.request(method, base + path, headers=h, timeout=30, **kw)
    except requests.RequestException as e:
        return False, 0, {"detail": f"Cannot reach the API at {base} ({e.__class__.__name__}). Is FastAPI running?"}
    try:
        data = r.json()
    except ValueError:
        data = r.text
    if r.status_code == 401 and st.session_state.token:
        st.session_state.token = ""
        st.session_state.flash = True
        st.rerun()
    return r.ok, r.status_code, data


def err_text(d):
    det = d.get("detail") if isinstance(d, dict) else d
    if isinstance(det, list):
        return "; ".join(f"{'.'.join(map(str, e.get('loc', [])[1:]))}: {e.get('msg')}" for e in det)
    return str(det)


def fail(status, data):
    if status == 403:  # the backend refused the role of this user
        st.error("🔒 Your role does not have permission to do this.")
    else:
        st.error(f"HTTP {status}: {err_text(data)}" if status else err_text(data))


def clear_caches():
    for k in ("_lk", "_opts", "_rows", "_meds"):
        st.session_state.pop(k, None)


def reset_ui_state():
    """Forget the widgets of the previous login so that a new role never inherits them."""
    prefixes = ("op_", "sb_", "search_widget_", "tbl|", "edit|", "xc|", "xb|", "addslot|", "slots|", "search_val_")
    for k in list(st.session_state.keys()):
        if str(k).startswith(prefixes):
            del st.session_state[k]
    clear_caches()


EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,}$")


def check_email(e):
    return None if EMAIL_RE.match((e or "").strip()) else "Enter a valid email address, for example name@example.com."


def check_password(p):
    p = p or ""
    if len(p) < 8 or not re.search(r"[A-Z]", p) or not re.search(r"[a-z]", p) or not re.search(r"\d", p):
        return "Password must be at least 8 characters and include an uppercase letter, a lowercase letter and a number."
    return None


def claims(tok):
    try:
        p = tok.split(".")[1]
        return json.loads(base64.urlsafe_b64decode(p + "=" * (-len(p) % 4)))
    except Exception:
        return {}


def role_of(tok):
    return str(claims(tok).get("role", "") or "")


def profile_from(data, tok, email):
    u = data.get("user") if isinstance(data.get("user"), dict) else {}
    c = claims(tok)

    def pick(*ks):
        return next((str(src[k]) for src in (data, u, c) for k in ks if src.get(k)), "")
    return {"name": pick("user_name", "name", "full_name", "username"), "role": pick("role", "user_role"),
            "email": pick("email") or email}


def me():
    p = st.session_state.get("profile") or {}
    email = p.get("email") or st.session_state.user
    name = p.get("name") or email.split("@")[0].replace(".", " ").title() or "Guest"
    return {"name": name, "email": email, "role": p.get("role") or role_of(st.session_state.token)}


def rows_of(d):
    if isinstance(d, list):
        return d
    if isinstance(d, dict):
        return next((d[k] for k in ("items", "data", "results") if isinstance(d.get(k), list)), None)
    return None


# Dropdown sources built from the get_all endpoints: kind -> (path, id key, name keys, label)
LOOK = {
    "dept": ("/doctor/departments", "department_id", ("name", "department_name"), "department"),
    "pat": ("/pateint/patient", "patient_id", ("patient_name", "name"), "patient"),
    "doc": ("/doctor/all-doctor", "doctor_id", ("docter_name", "doctor_name", "name"), "doctor"),
    "test": ("/Lab/all-lab-test", "test_id", ("test_name", "name"), "test"),
}


def lookup(kind):
    cache = st.session_state.setdefault("_lk", {})
    c = cache.get(kind)
    if c and (datetime.now() - c[0]).seconds < 60:
        return c[1]
    path, idk, names, _ = LOOK[kind]
    ok, _s, d = http("GET", path)
    m = {}
    for r in (rows_of(d) or []) if ok else []:
        if isinstance(r, dict) and r.get(idk) is not None:
            nm = next((r[n] for n in names if r.get(n)), None)
            m.setdefault(f"{nm} (#{r[idk]})" if nm else f"#{r[idk]}", {"id": r[idk], "name": nm})
    cache[kind] = (datetime.now(), m or None)
    return m or None


# ---------------------------------------------------------------- actions (from openapi.json)
# Field mini-language "section:name:type[!][=default]"  sections: p = path, q = query, b = body
DAYS = "enum(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)"
PATIENT = ["b:patient_name:text!", "b:phone_number:text!", "b:gender:enum(Male|Female|Other)!", "b:address:area!"]
DOCTOR = ["b:user_id:int!", "b:department_id:dept!", "b:docter_name:text!", "b:specialization:text!", "b:phone:text!"]
DEPT = ["b:name:text!", "b:description:area!"]
SLOT = ["b:available_day:" + DAYS + "!", "b:room_no:int!", "b:start_time:time!=17:00", "b:end_time:time!=21:00"]
MED = ["b:name:text!", "b:unit_price:num!", "b:quantity:int!", "b:expiry_date:date!"]
RANGE = ["q:from_date:date", "q:to_date:date"]
ALL = {"auto": 1}

OPS = {
    "Patients": [
        ("All patients", "GET", "/pateint/patient", [], ALL),
        ("Find by ID", "GET", "/pateint/", ["q:patient_id:pat!"]),
        ("Register", "POST", "/pateint/", PATIENT),
        ("Update", "PUT", "/pateint/", ["q:patient_id:pat!"] + PATIENT),
        ("Deactivate", "DELETE", "/pateint/", ["q:patient_id:pat!"], {"confirm": 1}),
        ("Reactivate", "PATCH", "/pateint/{patient_id}/reactivate", ["p:patient_id:int!"]),
    ],
    "Doctors": [
        ("All doctors", "GET", "/doctor/all-doctor", [], ALL),
        ("Find by ID", "GET", "/doctor/", ["q:doctor_id:doc!"]),
        ("Browse", "GET", "/doctor/retreive-doctordepartment-specialization", ["q:department_id:dept", "q:specialization:text"]),
        ("Add doctor", "POST", "/doctor/", DOCTOR),
        ("Update doctor", "PUT", "/doctor/", ["q:doctor_id:doc!"] + DOCTOR),
        ("Specialization", "GET", "/doctor/doctor-availability", ["q:doctor_id:doc!"]),
        ("Assign department", "PUT", "/doctor/assign-department", ["b:doctor_id:doc!", "b:department_id:dept!"]),
    ],
    "Departments": [
        ("All departments", "GET", "/doctor/departments", [], ALL),
        ("Find by ID", "GET", "/doctor/by-id", ["q:department_id:dept!"]),
        ("Add department", "POST", "/doctor/%7Badd%20doctor%7D", DEPT),
        ("Update", "PUT", "/doctor/update-by-id", ["q:department_id:dept!"] + DEPT),
        ("Delete", "DELETE", "/doctor/delete-by-id", ["q:department_id:dept!"], {"confirm": 1}),
    ],
    "Availability": [
        ("Weekly schedule", "GET", "/availability/", [], ALL),
        ("Doctor's slots", "GET", "/availability/doctor/{doctor_id}", ["p:doctor_id:doc!"]),
        ("Add slot", "POST", "/availability/", ["b:doctor_id:doc!"] + SLOT),
        ("Update slot", "PUT", "/availability/{availability_id}", ["p:availability_id:int!"] + SLOT),
        ("Remove slot", "DELETE", "/availability/{availability_id}", ["p:availability_id:int!"], {"confirm": 1}),
    ],
    "Appointments": [
        ("All appointments", "GET", "/appointment/all-appointment", [], ALL),
        ("Find by ID", "GET", "/appointment/", ["q:appointment_id:int!"]),
        ("Filter appointments", "GET", "/appointment/get-appointment-details", ["q:patient_id:pat", "q:doctor_id:doc", "q:appointment:date", "q:status:enum(Scheduled|Rescheduled|Completed|Cancelled)"]),
        ("Book", "POST", "/appointment/", ["b:patient_id:pat!", "b:doctor_id:doc!", "b:appointment:date!", "b:appointment_time:time!=17:00"]),
        ("Reschedule or cancel", "PUT", "/appointment/", ["q:appointment_id:int!", "b:appointment:date!", "b:status:enum(Rescheduled|Cancelled)!"]),
    ],
    "Laboratory": [
        ("All lab order", "GET", "/Lab/all-lab-order", [], ALL),
        ("All lab tests", "GET", "/Lab/all-lab-test", [], ALL),
        ("Request a test", "POST", "/Lab/", [], {"custom": "lab"}),
        ("Order status", "GET", "/Lab/{order_id}/status", ["p:order_id:int!"]),
        ("Results", "GET", "/Lab/lab-result", ["q:order_id:int", "q:patient_id:pat"]),
        ("Upload report", "POST", "/Lab/report", ["b:patient_id:pat!", "b:uploaded_by:int!", "b:file:file!"]),
    ],
    "Pharmacy": [
        ("All medicines", "GET", "/med/all-medicine", [], ALL),
        ("Add medicine", "POST", "/med/", MED),
        ("Update medicine", "PUT", "/med/", ["q:medicine_id:int!"] + MED),
        ("Low stock", "GET", "/med/low-stock", ["q:limit:int=20"]),
        ("Expiry status", "GET", "/med/expiry-status", [], ALL),
        ("Stock movement", "POST", "/med/stock-movement", ["b:inventory_id:int!", "b:transaction_type:enum(Addition|Deduction)!", "b:quantity:int!", "b:reason:text", "b:performed_by:int!"]),
    ],
    "Billing": [
        ("All invoices", "GET", "/invoice/all-invoices", [], ALL),
        ("Find invoices", "GET", "/invoice/", ["q:invoice_id:int", "q:patient_id:pat"]),
        ("New invoice", "POST", "/invoice/", ["b:patient_id:pat!", "b:total_amount:num!", "b:status:enum(Pending|Paid|Cancelled)!=Pending", "b:created_at:dt!"], {"dup": ["patient_id"]}),
        ("Add charge", "POST", "/invoice/add-other-charges", ["b:bill_id:int!", "b:description:text!", "b:charge_type:enum(Consultation|Laboratory|Pharmacy|Other)!", "b:amount:num!"], {"dup": ["bill_id"]}),
        ("Pay bill", "PUT", "/invoice/{bill_id}/pay", ["p:bill_id:int!", "b:payment_method:enum(Cash|Card)!"]),
        ("Track bill", "GET", "/invoice/track-bill", ["q:bill_id:int!"]),
        ("Outstanding", "GET", "/invoice/outsatndig-amount", ["q:bill_id:int", "q:patient_id:pat"]),
        ("Receipt", "GET", "/invoice/generate-receipt", ["q:bill_id:int!"], {"dl": 1}),
    ],
    "Reports": [
        ("Total patients", "GET", "/reports/total-patients", [], ALL),
        ("Doctors and departments", "GET", "/reports/-calculate-doctor-department", [], ALL),
        ("Appointment summary", "GET", "/reports/appointment-summary", ["q:period:enum(Daily|Weekly|Monthly)!=Monthly", "q:date:date"]),
        ("Revenue and outstanding", "GET", "/reports/revenue-outstanding", RANGE),
        ("Low stock and near expiry", "GET", "/reports/low-stock-near-expiry", ["q:low_stock_limit:int=20", "q:days:int=30"], {"chart": 1}),
        ("Lab test summary", "GET", "/reports/lab-test-summary", RANGE, {"chart": 1}),
    ],
    "Users": [("Create user", "POST", "/auth/signup", ["b:user_name:text!", "b:email:text!", "b:password:pass!", "b:role:enum(Admin|Doctor|Receptionist|LaboratoryStaff|PharmacyStaff)!"])],
}
ICON = {"Dashboard": "🏠", "Patients": "👥", "Doctors": "🩺", "Departments": "🏥", "Availability": "🗓️", "Appointments": "📅",
        "Laboratory": "🧪", "Pharmacy": "💊", "Billing": "💳", "Reports": "📊", "Users": "🔐"}

# ---------------------------------------------------------------- role based access control (RBAC)
# PERM[module][role] = "*" (everything) or a set of allowed actions.
#   An action is the label of an entry of OPS, "EDIT" (click a table row to edit it) or an EXTRA button
#   (Deactivate / Reactivate). A role that is missing for a module, or an unknown role, has no access at all.
#   Admin is the only role that can create users, and there is no sign up on the login page.
#   This only controls what is shown: the real check must also be done by the backend (a 403 is handled below).
PERM = {
    "Patients": {
        "admin": "*",
        "receptionist": {"All patients", "Find by ID", "Register", "Update", "EDIT"},
        "doctor": {"All patients", "Find by ID"},
    },
    "Doctors": {
        "admin": "*",
        "receptionist": {"All doctors", "Find by ID", "Browse", "Specialization"},
        "doctor": {"All doctors", "Find by ID", "Browse", "Specialization"},
    },
    "Departments": {"admin": "*"},
    "Availability": {
        "admin": "*",
        "receptionist": {"Weekly schedule", "Doctor's slots"},
        "doctor": {"Weekly schedule", "Doctor's slots"},
    },
    "Appointments": {
        "admin": "*",
        "receptionist": {"All appointments", "Find by ID", "Filter appointments", "Book", "Reschedule or cancel", "EDIT"},
        "doctor": {"All appointments", "Find by ID", "Filter appointments"},
    },
    "Laboratory": {
        "admin": "*",
        "doctor": {"All lab order", "All lab tests", "Request a test", "Order status", "Results"},
        "laboratorystaff": {"All lab order", "All lab tests", "Order status", "Results", "Upload report", "EDIT"},
    },
    "Pharmacy": {"admin": "*", "pharmacystaff": "*"},
    "Billing": {
        "admin": "*",
        "receptionist": {"All invoices", "Find invoices", "New invoice", "Add charge", "Pay bill", "Track bill",
                         "Outstanding", "Receipt"},
    },
    "Reports": {"admin": "*"},
    "Users": {"admin": "*"},
}


def role_key(r):
    """'Laboratory Staff' / 'laboratory_staff' / 'LaboratoryStaff' -> 'laboratorystaff'."""
    return re.sub(r"[\s_\-]", "", str(r or "")).lower()


def my_role():
    return role_key(me()["role"])


def can(mod, action, role=None):
    perms = PERM.get(mod, {}).get(my_role() if role is None else role_key(role))
    return perms == "*" or (perms is not None and action in perms)


def can_open(mod, role):
    """Dashboard is open to every signed-in user (its cards are limited by DASH); a module needs a PERM entry."""
    return mod == "Dashboard" or bool(PERM.get(mod, {}).get(role_key(role)))


# Body fields of the update endpoints (openapi: LabOrderUpdateSchema / InvoiceUpdateSchema)
LAB_EDIT = ["b:patient_id:pat!", "b:doctor_id:doc!", "b:test_id:test!", "b:status:text!", "b:ordered_at:dt!"]
INV_EDIT = ["b:patient_id:pat!", "b:total_amount:num!", "b:status:enum(Pending|Paid|Cancelled)!", "b:created_at:dt!",
            "b:payment_method:enum(Cash|Card)", "b:paid_at:dt"]

# Row click -> edit: the update endpoint of each module.
#   idcol = id column of the row, idsec = where the id goes (q = query param, p = path)
#   idcols = possible id column names in a row (the first one found is used)
#   role_edit = fields a role may change; the other fields are sent unchanged from the row
EDIT = {
    "Patients": dict(method="PUT", path="/pateint/", idcol="patient_id", idsec="q", fields=PATIENT),
    "Doctors": dict(method="PUT", path="/doctor/", idcol="doctor_id", idsec="q", fields=DOCTOR),
    "Departments": dict(method="PUT", path="/doctor/update-by-id", idcol="department_id", idsec="q", fields=DEPT),
    "Availability": dict(method="PUT", path="/availability/{availability_id}", idcol="availability_id", idsec="p", fields=SLOT),
    "Appointments": dict(method="PUT", path="/appointment/", idcol="appointment_id", idsec="q",
                         fields=["b:appointment:date!", "b:appointment_time:time", "b:status:enum(Rescheduled|Cancelled)!"]),
    "Pharmacy": dict(method="PUT", path="/med/", idcol="medicine_id", idsec="q", fields=MED),
    "Laboratory": dict(method="PUT", path="/Lab/", idcol="order_id", idcols=("order_id", "lab_order_id", "id"),
                       idsec="q", fields=LAB_EDIT, role_edit={"laboratorystaff": {"status"}}),
    "Billing": dict(method="PUT", path="/invoice/update/{bill_id}", idcol="bill_id",
                    idcols=("bill_id", "invoice_id", "id"), idsec="p", fields=INV_EDIT),
}

# Extra buttons under the edit form for state changes that are not plain field edits
EXTRA = {
    "Patients": [
        dict(label="Deactivate patient", perm="Deactivate", show=lambda r: is_on(r.get("is_active")), method="DELETE",
             path="/pateint/", idsec="q", idcol="patient_id", done="deactivated"),
        dict(label="Reactivate patient", perm="Reactivate", show=lambda r: not is_on(r.get("is_active")), method="PATCH",
             path="/pateint/{patient_id}/reactivate", idsec="p", idcol="patient_id", done="reactivated"),
    ],
}


# ---------------------------------------------------------------- generic forms
def fld(s):
    sec, name, rest = s.split(":", 2)
    d = None
    if "=" in rest:
        rest, d = rest.split("=", 1)
    return dict(sec=sec, name=name, req=rest.endswith("!"), t=rest.rstrip("!"), d=d)


def widget(f, key):
    lab = f["name"].replace("_", " ").title() + (" *" if f["req"] else "")
    t, d = f["t"], f["d"]
    if t in LOOK:
        m = lookup(t)
        if m:
            pick_ = st.selectbox(lab, list(m), index=None, placeholder=f"Choose a {LOOK[t][3]}", key=key)
            return m[pick_]["id"] if pick_ else None
        return st.number_input(lab, min_value=1, step=1, value=None, key=key)
    if t == "int":
        return st.number_input(lab, min_value=1, step=1, value=int(d) if d else None, key=key)
    if t == "num":
        return st.number_input(lab, min_value=0.0, step=0.5, value=float(d) if d else None, key=key)
    if t == "date":
        return st.date_input(lab, value=date.today() if f["req"] else None, key=key)
    if t == "time":
        h, m = (d or "17:00").split(":")
        return st.time_input(lab, value=dtime(int(h), int(m)), key=key)
    if t == "dt":
        return st.text_input(lab, value=datetime.now().strftime("%Y-%m-%dT%H:%M:%S"), key=key)
    if t == "area":
        return st.text_area(lab, key=key)
    if t == "pass":
        return st.text_input(lab, type="password", key=key)
    if t == "file":
        return st.file_uploader(lab + " (PDF, PNG or JPG, max 5 MB)", type=["pdf", "png", "jpg", "jpeg"], key=key)
    if t.startswith("enum("):
        o = t[5:-1].split("|")
        return st.selectbox(lab, o, index=o.index(d) if d in o else (0 if f["req"] else None), key=key)
    return st.text_input(lab, key=key)


# ---------------------------------------------------------------- row click -> edit
def _clean(v):
    """Turn NaN into None."""
    if v is None or isinstance(v, (list, dict)):
        return v
    return None if pd.isna(v) else v


def is_on(v):
    return str(_clean(v)).lower() in ("true", "1", "1.0")


def row_id(cfg, row):
    """Return the row id (first matching column of cfg['idcols'])."""
    for c in cfg.get("idcols", (cfg["idcol"],)):
        v = _clean(row.get(c))
        if v is not None:
            return v
    return None


def to_datetime_str(picked, original):
    """Date-time string for the API; the original time is kept when the date was not changed."""
    try:
        old = datetime.fromisoformat(str(original))
        if old.date() == picked:
            return old.isoformat()
    except (TypeError, ValueError):
        pass
    return datetime.combine(picked, dtime.min).isoformat()


def edit_widget(f, key, cur):
    """Same inputs as widget(), pre-filled with the selected row's current values."""
    cur = _clean(cur)
    lab = f["name"].replace("_", " ").title() + (" *" if f["req"] else "")
    t = f["t"]
    if t in LOOK:
        m = lookup(t)
        if m:
            names = list(m)
            idx = next((i for i, n in enumerate(names) if str(m[n]["id"]) == str(cur)), None)
            pick_ = st.selectbox(lab, names, index=idx, key=key)
            return m[pick_]["id"] if pick_ else None
        return st.number_input(lab, min_value=1, step=1, value=int(cur) if cur is not None else None, key=key)
    if t == "int":
        return st.number_input(lab, min_value=0, step=1, value=int(cur) if cur is not None else None, key=key)
    if t == "num":
        return st.number_input(lab, min_value=0.0, step=0.5, value=float(cur) if cur is not None else None, key=key)
    if t in ("date", "dt"):  # calendar picker; the optional ones may stay empty
        try:
            dv = datetime.fromisoformat(str(cur)[:10]).date()
        except ValueError:
            dv = date.today() if f["req"] else None
        return st.date_input(lab, value=dv, key=key)
    if t == "time":
        try:
            hh, mm = str(cur).split(":")[:2]
            tv = dtime(int(hh), int(mm))
        except ValueError:
            tv = dtime(17, 0)
        return st.time_input(lab, value=tv, key=key)
    if t == "area":
        return st.text_area(lab, value="" if cur is None else str(cur), key=key)
    if t.startswith("enum("):
        o = t[5:-1].split("|")
        idx = o.index(str(cur)) if str(cur) in o else (0 if f["req"] else None)  # optional fields may stay empty
        return st.selectbox(lab, o, index=idx, key=key)
    return st.text_input(lab, value="" if cur is None else str(cur), key=key)


def status_actions(mod, row, rid):
    """Deactivate / reactivate style buttons shown under the edit form (only for roles that may use them)."""
    acts = [a for a in EXTRA.get(mod, []) if can(mod, a["perm"]) and a["show"](row)]
    if not acts:
        return
    if "is_active" in row:
        st.caption("Current status: " + ("Active" if is_on(row.get("is_active")) else "Inactive"))
    for i, a in enumerate(acts):
        sure = st.checkbox(f"Confirm: {a['label'].lower()}", key=f"xc|{mod}|{rid}|{i}")
        if st.button(a["label"], key=f"xb|{mod}|{rid}|{i}", disabled=not sure):
            path, params = a["path"], {}
            if a["idsec"] == "p":
                path = path.replace("{" + a["idcol"] + "}", str(rid))
            else:
                params[a["idcol"]] = rid
            ok, status, data = http(a["method"], path, params=params)
            if not ok:
                fail(status, data)
                return
            clear_caches()
            st.session_state["_msg"] = f"{mod} #{rid} {a['done']} successfully"
            st.rerun()


def doctor_slots(rid):
    """Availability of one doctor, managed through the separate /availability endpoints."""
    if not can("Availability", "Add slot"):
        return
    with st.expander("🗓️ Availability of this doctor"):
        ok, status, data = http("GET", f"/availability/doctor/{rid}")
        rows = rows_of(data) if ok else None
        if rows:
            table(pd.DataFrame(rows), "Availability", f"slots|{rid}")
        elif ok or status == 404:
            st.info("No availability slots yet.")
        else:
            fail(status, data)
        fs, vals = [fld(x) for x in SLOT], {}
        with st.form(f"addslot|{rid}"):
            st.markdown("**Add a new slot**")
            cols = st.columns(2)
            for i, f in enumerate(fs):
                with cols[i % 2]:
                    vals[f["name"]] = widget(f, f"addslot|{rid}|{f['name']}")
            go = st.form_submit_button("Add slot", use_container_width=True)
        if go:
            if any(vals[f["name"]] in (None, "") for f in fs):
                st.error("Fill in every slot field.")
                return
            body = {"doctor_id": rid, **{k: (v.isoformat() if isinstance(v, dtime) else v) for k, v in vals.items()}}
            ok, status, data = http("POST", "/availability/", json=body)
            if not ok:
                fail(status, data)
                return
            clear_caches()
            st.session_state["_msg"] = "Availability slot added"
            st.rerun()


def edit_panel(mod, row):
    cfg = EDIT[mod]
    if not can(mod, "EDIT"):
        st.warning("🔒 Your role is not allowed to edit these records.")
        return
    rid = row_id(cfg, row)
    if rid is None:
        st.info(f"This row cannot be edited (no `{cfg['idcol']}` column found). "
                f"Select a row from the main list, for example \"All lab order\" in Laboratory.")
        return
    try:
        rid = int(rid)
    except (TypeError, ValueError):
        pass
    init = dict(row)
    ap = str(_clean(row.get("appointment")) or "")
    if mod == "Appointments" and _clean(row.get("appointment_time")) is None and len(ap) > 10:
        init["appointment_time"] = ap[11:16]  # take the time from the date-time value

    # A role may be limited to some fields (for example laboratory staff can only change the status);
    # the other fields are not shown and are sent unchanged from the row.
    only = cfg.get("role_edit", {}).get(my_role())
    allf = [fld(x) for x in cfg["fields"]]
    fs = [f for f in allf if only is None or f["name"] in only]
    locked = [f for f in allf if only is not None and f["name"] not in only]

    sec(f"✏️ Edit {mod} #{rid}")
    if only:
        st.caption("Your role can only change: " + ", ".join(f["name"].replace("_", " ") for f in fs))
    key, vals = f"edit|{mod}|{rid}", {}
    with st.form(key):
        cols = st.columns(2)
        for i, f in enumerate(fs):
            with cols[i % 2]:
                vals[f["name"]] = edit_widget(f, key + f["name"], init.get(f["name"]))
        go = st.form_submit_button("Save changes", type="primary", use_container_width=True)
    status_actions(mod, row, rid)
    if mod == "Doctors":
        doctor_slots(rid)
    if not go:
        return
    body = {}
    for f in fs:
        v = vals[f["name"]]
        if v in (None, ""):
            if f["req"]:
                st.error(f"{f['name'].replace('_', ' ').title()} is required")
                return
            continue
        if f["t"] == "dt" and isinstance(v, date):
            v = to_datetime_str(v, row.get(f["name"]))
        elif isinstance(v, (date, datetime, dtime)):
            v = v.isoformat()
        body[f["name"]] = v
    for f in locked:  # fields this role cannot change: keep the current value
        v = _clean(row.get(f["name"]))
        if v is None:
            if f["req"]:
                st.error(f"Cannot save: `{f['name']}` is missing in this record.")
                return
            continue
        if f["t"] in LOOK or f["t"] == "int":
            v = int(v)
        elif f["t"] == "num":
            v = float(v)
        body[f["name"]] = v if isinstance(v, (int, float)) else str(v)
    path, params = cfg["path"], {}
    if cfg["idsec"] == "p":
        path = path.replace("{" + cfg["idcol"] + "}", str(rid))
    else:
        params[cfg["idcol"]] = rid
    with st.spinner("Saving..."):
        ok, status, data = http(cfg["method"], path, params=params, json=body)
    if not ok:
        fail(status, data)
        return
    clear_caches()
    st.session_state["_msg"] = f"{mod} #{rid} updated successfully (HTTP {status})"
    st.rerun()


def table(df, mod, key):
    """Show a dataframe; for roles that may edit, clicking a row opens its edit form."""
    if mod not in EDIT or not can(mod, "EDIT"):
        st.dataframe(df, use_container_width=True, hide_index=True)
        return
    # The key contains a fingerprint of the data so a selection never survives a change of the table
    ev = st.dataframe(df, use_container_width=True, hide_index=True, on_select="rerun",
                      selection_mode="single-row", key=f"{key}|{hash(df.astype(str).to_csv())}")
    st.caption("👆 Click any row to edit it")
    if ev and ev.selection.rows:
        edit_panel(mod, df.iloc[ev.selection.rows[0]].to_dict())


def smart(data, fl, mod=None, key="tbl"):
    rows = rows_of(data)
    if rows and isinstance(rows[0], dict):
        df = pd.DataFrame(rows)
        if "available_day" in df:
            order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            df["available_day"] = pd.Categorical(df["available_day"], order, ordered=True)
            df = df.sort_values(["available_day"] + [c for c in ("start_time",) if c in df])
        table(df, mod, key)
        st.caption(f"{len(df)} record(s)")
        nums = df.select_dtypes("number").columns.tolist()
        if fl.get("chart") and len(df) > 1 and nums:
            st.bar_chart(df.set_index(df.columns[0])[nums])
    elif rows == []:
        st.info("No records found.")
    elif isinstance(data, dict):
        # A single record (for example "Find by ID"): offer the edit form as well
        if mod in EDIT and can(mod, "EDIT") and row_id(EDIT[mod], data) is not None and all(
                fld(x)["name"] in data for x in EDIT[mod]["fields"] if fld(x)["req"]):
            with st.expander("✏️ Edit this record"):
                edit_panel(mod, data)
        flat = {k: v for k, v in data.items() if not isinstance(v, (dict, list))}
        nested = {k: v for k, v in data.items() if isinstance(v, (dict, list))}
        if "message" in flat:
            st.info(flat.pop("message"))
        for i in range(0, len(flat), 4):
            cols = st.columns(4)
            for c, (k, v) in zip(cols, list(flat.items())[i:i + 4]):
                kpi(c, k.replace("_", " ").title(), str(v))
        for k, v in nested.items():
            st.markdown(f"**{k.replace('_', ' ').title()}**")
            st.dataframe(pd.DataFrame(v if isinstance(v, list) else [v]), use_container_width=True, hide_index=True)
    elif data not in (None, ""):
        st.write(data)


def lab_request_form():
    tests, pats, docs = lookup("test"), lookup("pat"), lookup("doc")
    with st.form("lab_request"):
        c1, c2, c3 = st.columns(3)
        with c1:
            if tests:
                tp = st.selectbox("Test name *", list(tests), index=None, placeholder="Click to see available tests")
            else:
                st.caption("Test list unavailable, enter the details manually.")
                tn = st.text_input("Test name *")
                ti = st.number_input("Test ID *", min_value=1, step=1, value=None)
        with c2:
            if pats:
                pp = st.selectbox("Patient *", list(pats), index=None, placeholder="Select the patient")
            else:
                pi = st.number_input("Patient ID *", min_value=1, step=1, value=None)
        with c3:
            if docs:
                dp = st.selectbox("Requested by (doctor) *", list(docs), index=None, placeholder="Select the doctor")
            else:
                di = st.number_input("Doctor ID *", min_value=1, step=1, value=None)
        go = st.form_submit_button("Submit request", type="primary", use_container_width=True)
    if not go:
        return
    test_id, name = (tests[tp]["id"], tests[tp]["name"] or tp) if tests and tp else (None, None)
    if not tests:
        test_id, name = ti, tn
    patient_id = pats[pp]["id"] if pats and pp else (None if pats else pi)
    doctor_id = docs[dp]["id"] if docs and dp else (None if docs else di)
    if not (test_id and name and patient_id and doctor_id):
        st.error("Please choose the test, the patient and the doctor.")
        return
    with st.spinner("Contacting the API..."):
        ok, status, data = http("POST", "/Lab/", json={"patient_id": patient_id, "doctor_id": doctor_id,
                                                        "test_id": int(test_id), "name": name})
    if not ok:
        fail(status, data)
        return
    clear_caches()
    st.success(f"Lab request submitted for {name}.")
    smart(data, {})


def render_op(mod, op):
    label, method, path, fields = op[:4]
    fl = op[4] if len(op) > 4 else {}
    if not can(mod, label):  # second check, in case an action was reached some other way
        st.error("🔒 Your role does not have permission to do this.")
        return
    if fl.get("custom") == "lab":
        lab_request_form()
        return

    fs, key, vals = [fld(x) for x in fields], f"{mod}|{label}", {}
    if fs:
        with st.form(key):
            cols = st.columns(2)
            for i, f in enumerate(fs):
                with cols[i % 2]:
                    vals[f["sec"] + f["name"]] = widget(f, key + f["name"])
            if fl.get("confirm"):
                vals["_ok"] = st.checkbox("I understand this cannot be undone", key=key + "ok")
            go = st.form_submit_button(label, type="primary", use_container_width=True)
    else:
        go = fl.get("auto") or st.button(label, type="primary", key=key)
    if not go:
        return

    for f in fs:
        if f["req"] and vals[f["sec"] + f["name"]] in (None, ""):
            st.error(f"{f['name'].replace('_', ' ').title()} is required")
            return
    if mod == "Users":
        msg = check_email(str(vals["bemail"])) or check_password(str(vals["bpassword"]))
        if msg:
            st.error(msg)
            return
    if fl.get("confirm") and not vals.get("_ok"):
        st.warning("Tick the confirmation box first.")
        return

    p, q, b, files = path, {}, {}, None
    for f in fs:
        v = vals[f["sec"] + f["name"]]
        if v in (None, ""):
            continue
        if isinstance(v, (date, datetime, dtime)):
            v = v.isoformat()
        if f["sec"] == "p":
            p = p.replace("{" + f["name"] + "}", str(v))
        elif f["sec"] == "q":
            q[f["name"]] = v
        elif f["t"] == "file":
            if v.size > 5 * 1024 * 1024:
                st.error("The file is larger than 5 MB")
                return
            files = {"file": (v.name, v.getvalue(), v.type)}
        else:
            b[f["name"]] = v
    for n in fl.get("dup", []):
        q[n] = b.get(n)

    kw = {"params": q}
    if files:
        kw.update(data=b, files=files)
    elif any(f["sec"] == "b" for f in fs):
        kw["json"] = b

    with st.spinner("Contacting the API..."):
        ok, status, data = http(method, p, **kw)
    if not ok:
        if status == 400:  # show backend validation errors clearly
            st.error(f"⚠️ {err_text(data)}")
        else:
            fail(status, data)
        return
    if method != "GET":
        clear_caches()
    if not fl.get("auto"):
        st.success(f"Success (HTTP {status})")
    if fl.get("dl"):
        st.download_button("Download as JSON", json.dumps(data, indent=2, default=str), "receipt.json", "application/json")
    if data is not None:
        smart(data, fl, mod, key=f"tbl|{mod}|{label}")


# ---------------------------------------------------------------- live search (dropdown + table filter)
# name -> (path, placeholder, id_key, name_keys, kind)
#   id_key    : unique id used to keep duplicates out (None = dedupe by display text)
#   name_keys : fields the display text is built from (the first non-empty one wins)
SEARCH = {
    "Patients": ("/pateint/patient", "🔍  Type a letter, e.g. a, and pick a patient", "patient_id", ("patient_name", "name"), "select"),
    "Doctors": ("/doctor/all-doctor", "🔍  Type a letter, e.g. d, and pick a doctor", "doctor_id", ("docter_name", "doctor_name", "name"), "select"),
    "Departments": ("/doctor/departments", "🔍  Type a letter, e.g. c, and pick a department", "department_id", ("name", "department_name"), "select"),
    "Availability": ("/availability/", "🔍  Type a letter, e.g. M, and pick a day", None, ("available_day",), "select"),
    "Appointments": ("/appointment/all-appointment", "🔍  Type a letter, e.g. S, and pick a status", None, ("status",), "select"),
    "Laboratory": ("/Lab/all-lab-test", "🔍  Type a letter, e.g. c, and pick a test", "test_id", ("test_name", "name"), "select"),
    "Pharmacy": ("/med/all-medicine", "🔍  Type a letter, e.g. p, and pick a medicine", "medicine_id", ("name",), "select"),
    "Billing": ("/invoice/all-invoices", "🔍  Type a letter, e.g. p, and pick a status", None, ("status", "payment_method"), "select"),
}


def search_options(name):
    """Sorted unique display strings for a module's dropdown (cached for 30 s)."""
    cfg = SEARCH.get(name)
    if not cfg or cfg[4] != "select":
        return None
    path, _ph, idk, name_keys, _kind = cfg
    cache = st.session_state.setdefault("_opts", {})
    c = cache.get(name)
    if c and (datetime.now() - c[0]).seconds < 30:
        return c[1]
    ok, _s, d = http("GET", path)
    out = None
    if ok:
        seen, vals = set(), []
        for r in (rows_of(d) or []):
            if not isinstance(r, dict):
                continue
            nm = next((str(r[k]) for k in name_keys if r.get(k) not in (None, "")), None)
            if not nm:
                continue
            key = ("id", r.get(idk)) if idk and r.get(idk) is not None else ("nm", nm)  # de-dupe by id or by text
            if key in seen:
                continue
            seen.add(key)
            vals.append(nm)
        out = sorted(vals, key=str.lower) or None
    cache[name] = (datetime.now(), out)
    return out


def fetch_cached(path, ttl=15):
    """Cache a GET list endpoint for 15 s so that typing does not call the API on every keystroke.
    The cache is cleared after every update or add."""
    cache = st.session_state.setdefault("_rows", {})
    c = cache.get(path)
    if c and (datetime.now() - c[0]).total_seconds() < ttl:
        return True, c[1], c[2]
    ok, status, data = http("GET", path)
    if ok:
        cache[path] = (datetime.now(), status, data)
    return ok, status, data


def run_search(name, q, exact=False):
    """Filter the module's list endpoint by q. exact=True matches the picked display string exactly;
    exact=False does a prefix match (starts with) and is used while typing."""
    cfg = SEARCH[name]
    name_keys = cfg[3]
    ok, status, data = fetch_cached(cfg[0])  # no spinner on purpose: it would change the page height on every keystroke
    if not ok:
        fail(status, data)
        return

    def display(r):
        return next((str(r[k]) for k in name_keys if r.get(k) not in (None, "")), None)

    rows, ql = [], q.lower()
    for r in (rows_of(data) or []):
        if not isinstance(r, dict):
            continue
        if exact:
            if display(r) == q:
                rows.append(r)
            continue
        # Prefix match: "A" -> "Ahmed", "ah" -> "Malik Ahmed" (start of any word)
        for v in r.values():
            if v is None or isinstance(v, (bool, dict, list)):
                continue
            s = str(v).lower()
            if s.startswith(ql) or any(w.startswith(ql) for w in s.split()):
                rows.append(r)
                break
    if not rows:
        st.info(f"No records match “{q}”.")
        return
    st.caption(f"{len(rows)} result(s) for “{q}”")
    table(pd.DataFrame(rows), name, f"tbl|{name}|search")


def make_search_fn(name):
    """Called on every keystroke: the dropdown lists only names that start with the typed text."""
    def fn(term):
        opts = search_options(name) or []
        t = (term or "").strip().lower()
        if not t:
            return opts
        return [o for o in opts if o.lower().startswith(t) or any(w.startswith(t) for w in re.split(r"\W+", o.lower()))]
    return fn


def module_page(name):
    ops = [o for o in OPS[name] if can(name, o[0])]  # only the actions this role may use
    if not ops:
        st.warning("🔒 Your role does not have access to this module.")
        return
    labels = [o[0] for o in ops]
    cfg = SEARCH.get(name)

    # Page heading and search box
    h1, h2 = st.columns([2, 1], gap="large", vertical_alignment="bottom")
    h1.markdown(f"<div class='pt' style='margin-bottom:0;'>{ICON[name]} {name}</div>", unsafe_allow_html=True)

    msg = st.session_state.pop("_msg", None)  # success message shown after a save
    if msg:
        st.success(msg)
    if name == "Users":
        st.caption("Only administrators can create accounts. There is no public sign up.")

    q, exact = "", False
    if cfg:
        with h2:
            if st_searchbox is not None:
                picked = st_searchbox(make_search_fn(name), placeholder=cfg[1], key=f"sb_{name}", clear_on_submit=False,
                                      default_options=(search_options(name) or [])[:50])
                state = st.session_state.get(f"sb_{name}")
                typed = (state.get("search") or "") if isinstance(state, dict) else ""
                q = picked or typed      # the picked value, otherwise whatever is typed
                exact = bool(picked)     # picked = exact match, typed = prefix match
            else:
                st.caption("For live search run: pip install streamlit-searchbox")
                picked = st.selectbox("Search", options=search_options(name) or [], index=None, placeholder=cfg[1],
                                      label_visibility="collapsed", key=f"search_widget_{name}")
                q, exact = (picked or ""), bool(picked)

    left, right = st.columns([1.3, 3.6], gap="large")
    with left:
        sel = st.radio("Actions", labels, label_visibility="collapsed", key="op_" + name)
    with right:
        if q and cfg:
            run_search(name, q, exact=exact)
        else:
            render_op(name, ops[labels.index(sel)])


# ---------------------------------------------------------------- dashboard
def pick(data, *names):
    want = {re.sub(r"[^a-z0-9]", "", n.lower()) for n in names}

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if re.sub(r"[^a-z0-9]", "", str(k).lower()) in want and isinstance(v, (int, float)):
                    return v
            for v in o.values():
                r = walk(v)
                if r is not None:
                    return r
        elif isinstance(o, list):
            for i in o:
                r = walk(i)
                if r is not None:
                    return r
    return walk(data)


def sec(t):
    st.markdown(f"<div class='sec'>{t}</div>", unsafe_allow_html=True)


def kpi(col, label, value, help=None):
    tip = f" title='{html.escape(str(help), quote=True)}'" if help else ""
    col.markdown(f"<div class='kpi'{tip}><div class='kl'>{html.escape(str(label))}</div>"
                 f"<div class='kv'>{html.escape(str(value))}</div></div>", unsafe_allow_html=True)


def bars(df, x, ycols, colors, height=320):
    """Same chart style for every dashboard graph: fixed bar width, same height, same axes."""
    long = df.melt(id_vars=x, value_vars=ycols, var_name="Series", value_name="Count")
    ch = alt.Chart(long).mark_bar(size=26, cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
        x=alt.X(f"{x}:N", sort=None, title=None, axis=alt.Axis(labelAngle=-35)),
        xOffset="Series:N",
        y=alt.Y("Count:Q", title=None, axis=alt.Axis(tickMinStep=1)),
        color=alt.Color("Series:N", scale=alt.Scale(domain=ycols, range=colors), legend=alt.Legend(orient="bottom", title=None)),
        tooltip=[x, "Series", "Count"],
    ).properties(height=height)
    st.altair_chart(ch, use_container_width=True)


def num(v):
    return "-" if v is None else f"{v:,.0f}"


def money(v):
    if v is None:
        return "-"
    if abs(v) >= 1_000_000:
        return f"Rs {v / 1_000_000:.2f}M"
    if abs(v) >= 10_000:
        return f"Rs {v / 1_000:.1f}K"
    return f"Rs {v:,.0f}"


# Dashboard widgets each role may see (deny by default, also when the role is unknown)
DASH = {
    "admin": {"pat", "docs", "depts", "appts", "money", "lab", "stock", "ch_appt", "ch_lab", "alerts"},
    "receptionist": {"pat", "docs", "depts", "appts", "money", "ch_appt"},
    "doctor": {"pat", "appts", "lab", "ch_appt", "ch_lab"},
    "laboratorystaff": {"lab", "ch_lab"},
    "pharmacystaff": {"stock", "alerts"},
}


def chart_appointments(ap):
    sec("Appointments by status")
    s = {k.title(): ap.get(k) or 0 for k in ("scheduled", "rescheduled", "completed", "cancelled")} if isinstance(ap, dict) else {}
    if any(s.values()):
        bars(pd.DataFrame({"Status": list(s), "Appointments": list(s.values())}), "Status", ["Appointments"], ["#13315C"])
    else:
        st.caption("No appointments in this period.")


def chart_lab(lab):
    sec("Laboratory requests by test")
    if lab and all("test_name" in r for r in lab):
        bars(pd.DataFrame(lab)[["test_name", "total_requests", "completed"]].rename(
            columns={"test_name": "Test", "total_requests": "Requested", "completed": "Completed"}),
            "Test", ["Requested", "Completed"], ["#13315C", "#0F766E"])
    else:
        st.caption("No lab requests yet.")


def dashboard():
    u = me()
    st.markdown("<div class='hero hero-row'><div><div class='ttl'>Welcome back</div>"
                "<p>Hospital Management System.</p></div>"
                f"<div class='who-r'><div><div class='nm'>{html.escape(u['name'])}</div>"
                f"<div class='rl'>{html.escape(u['role'] or 'Staff')}</div></div>"
                f"<details class='prof'><summary>{html.escape(u['name'][:1].upper())}</summary><div class='pc'>"
                f"<div class='row'><span>Name</span><b>{html.escape(u['name'])}</b></div>"
                f"<div class='row'><span>Email</span><b>{html.escape(u['email'])}</b></div>"
                f"<div class='row'><span>Role</span><b>{html.escape(u['role'] or 'Not available')}</b></div>"
                "<div class='row'><a href='?logout=true' target='_self' class='logout-btn'>Logout</a></div>"
                "</div></details></div></div>", unsafe_allow_html=True)

    show = DASH.get(role_key(u["role"]), set())
    if not show:
        st.info("No dashboard figures are available for your role.")
        return

    c1, c2 = st.columns([3, 1])
    period = c1.radio("Appointment period", ["Daily", "Weekly", "Monthly"], index=2, horizontal=True)
    c2.button("Refresh", use_container_width=True)
    today = date.today()
    start = {"Daily": today, "Weekly": today - timedelta(days=6), "Monthly": today - timedelta(days=29)}[period]
    rng = {"from_date": start.isoformat(), "to_date": (today + timedelta(days=1)).isoformat()}
    st.caption(f"Showing {start:%d %b %Y} to {today:%d %b %Y}")

    # Only the reports needed by the widgets of this role are requested
    wanted = {
        "pt": ("/pateint/patient", {}, {"pat"}),
        "dd": ("/reports/-calculate-doctor-department", {}, {"docs", "depts"}),
        "ap": ("/reports/appointment-summary", {"period": period}, {"appts", "ch_appt"}),
        "rev": ("/reports/revenue-outstanding", rng, {"money"}),
        "rev_all": ("/reports/revenue-outstanding", {}, {"money"}),
        "low": ("/reports/low-stock-near-expiry", {}, {"stock", "alerts"}),
        "exp": ("/med/expiry-status", {}, {"alerts"}),
        "lab": ("/reports/lab-test-summary", rng, {"lab", "ch_lab"}),
    }
    calls = {k: (p, q) for k, (p, q, feats) in wanted.items() if show & feats}
    with st.spinner("Loading dashboard..."):
        res = {k: http("GET", p, params=q) for k, (p, q) in calls.items()}
    d = {k: (v[2] if v[0] else None) for k, v in res.items()}
    bad = [f"{calls[k][0]} (HTTP {v[1] or 'no response'}: {err_text(v[2])[:140]})" for k, v in res.items() if not v[0]]
    if bad:
        st.warning("Some numbers could not load: " + ", ".join(bad) + ". A 403 means your role cannot read that report.")

    lab = d.get("lab") if isinstance(d.get("lab"), list) else []
    low = d.get("low") if isinstance(d.get("low"), list) else None
    per = period.lower()
    cards = []
    if "pat" in show:
        pt = rows_of(d.get("pt")) or []
        active = sum(1 for p in pt if p.get("status") == "Active" or p.get("is_active") is True or p.get("is_active") == 1)
        cards += [("Registered patients", num(len(pt)), None), ("Active Patients", num(active), None),
                  ("Inactive Patients", num(len(pt) - active), None)]
    if "docs" in show:
        cards.append(("Doctors", num(pick(d.get("dd"), "total_doctors", "doctors")), None))
    if "depts" in show:
        cards.append(("Departments", num(pick(d.get("dd"), "total_departments", "departments")), None))
    if "appts" in show:
        cards.append((f"Appointments ({per})", num(pick(d.get("ap"), "total_appointments")), None))
    if "money" in show:
        rev, out = pick(d.get("rev"), "total_revenue"), pick(d.get("rev"), "total_outstanding")
        cards += [(f"Revenue collected ({per})", money(rev), None if rev is None else f"Rs {rev:,.2f}"),
                  (f"Outstanding ({per})", money(out), None if out is None else f"Rs {out:,.2f}"),
                  ("Lifetime Revenue", money(pick(d.get("rev_all"), "total_revenue")), None),
                  ("Lifetime Outstanding", money(pick(d.get("rev_all"), "total_outstanding")), None)]
    if "lab" in show:
        cards.append((f"Lab requests ({per})", num(sum(r.get("total_requests") or 0 for r in lab)) if lab else "-", None))
    if "stock" in show:
        cards.append(("Low stock / near expiry", num(len(low)) if low is not None else "-", None))
    for i in range(0, len(cards), 4):
        for col, (label, value, tip) in zip(st.columns(4), cards[i:i + 4]):
            kpi(col, label, value, help=tip)
    if "money" in show:
        st.caption("Lifetime totals are not affected by the period selector.")

    charts = [c for c in ("ch_appt", "ch_lab") if c in show]
    for col, c in zip(st.columns(len(charts), gap="large") if charts else [], charts):
        with col:
            if c == "ch_appt":
                chart_appointments(d.get("ap"))
            else:
                chart_lab(lab)

    # Pharmacy alerts (low stock and expired)
    exp_data = d.get("exp")
    if "alerts" in show and (low is not None or exp_data):
        sec("Pharmacy Alerts")
        if low:
            st.markdown("**⚠️ Low Stock Medicines**")
            st.dataframe(pd.DataFrame(low), use_container_width=True, hide_index=True)
        if exp_data and isinstance(exp_data, list):
            st.markdown("**❌ Expired / Near Expiry Medicines**")
            st.dataframe(pd.DataFrame(exp_data), use_container_width=True, hide_index=True)


# ---------------------------------------------------------------- sign in (no sign up: only the admin creates users)
def auth_page():
    left, right = st.columns([1.1, 1], gap="large")
    left.markdown("<div class='hero' style='padding:46px 40px;margin-top:40px'><div class='ttl'>✚ MediCore</div>"
                  "<p style='font-size:1.15rem'>Hospital management in one place.</p><ul>"
                  "<li>Patients, doctors and departments</li><li>Appointments and doctor availability</li>"
                  "<li>Laboratory, pharmacy and billing</li><li>Live reports and dashboard</li></ul></div>", unsafe_allow_html=True)
    with right:
        st.write("")
        if st.session_state.pop("flash", None):
            st.warning("Your session expired. Please sign in again.")
        sec("Sign in")
        st.caption("Accounts are created by an administrator.")
        with st.form("login"):
            email = st.text_input("Email", placeholder="name@example.com")
            pw = st.text_input("Password", type="password")
            if st.form_submit_button("Sign in", type="primary", use_container_width=True):
                msg = check_email(email) or (None if pw else "Enter your password.")
                if msg:
                    st.error(msg)
                else:
                    ok, status, data = http("POST", "/auth/login", json={"email": email.strip(), "password": pw})
                    tok = (data.get("access_token") or data.get("token")) if ok and isinstance(data, dict) else None
                    if tok:
                        reset_ui_state()  # a new login never inherits widgets of a previous role
                        st.session_state.token, st.session_state.user = tok, email.strip()
                        st.session_state.profile = profile_from(data, tok, email.strip())
                        st.rerun()
                    st.error(err_text(data) if not ok else "The login response has no access_token.")


# ---------------------------------------------------------------- app shell
if not st.session_state.token:
    auth_page()
    st.stop()

user = me()
role = user["role"]
pages = [m for m in ["Dashboard"] + list(OPS) if can_open(m, role)]
with st.sidebar:
    st.markdown("<div class='pt' style='color:#fff;font-size:1.5rem'>✚ MediCore</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='who'>{html.escape(user['name'])}<br><span>{html.escape(role or 'Staff')}</span></div>", unsafe_allow_html=True)
    page = st.radio("Menu", pages, format_func=lambda x: f"{ICON[x]}  {x}", label_visibility="collapsed")
    st.divider()
    if st.button("Sign out", use_container_width=True):
        st.session_state.token = ""
        reset_ui_state()
        st.session_state.pop("profile", None)
        st.rerun()

if page == "Dashboard":
    dashboard()
else:
    module_page(page)