import streamlit as st
import json
import random
import string
from pathlib import Path

DATABASE = "database.json"

# Load Data
if Path(DATABASE).exists():
    with open(DATABASE, "r") as f:
        data = json.load(f)
else:
    data = []


def update_db():
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)


def generate_account():
    alpha = random.choices(string.ascii_letters, k=8)
    num = random.choices(string.digits, k=4)

    acc = alpha + num
    random.shuffle(acc)

    return "".join(acc)


def find_user(accno, pin):
    return [
        user
        for user in data
        if user["AccountNo."] == accno and user["pin"] == pin
    ]


st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Select Option",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Show Details",
        "Update Details",
        "Delete Account",
    ],
)

# CREATE ACCOUNT
if menu == "Create Account":

    st.header("Create Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=0)
    email = st.text_input("Email")
    pin = st.text_input("PIN", type="password")

    if st.button("Create Account"):

        if age < 12:
            st.error("Age must be at least 12")
        elif len(pin) != 4 or not pin.isdigit():
            st.error("PIN must be exactly 4 digits")
        else:

            account = generate_account()

            info = {
                "name": name,
                "age": age,
                "email": email,
                "AccountNo.": account,
                "pin": int(pin),
                "balance": 0,
            }

            data.append(info)
            update_db()

            st.success("Account Created Successfully")
            st.write("Account Number:", account)

# DEPOSIT
elif menu == "Deposit Money":

    st.header("Deposit Money")

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    amount = st.number_input(
        "Amount",
        min_value=1
    )

    if st.button("Deposit"):

        userdata = find_user(accno, int(pin))

        if not userdata:
            st.error("User not found")
        else:
            userdata[0]["balance"] += amount
            update_db()
            st.success("Money Deposited Successfully")

# WITHDRAW
elif menu == "Withdraw Money":

    st.header("Withdraw Money")

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    amount = st.number_input(
        "Amount",
        min_value=1
    )

    if st.button("Withdraw"):

        userdata = find_user(accno, int(pin))

        if not userdata:
            st.error("User not found")
        else:

            if amount > userdata[0]["balance"]:
                st.error("Insufficient Balance")
            else:
                userdata[0]["balance"] -= amount
                update_db()
                st.success("Money Withdrawn Successfully")

# SHOW DETAILS
elif menu == "Show Details":

    st.header("Show User Details")

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show Details"):

        userdata = find_user(accno, int(pin))

        if not userdata:
            st.error("No User Found")
        else:
            st.json(userdata[0])

# UPDATE DETAILS
elif menu == "Update Details":

    st.header("Update Details")

    accno = st.text_input("Account Number")
    pin = st.text_input("Current PIN", type="password")

    if st.button("Load User"):

        userdata = find_user(accno, int(pin))

        if not userdata:
            st.error("User Not Found")
        else:
            st.session_state.user = userdata[0]

    if "user" in st.session_state:

        user = st.session_state.user

        new_name = st.text_input(
            "New Name",
            value=user["name"]
        )

        new_email = st.text_input(
            "New Email",
            value=user["email"]
        )

        new_pin = st.text_input(
            "New PIN",
            value=str(user["pin"])
        )

        if st.button("Update"):

            user["name"] = new_name
            user["email"] = new_email
            user["pin"] = int(new_pin)

            update_db()

            st.success("Details Updated Successfully")

# DELETE ACCOUNT
elif menu == "Delete Account":

    st.header("Delete Account")

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    confirm = st.checkbox(
        "I want to permanently delete my account"
    )

    if st.button("Delete Account"):

        userdata = find_user(accno, int(pin))

        if not userdata:
            st.error("User Not Found")

        elif not confirm:
            st.warning("Please confirm deletion")

        else:
            data.remove(userdata[0])
            update_db()

            st.success("Account Deleted Successfully")