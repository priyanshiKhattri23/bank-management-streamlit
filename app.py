import streamlit as st
from main import Bank

bank = Bank()

st.set_page_config(page_title="Simple Bank App", layout="centered")
st.title("🏦 Welcome to Streamlit Bank")

menu = st.sidebar.selectbox("Choose Action", [
    "Create Account", "Deposit", "Withdraw",
    "Show Details", "Update Info", "Delete Account"
])

# Helper function
def safe_int(value):
    try:
        return int(value)
    except:
        return None

# ================= CREATE =================
if menu == "Create Account":
    st.subheader("Create New Account")
    name = st.text_input("Your Name")
    age = st.number_input("Your Age", min_value=0, step=1)
    email = st.text_input("Your Email")
    pin = st.text_input("4-digit PIN", type="password")

    if st.button("Create"):
        pin_val = safe_int(pin)

        if not (name and email and pin):
            st.warning("Fill all fields")
        elif pin_val is None or len(pin) != 4:
            st.error("PIN must be 4 digits")
        else:
            user = bank.create_account(name, int(age), email, pin_val)

            if isinstance(user, dict):
                st.success("Account created successfully")
                st.info(f"Account Number: {user['accountNo.']}")
            else:
                st.error(user)

# ================= DEPOSIT =================
elif menu == "Deposit":
    st.subheader("Deposit Money")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        pin_val = safe_int(pin)

        if not (acc_no and pin):
            st.warning("Fill all fields")
        elif pin_val is None:
            st.error("Invalid PIN")
        else:
            success, msg = bank.deposit(acc_no, pin_val, int(amount))
            if success:
                st.success(msg)
            else:
                st.error(msg)

# ================= WITHDRAW =================
elif menu == "Withdraw":
    st.subheader("Withdraw Money")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        pin_val = safe_int(pin)

        if not (acc_no and pin):
            st.warning("Fill all fields")
        elif pin_val is None:
            st.error("Invalid PIN")
        else:
            success, msg = bank.withdraw(acc_no, pin_val, int(amount))
            if success :
                st.success(msg)
            else:
                st.error(msg)

# ================= DETAILS =================
elif menu == "Show Details":
    st.subheader("Account Details")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show"):
        pin_val = safe_int(pin)

        if not (acc_no and pin):
            st.warning("Fill all fields")
        elif pin_val is None:
            st.error("Invalid PIN")
        else:
            user = bank.find_user(acc_no, pin_val)
            if user:
                st.json(user)
            else:
                st.error("No account found")

# ================= UPDATE =================
elif menu == "Update Info":
    st.subheader("Update Your Info")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("Current PIN", type="password")

    name = st.text_input("New Name (Optional)")
    email = st.text_input("New Email (Optional)")
    new_pin = st.text_input("New PIN (Optional)")

    if st.button("Update"):
        pin_val = safe_int(pin)
        new_pin_val = safe_int(new_pin) if new_pin else None

        if not (acc_no and pin):
            st.warning("Fill required fields")
        elif pin_val is None:
            st.error("Invalid PIN")
        else:
            success,msg = bank.update_user(acc_no, pin_val, name, email, new_pin_val)
            if success:
                st.success(msg)
            else:
                st.error(msg)

# ================= DELETE =================
elif menu == "Delete Account":
    st.subheader("Delete Account")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        pin_val = safe_int(pin)

        if not (acc_no and pin):
            st.warning("Fill all fields")
        elif pin_val is None:
            st.error("Invalid PIN")
        else:
            success,msg = bank.delete_user(acc_no, pin_val)
            if success :
                st.success(msg)
            else:
                st.error(msg)