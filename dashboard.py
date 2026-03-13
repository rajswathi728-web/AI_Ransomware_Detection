# dashboard.py
import streamlit as st
import os
import sqlite3
import pandas as pd
import random
import shutil
import csv
from datetime import datetime
import networkx as nx
import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Hospital Cyber Defense", layout="wide")

# -----------------------------
# BEAUTIFUL STYLE
# -----------------------------
st.markdown("""
<style>
.stApp{
    background-color:#f4f6fb;
    color:black;
}

/* MAIN TITLE */
.title{
    text-align:center;
    font-size:45px;
    color:#1f4e79;
    font-weight:bold;
}

/* SECTION HEADINGS */
.section{
    padding:10px;
    border-radius:10px;
    margin-top:25px;
    font-size:24px;
    font-weight:bold;
    color:white;
}

.file{background:#007bff;}
.honeypot{background:#28a745;}
.database{background:#ffc107;color:black;}
.attack{background:#dc3545;}
.network{background:#6f42c1;}
.timeline{background:#17a2b8;}
.backup{background:#20c997;}
.recovery{background:#fd7e14;}
.ai{background:#e83e8c;}

.stButton>button{
    background:#1f4e79;
    color:white;
    border-radius:8px;
}
.stButton>button:hover{
    background:#007bff;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.markdown("<div class='title'>🛡 AI Powered Hospital Ransomware Defense Dashboard</div>", unsafe_allow_html=True)
st.image("https://cdn-icons-png.flaticon.com/512/3063/3063820.png", width=120)

# -----------------------------
# FOLDERS
# -----------------------------
TEST_FOLDER="test_folder"
HONEYPOT_FOLDER="honeypot"
BACKUP_FOLDER="backup_folder"
DB_BACKUP = os.path.join(BACKUP_FOLDER, "hospital_backup.db")

os.makedirs(TEST_FOLDER, exist_ok=True)
os.makedirs(HONEYPOT_FOLDER, exist_ok=True)
os.makedirs(BACKUP_FOLDER, exist_ok=True)

# -----------------------------
# DATABASE INIT
# -----------------------------
DB_PATH="hospital.db"

def init_db():
    conn=sqlite3.connect(DB_PATH)
    c=conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS patients(
            id INTEGER PRIMARY KEY,
            name TEXT,
            diagnosis TEXT,
            device TEXT,
            record_modified_at TEXT
        )
    """)
    c.execute("SELECT COUNT(*) FROM patients")
    count=c.fetchone()[0]
    if count==0:
        devices=["PC1","PC2","PC3","Lab_PC","Radiology_PC"]
        for i in range(1,21):
            c.execute(
                "INSERT INTO patients VALUES(?,?,?,?,?)",
                (i,f"Patient{i}","Flu",
                 random.choice(devices),
                 datetime.now().strftime("%Y-%m-%d %H:%M"))
            )
    conn.commit()
    conn.close()

init_db()

# -----------------------------
# ATTACK LOG
# -----------------------------
ATTACK_LOG="attack_log.csv"
if not os.path.exists(ATTACK_LOG):
    with open(ATTACK_LOG,"w",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["Time","Patient","Device","Attack"])

# -----------------------------
# SECURITY OVERVIEW
# -----------------------------
st.subheader("📊 Security Overview")
timeline=pd.read_csv(ATTACK_LOG)
col1,col2,col3,col4=st.columns(4)
col1.metric("Patients",20)
col2.metric("Devices",6)
col3.metric("Attacks Detected",len(timeline))
col4.metric("System Status","Secure")

# -----------------------------
# FILE MONITOR
# -----------------------------
st.markdown("<div class='section file'>📂 File Monitoring</div>", unsafe_allow_html=True)
if st.button("Check Folder"):
    files=os.listdir(TEST_FOLDER)
    st.write(files)
    suspicious=[f for f in files if f.endswith(".exe")]
    if suspicious:
        st.error("⚠ Suspicious file detected")
    else:
        st.success("Folder safe")

# -----------------------------
# HONEYPOT
# -----------------------------
st.markdown("<div class='section honeypot'>🎯 Honeypot Monitoring</div>", unsafe_allow_html=True)
if st.button("Check Honeypot"):
    files=os.listdir(HONEYPOT_FOLDER)
    suspicious=[f for f in files if f.endswith(".exe")]
    if suspicious:
        st.error("⚠ Honeypot triggered")
    else:
        st.success("Honeypot safe")

# -----------------------------
# DATABASE
# -----------------------------
st.markdown("<div class='section database'>🏥 Hospital Database</div>", unsafe_allow_html=True)
conn=sqlite3.connect(DB_PATH)
df=pd.read_sql_query("SELECT * FROM patients",conn)
conn.close()
st.dataframe(df)

# -----------------------------
# ATTACK SIMULATION
# -----------------------------
st.markdown("<div class='section attack'>💀 Simulate Ransomware Attack</div>", unsafe_allow_html=True)
if st.button("Launch Attack"):
    conn=sqlite3.connect(DB_PATH)
    c=conn.cursor()
    patient=random.randint(1,20)
    c.execute("""
        UPDATE patients
        SET diagnosis='Malware Infection',record_modified_at=?
        WHERE id=?
    """,(datetime.now().strftime("%Y-%m-%d %H:%M"),patient))
    conn.commit()
    c.execute("SELECT device FROM patients WHERE id=?",(patient,))
    device=c.fetchone()[0]
    conn.close()
    with open(ATTACK_LOG,"a",newline="") as f:
        writer=csv.writer(f)
        writer.writerow([datetime.now(),patient,device,"Malware"])
    st.warning(f"⚠ Patient {patient} infected!")

# -----------------------------
# DATABASE BACKUP
# -----------------------------
st.markdown("<div class='section backup'>💾 Backup System</div>", unsafe_allow_html=True)
if st.button("Backup Files & DB"):
    # Backup files
    for file in os.listdir(TEST_FOLDER):
        src=os.path.join(TEST_FOLDER,file)
        dst=os.path.join(BACKUP_FOLDER,file)
        if os.path.isfile(src):
            shutil.copy2(src,dst)
    # Backup database
    shutil.copy2(DB_PATH, DB_BACKUP)
    st.success("✅ Files and Database backup completed")

# -----------------------------
# RECOVERY
# -----------------------------
st.markdown("<div class='section recovery'>♻ Recovery System</div>", unsafe_allow_html=True)
if st.button("Recover Files & DB"):
    # Recover files
    recovered=[]
    for file in os.listdir(BACKUP_FOLDER):
        src=os.path.join(BACKUP_FOLDER,file)
        dst=os.path.join(TEST_FOLDER,file)
        if os.path.isfile(src):
            shutil.copy2(src,dst)
            recovered.append(file)
    if recovered:
        st.write("Recovered files:", recovered)
    # Recover database
    if os.path.exists(DB_BACKUP):
        shutil.copy2(DB_BACKUP, DB_PATH)
        st.success("✅ Database restored from backup!")

# -----------------------------
# NETWORK MAP
# -----------------------------
st.markdown("<div class='section network'>🌐 Hospital Network Map</div>", unsafe_allow_html=True)
devices=["Server","PC1","PC2","PC3","Lab_PC","Radiology_PC"]
G=nx.Graph()
G.add_edges_from([("Server","PC1"),("Server","PC2"),("Server","PC3"),("Server","Lab_PC"),("Server","Radiology_PC")])
conn=sqlite3.connect(DB_PATH)
df=pd.read_sql_query("SELECT * FROM patients",conn)
conn.close()
infected=df[df["diagnosis"]=="Malware Infection"]["device"].unique()
colors=["red" if d in infected else "green" for d in devices]
plt.figure(figsize=(6,4))
nx.draw(G,with_labels=True,node_color=colors,node_size=2500)
st.pyplot(plt)

# -----------------------------
# ATTACK TIMELINE
# -----------------------------
st.markdown("<div class='section timeline'>📊 Attack Timeline</div>", unsafe_allow_html=True)
timeline=pd.read_csv(ATTACK_LOG)
st.line_chart(range(len(timeline)))
st.dataframe(timeline)

# -----------------------------
# AI GRAPH
# -----------------------------
st.markdown("<div class='section ai'>🤖 AI Anomaly Detection</div>", unsafe_allow_html=True)
data=[random.randint(1,10) for i in range(30)]
st.area_chart(data)