import streamlit as st
from core.auth import research_access_enabled

def locked(name):
    st.warning(f'{name} is reserved for Research access.')
    st.info('Open Access Control in the sidebar and enter the Research password.')

def render_reactor_engineering():
    if not research_access_enabled(): locked('Reactor Engineering'); return
    st.markdown('<div class="hros-section"><h2>Reactor Engineering Workspace</h2><p>Protected research area for pressure, temperature, pulse mode, plasma stability, steam ratio, argon recovery, thermal recovery and safety margins.</p></div>', unsafe_allow_html=True)
    pressure=st.slider('Operating pressure (bar)',1.0,40.0,8.0,0.5)
    temperature=st.slider('Plasma temperature assumption (°C)',1000,12000,5000,250)
    recovery=st.slider('Thermal recovery assumption (%)',0,90,45,1)
    c1,c2,c3=st.columns(3)
    with c1: st.metric('Pressure',f'{pressure:.1f} bar')
    with c2: st.metric('Temperature',f'{temperature:,} °C')
    with c3: st.metric('Thermal recovery',f'{recovery}%')
    st.caption('Inputs are exploratory and require experimental validation.')

def render_economic_analysis():
    if not research_access_enabled(): locked('Economic Analysis'); return
    st.markdown('<div class="hros-section"><h2>Economic Analysis Workspace</h2><p>Protected scenario layer for electricity price, operating time, specific energy consumption and indicative energy cost per kilogram of hydrogen.</p></div>', unsafe_allow_html=True)
    electricity=st.number_input('Electricity cost per kWh',0.0,5.0,0.12,0.01)
    sec=st.number_input('Specific electricity consumption (kWh/kg H₂)',20.0,100.0,50.0,0.5)
    hours=st.number_input('Operating hours per year',1,8760,4000,100)
    st.metric('Indicative electricity cost per kg H₂',f'{electricity*sec:.2f}')
    st.metric('Annual operating hours',f'{hours:,}')
    st.caption('This is not a complete LCOH calculation. CAPEX, maintenance, financing and replacement costs are excluded.')

def render_partner_room():
    if not research_access_enabled(): locked('Partner Room'); return
    st.markdown('<div class="hros-section"><h2>Partner Room</h2><p>Protected coordination area for validation scope, technical work packages, pilot opportunities, funding pathways and deployment-vehicle planning.</p></div><div class="hros-note">The public Research Operating System does not create equity, investment or commercial commitments. Formal agreements must be handled separately by the relevant legal entity.</div>', unsafe_allow_html=True)
