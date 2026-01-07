"""
Personal CRM - Streamlit Application
A professional interface for managing contacts, interactions, and interests
"""

import streamlit as st
from datetime import datetime, date
from database_manager import DatabaseManager
from crud_operations import CRMOperations
import pandas as pd


# Page configuration
st.set_page_config(
    page_title="Personal CRM",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .contact-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 10px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .interaction-item {
        background-color: #f8f9fa;
        padding: 10px;
        border-radius: 5px;
        margin: 5px 0;
        border-left: 3px solid #28a745;
    }
    .interest-badge {
        background-color: #e3f2fd;
        color: #1976d2;
        padding: 5px 10px;
        border-radius: 15px;
        margin: 2px;
        display: inline-block;
        font-size: 0.9em;
    }
    h1 {
        color: #1f77b4;
    }
    h2 {
        color: #2c3e50;
        border-bottom: 2px solid #1f77b4;
        padding-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)


# Initialize database connection
@st.cache_resource
def init_database():
    """Initialize database and return CRM operations object"""
    db_manager = DatabaseManager("personal_crm.db")
    db_manager.initialize_database()
    return CRMOperations(db_manager)


# Initialize session state
if 'crm' not in st.session_state:
    st.session_state.crm = init_database()

if 'page' not in st.session_state:
    st.session_state.page = 'Dashboard'

if 'refresh' not in st.session_state:
    st.session_state.refresh = 0


# Sidebar Navigation
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/business-network.png", width=80)
    st.title("Personal CRM")
    st.markdown("---")
    
    # Navigation buttons
    if st.button("📊 Dashboard", use_container_width=True):
        st.session_state.page = 'Dashboard'
        st.rerun()
    
    if st.button("➕ Add Contact", use_container_width=True):
        st.session_state.page = 'Add Contact'
        st.rerun()
    
    if st.button("👥 My Network", use_container_width=True):
        st.session_state.page = 'My Network'
        st.rerun()
    
    st.markdown("---")
    
    # Statistics in sidebar
    stats = st.session_state.crm.get_statistics()
    st.metric("Total Contacts", stats['total_contacts'])
    st.metric("Total Interactions", stats['total_interactions'])
    st.metric("Unique Interests", stats['unique_interests'])
    
    st.markdown("---")
    st.caption("Built with ❤️ using Streamlit")


# ==================== DASHBOARD PAGE ====================
def render_dashboard():
    st.title("📊 Dashboard")
    st.markdown("### Welcome to your Personal CRM")
    
    # Get statistics
    stats = st.session_state.crm.get_statistics()
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Contacts",
            value=stats['total_contacts'],
            delta="Active Network"
        )
    
    with col2:
        followup_contacts = st.session_state.crm.get_contacts_needing_followup(days=30)
        st.metric(
            label="Need Follow-up",
            value=len(followup_contacts),
            delta="Last 30 days",
            delta_color="inverse"
        )
    
    with col3:
        st.metric(
            label="Total Interactions",
            value=stats['total_interactions'],
            delta="Conversations"
        )
    
    with col4:
        st.metric(
            label="Interest Topics",
            value=stats['unique_interests'],
            delta="Categories"
        )
    
    st.markdown("---")
    
    # Two columns layout
    col_left, col_right = st.columns([1, 1])
    
    with col_left:
        st.subheader("🔥 Recent Interactions")
        recent_interactions = st.session_state.crm.get_recent_interactions(limit=5)
        
        if recent_interactions:
            for interaction in recent_interactions:
                with st.container():
                    st.markdown(f"""
                        <div class="interaction-item">
                            <strong>{interaction['contact_name']}</strong> 
                            <span style="color: #666;">({interaction['company']})</span>
                            <br>
                            <small>📅 {interaction['date']}</small>
                            <br>
                            {interaction['summary'][:100]}...
                        </div>
                    """, unsafe_allow_html=True)
        else:
            st.info("No interactions recorded yet. Start networking!")
    
    with col_right:
        st.subheader("⏰ Contacts Needing Follow-up")
        followup_contacts = st.session_state.crm.get_contacts_needing_followup(days=30)
        
        if followup_contacts:
            for contact in followup_contacts[:5]:
                last_contact = contact['last_contact_date'] or 'Never'
                with st.container():
                    st.markdown(f"""
                        <div class="contact-card">
                            <strong>{contact['name']}</strong><br>
                            <small>{contact['role']} at {contact['company']}</small><br>
                            <span style="color: #dc3545;">Last contact: {last_contact}</span>
                        </div>
                    """, unsafe_allow_html=True)
        else:
            st.success("✅ All contacts are up to date!")
    
    st.markdown("---")
    
    # Interest cloud
    st.subheader("🎯 Popular Interests")
    all_contacts = st.session_state.crm.get_all_contacts()
    interest_count = {}
    
    for contact in all_contacts:
        interests = st.session_state.crm.get_contact_interests(contact['id'])
        for interest in interests:
            topic = interest['topic']
            interest_count[topic] = interest_count.get(topic, 0) + 1
    
    if interest_count:
        # Display as badges
        sorted_interests = sorted(interest_count.items(), key=lambda x: x[1], reverse=True)[:10]
        interest_html = " ".join([
            f'<span class="interest-badge">{topic} ({count})</span>'
            for topic, count in sorted_interests
        ])
        st.markdown(interest_html, unsafe_allow_html=True)
    else:
        st.info("No interests recorded yet.")


# ==================== ADD CONTACT PAGE ====================
def render_add_contact():
    st.title("➕ Add New Contact")
    st.markdown("### Expand your professional network")
    
    with st.form("add_contact_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Full Name *", placeholder="e.g., John Smith")
            role = st.text_input("Role/Title", placeholder="e.g., Senior Product Manager")
            company = st.text_input("Company", placeholder="e.g., Tech Innovations Inc")
        
        with col2:
            linkedin_url = st.text_input("LinkedIn URL", placeholder="https://linkedin.com/in/...")
            interests_input = st.text_area(
                "Interests (comma-separated)",
                placeholder="e.g., AI/ML, Product Management, Cloud Computing",
                help="Enter interests separated by commas"
            )
            last_contact_date = st.date_input(
                "Last Contact Date (optional)",
                value=None,
                help="Leave empty if never contacted"
            )
        
        st.markdown("---")
        
        col_submit, col_cancel = st.columns([1, 4])
        with col_submit:
            submit_button = st.form_submit_button("💾 Save Contact", use_container_width=True)
        
        if submit_button:
            if not name:
                st.error("❌ Name is required!")
            else:
                try:
                    # Add contact
                    last_contact_str = last_contact_date.strftime('%Y-%m-%d') if last_contact_date else None
                    contact_id = st.session_state.crm.add_contact(
                        name=name,
                        linkedin_url=linkedin_url if linkedin_url else None,
                        role=role if role else None,
                        company=company if company else None,
                        last_contact_date=last_contact_str
                    )
                    
                    # Add interests
                    if interests_input:
                        interests_list = [i.strip() for i in interests_input.split(',') if i.strip()]
                        for interest in interests_list:
                            st.session_state.crm.add_interest(contact_id, interest)
                    
                    st.success(f"✅ Successfully added {name} to your network!")
                    st.balloons()
                    
                    # Increment refresh counter to force rerun
                    st.session_state.refresh += 1
                    
                except Exception as e:
                    st.error(f"❌ Error adding contact: {str(e)}")
    
    st.markdown("---")
    
    # Quick stats
    st.subheader("📈 Quick Stats")
    col1, col2, col3 = st.columns(3)
    
    stats = st.session_state.crm.get_statistics()
    with col1:
        st.info(f"**{stats['total_contacts']}** contacts in network")
    with col2:
        st.info(f"**{stats['total_interactions']}** interactions logged")
    with col3:
        st.info(f"**{stats['unique_interests']}** interest categories")


# ==================== MY NETWORK PAGE ====================
def render_my_network():
    st.title("👥 My Network")
    st.markdown("### Manage your professional relationships")
    
    # Search and filter
    col_search, col_filter = st.columns([3, 1])
    
    with col_search:
        search_term = st.text_input(
            "🔍 Search contacts",
            placeholder="Search by name, role, company, or interest...",
            key="search_input"
        )
    
    with col_filter:
        view_mode = st.selectbox("View Mode", ["Detailed", "Table"])
    
    # Get contacts
    if search_term:
        # Search in contacts
        contacts = st.session_state.crm.search_contacts(search_term)
        # Also search by interest
        interest_contacts = st.session_state.crm.search_by_interest(search_term)
        # Merge and deduplicate
        contact_ids = set([c['id'] for c in contacts])
        for ic in interest_contacts:
            if ic['id'] not in contact_ids:
                contacts.append(ic)
                contact_ids.add(ic['id'])
    else:
        contacts = st.session_state.crm.get_all_contacts()
    
    st.markdown(f"**Found {len(contacts)} contact(s)**")
    st.markdown("---")
    
    if not contacts:
        st.info("No contacts found. Add your first contact to get started!")
        return
    
    # Table view
    if view_mode == "Table":
        # Prepare data for dataframe
        df_data = []
        for contact in contacts:
            interests = st.session_state.crm.get_contact_interests(contact['id'])
            interests_str = ", ".join([i['topic'] for i in interests]) if interests else "None"
            
            df_data.append({
                "Name": contact['name'],
                "Role": contact['role'] or "N/A",
                "Company": contact['company'] or "N/A",
                "Last Contact": contact['last_contact_date'] or "Never",
                "Interests": interests_str
            })
        
        df = pd.DataFrame(df_data)
        st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Detailed view with expanders
    else:
        for contact in contacts:
            with st.expander(f"👤 {contact['name']} - {contact['role'] or 'No Role'} at {contact['company'] or 'No Company'}"):
                # Contact details
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown(f"**Name:** {contact['name']}")
                    st.markdown(f"**Role:** {contact['role'] or 'Not specified'}")
                    st.markdown(f"**Company:** {contact['company'] or 'Not specified'}")
                    if contact['linkedin_url']:
                        st.markdown(f"**LinkedIn:** [{contact['linkedin_url']}]({contact['linkedin_url']})")
                    st.markdown(f"**Last Contact:** {contact['last_contact_date'] or 'Never'}")
                
                with col2:
                    # Action buttons
                    if st.button(f"🗑️ Delete", key=f"delete_{contact['id']}"):
                        st.session_state.crm.delete_contact(contact['id'])
                        st.success(f"Deleted {contact['name']}")
                        st.rerun()
                
                st.markdown("---")
                
                # Interests
                st.markdown("**🎯 Interests:**")
                interests = st.session_state.crm.get_contact_interests(contact['id'])
                if interests:
                    interests_html = " ".join([
                        f'<span class="interest-badge">{interest["topic"]}</span>'
                        for interest in interests
                    ])
                    st.markdown(interests_html, unsafe_allow_html=True)
                else:
                    st.info("No interests recorded")
                
                st.markdown("")
                
                # Interactions history
                st.markdown("**📅 Interactions History:**")
                interactions = st.session_state.crm.get_contact_interactions(contact['id'])
                
                if interactions:
                    for interaction in interactions:
                        st.markdown(f"""
                            <div class="interaction-item">
                                <strong>📅 {interaction['date']}</strong><br>
                                {interaction['summary']}<br>
                                {f"<small>⚡ Action: {interaction['action_items']}</small>" if interaction['action_items'] else ""}
                            </div>
                        """, unsafe_allow_html=True)
                else:
                    st.info("No interactions recorded yet")
                
                st.markdown("")
                
                # Add new interaction form
                with st.form(f"add_interaction_{contact['id']}"):
                    st.markdown("**➕ Add New Interaction**")
                    
                    int_col1, int_col2 = st.columns([1, 2])
                    with int_col1:
                        interaction_date = st.date_input(
                            "Date",
                            value=date.today(),
                            key=f"int_date_{contact['id']}"
                        )
                    
                    with int_col2:
                        interaction_summary = st.text_area(
                            "Summary",
                            placeholder="Describe the interaction...",
                            key=f"int_summary_{contact['id']}"
                        )
                    
                    interaction_action = st.text_input(
                        "Action Items (optional)",
                        placeholder="Follow-up tasks...",
                        key=f"int_action_{contact['id']}"
                    )
                    
                    submit_interaction = st.form_submit_button("💾 Save Interaction")
                    
                    if submit_interaction:
                        if not interaction_summary:
                            st.error("Summary is required!")
                        else:
                            try:
                                st.session_state.crm.add_interaction(
                                    contact_id=contact['id'],
                                    date=interaction_date.strftime('%Y-%m-%d'),
                                    summary=interaction_summary,
                                    action_items=interaction_action if interaction_action else None
                                )
                                st.success("✅ Interaction added!")
                                st.rerun()
                            except Exception as e:
                                st.error(f"Error: {str(e)}")


# ==================== MAIN APP ROUTING ====================
def main():
    """Main application routing"""
    page = st.session_state.page
    
    if page == 'Dashboard':
        render_dashboard()
    elif page == 'Add Contact':
        render_add_contact()
    elif page == 'My Network':
        render_my_network()


if __name__ == "__main__":
    main()

