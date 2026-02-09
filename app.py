import streamlit as st
import pandas as pd
import openpyxl
from pathlib import Path

# Configure page
st.set_page_config(
    page_title="ATLAS Music School",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title and branding
st.markdown("""
    <style>
    .main { padding: 0rem 1rem; }
    .stTitle { color: #1f77b4; }
    </style>
    """, unsafe_allow_html=True)

st.title("🎵 ATLAS Music School")
st.markdown("**Teacher Availability & Instrument Directory**")
st.markdown("---")

# Load data
@st.cache_data
def load_data():
    excel_file = "Copy of ! ! ALTAS.xlsx"
    df_data = pd.read_excel(excel_file, sheet_name="Data")
    # Remove rows with NaN in Instrument column
    df_data = df_data[df_data['Instrument'].notna()].reset_index(drop=True)
    return df_data

df_data = load_data()

# Sidebar navigation
st.sidebar.markdown("## 📚 Navigation")
page = st.sidebar.radio(
    "Select a view:",
    ["🔍 Find Teachers by Instrument", "👥 Teacher Directory", "📅 Schedule Information"]
)

# Page 1: Find Teachers by Instrument
if page == "🔍 Find Teachers by Instrument":
    st.header("Find Teachers by Instrument")
    st.write("Select an instrument to see available teachers and their specialties.")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        selected_instrument = st.selectbox(
            "Select an Instrument or Class:",
            sorted(df_data['Instrument'].unique()),
            help="Use the dropdown to find teachers for a specific instrument"
        )
    
    if selected_instrument:
        # Get teacher data
        instrument_data = df_data[df_data['Instrument'] == selected_instrument].iloc[0]
        
        st.markdown(f"### {selected_instrument}")
        
        # Display teachers
        teachers_str = instrument_data['Teachers']
        st.write("**Available Teachers:**")
        
        # Split teachers by comma and display nicely
        if pd.notna(teachers_str):
            teacher_list = [t.strip() for t in str(teachers_str).split(',')]
            cols = st.columns(2)
            for idx, teacher in enumerate(teacher_list):
                with cols[idx % 2]:
                    st.write(f"• {teacher}")
        
        # Display details/specialties
        details = instrument_data['Detalles / Especialidades']
        if pd.notna(details):
            st.write("**Details & Specialties:**")
            st.info(str(details))
    
    # Statistics
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Instruments", len(df_data))
    with col2:
        total_teachers = set()
        for teachers in df_data['Teachers'].dropna():
            teacher_list = [t.strip() for t in str(teachers).split(',')]
            total_teachers.update(teacher_list)
        st.metric("Total Teachers", len(total_teachers))
    with col3:
        st.metric("Data Updated", "Feb 2026")


# Page 2: Teacher Directory
elif page == "👥 Teacher Directory":
    st.header("Complete Teacher Directory")
    st.write("Browse all teachers and their assigned instruments.")
    
    # Extract all unique teachers
    all_teachers = {}
    for _, row in df_data.iterrows():
        teachers_str = row['Teachers']
        instrument = row['Instrument']
        details = row['Detalles / Especialidades']
        
        if pd.notna(teachers_str):
            teacher_list = [t.strip() for t in str(teachers_str).split(',')]
            for teacher in teacher_list:
                if teacher not in all_teachers:
                    all_teachers[teacher] = {
                        'instruments': [],
                        'details': []
                    }
                all_teachers[teacher]['instruments'].append(instrument)
                if pd.notna(details):
                    all_teachers[teacher]['details'].append(str(details))
    
    # Search/filter
    search_term = st.text_input("🔍 Search for a teacher:", "")
    
    # Filter teachers
    if search_term:
        filtered_teachers = {k: v for k, v in all_teachers.items() 
                            if search_term.lower() in k.lower()}
    else:
        filtered_teachers = all_teachers
    
    # Display teachers
    if filtered_teachers:
        st.write(f"**Found {len(filtered_teachers)} teacher(s)**")
        
        for teacher_name in sorted(filtered_teachers.keys()):
            with st.expander(f"👨‍🏫 {teacher_name}"):
                teacher_info = filtered_teachers[teacher_name]
                st.write("**Instruments/Classes:**")
                
                for instrument in teacher_info['instruments']:
                    st.write(f"  • {instrument}")
                
                if teacher_info['details']:
                    st.write("**Specialties:**")
                    for detail in teacher_info['details']:
                        st.write(f"  • {detail}")
    else:
        st.warning("No teachers found matching your search.")
    
    # Download data
    st.markdown("---")
    csv = df_data.to_csv(index=False)
    st.download_button(
        label="📥 Download Full Directory (CSV)",
        data=csv,
        file_name="atlas_music_teachers.csv",
        mime="text/csv"
    )


# Page 3: Schedule Information
elif page == "📅 Schedule Information":
    st.header("📅 Important Information")
    
    st.markdown("""
    ### About ATLAS Music School
    
    ATLAS is a comprehensive music school offering lessons in various instruments and music classes.
    
    ### How to Use This App
    
    1. **Find Teachers by Instrument** - Search for available teachers for a specific instrument
    2. **Teacher Directory** - Browse all teachers and search by name
    3. **Schedule Information** - View general information (this page)
    
    ### Data Legend
    
    - **# alumnos necesarios**: Minimum number of students needed (for group classes)
    - **Availabilities marked as**:
      - Specific times (e.g., "10h-21h") indicate available hours
      - "X" indicates not available
      - Blank fields indicate to be arranged directly with teacher
    
    ### Contact
    
    For more information about courses, schedules, and enrollment, please contact the school directly.
    
    ---
    
    *Data last updated: February 2026*
    
    ### Spreadsheet Details
    
    This application displays data from the ATLAS teacher availability spreadsheet, which includes:
    - 48+ instruments and music classes
    - 50+ active teachers
    - Complete availability schedules
    - Teacher specialties and expertise
    """)
    
    # Show raw data option
    if st.checkbox("🔧 Show Raw Data (Advanced)"):
        st.write("### Raw Instrument Data")
        st.dataframe(df_data, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666; font-size: 0.8em;'>
    🎵 ATLAS Music School Teacher Directory | Data-driven scheduling tool | 2026
    </div>
    """, unsafe_allow_html=True)
