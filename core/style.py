import streamlit as st

def inject_global_style():
    st.markdown("""
<style>
:root{--bg:#06111c;--panel:#0b1b2a;--line:rgba(255,255,255,.09);--text:#eef7fb;--muted:#90a7b7;--cyan:#19c7ff;--green:#62c945;--orange:#ff8a3d}
.stApp{background:radial-gradient(circle at 83% 5%,rgba(25,199,255,.11),transparent 24%),radial-gradient(circle at 8% 28%,rgba(98,201,69,.08),transparent 21%),var(--bg);color:var(--text)}
.block-container{max-width:1540px;padding-top:1rem;padding-bottom:4rem}
[data-testid="stSidebar"]{background:#06101a;border-right:1px solid var(--line)}
[data-testid="stSidebar"] *{color:var(--text)}
h1,h2,h3,h4{color:var(--text)!important} p,li{color:var(--muted)}
.hros-top{display:flex;align-items:center;justify-content:space-between;gap:18px;padding:16px 20px;border:1px solid var(--line);border-radius:14px;background:rgba(10,24,38,.88);box-shadow:0 20px 55px rgba(0,0,0,.20);margin-bottom:18px}
.hros-brand{font-size:20px;font-weight:900;letter-spacing:1.3px;text-transform:uppercase}.hros-brand span{color:var(--green)}
.hros-badge{color:var(--green);font-size:11px;font-weight:900;letter-spacing:1.1px;text-transform:uppercase}
.hros-hero{padding:34px;border-radius:20px;border:1px solid var(--line);background:linear-gradient(135deg,rgba(13,27,42,.99),rgba(16,42,61,.94));box-shadow:0 30px 85px rgba(0,0,0,.26);margin-bottom:22px}
.hros-kicker{color:var(--green);font-size:12px;font-weight:900;letter-spacing:1.8px;text-transform:uppercase;margin-bottom:10px}
.hros-title{margin:0 0 16px;color:var(--text);font-size:48px;line-height:1.04;font-weight:900;letter-spacing:1.7px;text-transform:uppercase}.hros-title span{color:var(--cyan)}
.hros-lead{max-width:1140px;color:var(--muted);font-size:18px;line-height:1.65}
.hros-section{margin-top:24px;padding:24px;border-radius:18px;border:1px solid var(--line);background:rgba(10,24,38,.76)}
.hros-section h2{margin:0 0 18px;font-size:26px;text-transform:uppercase;letter-spacing:1px}
.hros-metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.hros-metric{padding:18px;border-radius:14px;border:1px solid var(--line);background:rgba(255,255,255,.025)}
.hros-metric small{display:block;color:var(--muted);font-size:10px;font-weight:900;letter-spacing:1px;text-transform:uppercase}.hros-metric strong{display:block;margin-top:10px;color:var(--text);font-size:24px}.hros-metric em{display:block;margin-top:7px;color:var(--cyan);font-size:11px;font-style:normal}
.hros-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.hros-card{padding:22px;min-height:220px;border-radius:16px;border:1px solid var(--line);background:linear-gradient(180deg,rgba(13,27,42,.99),rgba(8,19,31,.99));box-shadow:0 16px 42px rgba(0,0,0,.16)}
.hros-card.live{border-color:rgba(98,201,69,.38)}.hros-card.review{border-color:rgba(25,199,255,.28)}.hros-card.locked{border-color:rgba(255,138,61,.26)}
.hros-icon{width:52px;height:52px;border-radius:50%;display:flex;align-items:center;justify-content:center;border:1px solid rgba(25,199,255,.32);color:var(--cyan);background:rgba(25,199,255,.06);font-weight:900;margin-bottom:18px}
.hros-card h3{margin:0 0 10px;font-size:18px;text-transform:uppercase}.hros-card p{margin:0;font-size:14px;line-height:1.6}
.hros-status{display:inline-flex;margin-top:16px;padding:7px 10px;border-radius:999px;border:1px solid var(--line);font-size:10px;font-weight:900;letter-spacing:1px;text-transform:uppercase}.hros-status.live{color:var(--green)}.hros-status.review{color:var(--cyan)}.hros-status.locked{color:var(--orange)}
.hros-map{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}.hros-node{padding:18px;border-radius:14px;border:1px solid var(--line);background:rgba(255,255,255,.025);text-align:center}.hros-node.core{border-color:rgba(98,201,69,.38);background:linear-gradient(180deg,rgba(98,201,69,.08),rgba(25,199,255,.05))}.hros-node b{color:var(--text);font-size:14px;text-transform:uppercase}.hros-node span{display:block;margin-top:8px;color:var(--muted);font-size:12px}
.hros-timeline{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}.hros-step{padding:18px;border-radius:14px;border:1px solid var(--line);background:rgba(255,255,255,.025)}.hros-step b{color:var(--green);font-size:12px;letter-spacing:1px}.hros-step h4{margin:10px 0 8px;font-size:15px;text-transform:uppercase}.hros-step p{margin:0;font-size:13px;line-height:1.55}
.hros-note{padding:16px;border-left:4px solid var(--cyan);border-radius:10px;background:rgba(25,199,255,.06);color:var(--muted);line-height:1.6}.hros-warning{padding:16px;border-left:4px solid var(--orange);border-radius:10px;background:rgba(255,138,61,.06);color:var(--muted);line-height:1.6}.hros-footer{margin-top:26px;padding:22px;border-radius:16px;border:1px solid var(--line);background:linear-gradient(135deg,rgba(25,199,255,.05),rgba(98,201,69,.05))}
div.stButton>button,div.stLinkButton>a,div.stDownloadButton>button{border-radius:8px!important;min-height:44px!important;font-weight:800!important}
@media(max-width:1100px){.hros-grid{grid-template-columns:1fr 1fr}.hros-metrics,.hros-map,.hros-timeline{grid-template-columns:1fr 1fr}}
@media(max-width:650px){.hros-grid,.hros-metrics,.hros-map,.hros-timeline{grid-template-columns:1fr}.hros-title{font-size:34px}.hros-hero{padding:24px}.hros-top{flex-direction:column;align-items:flex-start}}
</style>
""", unsafe_allow_html=True)
