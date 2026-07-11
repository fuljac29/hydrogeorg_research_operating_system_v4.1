import streamlit as st
from core.auth import render_access_control, research_access_enabled
from core.constants import SITE_URL, CONTACT_URL, JOIN_URL
from core.style import inject_global_style
from modules.dashboard import render_dashboard
from modules.public_modules import render_plasma, render_geothermal, render_desalination, render_marine, render_reports
from modules.research_modules import render_reactor_engineering, render_economic_analysis, render_partner_room

st.set_page_config(page_title='HydrogenOrg Research Operating System V4.0',page_icon='⚡',layout='wide',initial_sidebar_state='expanded')
inject_global_style()
st.sidebar.markdown('## HYDROGENORG')
st.sidebar.caption('Research Operating System V4.0')
workspace=st.sidebar.radio('Workspace',['Command Dashboard','Plasma Hydrogen','Geothermal Systems','Plasma Desalination','Marine Systems','Reactor Engineering','Economic Analysis','Reports & Validation','Partner Room','Access Control'])
st.sidebar.markdown('---')
if research_access_enabled(): st.sidebar.success('Research access active')
else: st.sidebar.info('Public research mode')
st.sidebar.link_button('HydrogenOrg.ch',SITE_URL,width='stretch')
st.sidebar.link_button('Contact',CONTACT_URL,width='stretch')
st.sidebar.link_button('Join',JOIN_URL,width='stretch')
st.markdown('<div class="hros-top"><div class="hros-brand">HYDROGEN<span>ORG.CH</span> · RESEARCH OPERATING SYSTEM V4.0</div><div class="hros-badge">Research · Simulation · Validation · Partnerships</div></div>',unsafe_allow_html=True)
if workspace=='Command Dashboard': render_dashboard()
elif workspace=='Plasma Hydrogen': render_plasma()
elif workspace=='Geothermal Systems': render_geothermal()
elif workspace=='Plasma Desalination': render_desalination()
elif workspace=='Marine Systems': render_marine()
elif workspace=='Reactor Engineering': render_reactor_engineering()
elif workspace=='Economic Analysis': render_economic_analysis()
elif workspace=='Reports & Validation': render_reports()
elif workspace=='Partner Room': render_partner_room()
elif workspace=='Access Control': render_access_control()
st.markdown('<div class="hros-footer"><strong>HydrogenOrg operating principle:</strong><br>HydrogenOrg is the open research and simulation layer. Future companies and pilot vehicles are the deployment layer.</div>',unsafe_allow_html=True)
