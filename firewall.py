import streamlit as st
import pandas as pd
import random
import os
st.set_page_config(page_title="SIMPLE FIREWALL + PACKET SNIFFER", page_icon="🔐")
# 🎨 UI Styling (Readable + Professional)
st.markdown("""
<style>

/* 🌌 Background */
.stApp {
    background-image: url("https://media.licdn.com/dms/image/v2/D4D12AQGbWW-VkjpR5w/article-cover_image-shrink_720_1280/B4DZwd5pw4GYAM-/0/1770028179333?e=2147483647&v=beta&t=V9-d-o-xyKWmlysKJ5fZGFyWmsdEcCOeAyIlmrw0A9k");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* 🖤 Dark overlay */
.stApp::before {
    content: "";
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background: rgba(0,0,0,0.7);
    z-index: -1;
}

/* 🔤 Font */
html, body, [class*="css"] {
    font-family: "Times New Roman", Times, serif !important;
}

/* ✨ Headings */
h1, h2, h3 {
    color: #00ffff;
    text-align: center;
}

/* 📄 Text */
p, label, div {
    color: white !important;
    font-size: 16px;
}

/* 📊 Table */
.stDataFrame {
    background-color: rgba(0,0,0,0.6) !important;
    border-radius: 10px;
}

/* 🔘 Buttons */
.stButton>button {
    background-color: #00ffff;
    color: black;
    border-radius: 10px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# 🏷️ Title
st.title("🔐 Intelligent Network Security System")
st.write("""
This system simulates network monitoring, detects suspicious IP behavior,
and allows users to block harmful IP addresses safely.
""")
st.image("https://c8.alamy.com/comp/3D9GKJ1/padlock-security-icon-metal-lock-symbol-privacy-protection-sign-closed-safety-element-3D9GKJ1.jpg", width=100)

# 🧠 Session State
if "blocked_ips" not in st.session_state:
    st.session_state.blocked_ips = []

if "logs" not in st.session_state:
    st.session_state.logs = []

if "ip_count" not in st.session_state:
    st.session_state.ip_count = {}

# 🧠 IP Classification
def classify_ip(ip):
    if ip.startswith("192.168") or ip.startswith("10.") or ip == "127.0.0.1":
        return "🟢 Safe (Local)"
    else:
        return "🌍 Public"

# 🚨 Status Detection
def detect_status(ip):
    if ip in st.session_state.blocked_ips:
        return "❌ Blocked"
    elif st.session_state.ip_count.get(ip, 0) > 5:
        return "⚠️ Suspicious"
    else:
        return "✅ Allowed"

# 🔐 Sidebar
st.sidebar.header("🚫 Firewall Control")

ip_input = st.sidebar.text_input("Enter IP to block").strip()

if st.sidebar.button("Block IP"):
    if ip_input:
        if ip_input.startswith("192.168") or ip_input == "127.0.0.1":
            st.sidebar.error("⚠️ Cannot block LOCAL IP!")
        else:
            if ip_input not in st.session_state.blocked_ips:
                st.session_state.blocked_ips.append(ip_input)
                st.sidebar.success(f"{ip_input} blocked!")
            else:
                st.sidebar.warning("Already blocked!")

st.sidebar.write("Blocked IPs:")
st.sidebar.write(st.session_state.blocked_ips)

# 📡 Fake Packet Data (for deployment)
def generate_data():
    ips = ["192.168.1.8", "35.237.69.59", "119.8.160.175"]

    for i in range(15):
        src = random.choice(ips)
        dst = "142.250.183.14"

        st.session_state.ip_count[src] = st.session_state.ip_count.get(src, 0) + 1

        st.session_state.logs.append({
            "Source IP": src,
            "Destination IP": dst,
            "Type": classify_ip(src),
            "Packets": st.session_state.ip_count[src],
            "Status": detect_status(src)
        })

# ▶️ Start Monitoring
if st.button("Start Monitoring"):
    st.session_state.logs = []
    st.session_state.ip_count = {}
    st.success("📡 Monitoring Started...")
    generate_data()

# 📊 Display Logs
if st.session_state.logs:
    st.subheader("📊 Network Traffic Logs")
    df = pd.DataFrame(st.session_state.logs)
    st.dataframe(df)
else:
    st.info("Click 'Start Monitoring' to simulate traffic.")

# 👩‍💻 Footer
st.markdown("---")
st.write("👩‍💻 Developed by: Khatija Begum | B.Tech 2-2 Project")