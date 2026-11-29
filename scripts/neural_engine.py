"""Gold/cyan trust atlas: illustrative checks stay separate from measured evidence."""
from html import escape
import math

COLORS = {"bg": "#080B0D", "panel": "#101619", "gold": "#EBC477", "ivory": "#F5F1E7", "muted": "#A0A9AD", "green": "#78DBAD", "red": "#EE7B83", "cyan": "#76DCE3"}
INPUTS = [("AI AGENT", "Governed decisions"), ("WALLET", "Exact transaction consent"), ("ROBOT", "Illustrative machine intent"), ("API CALL", "Bound request payload"), ("MCP TOOL", "Tool inventory & trust"), ("PAYMENT", "Spend & payment policy"), ("DAPP", "Application authorization"), ("DEX", "Beside the execution rail"), ("RECEIPT", "Artifact & offline verifier"), ("TRUST CARD", "Structural findings & digests")]
STAGES = [("INTENT", "Declare the action", "Action · target · payload"), ("CONSENT", "Record permission", "Signed authorization scope"), ("AUTHORIZE", "Check authority", "Permission is not execution"), ("POLICY", "Enforce boundaries", "Spend · scope · expiry"), ("BINDING", "Bind exact bytes", "Refuse tampered payloads"), ("VERIFY", "Read the evidence", "PASS or a named refusal"), ("RECEIPT", "Keep the artifact", "Offline verification"), ("ANCHOR", "Commit the evidence", "Anchor is not settlement")]
DOCS = "https://coreguard-global.github.io/CoreGuard/DOCS.html"

def text(x, y, value, size=16, role="ivory", weight=600, anchor="start"):
    return f'<text x="{x}" y="{y}" fill="{COLORS[role]}" font-family="Segoe UI,Arial,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>'

def build(snap, animated=True):
    audit, docs = snap["boundaryAudit"], snap.get("docsNode", {})
    sha = snap["gitCommit"][:7]
    measured = snap["measuredAtUtc"][:16].replace("T", " ")
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1600" viewBox="0 0 1600 1600" role="img"><title>CoreGuard — Sovereign Trust Atlas</title><desc>Ten input surfaces and eight conceptual checks. Animated evidence chain and refusal examples are illustrative, not live transactions. Repository measurements are isolated below. Verified does not mean safe.</desc>']
    o.append(f'<defs><linearGradient id="gold" x2="1" y2="1"><stop stop-color="{COLORS["ivory"]}"/><stop offset=".45" stop-color="{COLORS["gold"]}"/><stop offset="1" stop-color="{COLORS["gold"]}" stop-opacity=".45"/></linearGradient><radialGradient id="auraG"><stop stop-color="#EBC477" stop-opacity=".16"/><stop offset="1" stop-color="#EBC477" stop-opacity="0"/></radialGradient><radialGradient id="auraC"><stop stop-color="#76DCE3" stop-opacity=".12"/><stop offset="1" stop-color="#76DCE3" stop-opacity="0"/></radialGradient><linearGradient id="panelG" x2="0" y2="1"><stop stop-color="#151D21"/><stop offset="1" stop-color="#0B1013"/></linearGradient><linearGradient id="headG" x2="1"><stop stop-color="#F5F1E7"/><stop offset=".55" stop-color="#EBC477"/><stop offset="1" stop-color="#76DCE3"/></linearGradient><pattern id="dots" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="16" cy="16" r="1" fill="#EBC477" fill-opacity=".07"/></pattern><path id="ring" d="M1372 448m-166 0a166 166 0 1 1 332 0a166 166 0 1 1-332 0"/><filter id="glow"><feGaussianBlur stdDeviation="2"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
    if animated:
        o.append('<style>.signal{stroke-dasharray:12 220;animation:flow 18s linear infinite}.phase{animation:phase 18s ease-in-out infinite}.halo{animation:halo 6s ease-in-out infinite}.ringtext{transform-origin:1372px 448px;animation:orbit 90s linear infinite reverse}.sweep{animation:sweep 9s linear infinite}@keyframes halo{0%,100%{opacity:.35}50%{opacity:1}}@keyframes sweep{0%{transform:translateX(-1700px)}100%{transform:translateX(1700px)}}.seal{transform-origin:1372px 448px;animation:orbit 60s linear infinite}.receipt{animation:reveal 18s ease-in-out infinite}@keyframes flow{0%,8%{opacity:0;stroke-dashoffset:232}9%,20%{opacity:1}30%,100%{opacity:0;stroke-dashoffset:-232}}@keyframes phase{0%,10%{opacity:1}24%,88%{opacity:.35}100%{opacity:1}}@keyframes reveal{0%,60%{opacity:.4}70%,90%{opacity:1}100%{opacity:.4}}@keyframes orbit{to{transform:rotate(360deg)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>')
    def line(x1, y1, x2, y2, role="gold", opacity=.25, extra=""):
        return f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{COLORS[role]}" stroke-opacity="{opacity}" {extra}/>'
    def box(x, y, w, h, role="gold", extra=""):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="url(#panelG)" stroke="{COLORS[role]}" stroke-opacity=".3" {extra}/>' + f'<path d="M{x+10} {y+.5}H{x+min(w-10,70)}" stroke="{COLORS[role]}" stroke-width="2" stroke-opacity=".8"/>'
    def section(y, number, label, note):
        return line(48,y-30,1552,y-30) + text(48,y,f"{number} / {label}",16,"gold",800) + text(1552,y,note,12,"muted",600,"end")
    o.append(f'<rect width="1600" height="1600" fill="{COLORS["bg"]}"/><rect width="1600" height="1600" fill="url(#dots)"/><circle cx="1372" cy="448" r="520" fill="url(#auraG)"/><circle cx="380" cy="470" r="460" fill="url(#auraC)"/><circle cx="800" cy="1420" r="520" fill="url(#auraG)"/>')
    if animated: o.append('<rect class="sweep" x="0" y="0" width="260" height="1600" fill="url(#auraC)" opacity=".5"/>')
    for x,y,dx,dy in [(20,20,38,38),(1580,20,-38,38),(20,1580,38,-38),(1580,1580,-38,-38)]:
        o.append(f'<path d="M{x} {y+dy}V{y}H{x+dx}" fill="none" stroke="{COLORS["gold"]}" stroke-width="2"/>')
    o += [text(48,56,"ESLAM-X / COREGUARD",22,"gold",800),text(1552,56,"SOVEREIGN TRUST ATLAS · 07",14,"muted",600,"end"),text(48,126,"INTELLIGENCE IS NOT PERMISSION.",48,"ivory",900).replace('fill="#F5F1E7"','fill="url(#headG)"',1),text(48,163,"Authority must be scoped. Evidence must survive the claim.",21,"muted"),line(48,192,1552,192),text(48,223,"01 / INPUT SURFACES",15,"cyan",800),text(352,223,"02 / TRUST BOUNDARY",15,"cyan",800),text(1372,223,"03 / EVIDENCE CORE",15,"cyan",800,"middle")]
    points = [[(380+j*106,310+i*42) for i in range(8)] for j in range(8)]
    for i,(label,sub) in enumerate(INPUTS):
        y=261+i*44
        o += [box(48,y-19,242,39),text(64,y+2,label,14,"ivory",800),text(64,y+16,sub,10,"muted"),line(290,y,380,points[0][i%8][1],"gold",.18)]
    # Two adjacent paths per node: legible topology, not a wall of glowing lines.
    for j,layer in enumerate(points):
        x=layer[0][0]
        o += [text(x,266,f"{j+1:02d}",14,"muted",600,"middle"),line(x,281,x,635,"gold",.12),text(x,676,STAGES[j][0],13,"gold",800,"middle")]
        o.append(f'<g class="phase" style="animation-delay:{j*1.5}s">')
        for i,(x,y) in enumerate(layer):
            if j<7:
                for k in (i,(i+1)%8):
                    tx,ty=points[j+1][k]
                    o.append(line(x,y,tx,ty,"gold",.18))
                    if k==i and i%2==0:
                        o.append(line(x,y,tx,ty,"cyan",.9,f'class="signal" stroke-width="2" style="animation-delay:{j*1.5}s"'))
            else:
                o.append(f'<path d="M{x} {y}Q1210 {y} 1225 448" fill="none" stroke="{COLORS["gold"]}" stroke-opacity=".25"/>')
            o += [f'<circle class="halo" style="animation-delay:{(i+j)*.4}s" cx="{x}" cy="{y}" r="12" fill="url(#auraC)"/>',f'<circle cx="{x}" cy="{y}" r="6" fill="{COLORS["bg"]}" stroke="{COLORS["gold"]}" stroke-width="1.5"/>',f'<circle cx="{x}" cy="{y}" r="2" fill="{COLORS["cyan"] if i%3==0 else COLORS["ivory"]}"/>']
        o.append('</g>')
    o += [text(755,719,"DECLARE  →  CONSTRAIN  →  VERIFY  →  PRESERVE",15,"muted",700,"middle"),text(48,719,"BOUND REQUESTS",12,"muted",700)]
    # A large, uncluttered seal; motion never crosses the shield or the labels.
    o.append(f'<circle cx="1372" cy="448" r="146" fill="{COLORS["bg"]}" stroke="url(#gold)" stroke-width="2"/>')
    o.append(f'<circle class="seal" cx="1372" cy="448" r="135" fill="none" stroke="{COLORS["gold"]}" stroke-width="2" stroke-dasharray="110 18 4 18" stroke-opacity=".65"/>')
    o.append(f'<circle cx="1372" cy="448" r="119" fill="none" stroke="{COLORS["cyan"]}" stroke-opacity=".25"/>')
    o.append(f'<circle class="halo" cx="1372" cy="448" r="182" fill="none" stroke="{COLORS["gold"]}" stroke-opacity=".18" stroke-width="10"/>')
    o.append(f'<g class="ringtext"><text font-family="Segoe UI,Arial,sans-serif" font-size="11" font-weight="800" fill="{COLORS["gold"]}" fill-opacity=".8"><textPath href="#ring" textLength="1036" lengthAdjust="spacing">INTENT ✦ CONSENT ✦ AUTHORIZE ✦ POLICY ✦ BINDING ✦ VERIFY ✦ RECEIPT ✦ ANCHOR ✦</textPath></text></g>')
    for i in range(32):
        a=math.pi*i/16
        o.append(line(round(1372+153*math.cos(a),2),round(448+153*math.sin(a),2),round(1372+159*math.cos(a),2),round(448+159*math.sin(a),2),"gold",.45))
    o += [text(1372,250,"EVIDENCE, NOT PROMISES",14,"gold",800,"middle"),f'<path d="M1372 360l66 30v61q0 57-66 89-66-32-66-89v-61Z" fill="{COLORS["panel"]}" stroke="url(#gold)" stroke-width="3"/>',f'<path d="M1372 372l56 26v53q0 49-56 77-56-28-56-77v-53Z" fill="none" stroke="{COLORS["cyan"]}" stroke-opacity=".35"/>',f'<path d="M1345 445l21 22 43-47" fill="none" stroke="{COLORS["cyan"]}" stroke-width="6" stroke-linecap="round" filter="url(#glow)"/>',text(1372,652,"VERIFIED ≠ SAFE",24,"ivory",800,"middle"),text(1372,680,"Consent ≠ execution",16,"muted",600,"middle"),text(1372,704,"Anchor ≠ settlement",16,"muted",600,"middle")]
    o.append(section(791,"04","THE EVIDENCE CHAIN","ILLUSTRATIVE ARTIFACTS · NOT A LIVE TRANSACTION"))
    chain=[("AUTHORIZATION","Signed scope"),("PAYLOAD BINDING","Exact request bytes"),("VERIFIER RESULT","PASS / named refusal"),("RECEIPT ARTIFACT","Offline-verifiable record"),("ANCHOR REFERENCE","Evidence commitment")]
    for i,(label,detail) in enumerate(chain):
        x=48+i*305
        o += [box(x,815,284,90,"cyan"),f'<g class="receipt" style="animation-delay:{i*.8}s">',text(x+16,842,f"0{i+1}",12,"cyan",700),text(x+16,866,label,15,"ivory",800),text(x+16,889,detail,13,"muted"),'</g>']
        if i<4: o.append(text(x+295,869,"›",24,"gold",800,"middle"))
    o.append(section(964,"05","EIGHT CONCEPTUAL CHECKS","PERMISSION IS NOT EXECUTION"))
    for j,(label,subtitle,detail) in enumerate(STAGES):
        x,y=48+(j%4)*381,988+(j//4)*99
        o += [line(x,y,x+356,y,"gold",.4),text(x,y+26,f"{j+1:02d} / {label}",16,"gold",800),text(x,y+53,subtitle,20,"ivory",700),text(x,y+77,detail,14,"muted")]
    o.append(section(1223,"06","REFUSAL EXAMPLES","ILLUSTRATIVE REASONS · NO INCIDENT COUNTS"))
    reasons=[("EXPIRED","Outside consent window"),("REPLAY","Previously used request"),("OUT OF SCOPE","Beyond authorization"),("BYTE MISMATCH","Altered request payload"),("NO AUTHORITY","Missing permission"),("NO EVIDENCE","No verifiable artifact")]
    for i,(label,detail) in enumerate(reasons):
        x=48+i*254
        o += [line(x,1249,x+228,1249,"red",.45),text(x,1275,"×  "+label,14,"red",800),text(x,1299,detail,12,"muted")]
    o.append(section(1360,"07","MEASURED REPOSITORY EVIDENCE","NOT PRODUCTION TRAFFIC · NOT STAGE COUNTS"))
    metrics=[(f'{snap["testsTotal"]:,}',"TESTS IN SNAPSHOT"),(f'{audit["filesScanned"]:,}',"FILES SCANNED"),(str(audit["violations"]),"BOUNDARY VIOLATIONS"),(str(docs.get("executed",0)),"DOC CHECKS"),(f'{snap["commitsAheadOfV060"]:,}',"COMMITS SINCE v0.6"),(sha,"SOURCE COMMIT")]
    for i,(value,label) in enumerate(metrics):
        x,y=48+(i%3)*508,1412+(i//3)*76
        o += [text(x,y,value,36,"cyan" if i==5 else "gold",800),text(x+168,y-3,label,14,"muted",700)]
    o += [line(48,1520,1552,1520),text(48,1562,f"MEASURED {measured} UTC · SNAPSHOT SYNC EVERY 6 HOURS",13,"muted"),f'<a href="{DOCS}">'+text(1552,1562,"INSPECT THE EVIDENCE ↗",16,"cyan",800,"end")+'</a>','</svg>']
    return ''.join(o)