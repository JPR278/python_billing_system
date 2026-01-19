import streamlit as st
import requests
st.title("🧾 Billing System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Product", "View Products", "Create Bill", "View Bills"]
)
if menu == "Add Product":
    st.subheader("Add Product")

    name = st.text_input("Product Name")
    price = st.number_input("Price", min_value=0.0)

    if st.button("Add"):
        response = requests.post("http://127.0.0.1:8000/addproduct",
            json={"name": name, "price": price}
        )
        if response.status_code == 200:
            st.success("Product added successfully")

elif menu == "View Products":
    st.subheader("Products")

    response = requests.get("http://127.0.0.1:8000/products")
    products = response.json()

    for p in products:
        st.write(f"{p['id']} | {p['name']} | ₹{p['price']}")

elif menu == "Create Bill":
    st.subheader("Create Bill")

    total = st.number_input("Enter total amount", min_value=0.0)

    if st.button("Generate Bill"):
        response = requests.post("http://127.0.0.1:8000/newbill",
            json={"total": total}
        )
        bill = response.json()

        st.success("Bill Created")
        st.write(f"Subtotal: ₹{bill['total']}")
        st.write(f"Tax (5%): ₹{bill['tax']}")
        st.write(f"Grand Total: ₹{bill['grand_total']}")

elif menu == "View Bills":
    st.subheader("Bill History")

    response = requests.get("http://127.0.0.1:8000/getbills")
    bills = response.json()

    for b in bills:
        st.write(
            f"ID: {b['id']} | Total: ₹{b['grand_total']} | Date: {b['created_at']}"
        )
