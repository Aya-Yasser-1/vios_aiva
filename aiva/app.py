import streamlit as st

# 1. Page Configuration (remove header/footer for app-like look)
st.set_page_config(layout="centered", page_title="Balance Recharge")

# 2. CSS for Mobile Styling
st.markdown("""
    <style>
    /* Remove Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Center the main content to mimic a phone */
    .block-container {
        max-width: 400px !important;
        padding-top: 20px;
    }
    
    /* Card Styling */
    .card {
        background: #ffffff;
        border: 1px solid #e0e0e0;
        border-radius: 20px;
        padding: 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.05);
        margin-bottom: 20px;
    }
    
    /* Custom button styling */
    .stButton>button {
        width: 100%;
        background-color: #ff8e8e;
        color: white;
        border: none;
        border-radius: 15px;
        padding: 15px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# 3. UI Implementation
# Header area
st.markdown("### <  &nbsp;&nbsp;&nbsp; Balance Recharge", unsafe_allow_html=True)

# Recharge For Section
st.write("#### Recharge For")

# Segmented Control for the "My Number" toggle
st.write("#### Recharge For")
selection = st.segmented_control(
    "", 
    options=["My Number", "Another Number"], 
    default="My Number",
    selection_mode="single",
    label_visibility="collapsed"
)

# Balance Card (Centered)
st.markdown("""
<div class="card" style="text-align: center;">
    <p style="font-size: 0.8rem; color: #555; margin-bottom: 4px;">Current Balance</p>
    <h3 style="color: #006d77; margin: 0;">EGP 0.02</h3>
</div>
""", unsafe_allow_html=True)

# Info section
st.info("💳 Balance details & Subscriptions")

# Recharge Amount Section
st.write("#### Recharge Amount")
col1, col2 = st.columns([1, 1])
with col1:
    amount = st.text_input("Amount to pay", placeholder="0.00")
with col2:
    balance = st.text_input("Balance", placeholder="0.00")

# Spacer to push button down
st.write("<br>" * 3, unsafe_allow_html=True)

# Fixed-like Button
st.button("Proceed to payment")