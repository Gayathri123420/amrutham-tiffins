import streamlit as st
from pathlib import Path

st.set_page_config(page_title="అమృతం టిఫిన్స్", page_icon="🍽️", layout="wide")
IMAGE_DIR = Path(__file__).parent / "images"

st.markdown("""
<style>
.stApp {background:#fff8ed;}
.hero {background:linear-gradient(120deg,#552817,#a0522d);padding:28px;border-radius:18px;text-align:center;color:white;}
.hero h1 {color:#ffe1a6;font-size:42px;}
.food-title {text-align:center;font-size:20px;font-weight:700;color:#552817;}
.food-price {text-align:center;font-size:22px;font-weight:800;color:#b74712;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>🍽️ అమృతం టిఫిన్స్</h1>
<h3>తాజా రుచులు • స్వచ్ఛమైన శాకాహారం</h3>
<p>బెంగళూరు</p>
</div>
""", unsafe_allow_html=True)

menu = [
    {"name":"ఇడ్లీ (2)","price":40,"category":"టిఫిన్స్","image":"idli.jpg"},
    {"name":"ప్లెయిన్ దోశ","price":60,"category":"టిఫిన్స్","image":"dosa.jpg"},
    {"name":"మసాలా దోశ","price":80,"category":"టిఫిన్స్","image":"masala_dosa.jpg"},
    {"name":"పూరి (2)","price":60,"category":"టిఫిన్స్","image":"puri.jpg"},
    {"name":"మినప వడ (2)","price":45,"category":"టిఫిన్స్","image":"vada.jpg"},
    {"name":"ఉప్మా","price":45,"category":"టిఫిన్స్","image":"upma.jpg"},
    {"name":"పొంగల్","price":60,"category":"టిఫిన్స్","image":"pongal.jpg"},
    {"name":"రవ్వ కేసరి","price":45,"category":"స్వీట్స్","image":"rava_kesari.jpg"},
    {"name":"గులాబ్ జామున్ (2)","price":50,"category":"స్వీట్స్","image":"gulab_jamun.jpg"},
    {"name":"లడ్డు (2)","price":50,"category":"స్వీట్స్","image":"laddu.jpg"},
    {"name":"ఫిల్టర్ కాఫీ","price":30,"category":"పానీయాలు","image":"coffee.jpg"},
    {"name":"టీ","price":15,"category":"పానీయాలు","image":"tea.jpg"},
    {"name":"హార్లిక్స్","price":40,"category":"పానీయాలు","image":"horlicks.jpg"},
    {"name":"బూస్ట్","price":40,"category":"పానీయాలు","image":"boost.jpg"},
]

st.subheader("🍴 మా మెనూ")
category = st.selectbox("కేటగిరీ ఎంచుకోండి", ["అన్ని రకాలు", "టిఫిన్స్", "స్వీట్స్", "పానీయాలు"])
items = menu if category == "అన్ని రకాలు" else [m for m in menu if m["category"] == category]
cols = st.columns(3)
for i, item in enumerate(items):
    with cols[i % 3]:
        image_path = IMAGE_DIR / item["image"]
        if image_path.exists():
            st.image(str(image_path), use_container_width=True)
        st.markdown(f'<div class="food-title">{item["name"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="food-price">₹{item["price"]}</div>', unsafe_allow_html=True)

st.divider()
st.subheader("🛒 ఆర్డర్ చేయండి")
with st.form("order_form"):
    customer = st.text_input("మీ పేరు")
    phone = st.text_input("మొబైల్ నంబర్")
    selected = st.selectbox("టిఫిన్ ఎంచుకోండి", [m["name"] for m in menu])
    quantity = st.number_input("ఎన్ని కావాలి?", min_value=1, max_value=50, value=1)
    price = next(m["price"] for m in menu if m["name"] == selected)
    total = price * quantity
    st.subheader(f"మొత్తం ధర: ₹{total}")
    submitted = st.form_submit_button("ఆర్డర్ చేయండి")
    if submitted:
        if customer.strip() and phone.strip():
            st.success(f"ధన్యవాదాలు {customer}! {selected} × {quantity} = ₹{total}")
        else:
            st.error("దయచేసి మీ పేరు, మొబైల్ నంబర్ నమోదు చేయండి.")

st.divider()
st.markdown("<center><h2>🍽️ అమృతం టిఫిన్స్</h2><p>మీ ఆదరణకు ధన్యవాదాలు! | 100% Pure Vegetarian</p></center>", unsafe_allow_html=True)
