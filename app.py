import streamlit as st

# Page configuration
st.set_page_config(page_title="HDFC Bank App", page_icon="🏦", layout="wide")

class BankAccount:
    bank_name = "HDFC"

    def __init__(self, name, age, mobile_number, account_no, balance):
        self.name = name
        self.age = age
        self.mobile_number = mobile_number
        self.account_no = account_no
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient Balance"
        self.balance -= amount
        return self.balance

    def mobile_number_update(self, new_mobile):
        self.mobile_number = new_mobile
        return self.mobile_number

    def check_balance(self):
        return self.balance


# Title
st.title("🏦 HDFC Bank Management System")
st.markdown("### Secure Digital Banking Interface")

# Sidebar menu
menu = st.sidebar.selectbox(
    "Select Operation",
    ["Create Account", "Deposit Money", "Withdraw Money", "Check Balance", "Update Mobile Number"]
)

# CREATE ACCOUNT
if menu == "Create Account":

    st.subheader("📝 Open a New Bank Account")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=18, max_value=100)

    with col2:
        mobile = st.text_input("Mobile Number")
        account_no = st.text_input("Account Number")

    balance = st.number_input("Initial Deposit", min_value=0)

    if st.button("Create Account"):
        st.session_state.account = BankAccount(name, age, mobile, account_no, balance)
        st.success("✅ Account Created Successfully!")


# IF ACCOUNT EXISTS
if "account" in st.session_state:

    account = st.session_state.account

    st.markdown("---")
    st.subheader("👤 Account Details")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(f"Name: {account.name}")

    with col2:
        st.info(f"Account No: {account.account_no}")

    with col3:
        st.info(f"Balance: ₹{account.balance}")

# DEPOSIT
if menu == "Deposit Money" and "account" in st.session_state:

    st.subheader("💰 Deposit Money")

    amount = st.number_input("Enter Amount", min_value=1)

    if st.button("Deposit"):
        new_balance = st.session_state.account.deposit(amount)
        st.success(f"₹{amount} Deposited Successfully")
        st.success(f"New Balance: ₹{new_balance}")


# WITHDRAW
if menu == "Withdraw Money" and "account" in st.session_state:

    st.subheader("💸 Withdraw Money")

    amount = st.number_input("Enter Amount", min_value=1)

    if st.button("Withdraw"):

        result = st.session_state.account.withdraw(amount)

        if result == "Insufficient Balance":
            st.error("❌ Insufficient Balance")
        else:
            st.success(f"₹{amount} Withdrawn Successfully")
            st.success(f"Remaining Balance: ₹{result}")


# CHECK BALANCE
if menu == "Check Balance" and "account" in st.session_state:

    st.subheader("📊 Account Balance")

    if st.button("Check Balance"):
        balance = st.session_state.account.check_balance()
        st.success(f"Your Current Balance is ₹{balance}")


# UPDATE MOBILE
if menu == "Update Mobile Number" and "account" in st.session_state:

    st.subheader("📱 Update Mobile Number")

    new_mobile = st.text_input("Enter New Mobile Number")

    if st.button("Update"):
        updated = st.session_state.account.mobile_number_update(new_mobile)
        st.success(f"Mobile Number Updated to {updated}")