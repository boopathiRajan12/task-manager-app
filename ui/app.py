import streamlit as st
import requests

API_URL = "http://localhost:8000"   # change after deployment

st.title("📝 Task Manager App")

menu = ["Add Task", "View Tasks","completed task"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Add Task":
    st.subheader("Create a new task")
    
    title = st.text_input("Task Title")
    desc = st.text_area("Task Description")

    if st.button("Add Task"):
        response = requests.post(f"{API_URL}/tasks", json={
            "title": title,
            "description": desc,
            "status": "pending"
        })
        st.success("Task added successfully!")

elif choice == "View Tasks":
    st.subheader("All Tasks")
    tasks = requests.get(f"{API_URL}/tasks").json()

    for t in tasks:
        st.write(f"### {t['title']}")
        st.write(t["description"])
        st.write(f"Status: **{t['status']}**")

        col1, col2 = st.columns(2)

        with col1:
            new_status = st.selectbox(
                "Update Status",
                ["pending", "completed"],
                key=f"status_{t['id']}"
            )

            if st.button("Update", key=f"update_{t['id']}"):
                requests.put(f"{API_URL}/tasks/{t['id']}", json={
                    "title": t['title'],
                    "description": t['description'],
                    "status": new_status
                })
                st.success("Updated successfully!")

        with col2:
            if st.button("Delete", key=f"delete_{t['id']}"):
                requests.delete(f"{API_URL}/tasks/{t['id']}")
                st.error("Deleted!")
