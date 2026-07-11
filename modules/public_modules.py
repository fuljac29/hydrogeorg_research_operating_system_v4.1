import streamlit as st
from core.constants import PLASMA_URL, PLASMA_DESALINATION_URL, CONTACT_URL

def render_plasma():
    st.markdown('<div class="hros-section"><h2>Plasma Hydrogen</h2><p>Public comparison environment for plasma-assisted assumptions, alkaline electrolysis and PEM electrolysis.</p></div>', unsafe_allow_html=True)
    st.link_button('Open Plasma vs Conventional Simulator', PLASMA_URL, width='stretch')
    st.markdown('<div class="hros-warning">Results depend on user-defined assumptions and do not constitute certified industrial performance.</div>', unsafe_allow_html=True)

def render_geothermal():
    st.markdown('<div class="hros-section"><h2>Geothermal Systems</h2><p>Research workspace for geothermal heat baselines, continuous thermal supply, heat recovery, electrical support and hybrid integration.</p></div><div class="hros-note">Current stage: structured model architecture. Next requirement: expert review of input ranges, thermal losses and regional geothermal constraints.</div>', unsafe_allow_html=True)

def render_desalination():
    st.markdown('<div class="hros-section"><h2>Plasma Desalination Systems</h2><p>Research workspace for clean-water output, brine concentration, salt recovery, geothermal support and plasma-assisted thermal enhancement.</p></div>', unsafe_allow_html=True)
    st.link_button('Open Plasma Desalination Project', PLASMA_DESALINATION_URL, width='stretch')

def render_marine():
    st.markdown('<div class="hros-section"><h2>Marine Hybrid Systems</h2><p>Research workspace for seawater intake, desalination, closed-loop plasma-H₂ concepts, fuel cells, batteries, ORC or steam recovery and electric propulsion support.</p></div><div class="hros-warning">This is a conceptual simulation layer and not a certified marine propulsion claim.</div>', unsafe_allow_html=True)

def render_reports():
    st.markdown('<div class="hros-section"><h2>Reports & Validation</h2><p>Central registry for model versions, assumptions, technical notes, validation requirements, expert comments and future PDF reports.</p></div>', unsafe_allow_html=True)
    st.link_button('Contact HydrogenOrg for Technical Review', CONTACT_URL, width='stretch')
