import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

# ==========================================
# PAGE SETUP
# ==========================================

st.set_page_config(
    page_title="Personal Finance Tracker",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Personal Finance Tracker")
st.caption("Track your income, expenses and balance easily.")


# ==========================================
# READ TRANSACTIONS
# ==========================================

data = pd.read_csv("transactions.csv")


# ==========================================
# ADD TRANSACTION
# ==========================================

st.header("➕ Add Transaction")

col1, col2 = st.columns(2)

with col1:
    transaction_type = st.selectbox(
        "Transaction Type",
        ["Income", "Expense"]
    )

with col2:
    amount = st.number_input(
        "Amount",
        min_value=0.0,
        step=1.0
    )

col3, col4 = st.columns(2)

with col3:
    category = st.text_input(
        "Category",
        placeholder="e.g. Food, Salary, Travel"
    )

with col4:
    transaction_date = st.date_input(
        "Date",
        date.today()
    )

description = st.text_input(
    "Description",
    placeholder="Enter description"
)

st.write("")

if st.button("➕ Add Transaction"):

    new_data = pd.DataFrame({
        "Date": [transaction_date],
        "Type": [transaction_type],
        "Amount": [amount],
        "Category": [category],
        "Description": [description]
    })

    new_data.to_csv(
        "transactions.csv",
        mode="a",
        header=False,
        index=False
    )

    st.success("Transaction Saved!")

    st.rerun()

st.divider()


# ==========================================
# SUMMARY
# ==========================================

income = data[data["Type"] == "Income"]["Amount"].sum()

expense = data[data["Type"] == "Expense"]["Amount"].sum()

balance = income - expense

st.header("📊 Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💰 Income",
        f"₹{income:,.2f}"
    )

with col2:
    st.metric(
        "💸 Expense",
        f"₹{expense:,.2f}"
    )

with col3:
    st.metric(
        "💵 Balance",
        f"₹{balance:,.2f}"
    )


# ==========================================
# FINANCIAL STATUS
# ==========================================

if balance > 0:
    st.success(
        "🟢 Financial Status: You are currently saving money."
    )

elif balance == 0:
    st.info(
        "🔵 Financial Status: Your income and expenses are equal."
    )

else:
    st.error(
        "🔴 Financial Status: Your expenses are higher than your income."
    )

st.write("")
st.divider()


# ==========================================
# QUICK FINANCIAL OVERVIEW
# ==========================================

st.header("📌 Quick Financial Overview")

col1, col2 = st.columns(2)

with col1:
    savings_rate = (
        (balance / income) * 100
        if income > 0
        else 0
    )

    st.metric(
        "📈 Savings Rate",
        f"{savings_rate:.1f}%"
    )

with col2:
    st.metric(
        "🧾 Total Transactions",
        len(data)
    )

st.write("")
st.divider()


# ==========================================
# TRANSACTION HISTORY
# ==========================================

st.header("📋 Transaction History")

if not data.empty:

    data["No."] = range(1, len(data) + 1)

    filter_type = st.selectbox(
        "Filter by Type",
        ["All", "Income", "Expense"]
    )

    if filter_type == "All":

        filtered_data = data

    else:

        filtered_data = data[
            data["Type"] == filter_type
        ]

    st.dataframe(
        filtered_data[
            [
                "No.",
                "Date",
                "Type",
                "Amount",
                "Category",
                "Description"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No transactions available.")

st.write("")
st.divider()


# ==========================================
# DELETE TRANSACTION
# ==========================================

st.subheader("🗑️ Delete Transaction")

if not data.empty:

    transaction_number = st.number_input(
        "Enter transaction number",
        min_value=1,
        max_value=len(data),
        step=1
    )

    st.write("")

    if st.button("🗑️ Delete Transaction"):

        data = data.drop(
            data.index[int(transaction_number) - 1]
        )

        data.drop(
            columns=["No."]
        ).to_csv(
            "transactions.csv",
            index=False
        )

        st.success(
            "Transaction deleted successfully!"
        )

        st.rerun()

else:

    st.info("No transactions available to delete.")

st.write("")
st.divider()


# ==========================================
# EXPENSE ANALYSIS
# ==========================================

st.header("📈 Expense Analysis")

expense_data = data[
    data["Type"] == "Expense"
]

if not expense_data.empty:

    category_expense = (
        expense_data
        .groupby("Category")["Amount"]
        .sum()
    )

    col1, col2 = st.columns(2)

    # BAR CHART
    with col1:

        st.subheader("📊 Expense by Category")

        st.bar_chart(
            category_expense
        )

    # PIE CHART
    with col2:

        st.subheader("🥧 Expense Distribution")

        fig, ax = plt.subplots()

        ax.pie(
            category_expense,
            labels=category_expense.index,
            autopct="%1.1f%%"
        )

        ax.set_title("Expense Distribution")

        st.pyplot(
            fig,
            use_container_width=True
        )

else:

    st.info(
        "No expense data available for analysis."
    )

st.write("")
st.divider()


# ==========================================
# MONTHLY ANALYSIS
# ==========================================

st.header("📅 Monthly Analysis")

data["Date"] = pd.to_datetime(data["Date"])

if not data.empty:

    selected_month = st.selectbox(
        "Select Month",
        sorted(
            data["Date"]
            .dt
            .strftime("%B %Y")
            .unique()
        )
    )

    monthly_data = data[
        data["Date"]
        .dt
        .strftime("%B %Y") == selected_month
    ]

    monthly_income = monthly_data[
        monthly_data["Type"] == "Income"
    ]["Amount"].sum()

    monthly_expense = monthly_data[
        monthly_data["Type"] == "Expense"
    ]["Amount"].sum()

    monthly_balance = (
        monthly_income - monthly_expense
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Income",
            f"₹{monthly_income:,.2f}"
        )

    with col2:
        st.metric(
            "Expense",
            f"₹{monthly_expense:,.2f}"
        )

    with col3:
        st.metric(
            "Savings",
            f"₹{monthly_balance:,.2f}"
        )

    # MONTHLY EXPENSE CHART

    st.subheader("📊 Monthly Expense by Category")

    monthly_expense_data = monthly_data[
        monthly_data["Type"] == "Expense"
    ]

    if not monthly_expense_data.empty:

        monthly_category_expense = (
            monthly_expense_data
            .groupby("Category")["Amount"]
            .sum()
        )

        st.bar_chart(
            monthly_category_expense
        )

    else:

        st.info(
            "No expenses recorded for this month."
        )

else:

    st.info("No monthly data available.")

st.write("")
st.divider()


# ==========================================
# TOP SPENDING CATEGORY
# ==========================================

st.header("🏆 Top Spending Category")

if not expense_data.empty:

    top_category = (
        expense_data
        .groupby("Category")["Amount"]
        .sum()
        .idxmax()
    )

    top_amount = (
        expense_data
        .groupby("Category")["Amount"]
        .sum()
        .max()
    )

    st.success(
        f"Highest Expense Category: "
        f"{top_category} (₹{top_amount:.2f})"
    )

else:

    st.info(
        "No expense data available."
    )

st.write("")
st.divider()


# ==========================================
# AI-BASED SPENDING INSIGHTS
# ==========================================

st.header("🤖 AI-Based Spending Insights")

if not expense_data.empty:

    category_expense = (
        expense_data
        .groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    top_category = category_expense.idxmax()

    top_amount = category_expense.max()

    total_expense = category_expense.sum()

    percentage = (
        top_amount / total_expense
    ) * 100

    st.info(
        f"💡 You are spending the most on "
        f"*{top_category}*, which accounts for "
        f"*{percentage:.1f}%* of your total expenses."
    )

    if percentage >= 40:

        st.warning(
            f"⚠️ High spending detected in "
            f"*{top_category}*. "
            "Consider reducing unnecessary expenses "
            "in this category."
        )

    elif percentage >= 25:

        st.warning(
            f"📌 Keep an eye on your "
            f"*{top_category}* expenses "
            "to improve your savings."
        )

    else:

        st.success(
            "✅ Your expenses are reasonably "
            "distributed across categories."
        )

else:

    st.info(
        "Add some expense transactions "
        "to generate spending insights."
    )


# ==========================================
# SMART SAVINGS RECOMMENDATION
# ==========================================

st.subheader("💰 Smart Savings Recommendation")

if not expense_data.empty:

    total_income = income

    current_balance = balance

    if total_income > 0:

        savings_percentage = (
            current_balance / total_income
        ) * 100

        if savings_percentage >= 30:

            st.success(
                f"🌟 Great! You are saving "
                f"{savings_percentage:.1f}% of your income. "
                "Keep maintaining this habit."
            )

        elif savings_percentage >= 15:

            st.info(
                f"👍 You are saving "
                f"{savings_percentage:.1f}% of your income. "
                "Try to increase your savings gradually."
            )

        elif savings_percentage >= 0:

            st.warning(
                f"⚠️ Your current savings are "
                f"{savings_percentage:.1f}% of your income. "
                "Consider reducing unnecessary expenses."
            )

        else:

            st.error(
                "🚨 Your expenses are higher than your income. "
                "Try to control unnecessary spending."
            )

    else:

        st.info(
            "Add income data to generate "
            "savings recommendations."
        )

else:

    st.info(
        "Add expense data to generate "
        "savings recommendations."
    )