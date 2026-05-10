"""
╔══════════════════════════════════════════════════════════╗
║     ACADEMIC AI PLATFORM — For University Lecturers      ║
║  PDF → Slides · MCQ · Exam · Summary · Flashcards · Q&A ║
║  Zero external packages — Python built-ins only          ║
╚══════════════════════════════════════════════════════════╝
"""

import streamlit as st
import requests
import json
import re
import base64
import io
import zipfile
import time

# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AcademicAI — Lecturer Platform",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=DM+Sans:wght@300;400;500;600&display=swap');

*, *::before, *::after { box-sizing: border-box; }
html, body, [class*=css] {
    font-family: 'DM Sans', sans-serif;
    background: #080c14 !important;
    color: #dde3ee !important;
}
.stApp { background: #080c14 !important; }
section[data-testid=stSidebar] {
    background: #050810 !important;
    border-right: 1px solid #1a2235;
}
section[data-testid=stSidebar] * { color: #8899bb !important; }
#MainMenu, footer, header { visibility: hidden; }

/* ── Hero ── */
.hero {
    background: linear-gradient(135deg, #0d1628 0%, #111e38 50%, #0d1628 100%);
    border: 1px solid #1e3060;
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    gap: 1.5rem;
}
.hero-icon { font-size: 3.5rem; line-height: 1; }
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: 2rem; font-weight: 800;
    color: #fff; margin: 0 0 .3rem;
}
.hero p { font-size: .95rem; color: #7a8fb5; margin: 0; }

/* ── Tool cards ── */
.tool-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-bottom: 1.5rem;
}
.tool-card {
    background: #0d1628;
    border: 1px solid #1a2a45;
    border-radius: 12px;
    padding: 1.1rem 1.2rem;
    cursor: pointer;
    transition: all .2s;
}
.tool-card:hover { border-color: #3a7bd5; background: #111e38; }
.tool-card.active { border-color: #3a7bd5; background: #0f1e3a; box-shadow: 0 0 0 1px #3a7bd5; }
.tool-icon { font-size: 1.8rem; margin-bottom: .4rem; }
.tool-name { font-family: 'Syne', sans-serif; font-size: .95rem; font-weight: 700; color: #fff; }
.tool-desc { font-size: .75rem; color: #5a7099; margin-top: 2px; }

/* ── Section cards ── */
.section-card {
    background: #0d1628;
    border: 1px solid #1a2a45;
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
}
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1rem; font-weight: 700;
    color: #fff; margin-bottom: .8rem;
    display: flex; align-items: center; gap: 8px;
}

/* ── MCQ ── */
.mcq-card {
    background: #0a1220;
    border: 1px solid #1a2a45;
    border-radius: 10px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 1rem;
}
.mcq-q {
    font-weight: 600; font-size: .95rem;
    color: #e0e8f8; margin-bottom: .7rem;
}
.mcq-opt {
    display: flex; align-items: flex-start; gap: 10px;
    padding: .4rem .6rem; border-radius: 6px;
    font-size: .88rem; color: #8899bb; margin-bottom: 3px;
    border: 1px solid transparent;
}
.mcq-opt.correct {
    background: #0a2a1a; border-color: #1a5a30; color: #4ade80;
}
.mcq-opt.wrong {
    background: #2a0a0a; border-color: #5a1a1a; color: #f87171;
}
.mcq-letter {
    font-family: 'Syne', sans-serif; font-weight: 700;
    color: #3a7bd5; min-width: 20px;
}
.mcq-explain {
    background: #0f2240;
    border-left: 3px solid #3a7bd5;
    border-radius: 0 6px 6px 0;
    padding: .6rem .9rem;
    font-size: .82rem; color: #7ab3d4;
    margin-top: .6rem;
}

/* ── Flashcard ── */
.flashcard {
    background: linear-gradient(135deg, #0d1e38 0%, #111e38 100%);
    border: 1px solid #2a4070;
    border-radius: 14px;
    padding: 2rem;
    text-align: center;
    min-height: 200px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    margin-bottom: 1rem;
    cursor: pointer;
    transition: all .2s;
}
.flashcard:hover { border-color: #3a7bd5; transform: translateY(-2px); }
.flashcard-front { font-size: 1.1rem; font-weight: 600; color: #e0e8f8; }
.flashcard-back { font-size: .95rem; color: #7ab3d4; margin-top: .8rem; display: none; }
.flashcard-label {
    font-size: .7rem; color: #3a7bd5; text-transform: uppercase;
    letter-spacing: .1em; margin-bottom: .8rem;
}
.fc-counter {
    font-size: .82rem; color: #5a7099; margin-top: .5rem;
}

/* ── Summary ── */
.summary-section {
    background: #0a1220;
    border: 1px solid #1a2a45;
    border-radius: 10px;
    padding: 1.2rem 1.4rem;
    margin-bottom: .8rem;
}
.summary-heading {
    font-family: 'Syne', sans-serif;
    font-size: .95rem; font-weight: 700;
    color: #3a7bd5; margin-bottom: .5rem;
}
.summary-text { font-size: .88rem; color: #8899bb; line-height: 1.7; }
.key-term {
    display: inline-block;
    background: #0f2240; border: 1px solid #2a4070;
    border-radius: 6px; padding: 3px 10px;
    font-size: .8rem; color: #60a5fa;
    margin: 2px 3px;
}

/* ── Exam ── */
.exam-header {
    background: linear-gradient(135deg, #1a0a2e 0%, #2a1050 100%);
    border: 1px solid #4a2080;
    border-radius: 12px;
    padding: 1.5rem;
    text-align: center;
    margin-bottom: 1.2rem;
}
.exam-title { font-family: 'Syne', sans-serif; font-size: 1.3rem; font-weight: 800; color: #fff; }
.exam-meta  { font-size: .82rem; color: #9a7bcc; margin-top: .3rem; }
.exam-section-hdr {
    background: #2a1050;
    border-radius: 8px;
    padding: .6rem 1rem;
    font-family: 'Syne', sans-serif;
    font-size: .9rem; font-weight: 700;
    color: #c4b5fd;
    margin: 1rem 0 .6rem;
}
.exam-q {
    padding: .6rem 0;
    border-bottom: 1px solid #1a2a45;
    font-size: .9rem; color: #dde3ee;
}
.exam-q .qnum { color: #7a5bcc; font-weight: 700; margin-right: 8px; }
.marks-badge {
    float: right;
    background: #1a0a2e;
    border: 1px solid #4a2080;
    border-radius: 20px;
    padding: 1px 8px;
    font-size: .75rem; color: #9a7bcc;
}
.answer-line {
    border-bottom: 1px dashed #2a3a55;
    height: 28px;
    margin: .4rem 0;
}

/* ── Q&A Chat ── */
.qa-msg {
    padding: .8rem 1rem;
    border-radius: 10px;
    margin-bottom: .6rem;
    font-size: .9rem;
    line-height: 1.6;
}
.qa-user {
    background: #0f2240;
    border: 1px solid #1e3a6a;
    color: #c0d4f5;
    text-align: right;
}
.qa-ai {
    background: #0a1a30;
    border: 1px solid #1a2a45;
    color: #8ab4d4;
}
.qa-label {
    font-size: .68rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: .1em;
    color: #3a7bd5; margin-bottom: .3rem;
}

/* ── Progress ── */
.progress-bar { background: #0d1628; border-radius: 8px; height: 5px; overflow: hidden; margin: .5rem 0; }
.progress-fill { height: 100%; border-radius: 8px; background: linear-gradient(90deg, #3a7bd5, #00c896); transition: width .4s ease; }

/* ── Stat pill ── */
.stat-pill {
    display: inline-flex; align-items: center; gap: 6px;
    background: #0d1628; border: 1px solid #1a2a45;
    border-radius: 20px; padding: 4px 12px;
    font-size: .8rem; color: #8899bb; margin-right: 8px;
}
.stat-pill b { color: #fff; }

/* ── Buttons override ── */
.stButton > button {
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
}
.stTextInput > div > div, .stTextArea textarea {
    background: #0d1628 !important;
    border-color: #1a2a45 !important;
    color: #dde3ee !important;
}
.stSelectbox > div > div {
    background: #0d1628 !important;
    border-color: #1a2a45 !important;
    color: #dde3ee !important;
}
.stTabs [data-baseweb=tab-list] { background: #0d1628; border-radius: 8px; padding: 4px; gap: 4px; }
.stTabs [data-baseweb=tab] { color: #5a7099 !important; font-family: 'DM Sans',sans-serif !important; font-size: 13px !important; }
.stTabs [aria-selected=true] { background: #1a2a45 !important; color: #fff !important; border-radius: 6px !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# THEMES FOR PPTX
# ─────────────────────────────────────────────────────────────
THEMES = {
    "Academic Dark":   {"bg":"0F1729","title_bg":"1E293B","accent":"60A5FA","text":"F8FAFC","sub":"94A3B8","box":"1E293B","mono":"93C5FD"},
    "University Blue": {"bg":"0A1940","title_bg":"0F2850","accent":"3B82F6","text":"FFFFFF","sub":"93C5FD","box":"143264","mono":"BAE6FD"},
    "Forest Research": {"bg":"0A1A0A","title_bg":"142E14","accent":"4ADE80","text":"F0FDF4","sub":"86EFAC","box":"143214","mono":"BBF7D0"},
    "Executive White": {"bg":"FFFFFF","title_bg":"F1F5F9","accent":"2563EB","text":"0F172A","sub":"64748B","box":"F8FAFC","mono":"1D4ED8"},
    "Crimson":         {"bg":"140505","title_bg":"280A0A","accent":"EF4444","text":"FEF2F2","sub":"FCA5A5","box":"280A0A","mono":"FECACA"},
    "Purple Scholar":  {"bg":"0F0F1A","title_bg":"1E1E3A","accent":"A855F7","text":"F8FAFC","sub":"C4B5FD","box":"1E1E3A","mono":"DDD6FE"},
}

# ─────────────────────────────────────────────────────────────
# GEMINI API
# ─────────────────────────────────────────────────────────────
def call_gemini(api_key, prompt, pdf_b64=None, max_tokens=8192):
    MODELS = ["gemini-2.5-flash","gemini-2.0-flash",
              "gemini-2.5-flash-preview-05-20","gemini-2.0-flash-lite","gemini-1.5-flash-latest"]
    parts = []
    if pdf_b64:
        parts.append({"inline_data": {"mime_type":"application/pdf","data":pdf_b64}})
    parts.append({"text": prompt})

    last_err = ""
    for model in MODELS:
        url  = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        body = {
            "contents": [{"parts": parts}],
            "generationConfig": {
                "temperature": 0.2,
                "maxOutputTokens": max_tokens,
                "responseMimeType": "application/json"
            }
        }
        try:
            r = requests.post(url, json=body, timeout=120)
        except requests.exceptions.Timeout:
            raise ValueError("Request timed out. Try a shorter document or fewer questions.")
        except requests.exceptions.ConnectionError:
            raise ValueError("No internet connection.")

        if r.status_code == 200:
            d = r.json()
            try:
                return d["candidates"][0]["content"]["parts"][0]["text"]
            except (KeyError, IndexError):
                raise ValueError(f"Unexpected response: {str(d)[:200]}")
        elif r.status_code == 404:
            last_err = r.text; continue
        elif r.status_code == 403:
            raise ValueError("Invalid API key. Get free key at aistudio.google.com/app/apikey")
        elif r.status_code == 429:
            raise ValueError("Rate limit. Wait 1 minute and try again.")
        else:
            raise ValueError(f"API error {r.status_code}: {r.text[:200]}")
    raise ValueError(f"No working Gemini model found.\n{last_err[:150]}")

def call_gemini_text(api_key, prompt, pdf_b64=None, max_tokens=4096):
    """Non-JSON call for Q&A chat."""
    MODELS = ["gemini-2.5-flash","gemini-2.0-flash","gemini-2.0-flash-lite"]
    parts  = []
    if pdf_b64:
        parts.append({"inline_data":{"mime_type":"application/pdf","data":pdf_b64}})
    parts.append({"text":prompt})
    for model in MODELS:
        url  = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        body = {"contents":[{"parts":parts}],"generationConfig":{"temperature":0.3,"maxOutputTokens":max_tokens}}
        try:
            r = requests.post(url, json=body, timeout=90)
            if r.status_code == 200:
                d = r.json()
                return d["candidates"][0]["content"]["parts"][0]["text"]
            elif r.status_code == 404: continue
        except: continue
    raise ValueError("Could not get AI response.")

# ─────────────────────────────────────────────────────────────
# JSON REPAIR
# ─────────────────────────────────────────────────────────────
def safe_parse(raw: str) -> dict:
    text = raw.strip()
    text = re.sub(r"^```(?:json)?","",text).strip()
    text = re.sub(r"```$","",text).strip()
    start = text.find("{"); end = text.rfind("}") + 1
    if start == -1: raise ValueError("No JSON found in AI response.")
    candidate = text[start:end]

    # Fix 1: literal newlines inside strings
    result=[]; in_s=False; esc=False
    for ch in candidate:
        if esc: result.append(ch); esc=False; continue
        if ch=="\\" and in_s: esc=True; result.append(ch); continue
        if ch=='"': in_s=not in_s; result.append(ch); continue
        if in_s and ch=="\n": result.append(" "); continue
        if in_s and ch=="\r": continue
        result.append(ch)
    candidate="".join(result)

    # Fix 2: trailing commas
    candidate = re.sub(r",\s*([\}\]])", r"\1", candidate)

    try: return json.loads(candidate)
    except json.JSONDecodeError: pass

    # Fix 3: bad backslashes
    candidate = re.sub(r'(?<!\\)\\([^"\\/bfnrtu])', r' ', candidate)
    try: return json.loads(candidate)
    except json.JSONDecodeError: pass

    # Fix 4: close unclosed structures
    stack=[]; in_s=False; esc=False
    for ch in candidate:
        if esc: esc=False; continue
        if ch=="\\" and in_s: esc=True; continue
        if ch=='"': in_s=not in_s; continue
        if not in_s:
            if ch in "{[": stack.append("}" if ch=="{" else "]")
            elif ch in "}]" and stack and stack[-1]==ch: stack.pop()
    candidate = candidate + "".join(reversed(stack))
    candidate = re.sub(r",\s*([\}\]])", r"\1", candidate)
    try: return json.loads(candidate)
    except: pass

    raise ValueError("Could not parse AI response. Click Generate again — sometimes Gemini returns different output.")

# ─────────────────────────────────────────────────────────────
# PPTX BUILDER (pure zipfile + xml)
# ─────────────────────────────────────────────────────────────
def emu(i): return int(i*914400)
def pt(p):  return int(p*12700)
SLIDE_W=emu(13.33); SLIDE_H=emu(7.5)

def xe(s):
    return (str(s).replace("&","&amp;").replace("<","&lt;")
            .replace(">","&gt;").replace('"',"&quot;").replace("'","&apos;"))

def sp_rect(n,x,y,w,h,fill,line=None,lw=0):
    ln=(f'<a:ln w="{pt(lw)}"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>'
        if line and lw>0 else '<a:ln><a:noFill/></a:ln>')
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="1" name="{n}"/>'
            f'<p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/>'
            f'<a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>{ln}</p:spPr></p:sp>')

def mk_para(text,sz,bold=False,italic=False,color="FFFFFF",
            align="l",font="Calibri",bullet="",spc=0):
    alg={"l":"l","c":"ctr","r":"r"}.get(align,"l")
    b=' b="1"' if bold else ""; i=' i="1"' if italic else ""
    bul=f'<a:buChar char="{xe(bullet)}"/>' if bullet else "<a:buNone/>"
    sa=f'<a:spcAft><a:spcPts val="{spc*100}"/></a:spcAft>' if spc else ""
    return (f'<a:p><a:pPr algn="{alg}" indent="0" marL="228600">{bul}{sa}</a:pPr>'
            f'<a:r><a:rPr lang="en-US" sz="{int(sz*100)}" dirty="0"{b}{i}>'
            f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
            f'<a:latin typeface="{font}"/></a:rPr>'
            f'<a:t>{xe(text)}</a:t></a:r></a:p>')

def txbox(n,x,y,w,h,paras):
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="2" name="{n}"/>'
            f'<p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/>'
            f'<a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
            f'<p:txBody><a:bodyPr wrap="square" lIns="45720" rIns="45720" tIns="45720" bIns="45720"/>'
            f'<a:lstStyle/>{"".join(paras)}</p:txBody></p:sp>')

def sld_xml(shapes,bg):
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
            f' xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
            f' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            f'<p:cSld><p:bg><p:bgPr>'
            f'<a:solidFill><a:srgbClr val="{bg}"/></a:solidFill>'
            f'<a:effectLst/></p:bgPr></p:bg><p:spTree>'
            f'<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            f'<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{SLIDE_W}" cy="{SLIDE_H}"/>'
            f'<a:chOff x="0" y="0"/><a:chExt cx="{SLIDE_W}" cy="{SLIDE_H}"/></a:xfrm></p:grpSpPr>'
            f'{"".join(shapes)}</p:spTree></p:cSld></p:sld>')

def hdr(title,T):
    return [sp_rect("top",0,0,13.33,0.14,T["accent"]),
            sp_rect("tb",0.4,0.22,12.53,0.90,T["title_bg"]),
            txbox("tt",0.55,0.24,12.2,0.86,[mk_para(title,26,bold=True,color=T["text"],font="Georgia")])]

def bld_title(s,T):
    return sld_xml([sp_rect("bg",0,0,13.33,7.5,T["bg"]),sp_rect("bar",0,0,0.22,7.5,T["accent"]),
                    sp_rect("ln",0.5,7.0,4.5,0.06,T["accent"]),
                    txbox("ti",0.5,1.1,12.3,2.2,[mk_para(s.get("title",""),44,bold=True,color=T["text"],font="Georgia")]),
                    txbox("su",0.5,3.4,12.3,0.9,[mk_para(s.get("subtitle",""),22,color=T["sub"])]),
                    txbox("au",0.5,4.5,12.3,0.7,[mk_para(s.get("body",""),16,italic=True,color=T["sub"])])],T["bg"])

def bld_bullets(s,T):
    sh=hdr(s.get("title",""),T)
    ps=[mk_para(b,18,color=T["sub"],bullet="▸",spc=4) for b in s.get("bullets",[])]
    sh.append(txbox("bd",0.6,1.28,12.2,5.9,ps))
    return sld_xml(sh,T["bg"])

def bld_lecture(s,T):
    sh=hdr(s.get("title",""),T); ps=[]
    def sec(lbl,content,mono=False):
        if not content: return
        ps.append(mk_para(lbl,14,bold=True,color=T["accent"],spc=2))
        fn="Courier New" if mono else "Calibri"
        col=T["mono"] if mono else T["sub"]
        for line in str(content).split("\\n"):
            ps.append(mk_para(line.strip() or " ",15 if mono else 16,color=col,font=fn,spc=1))
        ps.append(mk_para(" ",5,color=T["bg"]))
    sec("📖  THEORY",s.get("theory",""))
    sec("📐  FORMULA",s.get("formula",""),mono=True)
    if s.get("where"): ps.append(mk_para("   "+s["where"],13,italic=True,color=T["sub"])); ps.append(mk_para(" ",5,color=T["bg"]))
    sec("✏️  EXAMPLE",s.get("example",""))
    sec("🔢  CALCULATION",s.get("calculation",""),mono=True)
    sh.append(txbox("bd",0.6,1.26,12.2,6.0,ps))
    return sld_xml(sh,T["bg"])

def bld_formula(s,T):
    sh=hdr(s.get("title",""),T)
    sh.append(sp_rect("fb",1.5,1.32,10.3,1.4,T["title_bg"],T["accent"],1.2))
    sh.append(txbox("fml",1.6,1.35,10.1,1.35,[mk_para(s.get("formula",""),30,bold=True,color=T["text"],font="Courier New",align="c")]))
    ps=[]
    if s.get("where"):
        ps.append(mk_para("Where:",15,bold=True,color=T["accent"]))
        for p in str(s["where"]).split(","):
            ps.append(mk_para(p.strip(),15,color=T["sub"],bullet="•"))
        ps.append(mk_para(" ",5,color=T["bg"]))
    if s.get("example"):
        ps.append(mk_para("Worked Example:",15,bold=True,color=T["accent"]))
        ps.append(mk_para(s["example"],15,color=T["sub"]))
        ps.append(mk_para(" ",5,color=T["bg"]))
    if s.get("calculation"):
        ps.append(mk_para("Solution:",15,bold=True,color=T["accent"]))
        for line in str(s["calculation"]).split("\\n"):
            ps.append(mk_para(line.strip() or " ",15,color=T["mono"],font="Courier New"))
    if ps: sh.append(txbox("rest",0.6,2.88,12.2,4.4,ps))
    return sld_xml(sh,T["bg"])

def bld_two_col(s,T):
    sh=hdr(s.get("title",""),T)
    sh+=[sp_rect("lc",0.35,1.1,6.1,6.0,T["box"],T["accent"],0.7),
         sp_rect("lh",0.35,1.1,6.1,0.5,T["accent"]),
         txbox("lt",0.45,1.12,5.9,0.46,[mk_para(s.get("left_title",""),14,bold=True,color="FFFFFF",align="c")])]
    sh.append(txbox("lb",0.45,1.7,5.9,5.2,[mk_para(b,15,color=T["sub"],bullet="▸",spc=3) for b in s.get("left_points",[])]))
    sh+=[sp_rect("rc",6.88,1.1,6.1,6.0,T["box"],T["accent"],0.7),
         sp_rect("rh",6.88,1.1,6.1,0.5,T["accent"]),
         txbox("rt",6.98,1.12,5.9,0.46,[mk_para(s.get("right_title",""),14,bold=True,color="FFFFFF",align="c")])]
    sh.append(txbox("rb",6.98,1.7,5.9,5.2,[mk_para(b,15,color=T["sub"],bullet="▸",spc=3) for b in s.get("right_points",[])]))
    return sld_xml(sh,T["bg"])

def bld_stat(s,T):
    sh=hdr(s.get("title",""),T); xpos=[0.4,4.65,8.9]; ww=3.9
    for i,si in enumerate(s.get("stats",[])[:3]):
        xp=xpos[i]
        sh+=[sp_rect(f"sc{i}",xp,1.3,ww,3.6,T["box"],T["accent"],0.8),
             sp_rect(f"sl{i}",xp,1.3,ww,0.12,T["accent"]),
             txbox(f"sv{i}",xp+0.1,1.55,ww-0.2,1.5,[mk_para(si.get("value",""),52,bold=True,color=T["accent"],font="Georgia",align="c")]),
             txbox(f"slb{i}",xp+0.1,3.1,ww-0.2,0.6,[mk_para(si.get("label",""),14,color=T["sub"],align="c")])]
        if si.get("note"): sh.append(txbox(f"sn{i}",xp+0.1,3.72,ww-0.2,0.6,[mk_para(si["note"],12,italic=True,color=T["sub"],align="c")]))
    if s.get("body"): sh.append(txbox("bd",0.5,5.1,12.3,1.1,[mk_para(s["body"],14,italic=True,color=T["sub"])]))
    return sld_xml(sh,T["bg"])

def bld_table(s,T):
    sh=hdr(s.get("title",""),T); ps=[]
    headers=s.get("headers",[]); rows=s.get("rows",[])
    if headers:
        ps.append(mk_para("  |  ".join(str(h)[:18] for h in headers),14,bold=True,color=T["accent"],font="Courier New"))
        ps.append(mk_para("─"*60,10,color=T["sub"],font="Courier New"))
        for row in rows[:14]:
            cells=[str(v)[:18] for v in row[:len(headers)]]
            while len(cells)<len(headers): cells.append("")
            ps.append(mk_para("  |  ".join(cells),13,color=T["sub"],font="Courier New",spc=2))
    else: ps.append(mk_para("No table data.",16,color=T["sub"]))
    sh.append(txbox("tbl",0.5,1.3,12.3,5.9,ps))
    return sld_xml(sh,T["bg"])

def bld_conclusion(s,T):
    sh=hdr(s.get("title","Key Takeaways"),T)
    sh+=[sp_rect("cb",0.4,1.2,12.53,5.9,T["box"],T["accent"],0.8),sp_rect("bb",0,7.36,13.33,0.14,T["accent"])]
    ps=[mk_para(b,18,color=T["sub"],bullet="✓",spc=6) for b in s.get("bullets",[])]
    sh.append(txbox("bd",0.7,1.4,12.0,5.7,ps))
    return sld_xml(sh,T["bg"])

def build_slide(s,T):
    t=s.get("type","bullets")
    if   t=="title":        return bld_title(s,T)
    elif t=="lecture":      return bld_lecture(s,T)
    elif t=="formula":      return bld_formula(s,T)
    elif t=="two_col":      return bld_two_col(s,T)
    elif t=="stat_callout": return bld_stat(s,T)
    elif t=="table":        return bld_table(s,T)
    elif t=="conclusion":   return bld_conclusion(s,T)
    else:                   return bld_bullets(s,T)

def assemble_pptx(slides_xml_list):
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,"w",zipfile.ZIP_DEFLATED) as z:
        ct_s="\n".join(f'<Override PartName="/ppt/slides/slide{i+1}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>' for i in range(len(slides_xml_list)))
        z.writestr("[Content_Types].xml",f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>
<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>
<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>
<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
{ct_s}</Types>""")
        z.writestr("_rels/.rels",'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/></Relationships>')
        z.writestr("docProps/app.xml",'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>AcademicAI Platform</Application></Properties>')
        z.writestr("ppt/theme/theme1.xml",'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="T"><a:themeElements><a:clrScheme name="O"><a:dk1><a:sysClr lastClr="000000" val="windowText"/></a:dk1><a:lt1><a:sysClr lastClr="FFFFFF" val="window"/></a:lt1><a:dk2><a:srgbClr val="44546A"/></a:dk2><a:lt2><a:srgbClr val="E7E6E6"/></a:lt2><a:accent1><a:srgbClr val="4472C4"/></a:accent1><a:accent2><a:srgbClr val="ED7D31"/></a:accent2><a:accent3><a:srgbClr val="A9D18E"/></a:accent3><a:accent4><a:srgbClr val="FFC000"/></a:accent4><a:accent5><a:srgbClr val="5B9BD5"/></a:accent5><a:accent6><a:srgbClr val="70AD47"/></a:accent6><a:hlink><a:srgbClr val="0563C1"/></a:hlink><a:folHlink><a:srgbClr val="954F72"/></a:folHlink></a:clrScheme><a:fontScheme name="O"><a:majorFont><a:latin typeface="Calibri Light"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont><a:minorFont><a:latin typeface="Calibri"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont></a:fontScheme><a:fmtScheme name="O"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst><a:lnStyleLst><a:ln w="6350"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="12700"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="19050"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst><a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst><a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst></a:fmtScheme></a:themeElements></a:theme>')
        z.writestr("ppt/slideMasters/slideMaster1.xml",'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><p:cSld><p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/><p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst><p:txStyles><p:titleStyle><a:lstStyle/></p:titleStyle><p:bodyStyle><a:lstStyle/></p:bodyStyle><p:otherStyle><a:lstStyle/></p:otherStyle></p:txStyles></p:sldMaster>')
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels",'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/></Relationships>')
        z.writestr("ppt/slideLayouts/slideLayout1.xml",'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" type="blank"><p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>')
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels",'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/></Relationships>')
        sld_ids="\n".join(f'<p:sldId id="{256+i}" r:id="rId{i+3}"/>' for i in range(len(slides_xml_list)))
        prs_rels="\n".join(f'<Relationship Id="rId{i+3}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i+1}.xml"/>' for i in range(len(slides_xml_list)))
        for i,xml in enumerate(slides_xml_list):
            z.writestr(f"ppt/slides/slide{i+1}.xml",xml)
            z.writestr(f"ppt/slides/_rels/slide{i+1}.xml.rels",'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/></Relationships>')
        z.writestr("ppt/presentation.xml",f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
                xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
                xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" saveSubsetFonts="1">
<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>
<p:sldIdLst>{sld_ids}</p:sldIdLst>
<p:sldSz cx="{SLIDE_W}" cy="{SLIDE_H}" type="custom"/>
<p:notesSz cx="{emu(7.5)}" cy="{emu(10)}"/>
</p:presentation>""")
        z.writestr("ppt/_rels/presentation.xml.rels",f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>
{prs_rels}</Relationships>""")
    buf.seek(0); return buf.read()

# ─────────────────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────────────────
for k,v in {"tool":"slides","pdf_b64":None,"filename":"","chat":[],"fc_idx":0,"fc_show":False,"mcq_data":None,"summary_data":None,"exam_data":None,"fc_data":None}.items():
    if k not in st.session_state: st.session_state[k]=v

# ─────────────────────────────────────────────────────────────
# PROGRESS HELPERS
# ─────────────────────────────────────────────────────────────
def show_progress(status_el, prog_el, msg, pct):
    status_el.markdown(f'<div style="text-align:center;font-size:.9rem;color:#5a7099;margin:.4rem 0">{msg}</div>',unsafe_allow_html=True)
    prog_el.markdown(f'<div class="progress-bar"><div class="progress-fill" style="width:{pct}%"></div></div>',unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🔑 Gemini API Key")
    st.markdown('<div style="background:#0a1220;border:1px solid #1e3060;border-radius:8px;padding:.8rem;font-size:.78rem;color:#5a7099;line-height:1.7;margin-bottom:.8rem">Free key at <a href="https://aistudio.google.com/app/apikey" target="_blank" style="color:#3a7bd5">aistudio.google.com</a><br>No credit card · No signup fee</div>',unsafe_allow_html=True)
    api_key = st.text_input("","",type="password",placeholder="AIzaSy...",label_visibility="collapsed")
    st.markdown("---")
    st.markdown("### 📄 Upload PDF")
    uploaded = st.file_uploader("",type=["pdf"],label_visibility="collapsed")
    if uploaded:
        b64 = base64.standard_b64encode(uploaded.getvalue()).decode()
        st.session_state.pdf_b64   = b64
        st.session_state.filename  = uploaded.name
        kb = len(uploaded.getvalue())//1024
        st.markdown(f'<div style="background:#0a1e0a;border:1px solid #1a4a1a;border-radius:8px;padding:.6rem .9rem;font-size:.8rem;color:#4ade80">✓ {uploaded.name}<br><span style="color:#5a7099">{kb} KB</span></div>',unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### 🎨 Slide Theme")
    sel_theme = st.selectbox("",list(THEMES.keys()),label_visibility="collapsed")
    st.markdown("---")
    st.markdown("### ⚙️ Settings")
    num_slides   = st.slider("Slides",        6, 20, 10)
    num_mcq      = st.slider("MCQ questions", 5, 30, 15)
    num_fc       = st.slider("Flashcards",    5, 30, 12)
    difficulty   = st.selectbox("Exam difficulty",["Easy","Medium","Hard","Mixed"])
    course_name  = st.text_input("Course name (optional)",placeholder="e.g. Engineering Mathematics")
    focus_topic  = st.text_input("Focus topic (optional)",placeholder="e.g. integration, Newton's laws")

# ─────────────────────────────────────────────────────────────
# HERO
# ─────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="hero">
  <div class="hero-icon">🎓</div>
  <div>
    <h1>AcademicAI — Lecturer Platform</h1>
    <p>PDF → Lecture Slides · MCQ · Exam Paper · Summary · Flashcards · Q&A Chat · All in one place</p>
  </div>
  <div style="margin-left:auto;text-align:right">
    <div class="stat-pill"><b>{st.session_state.filename[:20] + "..." if len(st.session_state.filename)>20 else st.session_state.filename or "No PDF"}</b></div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# TOOL SELECTOR
# ─────────────────────────────────────────────────────────────
TOOLS = [
    ("slides",     "📊", "Lecture Slides",  "PPTX with formulas, examples, charts"),
    ("mcq",        "❓", "MCQ Generator",   "Multiple choice with answers & explanations"),
    ("exam",       "📝", "Exam Paper",      "Full exam with sections and mark scheme"),
    ("summary",    "📋", "Smart Summary",   "Key concepts, terms, and mind map"),
    ("flashcards", "🃏", "Flashcards",      "Study cards with Q&A for revision"),
    ("qa",         "💬", "AI Tutor Chat",   "Ask any question about your document"),
]

cols = st.columns(6)
for i,(tid,icon,name,desc) in enumerate(TOOLS):
    with cols[i]:
        active = "active" if st.session_state.tool==tid else ""
        if st.button(f"{icon}\n{name}", key=f"tool_{tid}", use_container_width=True):
            st.session_state.tool = tid
            st.rerun()
        st.markdown(f'<div style="font-size:.68rem;color:#5a7099;text-align:center;margin-top:-8px">{desc}</div>',unsafe_allow_html=True)

st.markdown("---")

# ─────────────────────────────────────────────────────────────
# GUARD
# ─────────────────────────────────────────────────────────────
def check_ready():
    if not api_key:
        st.warning("🔑 Enter your Gemini API key in the sidebar. Free at aistudio.google.com/app/apikey")
        return False
    if not st.session_state.pdf_b64:
        st.warning("📄 Upload a PDF in the sidebar to get started.")
        return False
    return True

tool = st.session_state.tool

# ═════════════════════════════════════════════════════════════
# 1. LECTURE SLIDES
# ═════════════════════════════════════════════════════════════
if tool == "slides":
    st.markdown("## 📊 Lecture Slides Generator")
    c1,c2 = st.columns([2,1])
    with c1:
        pres_style = st.selectbox("Presentation style",["University Lecture","Research Paper Summary","Technical Report","Business Analysis"])
        incl_forms = st.checkbox("Extract formulas & equations", value=True)
        incl_examp = st.checkbox("Include worked examples",      value=True)
        incl_tabl  = st.checkbox("Extract tables & data",        value=True)
    with c2:
        st.markdown('<div style="background:#0a1220;border:1px solid #1a2a45;border-radius:8px;padding:1rem;font-size:.82rem;color:#5a7099"><b style="color:#fff">Slide Types:</b><br>📖 Theory · 📐 Formula<br>✏️ Example · 🔢 Calculation<br>📊 Table · 🔄 Two-column<br>📈 Statistics · ✓ Conclusion</div>',unsafe_allow_html=True)

    if st.button("✨ Generate Lecture Slides", type="primary", use_container_width=True):
        if not check_ready(): st.stop()
        st_el=st.empty(); pr_el=st.empty()
        try:
            show_progress(st_el,pr_el,"🧠 AI reading PDF as university professor…",20)
            focus_instr = f"Focus especially on: {focus_topic}." if focus_topic else ""
            course_instr = f"This is for the course: {course_name}." if course_name else ""
            prompt = f"""You are a brilliant university professor. Read this entire PDF deeply.
Create a {num_slides}-slide {pres_style} presentation. {course_instr} {focus_instr}

RULES: Use ONLY real content from the PDF. Never invent. Act as a lecturer.
For every formula: show it exactly, define variables, give a worked numerical example with steps.
{"Extract every formula and equation exactly." if incl_forms else ""}
{"Include worked examples with step-by-step calculation." if incl_examp else ""}
{"Extract all tables with exact data." if incl_tabl else ""}

CRITICAL JSON: Return raw JSON only. No fences. Strings on ONE line. Use \\n for line breaks. No trailing commas.

{{
  "title":"document title","subtitle":"subject","author":"author",
  "slides":[
    {{"slide_num":1,"type":"title","title":"...","subtitle":"...","body":"Author · Year"}},
    {{"slide_num":2,"type":"bullets","title":"...","bullets":["fact 1","fact 2","fact 3","fact 4","fact 5"]}},
    {{"slide_num":3,"type":"lecture","title":"Concept","theory":"explanation","formula":"y=mx+c","where":"y=output, m=slope, x=input, c=intercept","example":"Given m=3 c=2 x=4","calculation":"y=3*4+2\\ny=14"}},
    {{"slide_num":4,"type":"formula","title":"Formula Name","formula":"E=mc^2","where":"E=energy, m=mass, c=speed of light","example":"Find energy for 0.5kg","calculation":"E=0.5*(3e8)^2\\nE=4.5e16 J"}},
    {{"slide_num":5,"type":"two_col","title":"...","left_title":"...","left_points":["a","b","c"],"right_title":"...","right_points":["x","y","z"]}},
    {{"slide_num":6,"type":"stat_callout","title":"...","stats":[{{"value":"87%","label":"name","note":"context"}},{{"value":"3.14","label":"name","note":"ctx"}},{{"value":"2.4M","label":"name","note":"ctx"}}],"body":"context"}},
    {{"slide_num":7,"type":"table","title":"...","headers":["Col1","Col2","Col3"],"rows":[["a","b","c"],["d","e","f"]]}},
    {{"slide_num":8,"type":"conclusion","title":"Key Takeaways","bullets":["finding 1","finding 2","formula learned","application","next steps"]}}
  ]
}}
Generate exactly {num_slides} slides. Use lecture/formula for technical content."""

            raw = call_gemini(api_key, prompt, st.session_state.pdf_b64, 8192)
            show_progress(st_el,pr_el,"🔧 Repairing & parsing JSON…",50)
            plan = safe_parse(raw)
            show_progress(st_el,pr_el,"🎨 Building slides…",65)
            T    = THEMES[sel_theme]
            xmls = []
            slides = plan.get("slides",[])
            for i,s in enumerate(slides):
                show_progress(st_el,pr_el,f"🖼️ Slide {i+1}/{len(slides)}…",65+int(i/max(len(slides),1)*25))
                xmls.append(build_slide(s,T))
            show_progress(st_el,pr_el,"💾 Assembling PPTX…",93)
            pptx = assemble_pptx(xmls)
            st_el.empty(); pr_el.empty()
            st.success(f"✅ {len(xmls)} slides ready!")
            safe=re.sub(r"[^a-zA-Z0-9_\- ]","",plan.get("title","slides"))[:40].strip().replace(" ","_") or "slides"
            st.download_button("⬇️ Download Slides (.pptx)",data=pptx,file_name=f"{safe}.pptx",
                               mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                               use_container_width=True)
        except (ValueError, Exception) as e:
            st_el.empty(); pr_el.empty()
            st.error(str(e))

# ═════════════════════════════════════════════════════════════
# 2. MCQ GENERATOR
# ═════════════════════════════════════════════════════════════
elif tool == "mcq":
    st.markdown("## ❓ MCQ Generator")
    c1,c2,c3 = st.columns(3)
    with c1: mcq_diff = st.selectbox("Difficulty",["Easy","Medium","Hard","Mixed"])
    with c2: mcq_type = st.selectbox("Question type",["Conceptual","Calculation-based","Mixed"])
    with c3: show_ans = st.checkbox("Show answers & explanations",value=True)

    if st.button("🎯 Generate MCQ Questions", type="primary", use_container_width=True):
        if not check_ready(): st.stop()
        st_el=st.empty(); pr_el=st.empty()
        try:
            show_progress(st_el,pr_el,"🧠 AI generating MCQ questions…",30)
            focus_instr = f"Focus on: {focus_topic}." if focus_topic else ""
            prompt = f"""You are a university examiner. Read this PDF and create {num_mcq} multiple choice questions.
Difficulty: {mcq_diff}. Type: {mcq_type}. {focus_instr}
Include calculation-based questions with real numbers from the document where possible.
Each question must have 4 options (A,B,C,D) with exactly one correct answer.

Return raw JSON only, no fences, no explanation:
{{
  "subject": "subject name from PDF",
  "questions": [
    {{
      "num": 1,
      "question": "Question text here?",
      "options": {{"A":"option text","B":"option text","C":"option text","D":"option text"}},
      "correct": "A",
      "explanation": "Why A is correct and others wrong. Include formula/calculation if applicable.",
      "difficulty": "Easy",
      "topic": "specific topic from PDF"
    }}
  ]
}}
Generate exactly {num_mcq} questions covering all major topics in the document."""

            raw = call_gemini(api_key, prompt, st.session_state.pdf_b64, 8192)
            show_progress(st_el,pr_el,"✅ Parsing questions…",80)
            data = safe_parse(raw)
            st.session_state.mcq_data = data
            st_el.empty(); pr_el.empty()
        except (ValueError, Exception) as e:
            st_el.empty(); pr_el.empty()
            st.error(str(e))

    if st.session_state.mcq_data:
        data = st.session_state.mcq_data
        qs   = data.get("questions",[])
        subj = data.get("subject","")
        st.markdown(f'<div style="margin-bottom:1rem"><span class="stat-pill">📚 <b>{subj}</b></span><span class="stat-pill">❓ <b>{len(qs)}</b> questions</span></div>',unsafe_allow_html=True)

        # Download as text
        txt = f"MCQ — {subj}\n{'='*60}\n\n"
        for q in qs:
            txt += f"Q{q.get('num','')}: [{q.get('difficulty','')}] {q.get('question','')}\n"
            for k,v in q.get("options",{}).items():
                marker = " ✓" if k==q.get("correct","") and show_ans else ""
                txt += f"  {k}) {v}{marker}\n"
            if show_ans: txt += f"  → Answer: {q.get('correct','')} | {q.get('explanation','')}\n"
            txt += "\n"
        st.download_button("⬇️ Download MCQ (.txt)",data=txt.encode(),file_name="mcq.txt",mime="text/plain")

        # Display
        for q in qs:
            corr = q.get("correct","")
            st.markdown(f"""
            <div class="mcq-card">
              <div style="display:flex;justify-content:space-between;margin-bottom:.4rem">
                <span style="font-size:.7rem;color:#3a7bd5;font-weight:700">Q{q.get("num","")} · {q.get("topic","")}</span>
                <span style="font-size:.7rem;background:#0f2240;border:1px solid #1e3a6a;border-radius:20px;padding:1px 8px;color:#7ab3d4">{q.get("difficulty","")}</span>
              </div>
              <div class="mcq-q">{q.get("question","")}</div>
            """, unsafe_allow_html=True)
            for k,v in q.get("options",{}).items():
                cls = ""
                if show_ans:
                    cls = "correct" if k==corr else ""
                st.markdown(f'<div class="mcq-opt {cls}"><span class="mcq-letter">{k}</span>{v}</div>',unsafe_allow_html=True)
            if show_ans and q.get("explanation"):
                st.markdown(f'<div class="mcq-explain">💡 {q["explanation"]}</div>',unsafe_allow_html=True)
            st.markdown("</div>",unsafe_allow_html=True)

# ═════════════════════════════════════════════════════════════
# 3. EXAM PAPER
# ═════════════════════════════════════════════════════════════
elif tool == "exam":
    st.markdown("## 📝 Exam Paper Generator")
    c1,c2,c3,c4 = st.columns(4)
    with c1: exam_dur  = st.selectbox("Duration",["1 hour","1.5 hours","2 hours","2.5 hours","3 hours"])
    with c2: total_mks = st.selectbox("Total marks",["50","60","80","100"])
    with c3: incl_ms   = st.checkbox("Include mark scheme",value=True)
    with c4: incl_calc = st.checkbox("Calculation questions",value=True)

    if st.button("📝 Generate Exam Paper", type="primary", use_container_width=True):
        if not check_ready(): st.stop()
        st_el=st.empty(); pr_el=st.empty()
        try:
            show_progress(st_el,pr_el,"🧠 AI generating exam paper…",30)
            course_instr = f"Course: {course_name}." if course_name else ""
            focus_instr  = f"Focus on: {focus_topic}." if focus_topic else ""
            prompt = f"""You are a chief university examiner. Read this PDF and create a professional exam paper.
{course_instr} Duration: {exam_dur}. Total marks: {total_mks}. Difficulty: {difficulty}. {focus_instr}
{"Include calculation questions with real numerical values from the document." if incl_calc else ""}

Return raw JSON only, no fences:
{{
  "title": "exam title",
  "course": "course name",
  "duration": "{exam_dur}",
  "total_marks": {total_mks},
  "instructions": ["Answer ALL questions in Section A","Answer any 3 questions from Section B","Show all working for calculation questions","Write clearly"],
  "sections": [
    {{
      "name": "Section A",
      "description": "Short answer questions",
      "marks": 30,
      "questions": [
        {{
          "num": "1",
          "text": "Define [key term from PDF] and give two examples. (3 marks)",
          "marks": 3,
          "answer_lines": 4,
          "model_answer": "Full model answer here with all marking points clearly stated"
        }}
      ]
    }},
    {{
      "name": "Section B",
      "description": "Long answer and calculation questions",
      "marks": 50,
      "questions": [
        {{
          "num": "2",
          "text": "Full question with multiple parts here. Show all workings.",
          "marks": 15,
          "answer_lines": 12,
          "parts": [
            {{"part":"a","text":"First part of question (5 marks)","marks":5,"model_answer":"answer"}},
            {{"part":"b","text":"Second part (5 marks)","marks":5,"model_answer":"answer"}},
            {{"part":"c","text":"Third part involving calculation (5 marks)","marks":5,"model_answer":"step1 → step2 → answer"}}
          ]
        }}
      ]
    }}
  ]
}}
Create a complete, balanced exam covering all major topics in the document."""

            raw  = call_gemini(api_key, prompt, st.session_state.pdf_b64, 8192)
            show_progress(st_el,pr_el,"✅ Parsing exam paper…",80)
            data = safe_parse(raw)
            st.session_state.exam_data = data
            st_el.empty(); pr_el.empty()
        except (ValueError, Exception) as e:
            st_el.empty(); pr_el.empty()
            st.error(str(e))

    if st.session_state.exam_data:
        data = st.session_state.exam_data

        # Build text version for download
        txt  = f"{'='*70}\n{data.get('title','EXAM').upper()}\n{'='*70}\n"
        txt += f"Course: {data.get('course','')} | Duration: {data.get('duration','')} | Total Marks: {data.get('total_marks','')}\n\n"
        txt += "INSTRUCTIONS:\n"
        for inst in data.get("instructions",[]): txt += f"  • {inst}\n"
        txt += "\n"
        for sec in data.get("sections",[]):
            txt += f"\n{sec.get('name','').upper()} — {sec.get('description','')} ({sec.get('marks','')} marks)\n{'─'*60}\n"
            for q in sec.get("questions",[]):
                txt += f"\nQ{q.get('num','')}. {q.get('text','')}  [{q.get('marks','')} marks]\n"
                if q.get("parts"):
                    for p in q["parts"]: txt += f"  ({p.get('part','')}) {p.get('text','')}  [{p.get('marks','')} marks]\n"
                txt += "\n"+"_"*50+"\n"*(q.get("answer_lines",4))
        if incl_ms:
            txt += "\n\n" + "="*70 + "\nMARK SCHEME\n" + "="*70 + "\n"
            for sec in data.get("sections",[]):
                txt += f"\n{sec.get('name','').upper()}\n"
                for q in sec.get("questions",[]):
                    txt += f"\nQ{q.get('num','')} [{q.get('marks','')} marks]:\n{q.get('model_answer','')}\n"
                    if q.get("parts"):
                        for p in q["parts"]: txt += f"  ({p.get('part','')}) {p.get('model_answer','')}\n"

        st.download_button("⬇️ Download Exam Paper (.txt)", data=txt.encode(),
                           file_name="exam_paper.txt", mime="text/plain")

        # Display exam
        st.markdown(f"""
        <div class="exam-header">
          <div class="exam-title">{data.get('title','EXAMINATION')}</div>
          <div class="exam-meta">
            {data.get('course','')} &nbsp;·&nbsp;
            Duration: {data.get('duration','')} &nbsp;·&nbsp;
            Total Marks: {data.get('total_marks','')}
          </div>
        </div>""", unsafe_allow_html=True)

        st.markdown("**Instructions:**")
        for inst in data.get("instructions",[]): st.markdown(f"- {inst}")
        st.markdown("---")

        for sec in data.get("sections",[]):
            st.markdown(f'<div class="exam-section-hdr">{sec.get("name","")} — {sec.get("description","")} &nbsp; ({sec.get("marks","")} marks)</div>',unsafe_allow_html=True)
            for q in sec.get("questions",[]):
                st.markdown(f'<div class="exam-q"><span class="qnum">Q{q.get("num","")}.</span>{q.get("text","")}<span class="marks-badge">[{q.get("marks","")} marks]</span></div>',unsafe_allow_html=True)
                if q.get("parts"):
                    for p in q["parts"]:
                        st.markdown(f'<div class="exam-q" style="padding-left:1.5rem"><span class="qnum">({p.get("part","")})</span>{p.get("text","")}<span class="marks-badge">[{p.get("marks","")} marks]</span></div>',unsafe_allow_html=True)
                for _ in range(min(q.get("answer_lines",4),8)):
                    st.markdown('<div class="answer-line"></div>',unsafe_allow_html=True)

        if incl_ms:
            with st.expander("📋 Mark Scheme"):
                for sec in data.get("sections",[]):
                    st.markdown(f"**{sec.get('name','')}**")
                    for q in sec.get("questions",[]):
                        st.markdown(f"**Q{q.get('num','')}** [{q.get('marks','')} marks]: {q.get('model_answer','')}")
                        if q.get("parts"):
                            for p in q["parts"]:
                                st.markdown(f"  *({p.get('part','')})* {p.get('model_answer','')}")

# ═════════════════════════════════════════════════════════════
# 4. SMART SUMMARY
# ═════════════════════════════════════════════════════════════
elif tool == "summary":
    st.markdown("## 📋 Smart Academic Summary")
    c1,c2 = st.columns(2)
    with c1:
        sum_depth = st.selectbox("Summary depth",["Quick overview (1 page)","Standard (2-3 pages)","Detailed (5+ pages)"])
        incl_kw   = st.checkbox("Key terms & definitions",  value=True)
    with c2:
        incl_form = st.checkbox("Extract all formulas",      value=True)
        incl_mind = st.checkbox("Mind map structure",        value=True)

    if st.button("📋 Generate Smart Summary", type="primary", use_container_width=True):
        if not check_ready(): st.stop()
        st_el=st.empty(); pr_el=st.empty()
        try:
            show_progress(st_el,pr_el,"🧠 AI summarizing document…",30)
            focus_instr = f"Focus especially on: {focus_topic}." if focus_topic else ""
            prompt = f"""You are a university professor creating a comprehensive academic summary.
Read this entire PDF and create a {sum_depth} summary. {focus_instr}

Return raw JSON only, no fences:
{{
  "title": "document title",
  "subject": "subject area",
  "overview": "2-3 sentence overview of the entire document",
  "sections": [
    {{
      "heading": "Section/Chapter name",
      "summary": "Detailed summary of this section in 3-5 sentences with specific data.",
      "key_points": ["specific point 1 with data","specific point 2","specific point 3"]
    }}
  ],
  "key_terms": [
    {{"term":"Term name","definition":"Clear academic definition","example":"Practical example"}}
  ],
  "formulas": [
    {{"name":"Formula name","formula":"mathematical expression","meaning":"what it calculates","variables":"variable definitions"}}
  ],
  "mind_map": {{
    "center": "Main topic",
    "branches": [
      {{"topic":"Branch 1","subtopics":["subtopic a","subtopic b","subtopic c"]}},
      {{"topic":"Branch 2","subtopics":["subtopic a","subtopic b"]}},
      {{"topic":"Branch 3","subtopics":["subtopic a","subtopic b","subtopic c"]}}
    ]
  }},
  "key_conclusions": ["conclusion 1","conclusion 2","conclusion 3","conclusion 4"],
  "further_reading": ["suggested topic or reference 1","suggested topic 2"]
}}
Be specific — use real data, numbers, and terms from the document."""

            raw  = call_gemini(api_key, prompt, st.session_state.pdf_b64, 8192)
            show_progress(st_el,pr_el,"✅ Parsing summary…",80)
            data = safe_parse(raw)
            st.session_state.summary_data = data
            st_el.empty(); pr_el.empty()
        except (ValueError, Exception) as e:
            st_el.empty(); pr_el.empty()
            st.error(str(e))

    if st.session_state.summary_data:
        data = st.session_state.summary_data

        # Build text download
        txt  = f"ACADEMIC SUMMARY\n{'='*60}\n{data.get('title','')}\nSubject: {data.get('subject','')}\n\n"
        txt += f"OVERVIEW\n{data.get('overview','')}\n\n"
        for sec in data.get("sections",[]):
            txt += f"\n{sec.get('heading','').upper()}\n{sec.get('summary','')}\nKey points:\n"
            for kp in sec.get("key_points",[]): txt += f"  • {kp}\n"
        if data.get("key_terms"):
            txt += "\n\nKEY TERMS\n"
            for kt in data["key_terms"]: txt += f"  {kt.get('term','')}: {kt.get('definition','')}\n"
        if data.get("formulas"):
            txt += "\n\nFORMULAS\n"
            for f in data["formulas"]: txt += f"  {f.get('name','')}: {f.get('formula','')} — {f.get('meaning','')}\n"
        txt += "\n\nKEY CONCLUSIONS\n"
        for c in data.get("key_conclusions",[]): txt += f"  ✓ {c}\n"
        st.download_button("⬇️ Download Summary (.txt)",data=txt.encode(),file_name="summary.txt",mime="text/plain")

        # Display overview
        st.markdown(f"""
        <div class="section-card">
          <div class="section-title">📌 Overview</div>
          <div style="font-size:.92rem;color:#8899bb;line-height:1.8">{data.get('overview','')}</div>
        </div>""", unsafe_allow_html=True)

        # Sections
        for sec in data.get("sections",[]):
            st.markdown(f"""
            <div class="summary-section">
              <div class="summary-heading">{sec.get('heading','')}</div>
              <div class="summary-text">{sec.get('summary','')}</div>
            </div>""", unsafe_allow_html=True)
            if sec.get("key_points"):
                for kp in sec["key_points"]:
                    st.markdown(f'<div style="padding:.2rem .5rem .2rem 1rem;font-size:.85rem;color:#8ab4d4">▸ {kp}</div>',unsafe_allow_html=True)

        c1,c2 = st.columns(2)
        with c1:
            if incl_kw and data.get("key_terms"):
                st.markdown('<div class="section-card"><div class="section-title">📚 Key Terms</div>',unsafe_allow_html=True)
                for kt in data["key_terms"]:
                    st.markdown(f'<div style="margin-bottom:.8rem"><span class="key-term">{kt.get("term","")}</span><div style="font-size:.82rem;color:#8899bb;margin-top:.3rem">{kt.get("definition","")}</div></div>',unsafe_allow_html=True)
                st.markdown('</div>',unsafe_allow_html=True)

        with c2:
            if incl_form and data.get("formulas"):
                st.markdown('<div class="section-card"><div class="section-title">📐 Formulas</div>',unsafe_allow_html=True)
                for f in data["formulas"]:
                    st.markdown(f'<div style="margin-bottom:.9rem"><div style="font-family:monospace;font-size:1rem;color:#60a5fa;background:#0a1628;padding:.4rem .7rem;border-radius:6px;margin-bottom:.3rem">{f.get("formula","")}</div><div style="font-size:.78rem;color:#5a7099">{f.get("name","")} — {f.get("meaning","")}</div></div>',unsafe_allow_html=True)
                st.markdown('</div>',unsafe_allow_html=True)

        if incl_mind and data.get("mind_map"):
            mm = data["mind_map"]
            st.markdown('<div class="section-card"><div class="section-title">🗺️ Mind Map</div>',unsafe_allow_html=True)
            st.markdown(f'<div style="text-align:center;font-family:Syne,sans-serif;font-size:1.2rem;font-weight:700;color:#3a7bd5;padding:.8rem;background:#0a1628;border-radius:8px;margin-bottom:.8rem">{mm.get("center","")}</div>',unsafe_allow_html=True)
            br_cols = st.columns(min(len(mm.get("branches",[])),4))
            for i,br in enumerate(mm.get("branches",[])):
                with br_cols[i%len(br_cols)]:
                    st.markdown(f'<div style="background:#0a1220;border:1px solid #1e3060;border-radius:8px;padding:.7rem;margin-bottom:.5rem"><div style="font-weight:600;color:#60a5fa;font-size:.85rem;margin-bottom:.4rem">{br.get("topic","")}</div>',unsafe_allow_html=True)
                    for st_ in br.get("subtopics",[]):
                        st.markdown(f'<div style="font-size:.78rem;color:#5a7099;padding:1px 0">· {st_}</div>',unsafe_allow_html=True)
                    st.markdown('</div>',unsafe_allow_html=True)
            st.markdown('</div>',unsafe_allow_html=True)

        st.markdown('<div class="section-card"><div class="section-title">✅ Key Conclusions</div>',unsafe_allow_html=True)
        for c in data.get("key_conclusions",[]): st.markdown(f'<div style="padding:.3rem 0;font-size:.9rem;color:#8ab4d4">✓ &nbsp;{c}</div>',unsafe_allow_html=True)
        st.markdown('</div>',unsafe_allow_html=True)

# ═════════════════════════════════════════════════════════════
# 5. FLASHCARDS
# ═════════════════════════════════════════════════════════════
elif tool == "flashcards":
    st.markdown("## 🃏 Flashcard Study Set")
    c1,c2 = st.columns(2)
    with c1: fc_type = st.selectbox("Card type",["Definition","Concept & Explanation","Formula & Application","Mixed"])
    with c2: fc_lvl  = st.selectbox("Level",["Introductory","Intermediate","Advanced"])

    if st.button("🃏 Generate Flashcards", type="primary", use_container_width=True):
        if not check_ready(): st.stop()
        st_el=st.empty(); pr_el=st.empty()
        try:
            show_progress(st_el,pr_el,"🧠 AI creating flashcards…",40)
            focus_instr = f"Focus on: {focus_topic}." if focus_topic else ""
            prompt = f"""Create {num_fc} study flashcards from this PDF. Type: {fc_type}. Level: {fc_lvl}. {focus_instr}
Include formula cards with worked examples where applicable.

Return raw JSON only, no fences:
{{
  "subject": "subject name",
  "cards": [
    {{
      "num": 1,
      "front": "Question or term on front of card",
      "back": "Complete answer, definition, or solution on back of card",
      "type": "Definition",
      "topic": "topic area",
      "hint": "memory hint or mnemonic"
    }}
  ]
}}
Generate exactly {num_fc} cards covering all important topics in the document."""

            raw  = call_gemini(api_key, prompt, st.session_state.pdf_b64, 4096)
            show_progress(st_el,pr_el,"✅ Parsing flashcards…",85)
            data = safe_parse(raw)
            st.session_state.fc_data = data
            st.session_state.fc_idx  = 0
            st.session_state.fc_show = False
            st_el.empty(); pr_el.empty()
        except (ValueError, Exception) as e:
            st_el.empty(); pr_el.empty()
            st.error(str(e))

    if st.session_state.fc_data:
        data  = st.session_state.fc_data
        cards = data.get("cards",[])
        idx   = st.session_state.fc_idx
        show  = st.session_state.fc_show

        if cards:
            card = cards[idx % len(cards)]
            pct  = int((idx+1)/len(cards)*100)

            st.markdown(f'<div class="progress-bar"><div class="progress-fill" style="width:{pct}%"></div></div>',unsafe_allow_html=True)
            st.markdown(f'<div style="text-align:center;font-size:.78rem;color:#5a7099;margin-bottom:.5rem">Card {idx+1} of {len(cards)} · {card.get("topic","")} · <span style="color:#3a7bd5">{card.get("type","")}</span></div>',unsafe_allow_html=True)

            st.markdown(f"""
            <div class="flashcard">
              <div class="flashcard-label">{'ANSWER ↑' if show else 'QUESTION — Click Flip to reveal'}</div>
              <div class="flashcard-front">{card.get('back','') if show else card.get('front','')}</div>
              {'<div class="flashcard-label" style="margin-top:.8rem;color:#5a7099">💡 '+card.get('hint','')+'</div>' if show and card.get('hint') else ''}
            </div>""", unsafe_allow_html=True)

            bc1,bc2,bc3,bc4 = st.columns(4)
            with bc1:
                if st.button("⬅️ Previous", use_container_width=True):
                    st.session_state.fc_idx  = max(0, idx-1)
                    st.session_state.fc_show = False
                    st.rerun()
            with bc2:
                if st.button("🔄 Flip Card", use_container_width=True, type="primary"):
                    st.session_state.fc_show = not show
                    st.rerun()
            with bc3:
                if st.button("➡️ Next", use_container_width=True):
                    st.session_state.fc_idx  = min(len(cards)-1, idx+1)
                    st.session_state.fc_show = False
                    st.rerun()
            with bc4:
                if st.button("🔀 Shuffle", use_container_width=True):
                    import random
                    random.shuffle(cards)
                    st.session_state.fc_data["cards"] = cards
                    st.session_state.fc_idx  = 0
                    st.session_state.fc_show = False
                    st.rerun()

        # Download all
        txt = f"FLASHCARDS — {data.get('subject','')}\n{'='*50}\n\n"
        for c in cards:
            txt += f"Card {c.get('num','')} [{c.get('type','')}] — {c.get('topic','')}\n"
            txt += f"Q: {c.get('front','')}\nA: {c.get('back','')}\n"
            if c.get('hint'): txt += f"💡 {c['hint']}\n"
            txt += "\n"
        st.download_button("⬇️ Download All Flashcards (.txt)",data=txt.encode(),file_name="flashcards.txt",mime="text/plain")

        # Grid view
        with st.expander("📋 View All Cards"):
            for c in cards:
                with st.expander(f"Card {c.get('num','')} · {c.get('front','')[:60]}"):
                    st.markdown(f"**Q:** {c.get('front','')}")
                    st.markdown(f"**A:** {c.get('back','')}")
                    if c.get('hint'): st.markdown(f"💡 *{c['hint']}*")

# ═════════════════════════════════════════════════════════════
# 6. Q&A CHAT
# ═════════════════════════════════════════════════════════════
elif tool == "qa":
    st.markdown("## 💬 AI Tutor — Ask Anything About Your Document")

    if not st.session_state.pdf_b64:
        st.warning("📄 Upload a PDF in the sidebar to start chatting.")
    else:
        # Quick question buttons
        st.markdown('<div style="margin-bottom:.8rem;font-size:.82rem;color:#5a7099">Quick questions:</div>',unsafe_allow_html=True)
        qcols = st.columns(4)
        quick_qs = [
            "Summarise the main topics",
            "What are the key formulas?",
            "List all definitions",
            "What are the main conclusions?",
            "Create a study plan for this",
            "Explain the most complex concept",
            "What topics appear in exams?",
            "Give me 3 practice questions",
        ]
        for i,qq in enumerate(quick_qs):
            with qcols[i%4]:
                if st.button(qq, key=f"qq{i}", use_container_width=True):
                    if api_key:
                        st.session_state.chat.append({"role":"user","content":qq})

        # Chat display
        for msg in st.session_state.chat:
            if msg["role"]=="user":
                st.markdown(f'<div class="qa-msg qa-user"><div class="qa-label">You</div>{msg["content"]}</div>',unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="qa-msg qa-ai"><div class="qa-label">🎓 AI Tutor</div>{msg["content"]}</div>',unsafe_allow_html=True)

        # Auto-respond to last user message
        if st.session_state.chat and st.session_state.chat[-1]["role"]=="user" and api_key:
            with st.spinner("Thinking…"):
                try:
                    history = "\n".join([f"{'Student' if m['role']=='user' else 'Professor'}: {m['content']}" for m in st.session_state.chat[-6:]])
                    prompt = f"""You are an expert university professor and tutor. A student is asking you about a document they uploaded.
Answer academically but clearly. Include formulas, examples, and calculations where relevant.
Be like a helpful professor in office hours — thorough, patient, and educational.

Conversation history:
{history}

Answer the latest student question based on the uploaded document. Be specific and educational."""
                    response = call_gemini_text(api_key, prompt, st.session_state.pdf_b64, 2048)
                    st.session_state.chat.append({"role":"assistant","content":response})
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

        # Input
        with st.container():
            c1,c2 = st.columns([5,1])
            with c1:
                user_input = st.text_input("Ask your AI tutor anything…","",
                                           placeholder="e.g. Can you explain Newton's second law with a calculation?",
                                           label_visibility="collapsed",
                                           key="chat_input")
            with c2:
                send = st.button("Send 📨", use_container_width=True, type="primary")

            if send and user_input.strip():
                if not api_key:
                    st.warning("Enter API key in sidebar.")
                else:
                    st.session_state.chat.append({"role":"user","content":user_input.strip()})
                    st.rerun()

        if st.session_state.chat:
            if st.button("🗑️ Clear conversation"):
                st.session_state.chat = []
                st.rerun()
