import streamlit as st

def research_access_enabled():
    return bool(st.session_state.get("research_access", False))

def render_access_control():
    st.markdown("## Research Access")
    st.write("Advanced modules are protected through Streamlit Secrets. Public modules remain open.")
    try:
        expected = str(st.secrets.get("RESEARCH_ACCESS_PASSWORD", "")).strip()
    except Exception:
        expected = ""
    if not expected:
        st.warning("No research password is configured. Add RESEARCH_ACCESS_PASSWORD in Manage app → Settings → Secrets.")
        return
    if research_access_enabled():
        st.success("Research access is active for this session.")
        if st.button("Lock research access"):
            st.session_state["research_access"] = False
            st.rerun()
        return
    password = st.text_input("Research password", type="password")
    if st.button("Unlock research workspace", type="primary"):
        if password == expected:
            st.session_state["research_access"] = True
            st.success("Research workspace unlocked.")
            st.rerun()
        else:
            st.error("Incorrect password.")
