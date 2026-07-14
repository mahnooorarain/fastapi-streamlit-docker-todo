import streamlit as st
import pandas as pd
import numpy as np
import requests

API_URL = "http://fastapi:8000"

# ===== Page Config =====
st.set_page_config(
    page_title="Mahnoor's Streamlit Demo",
    page_icon="💻",
    layout="wide"
)

# ===== Custom Styling =====
st.markdown("""
    <style>
    .main {
        background-color: #f9f5ff;
    }
    h1 {
        color: #6c3483;
    }
    h2 {
        color: #884ea0;
    }
    .stButton>button {
        background-color: #a569bd;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 8px 20px;
    }
    .stButton>button:hover {
        background-color: #6c3483;
    }
    </style>
""", unsafe_allow_html=True)

# ===== Sidebar =====
st.sidebar.title("Navigation")
st.sidebar.write("Use this panel to filter and explore the app.")
theme_choice = st.sidebar.radio("Choose a mood:", ["Dark Academia", "Minimal", "Bold"])
st.sidebar.divider()
st.sidebar.info("Built with Streamlit by Mahnoor Suhail")

# ===== Title =====
st.title("💻 Interactive Streamlit Demo App")
st.write("A demo application showcasing core Streamlit components, styling, and CRUD operations connected to a FastAPI backend.")

st.divider()

# ===== Metrics Row =====
st.header("Quick Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Projects Completed", "5", "+1 this month")
col2.metric("Technologies Used", "6")
col3.metric("Internship", "CogniMind AI", "ML")

st.divider()

# ================================
# ===== TODO MANAGER (CRUD) ======
# ================================
st.header("📋 Todo Manager (Connected to FastAPI)")

# ----- READ: Show all todos -----
st.subheader("All Todos")

try:
    response = requests.get(f"{API_URL}/get-all-todos")
    todos = response.json()

    if todos:
        todo_list = []
        for todo_id, todo in todos.items():
            todo_list.append({
                "ID": todo_id,
                "Title": todo["title"],
                "Description": todo["description"],
                "Done": todo["done"]
            })
        st.dataframe(pd.DataFrame(todo_list), use_container_width=True)
    else:
        st.info("No todos found yet. Add one below!")

except requests.exceptions.ConnectionError:
    st.error("Could not connect to FastAPI server. Make sure it's running (uvicorn todo_api:app --reload).")

st.divider()

# ----- CREATE: Add new todo -----
st.subheader("➕ Add a New Todo")

col1, col2 = st.columns(2)
with col1:
    new_id = st.number_input("Todo ID", min_value=1, step=1, key="create_id")
    new_title = st.text_input("Title", key="create_title")
with col2:
    new_description = st.text_input("Description", key="create_description")
    new_done = st.checkbox("Mark as done?", key="create_done")

if st.button("Add Todo"):
    new_todo = {
        "title": new_title,
        "description": new_description,
        "done": new_done
    }
    result = requests.post(f"{API_URL}/create-todo/{int(new_id)}", json=new_todo)
    st.success("Todo added successfully!")
    st.rerun()

st.divider()

# ----- UPDATE: Edit existing todo -----
st.subheader("✏️ Update a Todo")

update_id = st.number_input("Enter Todo ID to update", min_value=1, step=1, key="update_id")
col1, col2 = st.columns(2)
with col1:
    update_title = st.text_input("New Title (leave blank to keep unchanged)", key="update_title")
with col2:
    update_description = st.text_input("New Description (leave blank to keep unchanged)", key="update_description")
update_done = st.checkbox("Mark as done?", key="update_done")

if st.button("Update Todo"):
    update_data = {}
    if update_title:
        update_data["title"] = update_title
    if update_description:
        update_data["description"] = update_description
    update_data["done"] = update_done

    result = requests.put(f"{API_URL}/update-todo/{int(update_id)}", json=update_data)

    if "Error" in result.json():
        st.error(result.json()["Error"])
    else:
        st.success("Todo updated successfully!")
        st.rerun()

st.divider()

# ----- DELETE: Remove a todo -----
st.subheader("🗑️ Delete a Todo")

delete_id = st.number_input("Enter Todo ID to delete", min_value=1, step=1, key="delete_id")

if st.button("Delete Todo"):
    result = requests.delete(f"{API_URL}/delete-todo/{int(delete_id)}")
    if "Error" in result.json():
        st.error(result.json()["Error"])
    else:
        st.success("Todo deleted successfully!")
        st.rerun()

st.divider()

# ===== Other Demo Sections =====

st.header("📊 Bar Chart Example")
project_data = pd.DataFrame({
    "Project": [
        "Internship Tracker System",
        "AI-Powered Study Planner",
        "Tour Splitter App",
        "File System Monitoring Tool"
    ],
    "Complexity Score": [8, 7, 6, 5]
})
st.bar_chart(project_data.set_index("Project"), color="#a569bd")

st.divider()

st.header("📈 Line Chart Example")
trend_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["Metric A", "Metric B", "Metric C"]
)
st.line_chart(trend_data)

st.divider()

st.header("🖼️ Image Display")
st.image(
    "https://images.unsplash.com/photo-1461749280684-dccba630e2f6",
    caption="Sample Technology Image",
    width=400
)

st.divider()

st.header("📁 File Upload")
uploaded_file = st.file_uploader("Upload a CSV file")
if uploaded_file is not None:
    uploaded_data = pd.read_csv(uploaded_file)
    st.write("Preview of uploaded data:")
    st.dataframe(uploaded_data, use_container_width=True)