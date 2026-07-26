import streamlit as st
import pandas as pd

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Glow & Grace Unisex Salon", 
    page_icon="✂️", 
    layout="wide"
)

# Custom Styling
st.markdown("""
    <style>
    .main-header {
        font-size: 36px;
        font-weight: bold;
        color: #1E1E1E;
        text-align: center;
    }
    .sub-header {
        font-size: 18px;
        color: #D4AF37;
        text-align: center;
        margin-bottom: 25px;
    }
    </style>
""", unsafe_allow_html=True)

# Title Banner
st.markdown('<div class="main-header">GLOW & GRACE SALON</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">EXPERT HAIR & BEAUTY CARE</div>', unsafe_allow_html=True)
st.write("---")

# --- 2. TEMPORARY SESSION MEMORY (NO PERMANENT SAVING) ---
if "booked_appointments" not in st.session_state:
    st.session_state.booked_appointments = []

# --- 3. WEBSITE NAVIGATION TABS ---
tab_about, tab_services, tab_booking, tab_contact, tab_backend = st.tabs([
    "🏠 About & Owner Profile", 
    "💆 Services & Rate List", 
    "📅 Quick Appointment Booking", 
    "📍 Location & Contact", 
    "🔒 Staff Backend View"
])


# =============================================================
# TAB 1: ABOUT PARLOUR & OWNER PROFILE
# =============================================================
with tab_about:
    st.header("About Our Salon")
    st.write("""
    Welcome to **Glow & Grace Salon**! We offer top-tier hair styling, skin treatments, and bridal makeovers 
    using international-grade products in a hygienic and relaxing atmosphere.
    """)
    
    st.write("---")
    
    st.header("Meet the Owner & Lead Stylist")
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Placeholder box for owner picture
        st.info("👩‍🎨 **Owner Profile**\n\n**Name:** Mrs. Ananya Sharma\n\n**Experience:** 12+ Years")
        
    with col2:
        st.subheader("Qualifications & Professional Certificates")
        st.write("""
        * 📜 **Advanced Diploma in Cosmetology** – International Academy of Beauty (2014)
        * 📜 **Certified Master Hair Colorist** – L'Oréal Professionnel Academy
        * 📜 **Certified Skin Specialist & Aesthetician** – Dermat Care Institute
        * 📜 **Bridal & High-Definition Makeup Certification** – Bollywood Makeup Studio
        """)


# =============================================================
# TAB 2: SERVICES & COST LIST
# =============================================================
with tab_services:
    st.header("Our Services & Price List")
    st.write("Transparent pricing with no hidden charges.")

    services_data = {
        "Category": ["Hair", "Hair", "Hair", "Skin", "Skin", "Sparing & Waxing", "Special"],
        "Service Name": ["Classic Hair Cut", "Global Hair Color", "Keratin / Botox Treatment", "Fruit Glow Facial", "Deep Clean-up", "Full Body Waxing", "Bridal HD Makeup"],
        "Price (₹)": [350, 1800, 3500, 800, 450, 900, 6000]
    }
    df_services = pd.DataFrame(services_data)

    st.table(df_services[["Category", "Service Name", "Price (₹)"]])


# =============================================================
# TAB 3: CUSTOMER APPOINTMENT BOOKING (MINIMAL DATA)
# =============================================================
with tab_booking:
    st.header("Book an Appointment")
    st.caption("We respect your privacy: Only basic contact and time details are requested.")
    
    with st.form("quick_booking_form"):
        cust_name = st.text_input("Customer Name:")
        cust_phone = st.text_input("Contact Number:")
        
        selected_service = st.selectbox("Select Service:", df_services["Service Name"])
        booking_date = st.date_input("Select Date:")
        
        # Time Slots Dropdown
        time_slot = st.selectbox("Choose Preferred Time Slot:", [
            "10:00 AM - 11:00 AM",
            "11:00 AM - 12:00 PM",
            "12:00 PM - 01:00 PM",
            "02:00 PM - 03:00 PM",
            "03:00 PM - 04:00 PM",
            "04:00 PM - 05:00 PM",
            "05:00 PM - 06:00 PM",
            "06:00 PM - 07:00 PM"
        ])
        
        submit_btn = st.form_submit_button("Confirm Booking Slot")

        if submit_btn:
            if cust_name.strip() and cust_phone.strip():
                # Save temporarily to session memory
                st.session_state.booked_appointments.append({
                    "Customer Name": cust_name,
                    "Contact No": cust_phone,
                    "Service": selected_service,
                    "Date": str(booking_date),
                    "Time Slot": time_slot
                })
                st.success(f"Appointment booked for {cust_name} on {booking_date} ({time_slot})!")
            else:
                st.error("Please enter both Name and Contact Number to complete the booking.")


# =============================================================
# TAB 4: LOCATION & CONTACT DETAILS
# =============================================================
with tab_contact:
    st.header("Address & Contact Information")
    
    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("📍 Salon Address")
        st.write("""
        **Glow & Grace Salon**  
        Shop No. 4, Ground Floor,  
        Main Market Road, Near City Mall,  
        Mumbai, Maharashtra - 400001
        """)
    
    with col_b:
        st.subheader("📞 Direct Contact")
        st.write("""
        * **Owner Mobile / WhatsApp:** +91 98765 43210
        * **Reception Desk:** 022-25001122
        * **Email:** contact@glowandgrace.com
        * **Operating Hours:** 10:00 AM – 8:00 PM (Tuesday – Sunday)
        """)


# =============================================================
# TAB 5: BACKEND (STAFF VIEW)
# =============================================================
with tab_backend:
    st.header("🔒 Staff & Backend Management Panel")
    st.write("This panel is used by salon staff to view current bookings and time slots.")

    st.subheader("📋 Active Bookings Queue")
    
    if len(st.session_state.booked_appointments) > 0:
        df_bookings = pd.DataFrame(st.session_state.booked_appointments)
        st.dataframe(df_bookings, use_container_width=True)
    else:
        st.info("No active appointments booked in the system right now.")

    st.write("---")
    
    # Material Usage & Cost View for Staff
    st.subheader("🧪 Service Raw Material Calculator")
    calc_svc = st.selectbox("Calculate Material Needs For:", ["Hair Color / Keratin", "Facial Treatment"])
    calc_qty = st.number_input("Number of Clients Scheduled:", min_value=1, value=3)

    if calc_svc == "Hair Color / Keratin":
        st.write(f"- **Color/Treatment Cream Required:** {calc_qty * 50} grams")
        st.write(f"- **Developer Solution Required:** {calc_qty * 75} ml")
        st.write(f"- **Estimated Material Cost:** ₹{calc_qty * 350}")
    elif calc_svc == "Facial Treatment":
        st.write(f"- **Cleanser & Scrub Required:** {calc_qty * 30} grams")
        st.write(f"- **Face Pack Cream:** {calc_qty * 25} grams")
        st.write(f"- **Estimated Material Cost:** ₹{calc_qty * 120}")
