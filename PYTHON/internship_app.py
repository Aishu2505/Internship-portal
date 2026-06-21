# Professional Internship Portal
# Run: python -m streamlit run internship_app.py

import streamlit as st
import pandas as pd
import os
import random

st.set_page_config(page_title='Professional Internship Portal', page_icon='🎓', layout='wide')

# Dark theme colors (default)
colors = {
    'bg': 'linear-gradient(135deg, #1a1a2e 0%, #16213e 100%)',
    'sidebar_bg': 'linear-gradient(180deg, #0f3460 0%, #1a1a2e 100%)',
    'navbar_bg': '#0f3460',
    'navbar_border': '#7B68EE',
    'primary': '#7B68EE',
    'secondary': '#9370DB',
    'accent': '#2a2a4e',
    'text': '#E8E8E8',
    'card_bg': 'linear-gradient(135deg, #1a1a2e 0%, #0f3460 100%)',
    'form_bg': 'linear-gradient(135deg, #1a1a2e 0%, #0f3460 100%)',
    'form_border': '#7B68EE',
}

# Custom CSS for both themes
st.markdown(f"""
    <style>
        :root {{
            --primary-color: {colors['primary']};
            --secondary-color: {colors['secondary']};
            --accent-color: {colors['accent']};
            --text: {colors['text']};
        }}
        
        /* Main background */
        .stApp {{
            background: {colors['bg']};
        }}
        
        /* Navigation bar */
        .navbar {{
            background: {colors['navbar_bg']};
            border-bottom: 3px solid {colors['navbar_border']};
            padding: 15px 30px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(123, 104, 238, 0.15);
            margin-bottom: 25px;
        }}
        
        .navbar-title {{
            font-size: 24px;
            font-weight: 700;
            color: {colors['primary']};
            margin: 0;
        }}
        
        .navbar-user {{
            color: {colors['text']};
            font-weight: 600;
            font-size: 15px;
        }}
        
        /* Custom card styling */
        .company-card {{
            background: {colors['card_bg']};
            border-left: 5px solid {colors['primary']};
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(123, 104, 238, 0.1);
            transition: all 0.3s ease;
            margin-bottom: 15px;
        }}
        
        .company-card:hover {{
            box-shadow: 0 8px 15px rgba(123, 104, 238, 0.2);
            transform: translateY(-2px);
        }}
        
        /* Custom button styling */
        .stButton > button {{
            background: linear-gradient(135deg, {colors['primary']} 0%, {colors['secondary']} 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 10px 24px;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 8px rgba(123, 104, 238, 0.3);
        }}
        
        .stButton > button:hover {{
            background: linear-gradient(135deg, {colors['secondary']} 0%, {colors['primary']} 100%);
            box-shadow: 0 6px 12px rgba(123, 104, 238, 0.4);
            transform: translateY(-2px);
        }}
        
        .stButton > button:active {{
            transform: translateY(0px);
        }}
        
        /* Selectbox styling */
        .stSelectbox {{
            border-radius: 8px;
        }}
        
        /* Titles and headers */
        h1 {{
            color: {colors['primary']};
            font-weight: 700;
            text-align: center;
        }}
        
        h2 {{
            color: {colors['secondary']};
            font-weight: 600;
        }}
        
        h3 {{
            color: {colors['primary']};
            font-weight: 600;
        }}
        
        p {{
            color: {colors['text']};
        }}
        
        /* Status badges */
        .status-available {{
            background: linear-gradient(135deg, #90EE90 0%, #98FB98 100%);
            color: #2D5016;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: 600;
            display: inline-block;
            margin-top: 10px;
        }}
        
        .status-unavailable {{
            background: linear-gradient(135deg, #FFB6C6 0%, #FFC0CB 100%);
            color: #8B0000;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: 600;
            display: inline-block;
            margin-top: 10px;
        }}
        
        /* Sidebar styling */
        .stSidebar {{
            background: {colors['sidebar_bg']};
            border-right: 2px solid {colors['navbar_border']};
        }}
        
        .stSidebar .stSelectbox > div > div {{
            border-color: {colors['primary']};
        }}
        
        /* Success and error messages */
        .stSuccess {{
            background: linear-gradient(135deg, #E8F5E9 0%, #F1F8E9 100%);
            border-left: 4px solid #4CAF50;
        }}
        
        .stError {{
            background: linear-gradient(135deg, #FFEBEE 0%, #FCE4EC 100%);
            border-left: 4px solid #F44336;
        }}
        
        /* Form styling */
        .stForm {{
            background: {colors['form_bg']};
            border: 2px solid {colors['form_border']};
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(123, 104, 238, 0.1);
        }}
        
        .stTextInput > div > div > input {{
            border-color: {colors['form_border']};
            border-radius: 8px;
            background-color: {colors['accent']};
            color: {colors['text']};
        }}
        
        .stTextInput > div > div > input:focus {{
            border-color: {colors['primary']};
            box-shadow: 0 0 0 3px rgba(123, 104, 238, 0.1);
        }}
        
        /* Theme toggle button */
        .theme-toggle {{
            background: {colors['primary']};
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.3s ease;
        }}
        
        .theme-toggle:hover {{
            background: {colors['secondary']};
            transform: scale(1.05);
        }}
        
        /* Flipkart style navbar */
        .flipkart-navbar {{
            background: {colors['navbar_bg']};
            padding: 12px 20px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 20px;
            border-bottom: 3px solid {colors['primary']};
            flex-wrap: wrap;
            margin-bottom: 20px;
            border-radius: 8px;
        }}
        
        .navbar-logo {{
            font-size: 20px;
            font-weight: 800;
            color: {colors['primary']};
            white-space: nowrap;
            flex-shrink: 0;
        }}
        
        .navbar-search {{
            flex: 1;
            min-width: 300px;
        }}
        
        .navbar-actions {{
            display: flex;
            gap: 10px;
            align-items: center;
            flex-shrink: 0;
        }}
        
        .search-input {{
            width: 100%;
            padding: 10px 15px;
            border: 2px solid {colors['primary']};
            border-radius: 6px;
            background-color: {colors['accent']};
            color: {colors['text']};
            font-size: 14px;
        }}
        
        .search-input::placeholder {{
            color: #888;
        }}
    </style>
""", unsafe_allow_html=True)

USER_FILE='users.csv'
APPLICATION_FILE='applications.csv'

if 'logged_in' not in st.session_state:
    st.session_state.logged_in=False
if 'current_user' not in st.session_state:
    st.session_state.current_user=''
if 'page' not in st.session_state:
    st.session_state.page='home'

TECHNICAL=['Full Stack Development','Frontend Development','Backend Development','Data Analyst','AI/ML Engineer','Cloud Engineer','DevOps Engineer']
NON_TECHNICAL=['Video Editing','Graphic Designing','Digital Marketing','Content Writing','HR Specialist','Sales Executive','Business Analyst']
COMPANIES=['Google','Microsoft','Amazon','Zoho','Infosys','TCS','Wipro','Accenture','IBM','Cognizant','HCL','Capgemini','Deloitte']

# Stipend by company and role
stipend_map={
    'Google':{'technical':'₹35000/month','non_technical':'₹18000/month'},
    'Microsoft':{'technical':'₹32000/month','non_technical':'₹17000/month'},
    'Amazon':{'technical':'₹30000/month','non_technical':'₹16000/month'},
    'Zoho':{'technical':'₹25000/month','non_technical':'₹14000/month'},
    'Infosys':{'technical':'₹22000/month','non_technical':'₹13000/month'},
    'TCS':{'technical':'₹20000/month','non_technical':'₹12000/month'},
    'Wipro':{'technical':'₹21000/month','non_technical':'₹12500/month'},
    'Accenture':{'technical':'₹23000/month','non_technical':'₹13500/month'},
    'IBM':{'technical':'₹28000/month','non_technical':'₹15000/month'},
    'Cognizant':{'technical':'₹19000/month','non_technical':'₹11000/month'},
    'HCL':{'technical':'₹20000/month','non_technical':'₹11500/month'},
    'Capgemini':{'technical':'₹24000/month','non_technical':'₹14000/month'},
    'Deloitte':{'technical':'₹26000/month','non_technical':'₹15500/month'},
}

skills_map={
    'Full Stack Development':['React','Node.js','MongoDB','JavaScript'],
    'Frontend Development':['React','Vue.js','CSS','HTML','JavaScript'],
    'Backend Development':['Python','Java','MySQL','RESTful APIs'],
    'Data Analyst':['Python','SQL','Tableau','Excel','Statistics'],
    'AI/ML Engineer':['Python','TensorFlow','Machine Learning','Data Science'],
    'Cloud Engineer':['AWS','Azure','Docker','Kubernetes'],
    'DevOps Engineer':['Jenkins','Docker','Kubernetes','Git','CI/CD'],
    'Video Editing':['Adobe Premiere','Final Cut Pro','DaVinci Resolve'],
    'Graphic Designing':['Adobe XD','Figma','Photoshop','Illustrator'],
    'Digital Marketing':['SEO','Social Media','Google Analytics','Content Writing'],
    'Content Writing':['Copywriting','Research','Blog Writing','SEO Writing'],
    'HR Specialist':['Recruitment','Employee Relations','HR Tools','Communication'],
    'Sales Executive':['Sales','CRM','Negotiation','Client Management'],
    'Business Analyst':['Data Analysis','SQL','PowerPoint','Communication'],
}

internships=[]
for c in COMPANIES:
    for r in TECHNICAL:
        internships.append({
            'company':c,
            'category':'Technical',
            'role':r,
            'location':'Remote',
            'stipend':stipend_map[c]['technical'],
            'duration':'3-6 months',
            'skills':', '.join(skills_map.get(r, [])),
            'experience':'0-2 years',
            'available':True
        })
    for r in NON_TECHNICAL:
        internships.append({
            'company':c,
            'category':'Non Technical',
            'role':r,
            'location':'Hybrid',
            'stipend':stipend_map[c]['non_technical'],
            'duration':'2-4 months',
            'skills':', '.join(skills_map.get(r, [])),
            'experience':'0-1 years',
            'available':len(r)%2==0
        })

def render_navbar(user=None, show_search=True):
    """Render Flipkart-style navigation bar"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col1:
        st.markdown("#### 🎓 InternHub", unsafe_allow_html=True)
    
    if show_search:
        with col2:
            st.text_input('🔍 Search internships...', key=f'search_{id(col2)}', label_visibility='collapsed')
    
    with col3:
        if user:
            st.markdown(f"<p style='text-align: right; color: {colors['primary']}; font-weight: 600;'>👤 {user}</p>", unsafe_allow_html=True)
    
    st.markdown("<hr style='border: 1px solid " + colors['navbar_border'] + "; margin: 10px 0;'>", unsafe_allow_html=True)

def register():
    render_navbar(show_search=False)
    
    st.markdown("""
        <div style='text-align: center; margin-bottom: 30px;'>
            <p style='font-size: 16px;'>Create a new account to explore internship opportunities</p>
        </div>
    """, unsafe_allow_html=True)
    
    u = st.text_input('👤 Username', placeholder='Choose a unique username')
    p = st.text_input('🔒 Password', type='password', placeholder='Enter a strong password')
    p_confirm = st.text_input('🔒 Confirm Password', type='password', placeholder='Re-enter your password')
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button('✨ Register', use_container_width=True):
            if not u or not p:
                st.error('❌ Please fill all fields!')
                return
            
            if p != p_confirm:
                st.error('❌ Passwords do not match!')
                return
            
            if os.path.exists(USER_FILE):
                df = pd.read_csv(USER_FILE)
            else:
                df = pd.DataFrame(columns=['Username', 'Password'])
            
            if u in df['Username'].astype(str).values:
                st.error('❌ Username already exists!')
                return
            
            df.loc[len(df)] = [u, p]
            df.to_csv(USER_FILE, index=False)
            st.success('✅ Registration Successful! Please login now.')


def login():
    render_navbar(show_search=False)
    
    st.markdown("""
        <div style='text-align: center; margin-bottom: 30px;'>
            <p style='font-size: 16px;'>Welcome back! Please login to continue</p>
        </div>
    """, unsafe_allow_html=True)
    
    u = st.text_input('👤 Username', placeholder='Enter your username')
    p = st.text_input('🔒 Password', type='password', placeholder='Enter your password')
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button('🚀 Login', use_container_width=True):
            if not os.path.exists(USER_FILE):
                st.error('❌ No users found. Please register first!')
                return
            
            df = pd.read_csv(USER_FILE)
            user = df[(df['Username'].astype(str) == u) & (df['Password'].astype(str) == p)]
            
            if not user.empty:
                st.session_state.logged_in = True
                st.session_state.current_user = u
                st.success('✅ Login Successful!')
                st.rerun()
            else:
                st.error('❌ Invalid credentials!')

def home():
    col_logout_1, col_logout_2 = st.columns([1, 0.25])
    with col_logout_2:
        if st.button('🚪 Logout', use_container_width=True, key='logout_btn'):
            st.session_state.logged_in = False
            st.rerun()
    
    render_navbar(st.session_state.current_user)
    
    st.markdown("<hr style='border: 1px solid " + colors['form_border'] + "; margin: 15px 0;'>", unsafe_allow_html=True)
    
    # Advanced Filter & Sort Section
    col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 1, 1])
    
    with col1:
        category = st.selectbox('📋 Category', ['All', 'Technical', 'Non Technical'], key='category_select')
    
    with col2:
        company = st.selectbox('🏢 Company', ['All'] + COMPANIES, key='company_select')
    
    with col3:
        sort_by = st.selectbox('📊 Sort By', ['Latest', 'Stipend (High to Low)', 'Stipend (Low to High)', 'Company (A-Z)'], key='sort_select')
    
    with col4:
        location = st.selectbox('📍 Location', ['All', 'Remote', 'Hybrid'], key='location_select')
    
    with col5:
        availability = st.selectbox('✅ Status', ['All', 'Available', 'Not Available'], key='status_select')
    
    # Search filter
    search_query = st.text_input('🔍 Search by Role', placeholder='Search internship roles...', key='search_role')
    
    st.markdown("<hr style='border: 1px solid " + colors['form_border'] + "; margin: 15px 0;'>", unsafe_allow_html=True)
    
    # Apply filters
    data = internships.copy()
    
    # Category filter
    if category != 'All':
        data = [x for x in data if x['category'] == category]
    
    # Company filter
    if company != 'All':
        data = [x for x in data if x['company'] == company]
    
    # Location filter
    if location != 'All':
        data = [x for x in data if x['location'] == location]
    
    # Availability filter
    if availability == 'Available':
        data = [x for x in data if x['available']]
    elif availability == 'Not Available':
        data = [x for x in data if not x['available']]
    
    # Search filter
    if search_query:
        search_query_lower = search_query.lower()
        data = [x for x in data if search_query_lower in x['role'].lower()]
    
    # Sorting
    if sort_by == 'Stipend (High to Low)':
        data = sorted(data, key=lambda x: int(x['stipend'].replace('₹', '').replace('/month', '').replace(',', '')), reverse=True)
    elif sort_by == 'Stipend (Low to High)':
        data = sorted(data, key=lambda x: int(x['stipend'].replace('₹', '').replace('/month', '').replace(',', '')))
    elif sort_by == 'Company (A-Z)':
        data = sorted(data, key=lambda x: x['company'])
    

    
    if data:
        cols = st.columns(2)
        for i, j in enumerate(data):
            col = cols[i % 2]
            with col:
                with st.container(border=True):
                    st.markdown(f"<h3 style='margin: 0; color: {colors['primary']};'>🏢 {j['company']}</h3>", unsafe_allow_html=True)
                    
                    # Role details
                    st.markdown(f"<p style='margin: 12px 0;'><b>💼 Role:</b> {j['role']}</p>", unsafe_allow_html=True)
                    
                    # Category badge
                    category_color = colors['primary'] if j['category'] == 'Technical' else colors['secondary']
                    st.markdown(f"<p style='margin: 12px 0;'><b>📂 Category:</b> <span style='background: {category_color}; color: white; padding: 4px 12px; border-radius: 20px; font-size: 12px;'>{j['category']}</span></p>", unsafe_allow_html=True)
                    
                    # Location
                    st.markdown(f"<p style='margin: 12px 0;'><b>📍 Location:</b> {j['location']}</p>", unsafe_allow_html=True)
                    
                    # Duration
                    st.markdown(f"<p style='margin: 12px 0;'><b>⏱️ Duration:</b> {j['duration']}</p>", unsafe_allow_html=True)
                    
                    # Experience
                    st.markdown(f"<p style='margin: 12px 0;'><b>📈 Experience:</b> {j['experience']}</p>", unsafe_allow_html=True)
                    
                    # Skills
                    st.markdown(f"<p style='margin: 12px 0;'><b>🛠️ Skills:</b> <span style='font-size: 12px;'>{j['skills']}</span></p>", unsafe_allow_html=True)
                    
                    # Stipend - Random amount
                    random_stipend = f"₹{random.randint(5000, 15000)}/month"
                    st.markdown(f"<p style='margin: 12px 0; color: " + colors['primary'] + "; font-weight: 600; font-size: 16px;'>💰 {random_stipend}</p>", unsafe_allow_html=True)
                    
                    # Availability status
                    if j['available']:
                        st.markdown("<span class='status-available'>🟢 Available</span>", unsafe_allow_html=True)
                        if st.button(f"✨ Apply Now", key=f"apply_{i}", use_container_width=True):
                            st.session_state.selected_company = j['company']
                            st.session_state.selected_role = j['role']
                            st.session_state.page = 'apply'
                            st.rerun()
                    else:
                        st.markdown("<span class='status-unavailable'>🔴 Not Available</span>", unsafe_allow_html=True)
    else:
        st.markdown(f"""
            <div style='text-align: center; padding: 40px; background: {colors['accent']}; border-radius: 12px;'>
                <p style='font-size: 24px; color: """ + colors['secondary'] + """;'>😔 No internships found</p>
                <p style='color: """ + colors['primary'] + """;'>Try adjusting your filters or search</p>
            </div>
        """, unsafe_allow_html=True)

def apply():
    render_navbar(st.session_state.current_user)
    
    st.markdown("<hr style='border: 1px solid " + colors['form_border'] + "; margin: 15px 0;'>", unsafe_allow_html=True)
    
    # Display selected position
    st.markdown(f"""
        <div style='background: {colors['accent']}; padding: 20px; border-radius: 12px; margin-bottom: 20px; border-left: 5px solid """ + colors['primary'] + """;'>
            <p style='margin: 0; color: """ + colors['primary'] + """; font-weight: 600;'>🏢 Company: <span style='font-size: 18px; color: """ + colors['text'] + """;'>{st.session_state.get('selected_company', '')}</span></p>
            <p style='margin: 10px 0 0 0; color: """ + colors['primary'] + """; font-weight: 600;'>💼 Role: <span style='font-size: 18px; color: """ + colors['text'] + """;'>{st.session_state.get('selected_role', '')}</span></p>
        </div>
    """, unsafe_allow_html=True)
    
    # Back button
    col1, col2 = st.columns([4, 1])
    with col2:
        if st.button('← Back', use_container_width=True):
            st.session_state.page = 'home'
            st.rerun()
    
    st.markdown("<hr style='border: 1px solid " + colors['form_border'] + "; margin: 15px 0;'>", unsafe_allow_html=True)
    
    # Application form
    with st.form('app'):
        st.markdown("<p style='color: " + colors['primary'] + "; font-weight: 600; font-size: 16px;'>📝 Fill Your Details</p>", unsafe_allow_html=True)
        
        name = st.text_input('👤 Full Name', placeholder='Enter your full name')
        email = st.text_input('📧 Email Address', placeholder='Enter your email address')
        phone = st.text_input('📱 Phone Number', placeholder='Enter your phone number')
        experience = st.selectbox('📈 Years of Experience', ['0-1 years', '1-2 years', '2-3 years', '3+ years'])
        skills = st.text_input('🛠️ Relevant Skills', placeholder='e.g., Python, React, SQL')
        motivation = st.text_area('💡 Why do you want this internship?', placeholder='Tell us about your interest...', height=80)
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            submit = st.form_submit_button('✅ Submit Application', use_container_width=True)
    
    if submit:
        if not name or not email or not phone or not skills or not motivation:
            st.error('❌ Please fill all fields!')
            return
        
        if '@' not in email:
            st.error('❌ Please enter a valid email!')
            return
        
        if len(phone) < 10:
            st.error('❌ Please enter a valid phone number!')
            return
        
        row = {
            'User': st.session_state.current_user,
            'Company': st.session_state.get('selected_company', ''),
            'Role': st.session_state.get('selected_role', ''),
            'Name': name,
            'Email': email,
            'Phone': phone,
            'Experience': experience,
            'Skills': skills,
            'Motivation': motivation
        }
        
        if os.path.exists(APPLICATION_FILE):
            df = pd.read_csv(APPLICATION_FILE)
            df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
        else:
            df = pd.DataFrame([row])
        
        df.to_csv(APPLICATION_FILE, index=False)
        st.balloons()
        st.success('🎉 Application Submitted Successfully!')
        st.markdown("<p style='color: " + colors['primary'] + "; font-weight: 600;'>Thank you for applying! Best of luck! 🚀</p>", unsafe_allow_html=True)
        
        # Auto return to home after 3 seconds
        import time
        time.sleep(3)
        st.session_state.page = 'home'
        st.rerun()

if st.session_state.logged_in:
    if st.session_state.page == 'home':
        home()
    else:
        apply()
else:
    # Sidebar for authentication
    with st.sidebar:
        st.markdown("""
            <div style='text-align: center; padding: 20px 0;'>
                <h2 style='margin: 0;'>🎓</h2>
                <h3 style='margin-top: 10px;'>InternHub</h3>
                <p style='font-size: 14px;'>Your gateway to professional growth</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<hr style='border: 2px solid " + colors['navbar_border'] + "; margin: 20px 0;'>", unsafe_allow_html=True)
    
    m = st.sidebar.selectbox('🔑 Choose an option', ['🔐 Login', '📝 Register'])
    
    st.sidebar.markdown("<hr style='border: 1px solid " + colors['navbar_border'] + "; margin: 20px 0;'>", unsafe_allow_html=True)
    
    if m == '🔐 Login':
        login()
    else:
        register()