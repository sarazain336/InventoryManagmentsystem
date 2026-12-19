
import streamlit as st
import pandas as pd

from product import Product
from inventory import Inventory
from search import binary_search, update_quantity, update_price
from low_stock_list import get_low_stock


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Bloom Inventory",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #fff7fb 0%, #f0fff7 55%, #f7f2ff 100%);
    color: #343044;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #fce4ef 0%, #e4f8ed 100%);
    border-right: 1px solid #f3c8dc;
}

/* Headings */
h1, h2, h3 {
    color: #583d58 !important;
    font-weight: 750 !important;
}

/* Paragraphs */
p, label {
    color: #554b5a;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #e98ab5, #8ac9a4);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.55rem 1.2rem;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(90deg, #d96b9e, #68b98a);
    color: white;
    border: none;
    transform: translateY(-2px);
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px !important;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.85);
    border: 1px solid #f1d6e4;
    padding: 18px;
    border-radius: 18px;
    box-shadow: 0 4px 14px rgba(140, 90, 120, 0.07);
}

/* Dataframes */
div[data-testid="stDataFrame"] {
    border: 1px solid #ead6e4;
    border-radius: 14px;
    overflow: hidden;
}

/* Tabs */
button[data-baseweb="tab"] {
    font-weight: 650;
}

/* Divider */
hr {
    border-color: #efd9e7;
}

/* Info boxes */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE
# =====================================================

if "inventory" not in st.session_state:
    st.session_state.inventory = Inventory()

inventory = st.session_state.inventory


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def get_inventory_data():
    """Convert inventory products into a list of dictionaries."""
    data = []

    for product in inventory.products:
        data.append({
            "Name": product.name,
            "ID": product.id,
            "Price": product.price,
            "Quantity": product.quantity,
            "Total Value": product.price * product.quantity
        })

    return data


def get_low_stock_products(threshold):
    """Get low-stock products from the Singly Linked List."""
    linked_list = get_low_stock(inventory.products, threshold)

    products = []
    current = linked_list.head

    while current is not None:
        products.append(current.product)
        current = current.next

    return products


def page_header(title, subtitle):
    st.title(title)
    st.caption(subtitle)
    st.divider()


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:
    st.markdown("# 🌸 Bloom")
    st.markdown("### Inventory Management")
    st.caption("Organize your stock beautifully.")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard",
            "➕ Add Product",
            "🔎 Search Product",
            "📦 Update Quantity",
            "💰 Update Price",
            "🗑️ Remove Product",
            "📋 Display Inventory",
            "⚠️ Low Stock"
        ],
        label_visibility="visible"
    )

    st.divider()
    st.markdown("💗 **Inventory made simple.**")
    st.caption("Bloom Inventory System")


# =====================================================
# DASHBOARD
# =====================================================

if page == "🏠 Dashboard":

    page_header(
        "Welcome to Bloom Inventory 🌷",
        "Your inventory overview at a glance."
    )

    products = inventory.products

    total_products = len(products)
    total_quantity = sum(p.quantity for p in products)
    total_value = sum(p.price * p.quantity for p in products)

    col1, col2, col3 = st.columns(3)

    col1.metric("🌸 Total Products", total_products)
    col2.metric("📦 Total Items", total_quantity)
    col3.metric("💰 Inventory Value", f"{total_value:,.2f}")

    st.divider()

    st.subheader("✨ Quick Overview")

    if not products:
        st.info("Your inventory is empty. Add your first product to get started!")
    else:
        inventory_data = get_inventory_data()
        df = pd.DataFrame(inventory_data)

        col1, col2 = st.columns([1.5, 1])

        with col1:
            st.markdown("#### Recent Inventory")
            st.dataframe(
                df[["Name", "ID", "Price", "Quantity"]],
                use_container_width=True,
                hide_index=True
            )

        with col2:
            st.markdown("#### Stock Status")

            low_count = sum(1 for p in products if p.quantity < 5)
            healthy_count = total_products - low_count

            st.metric("🟢 Healthy Stock", healthy_count)
            st.metric("🩷 Low Stock", low_count)

    st.divider()
    st.markdown("Made with 💗 using Python & Streamlit")


# =====================================================
# ADD PRODUCT
# =====================================================

elif page == "➕ Add Product":

    page_header(
        "Add New Product 🌷",
        "Enter the product details to add it to your inventory."
    )

    with st.form("add_product_form"):

        name = st.text_input("Product Name", placeholder="e.g. Laptop")
        product_id = st.number_input(
            "Product ID",
            min_value=1,
            step=1
        )
        price = st.number_input(
            "Product Price",
            min_value=0.0,
            step=10.0,
            format="%.2f"
        )
        quantity = st.number_input(
            "Product Quantity",
            min_value=0,
            step=1
        )

        submitted = st.form_submit_button(
            "✨ Add Product",
            use_container_width=True
        )

        if submitted:
            try:
                product = Product(
                    name,
                    price,
                    int(product_id),
                    int(quantity)
                )

                inventory.add_product(product)

                st.success(f"🎉 {name} was added successfully!")
                st.rerun()

            except ValueError as e:
                st.error(str(e))


# =====================================================
# SEARCH PRODUCT
# =====================================================

elif page == "🔎 Search Product":

    page_header(
        "Search Product 🔍",
        "Find a product using its unique ID."
    )

    target_id = st.number_input(
        "Enter Product ID",
        min_value=1,
        step=1,
        key="search_id"
    )

    if st.button("🔎 Search", use_container_width=True):

        result = binary_search(inventory.products, int(target_id))

        if result is not None:
            st.success("Product found!")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Product Name", result.name)
                st.metric("Product ID", result.id)

            with col2:
                st.metric("Price", f"{result.price:,.2f}")
                st.metric("Quantity", result.quantity)

        else:
            st.error("Product does not exist.")


# =====================================================
# UPDATE QUANTITY
# =====================================================

elif page == "📦 Update Quantity":

    page_header(
        "Update Quantity 📦",
        "Change the available quantity of an existing product."
    )

    with st.form("update_quantity_form"):

        target_id = st.number_input(
            "Product ID",
            min_value=1,
            step=1
        )

        new_quantity = st.number_input(
            "New Quantity",
            min_value=0,
            step=1
        )

        submitted = st.form_submit_button(
            "📦 Update Quantity",
            use_container_width=True
        )

        if submitted:
            try:
                result = update_quantity(
                    inventory.products,
                    int(target_id),
                    int(new_quantity)
                )

                if result == "Quantity updated successfully":
                    st.success(result)
                else:
                    st.error(result)

            except ValueError as e:
                st.error(str(e))


# =====================================================
# UPDATE PRICE
# =====================================================

elif page == "💰 Update Price":

    page_header(
        "Update Product Price 💰",
        "Change the price of an existing product."
    )

    with st.form("update_price_form"):

        target_id = st.number_input(
            "Product ID",
            min_value=1,
            step=1
        )

        new_price = st.number_input(
            "New Price",
            min_value=0.0,
            step=10.0,
            format="%.2f"
        )

        submitted = st.form_submit_button(
            "💗 Update Price",
            use_container_width=True
        )

        if submitted:
            try:
                result = update_price(
                    inventory.products,
                    int(target_id),
                    float(new_price)
                )

                if result == "Price updated successfully":
                    st.success(result)
                else:
                    st.error(result)

            except ValueError as e:
                st.error(str(e))


# =====================================================
# REMOVE PRODUCT
# =====================================================

elif page == "🗑️ Remove Product":

    page_header(
        "Remove Product 🗑️",
        "Remove a product from your inventory using its ID."
    )

    with st.form("remove_product_form"):

        target_id = st.number_input(
            "Product ID to Remove",
            min_value=1,
            step=1
        )

        submitted = st.form_submit_button(
            "🗑️ Remove Product",
            use_container_width=True
        )

        if submitted:
            result = inventory.remove_product(int(target_id))

            if result == "product has been removed":
                st.success("Product removed successfully!")
            else:
                st.error("Product does not exist.")


# =====================================================
# DISPLAY INVENTORY
# =====================================================

elif page == "📋 Display Inventory":

    page_header(
        "Your Inventory 📋",
        "View all products currently stored in the system."
    )

    inventory_data = get_inventory_data()

    if not inventory_data:
        st.info("There are no products in your inventory yet.")
    else:
        df = pd.DataFrame(inventory_data)

        st.metric("Total Products", len(inventory_data))

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Inventory as CSV",
            data=csv,
            file_name="inventory.csv",
            mime="text/csv",
            use_container_width=True
        )


# =====================================================
# LOW STOCK
# =====================================================

elif page == "⚠️ Low Stock":

    page_header(
        "Low Stock Alerts ⚠️",
        "Find products whose quantity is below your selected threshold."
    )

    threshold = st.number_input(
        "Minimum Stock Threshold",
        min_value=0,
        step=1,
        value=5
    )

    if st.button("🔍 Check Low Stock", use_container_width=True):

        low_products = get_low_stock_products(int(threshold))

        if not low_products:
            st.success("🎉 No low-stock products found!")
        else:
            st.warning(f"Found {len(low_products)} low-stock product(s).")

            low_data = []

            for product in low_products:
                low_data.append({
                    "Name": product.name,
                    "ID": product.id,
                    "Price": product.price,
                    "Quantity": product.quantity
                })

            st.dataframe(
                pd.DataFrame(low_data),
                use_container_width=True,
                hide_index=True
            )
