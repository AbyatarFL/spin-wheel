import streamlit as st
import pandas as pd
import random
import time
import plotly.graph_objects as go

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(page_title="🎯 DSPK - Door Prize Session", layout="wide")
st.title("🎭🎡Gathering DSPK 2025 - Door Prize Session")

# ===============================
# SESSION INITIALIZATION
# ===============================
for key in ["wheel1", "wheel2", "selected1", "selected2", "wheel1_loaded", "wheel2_loaded"]:
    if key not in st.session_state:
        if "selected" in key:
            st.session_state[key] = None
        elif "_loaded" in key:
            st.session_state[key] = False
        else:
            st.session_state[key] = pd.DataFrame(columns=["Name", "Info"])

# ===============================
# HELPER FUNCTIONS
# ===============================
def read_excel(uploaded_file):
    df = pd.read_excel(uploaded_file)
    df = df.fillna("")
    if len(df.columns) == 1:
        df.columns = ["Name"]
        df["Info"] = ""
    else:
        df = df.iloc[:, :2]
        df.columns = ["Name", "Info"]
    df["Name"] = df["Name"].astype(str).str.strip()
    df = df[df["Name"] != ""]
    return df

def remove_from_both(names):
    for wheel_key in ["wheel1", "wheel2"]:
        df = st.session_state[wheel_key]
        if isinstance(df, pd.DataFrame):
            st.session_state[wheel_key] = df[~df["Name"].isin(names)]

def spin_animation(names, spins=25, flicker_speed=0.07):
    container = st.empty()
    for _ in range(spins):
        choice = random.choice(names)
        container.markdown(
            f"""
            <div style="text-align:center; font-size:28px; color:white;
                        background-color:rgba(0,255,0,0.15);
                        padding:10px; border-radius:8px;">
                🎡 Spinning... <b>{choice}</b>
            </div>
            """, unsafe_allow_html=True,
        )
        time.sleep(flicker_speed)
    container.empty()
    return choice

def is_empty(x):
    if x is None:
        return True
    if isinstance(x, pd.DataFrame):
        return x.empty
    if isinstance(x, list):
        return len(x) == 0
    return False

def render_wheel(df, title=""):
    if df is not None and not df.empty:
        fig = go.Figure(data=[go.Pie(labels=df["Name"], textinfo="none", hole=0.3)])
        fig.update_layout(
            width=450, height=450,
            margin=dict(l=20, r=20, t=40, b=20),
            showlegend=True,
            legend=dict(
                orientation="v",
                yanchor="top",
                y=1,
                xanchor="right",
                x=1.5,
                font=dict(size=12),
            ),
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info(f"🎡 {title} is empty!")

# ===============================
# UPLOAD FILES
# ===============================
st.markdown("### 📂 Upload Excel Files to Start")
col1, col2 = st.columns(2)

with col1:
    file1 = st.file_uploader("📘 Upload Excel for Wheel 1", type=["xlsx"])
    if file1 and not st.session_state.wheel1_loaded:
        st.session_state.wheel1 = read_excel(file1)
        st.session_state.wheel1_loaded = True

with col2:
    file2 = st.file_uploader("📗 Upload Excel for Wheel 2", type=["xlsx"])
    if file2 and not st.session_state.wheel2_loaded:
        st.session_state.wheel2 = read_excel(file2)
        st.session_state.wheel2_loaded = True

if is_empty(st.session_state.wheel1) and is_empty(st.session_state.wheel2):
    st.info("👆 Please upload both Excel files to start.")
    st.stop()

# ===============================
# WHEEL 1 SECTION
# ===============================
st.markdown("---")
st.header("🎯 Door Prize")

colA, colB = st.columns([1, 1.2])

with colA:
    df1 = st.session_state.wheel1
    remaining1 = 0 if df1 is None else len(df1)
    st.write(f"Remaining participants: {remaining1}")

    num_select1 = st.number_input(
        "How many names to select?",
        min_value=1, max_value=max(1, remaining1), value=1, key="num_select1"
    )

    if st.button("Spin Wheel 1 🎡", key="spin1"):
        if df1 is not None and not df1.empty:
            selected_rows = []
            available_names = df1["Name"].tolist()

            for _ in range(num_select1):
                if not available_names:
                    break

                final_choice = spin_animation(available_names)
                chosen_row = df1[df1["Name"] == final_choice].iloc[0]
                selected_rows.append(chosen_row)
                available_names.remove(final_choice)

                st.balloons()

                st.markdown(
                    f"""
                    <div style="background-color:rgba(0,255,0,0.12);
                                padding:10px 15px;
                                border-radius:10px;
                                margin-top:10px;
                                color:white;
                                font-size:20px;
                                animation:fadeIn 1s ease-in-out;">
                        ✅🎉 Selected: <b>{final_choice}</b>
                    </div>
                    <style>
                    @keyframes fadeIn {{
                        from {{opacity:0; transform:translateY(10px);}}
                        to {{opacity:1; transform:translateY(0);}}
                    }}
                    </style>
                    """, unsafe_allow_html=True
                )

                time.sleep(1.5)

            choices = pd.DataFrame(selected_rows)
            st.session_state.selected1 = choices

            # REMOVE FROM BOTH WHEELS ✔
            remove_from_both(choices["Name"].tolist())
        else:
            st.warning("Wheel 1 has no more participants!")

    if st.session_state.selected1 is not None and not st.session_state.selected1.empty:
        names_list = "".join([f"<li><b>{x['Name']}</b></li>" for _, x in st.session_state.selected1.iterrows()])
        st.markdown(
            f"""
            <div style="background-color:rgba(0,255,0,0.08);
                        padding:10px 15px;
                        border-radius:8px;
                        color:white;">
                <b>Last Selected (Wheel 1):</b>
                <ul style="margin-top:6px;">{names_list}</ul>
            </div>
            """, unsafe_allow_html=True
        )

with colB:
    render_wheel(st.session_state.wheel1, "Wheel 1")

# ===============================
# WHEEL 2 SECTION
# ===============================
st.markdown("---")
st.header("🎯💰 Grand Prize")

colC, colD = st.columns([1, 1.2])

with colC:
    df2 = st.session_state.wheel2
    remaining2 = 0 if df2 is None else len(df2)
    st.write(f"Remaining participants: {remaining2}")

    num_select2 = st.number_input(
        "How many names to select?",
        min_value=1, max_value=max(1, remaining2), value=1, key="num_select2"
    )

    if st.button("Spin Wheel 2 🎡", key="spin2"):
        if df2 is not None and not df2.empty:
            selected_rows = []
            available_names = df2["Name"].tolist()

            for _ in range(num_select2):
                if not available_names:
                    break

                final_choice = spin_animation(available_names)
                chosen_row = df2[df2["Name"] == final_choice].iloc[0]
                selected_rows.append(chosen_row)
                available_names.remove(final_choice)

                st.balloons()

                st.markdown(
                    f"""
                    <div style="background-color:rgba(0,255,0,0.12);
                                padding:10px 15px;
                                border-radius:10px;
                                margin-top:10px;
                                color:white;
                                font-size:20px;
                                animation:fadeIn 1s ease-in-out;">
                        💰🎉 Selected: <b>{final_choice}</b>
                    </div>
                    <style>
                    @keyframes fadeIn {{
                        from {{opacity:0; transform:translateY(10px);}}
                        to {{opacity:1; transform:translateY(0);}}
                    }}
                    </style>
                    """, unsafe_allow_html=True
                )

                time.sleep(1.5)

            choices = pd.DataFrame(selected_rows)
            st.session_state.selected2 = choices

            # REMOVE FROM BOTH WHEELS ✔
            remove_from_both(choices["Name"].tolist())
        else:
            st.warning("Wheel 2 has no more participants!")

    if st.session_state.selected2 is not None and not st.session_state.selected2.empty:
        names_list2 = "".join([f"<li><b>{x['Name']}</b></li>" for _, x in st.session_state.selected2.iterrows()])
        st.markdown(
            f"""
            <div style="background-color:rgba(255,215,0,0.08);
                        padding:10px 15px;
                        border-radius:8px;
                        color:white;">
                <b>Last Selected (Wheel 2):</b>
                <ul style="margin-top:6px;">{names_list2}</ul>
            </div>
            """,
            unsafe_allow_html=True
        )

with colD:
    render_wheel(st.session_state.wheel2, "Wheel 2")

# ===============================
# RESET / END
# ===============================
st.markdown("---")
if is_empty(st.session_state.wheel1) and is_empty(st.session_state.wheel2):
    st.success("🎉 All participants from both wheels have been selected!")
    if st.button("🔄 Reset Everything"):
        for key in ["wheel1", "wheel2", "selected1", "selected2", "wheel1_loaded", "wheel2_loaded"]:
            st.session_state.pop(key, None)
        st.rerun()
else:
    if st.button("🔄 Reset Everything"):
        for key in ["wheel1", "wheel2", "selected1", "selected2", "wheel1_loaded", "wheel2_loaded"]:
            st.session_state.pop(key, None)
        st.rerun()
