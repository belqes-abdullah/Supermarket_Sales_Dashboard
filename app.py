import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. إعداد الصفحة والهوية البصرية
# ==========================================

st.set_page_config(
    page_title="لوحة تحليل المبيعات",
    layout="wide",
    initial_sidebar_state="collapsed"
)

NAVY = "#123B50"
TEAL = "#159A9C"
LIGHT = "#EAF2F4"
WHITE = "#FFFFFF"

st.markdown("""
<style>

/* الصفحة */
.stApp {
    direction: RTL;
    text-align: right;
    background-color: #FFFFFF;
}

/* النصوص */
h1, h2, h3, p, label {
    text-align: right;
}

/* الهيدر */
.st-key-top_header {
    position: sticky;
    top: 0;
    z-index: 999;
    background-color: #FFFFFF;
    padding: 12px 0 12px 0;
    border-bottom: 2px solid #159A9C;
}

/* لوحة التنقل اليمنى */
.st-key-right_panel {
    background-color: #F2F7F8;
    padding: 18px;
    border-radius: 14px;
}

/* الأزرار */
.stButton button {
    border-radius: 8px;
    font-weight: 500;
    transition: 0.2s;
}

/* الزر النشط */
.stButton button[kind="primary"] {
    background-color: #123B50;
    border-color: #123B50;
    color: #FFFFFF;
}

/* الأزرار غير النشطة */
.stButton button[kind="secondary"] {
    background-color: #FFFFFF;
    border: 1px solid #D5E4E8;
    color: #123B50;
}

/* تنسيق الفلاتر */
.stSelectbox [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #159A9C !important;
    border-radius: 8px !important;
    min-height: 42px;
}

/* النص والقيمة المحددة داخل الفلاتر */
.stSelectbox [data-baseweb="select"] div,
.stSelectbox [data-baseweb="select"] span {
    color: #123B50 !important;
    opacity: 1 !important;
}

/* خيارات القائمة المنسدلة */
[data-baseweb="popover"],
[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}

[role="option"] {
    color: #123B50 !important;
    background-color: #FFFFFF !important;
}

[role="option"]:hover {
    background-color: #EAF2F4 !important;
}

/* المؤشرات */
[data-testid="stMetric"] {
    background-color: #EAF2F4;
    padding: 16px;
    border-radius: 12px;
    border-bottom: 3px solid #159A9C;
}

/* الفوتر */
.custom-footer {
    text-align: center;
    padding: 22px 10px;
    margin-top: 35px;
    border-top: 2px solid #159A9C;
    color: #123B50;
    line-height: 2;
}

.custom-footer .author {
    color: #159A9C;
    font-weight: 600;
    font-size: 15px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. تحميل البيانات
# ==========================================


@st.cache_data
def load_data():
    data = pd.read_csv("supermarket_sales.csv")
    data["Date"] = pd.to_datetime(data["Date"])
    return data


try:
    df = load_data()
except FileNotFoundError:
    st.error("لم يتم العثور على ملف supermarket_sales.csv")
    st.stop()

# ==========================================
# 3. تعريف الأقسام والقوائم الفرعية
# ==========================================

menus = {
    "نظرة عامة": [
        "ملخص الأداء"
    ],

    "تحليل المبيعات": [
        "المبيعات حسب المنتجات",
        "اتجاهات المبيعات",
        "توزيع قيم الفواتير",
        "الكمية مقابل المبيعات"
    ],

    "تحليل العملاء": [
        "طرق الدفع",
        "أنواع العملاء",
        "الدفع حسب نوع العميل",
        "تقييمات العملاء"
    ],

    "تحليل الفروع": [
        "مقارنة الفروع",
        "توزيع الفواتير",
        "العلاقات بين المتغيرات"
    ],

    "النتائج والاستنتاجات": [
        "أبرز النتائج",
        "قصة البيانات"
    ]
}

# ==========================================
# 4. إدارة التنقل
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "نظرة عامة"

if "subpage" not in st.session_state:
    st.session_state.subpage = "ملخص الأداء"


def select_page(name):
    st.session_state.page = name
    st.session_state.subpage = menus[name][0]


def select_subpage(name):
    st.session_state.subpage = name


if st.session_state.subpage not in menus[st.session_state.page]:
    st.session_state.subpage = menus[st.session_state.page][0]

# ==========================================
# 5. الهيدر العلوي
# ==========================================

with st.container(key="top_header"):

    st.markdown(
        "<h2 style='color:#123B50; margin-bottom:0;'>"
        "لوحة تحليل المبيعات</h2>",
        unsafe_allow_html=True
    )

    st.caption("Supermarket Sales Analytics")

    header_columns = st.columns(5)

    for i, name in enumerate(menus.keys()):

        with header_columns[i]:

            st.button(
                name,
                key=f"header_{i}",
                type=(
                    "primary"
                    if st.session_state.page == name
                    else "secondary"
                ),
                on_click=select_page,
                args=(name,),
                width="stretch"
            )

# ==========================================
# 6. تقسيم الصفحة
# ==========================================

right_panel, main_content = st.columns(
    [1.15, 4],
    gap="large"
)

# ==========================================
# 7. القائمة اليمنى والفلاتر الثلاثة
# ==========================================

with right_panel:

    with st.container(key="right_panel"):

        for i, item in enumerate(menus[st.session_state.page]):

            st.button(
                item,
                key=f"sub_{st.session_state.page}_{i}",
                type=(
                    "primary"
                    if st.session_state.subpage == item
                    else "secondary"
                ),
                on_click=select_subpage,
                args=(item,),
                width="stretch"
            )

        st.divider()

        st.markdown("### تصفية البيانات")

        branch_options = ["الكل"] + sorted(
            df["Branch"].dropna().unique().tolist()
        )

        product_options = ["الكل"] + sorted(
            df["Product line"].dropna().unique().tolist()
        )

        payment_options = ["الكل"] + sorted(
            df["Payment"].dropna().unique().tolist()
        )

        selected_branch = st.selectbox(
            "الفرع",
            branch_options,
            index=0,
            key="branch_filter"
        )

        selected_product = st.selectbox(
            "فئة المنتجات",
            product_options,
            index=0,
            key="product_filter"
        )

        selected_payment = st.selectbox(
            "طريقة الدفع",
            payment_options,
            index=0,
            key="payment_filter"
        )

# ==========================================
# 8. دالة تطبيق الفلاتر مع استثناء متغير المقارنة
# ==========================================


def get_filtered_data(exclude=None):
    filtered = df.copy()

    if exclude != "branch" and selected_branch != "الكل":
        filtered = filtered[filtered["Branch"] == selected_branch]

    if exclude != "product" and selected_product != "الكل":
        filtered = filtered[filtered["Product line"] == selected_product]

    if exclude != "payment" and selected_payment != "الكل":
        filtered = filtered[filtered["Payment"] == selected_payment]

    return filtered


data = get_filtered_data()

if data.empty:
    with main_content:
        st.warning("لا توجد بيانات تطابق خيارات التصفية.")
    st.stop()

# ==========================================
# 9. دوال المؤشرات والرسوم (عناوين ومحاور إنجليزية)
# ==========================================


def show_metrics(target_df):

    r1_c1, r1_c2 = st.columns(2)

    r1_c1.metric(
        "إجمالي المبيعات (Total Sales)",
        f"${target_df['Total'].sum():,.2f}"
    )

    r1_c2.metric(
        "عدد الفواتير (Invoices)",
        f"{target_df['Invoice ID'].nunique():,}"
    )

    r2_c1, r2_c2 = st.columns(2)

    r2_c1.metric(
        "متوسط قيمة الفاتورة (Average Invoice)",
        f"${target_df['Total'].mean():,.2f}"
    )

    r2_c2.metric(
        "الدخل الإجمالي (Gross Income)",
        f"${target_df['gross income'].sum():,.2f}"
    )

    st.caption(
        "ملاحظة: Gross Income هو الدخل الإجمالي من المبيعات، وليس صافي الربح."
    )


def product_chart():
    comp_df = get_filtered_data(exclude="product")

    result = (
        comp_df.groupby("Product line", as_index=False)["Total"]
        .sum()
        .sort_values("Total")
    )

    fig = px.bar(
        result,
        x="Total",
        y="Product line",
        orientation="h",
        text_auto=".2s",
        color="Total",
        color_continuous_scale=["#8CCFD0", TEAL],
        title="Total Sales by Product Line",
        labels={
            "Total": "Total Sales ($)",
            "Product line": "Product Line"
        }
    )

    fig.update_layout(
        template="plotly_white",
        coloraxis_showscale=False
    )

    st.plotly_chart(fig, width="stretch")


def daily_trend_chart():
    result = (
        data.groupby("Date", as_index=False)["Total"]
        .sum()
        .sort_values("Date")
    )

    fig = px.line(
        result,
        x="Date",
        y="Total",
        markers=True,
        title="Daily Sales Trend",
        labels={
            "Date": "Date",
            "Total": "Total Sales ($)"
        }
    )

    fig.update_traces(
        line_color=TEAL,
        marker_color=NAVY
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, width="stretch")


def monthly_trend_chart():
    monthly_df = data.copy()
    monthly_df["Month"] = monthly_df["Date"].dt.to_period("M").astype(str)

    result = (
        monthly_df.groupby("Month", as_index=False)["Total"]
        .sum()
        .sort_values("Month")
    )

    fig = px.line(
        result,
        x="Month",
        y="Total",
        markers=True,
        text="Total",
        title="Monthly Sales Trend",
        labels={
            "Month": "Month",
            "Total": "Total Sales ($)"
        }
    )

    fig.update_traces(
        line_color=NAVY,
        marker_color=TEAL,
        marker_size=9,
        texttemplate="$%{text:,.0f}",
        textposition="top center"
    )

    fig.update_layout(template="plotly_white")

    st.plotly_chart(fig, width="stretch")

# ==========================================
# 10. محتوى الواجهات
# ==========================================


with main_content:

    page = st.session_state.page
    sub = st.session_state.subpage

    # --------------------------------------
    # نظرة عامة
    # --------------------------------------

    if page == "نظرة عامة":

        st.title("نظرة عامة")
        st.write("ملخص المؤشرات الرئيسية واستعراض عينة من بيانات السوبرماركت.")
        st.divider()

        show_metrics(data)

        st.divider()

        st.subheader("عينة من سجل الفواتير")
        st.dataframe(data.head(10), width="stretch", hide_index=True)

    # --------------------------------------
    # تحليل المبيعات
    # --------------------------------------

    elif page == "تحليل المبيعات":

        st.title("تحليل المبيعات")

        if sub == "المبيعات حسب المنتجات":

            st.subheader("المبيعات حسب فئة المنتجات")
            product_chart()

        elif sub == "اتجاهات المبيعات":

            st.subheader("الاتجاه اليومي للمبيعات")
            daily_trend_chart()

            st.divider()

            st.subheader("الاتجاه الشهري للمبيعات")
            monthly_trend_chart()

        elif sub == "توزيع قيم الفواتير":

            st.subheader("توزيع قيم الفواتير")

            fig, ax = plt.subplots(figsize=(10, 5))

            sns.histplot(
                data=data,
                x="Total",
                bins=25,
                kde=True,
                color=TEAL,
                ax=ax
            )

            ax.set_xlabel("Invoice Total ($)")
            ax.set_ylabel("Number of Invoices")
            ax.set_title("Distribution of Invoice Values")

            st.pyplot(fig)
            plt.close(fig)

        elif sub == "الكمية مقابل المبيعات":

            st.subheader("العلاقة بين الكمية وقيمة الفاتورة")

            fig = px.scatter(
                data,
                x="Quantity",
                y="Total",
                color="Product line",
                color_discrete_sequence=[
                    NAVY, TEAL, "#2A6F8E", "#52B2B4", "#8CCFD0", "#1B4F6C"
                ],
                hover_data=["Unit price", "Branch", "Customer type"],
                title="Quantity vs. Total Sales",
                labels={
                    "Quantity": "Quantity Purchased",
                    "Total": "Invoice Total ($)",
                    "Product line": "Product Line"
                }
            )

            fig.update_layout(template="plotly_white")

            st.plotly_chart(fig, width="stretch")

    # --------------------------------------
    # تحليل العملاء
    # --------------------------------------

    elif page == "تحليل العملاء":

        st.title("تحليل العملاء")

        if sub == "طرق الدفع":

            st.subheader("توزيع طرق الدفع")

            comp_df = get_filtered_data(exclude="payment")

            payment_data = (
                comp_df["Payment"]
                .value_counts()
                .reset_index()
            )
            payment_data.columns = ["Payment", "Count"]

            fig = px.pie(
                payment_data,
                names="Payment",
                values="Count",
                hole=0.45,
                color_discrete_sequence=[NAVY, TEAL, "#8CCFD0"],
                title="Payment Method Distribution",
                labels={
                    "Payment": "Payment Method",
                    "Count": "Number of Transactions"
                }
            )

            fig.update_layout(template="plotly_white")

            st.plotly_chart(fig, width="stretch")

        elif sub == "أنواع العملاء":

            st.subheader("مقارنة متوسط الإنفاق حسب نوع العميل")

            result = (
                data.groupby("Customer type", as_index=False)["Total"]
                .mean()
            )

            fig = px.bar(
                result,
                x="Customer type",
                y="Total",
                text_auto=".2f",
                color="Customer type",
                color_discrete_sequence=[NAVY, TEAL],
                title="Average Invoice Value by Customer Type",
                labels={
                    "Customer type": "Customer Type",
                    "Total": "Average Invoice Total ($)"
                }
            )

            fig.update_layout(
                template="plotly_white",
                showlegend=False
            )

            st.plotly_chart(fig, width="stretch")

        elif sub == "الدفع حسب نوع العميل":

            st.subheader("مقارنة طرق الدفع حسب نوع العميل")

            comp_df = get_filtered_data(exclude="payment")

            grouped = (
                comp_df.groupby(["Customer type", "Payment"], as_index=False)
                .size()
                .rename(columns={"size": "Count"})
            )

            fig = px.bar(
                grouped,
                x="Customer type",
                y="Count",
                color="Payment",
                barmode="stack",
                text_auto=True,
                color_discrete_sequence=[NAVY, TEAL, "#8CCFD0"],
                title="Payment Methods by Customer Type",
                labels={
                    "Customer type": "Customer Type",
                    "Count": "Number of Transactions",
                    "Payment": "Payment Method"
                }
            )

            fig.update_layout(template="plotly_white")

            st.plotly_chart(fig, width="stretch")

        elif sub == "تقييمات العملاء":

            st.subheader("متوسط التقييم حسب فئة المنتجات")

            comp_df = get_filtered_data(exclude="product")

            result = (
                comp_df.groupby("Product line", as_index=False)["Rating"]
                .mean()
            )

            fig = px.bar(
                result,
                x="Product line",
                y="Rating",
                text_auto=".2f",
                color="Rating",
                color_continuous_scale=["#8CCFD0", TEAL],
                title="Average Customer Rating by Product Line",
                labels={
                    "Product line": "Product Line",
                    "Rating": "Average Rating (out of 10)"
                }
            )

            fig.update_layout(
                template="plotly_white",
                coloraxis_showscale=False
            )

            st.plotly_chart(fig, width="stretch")

    # --------------------------------------
    # تحليل الفروع
    # --------------------------------------

    elif page == "تحليل الفروع":

        st.title("تحليل الفروع")

        if sub == "مقارنة الفروع":

            st.subheader("إجمالي المبيعات حسب الفرع")

            comp_df = get_filtered_data(exclude="branch")

            result = (
                comp_df.groupby("Branch", as_index=False)["Total"]
                .sum()
                .sort_values("Branch")
            )

            fig = px.bar(
                result,
                x="Branch",
                y="Total",
                color="Branch",
                text_auto=".2f",
                color_discrete_sequence=[NAVY, TEAL, "#8CCFD0"],
                title="Total Sales by Branch",
                labels={
                    "Branch": "Branch",
                    "Total": "Total Sales ($)"
                }
            )

            fig.update_layout(
                template="plotly_white",
                showlegend=False
            )

            st.plotly_chart(fig, width="stretch")

        elif sub == "توزيع الفواتير":

            st.subheader("توزيع قيم الفواتير حسب الفرع")

            comp_df = get_filtered_data(exclude="branch")

            fig, ax = plt.subplots(figsize=(9, 5))

            sns.boxplot(
                data=comp_df,
                x="Branch",
                y="Total",
                hue="Branch",
                palette=[NAVY, TEAL, "#8CCFD0"],
                legend=False,
                ax=ax
            )

            ax.set_xlabel("Branch")
            ax.set_ylabel("Invoice Total ($)")
            ax.set_title("Invoice Value Distribution by Branch")

            st.pyplot(fig)
            plt.close(fig)

        elif sub == "العلاقات بين المتغيرات":

            st.subheader("خريطة الارتباط")

            numeric_columns = [
                "Unit price",
                "Quantity",
                "Tax 5%",
                "Total",
                "cogs",
                "gross income",
                "Rating"
            ]

            correlation = data[numeric_columns].corr()

            fig, ax = plt.subplots(figsize=(10, 6))

            sns.heatmap(
                correlation,
                annot=True,
                cmap=sns.color_palette(
                    [LIGHT, TEAL, NAVY],
                    as_cmap=True
                ),
                fmt=".2f",
                linewidths=0.5,
                ax=ax
            )

            ax.set_title("Correlation Matrix Between Variables")

            st.pyplot(fig)
            plt.close(fig)

            st.caption(
                "ملاحظة: بعض الارتباطات القوية ناتجة عن طريقة حساب البيانات، "
                "ولا تعني بالضرورة وجود علاقة سببية.")

    # --------------------------------------
    # النتائج والاستنتاجات
    # --------------------------------------

    elif page == "النتائج والاستنتاجات":

        st.title("النتائج والاستنتاجات")

        product_sales = data.groupby("Product line")["Total"].sum()
        branch_sales = data.groupby("Branch")["Total"].sum()
        payment_counts = data["Payment"].value_counts()

        top_product = product_sales.idxmax()
        top_branch = branch_sales.idxmax()
        top_payment = payment_counts.idxmax()

        if sub == "أبرز النتائج":

            st.subheader("أهم النتائج")

            c1, c2 = st.columns(2)

            c1.metric(
                "الفئة الأعلى من حيث قيمة المبيعات",
                top_product
            )

            c2.metric(
                "الفرع الأعلى مبيعًا",
                top_branch
            )

            c3, c4 = st.columns(2)

            c3.metric(
                "طريقة الدفع الأكثر استخدامًا",
                top_payment
            )

            c4.metric(
                "متوسط تقييم العملاء",
                f"{data['Rating'].mean():.2f} / 10"
            )

        elif sub == "قصة البيانات":

            st.subheader("ماذا تخبرنا البيانات؟")

            st.markdown(f"""
            **أولاً: أداء المنتجات**

            حققت فئة **{top_product}** أعلى إجمالي مبيعات،
            بقيمة **${product_sales.max():,.2f}**.

            **ثانياً: أداء الفروع**

            سجل الفرع **{top_branch}** أعلى إجمالي مبيعات،
            بقيمة **${branch_sales.max():,.2f}**.

            **ثالثاً: سلوك الدفع**

            كانت طريقة الدفع **{top_payment}** الأكثر استخدامًا،
            بعدد **{payment_counts.max():,}** عملية.

            **رابعاً: تقييم العملاء**

            بلغ متوسط تقييم العملاء
            **{data['Rating'].mean():.2f} من 10**.
            """)

            st.info(
                "تتغير هذه النتائج تلقائيًا عند تغيير عوامل التصفية."
            )

# ==========================================
# 11. الفوتر
# ==========================================

st.markdown("""
<div class="custom-footer">
    <div>Data Visualization & Storytelling</div>
    <div>Supermarket Sales Analysis</div>
    <div class="author">
        إعداد: بلقيس عبدالله سعيد حسين 
    </div>
</div>
""", unsafe_allow_html=True)
