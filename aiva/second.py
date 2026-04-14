import streamlit as st

st.set_page_config(page_title="Balance Recharge", layout="centered")

# Custom CSS
st.markdown("""
<style>
body {
    background-color: #f5f5f5;
}
.container {
    background: white;
    padding: 20px;
    border-radius: 15px;
}
.balance-box {
    background: #eef5f7;
    padding: 15px;
    border-radius: 10px;
    text-align: center;
}
.balance {
    color: #0b6e6e;
    font-size: 22px;
    font-weight: bold;
}
.btn {
    background-color: #e88c8c;
    color: white;
    padding: 12px;
    border-radius: 10px;
    text-align: center;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="container">', unsafe_allow_html=True)

st.title("Balance Recharge")

# Tabs
tab1, tab2 = st.tabs(["My Number", "Another Number"])

with tab1:
    st.markdown("#### Current Balance")
    st.markdown('<div class="balance-box">EGP <span class="balance">0.02</span></div>', unsafe_allow_html=True)

# Subscription box
st.info("Balance details & Subscriptions")

# Amount input
col1, col2 = st.columns(2)
with col1:
    amount = st.text_input("Amount to pay")
with col2:
    balance = st.text_input("Balance")

# Button
st.markdown('<div class="btn">Proceed to payment</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)