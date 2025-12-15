import streamlit as st

FILE_NAME = "tasks.txt"

def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return file.readlines()
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        file.writelines(tasks)

st.set_page_config(
    page_title="To-Do List App",
    page_icon="📝",
    layout="centered"
)
st.markdown(
    """
    <style>
    .task-card {
        background-color: #f9fafb;
        padding: 12px;
        border-radius: 10px;
        margin-bottom: 10px;
        border: 1px solid #e5e7eb;
    }
    .completed {
        color: #16a34a;
        font-weight: 600;
    }
    .pending {
        color: #dc2626;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True
)


st.title("📝 To-Do List Application")

tasks = load_tasks()

# Add Task
new_task = st.text_input("Add a new task")

if st.button("Add Task"):
    if new_task.strip():
        tasks.append(f"{new_task.strip()} | Pending\n")
        save_tasks(tasks)
        st.success("Task added successfully!")
    else:
        st.warning("Task cannot be empty")

st.divider()

# Show Tasks
st.subheader("Your Tasks")

if not tasks:
    st.info("No tasks available")
else:
    for i, task in enumerate(tasks):
        task_name, status = task.strip().split(" | ")

        status_class = "completed" if status == "Completed" else "pending"

        st.markdown(
            f"""
            <div class="task-card">
                <b>{i+1}. {task_name}</b>
                <span class="{status_class}" style="float:right;">
                    {status}
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        if col1.button("✔ Mark Done", key=f"done_{i}"):
            tasks[i] = f"{task_name} | Completed\n"
            save_tasks(tasks)
            st.rerun()

        if col2.button("🗑 Delete", key=f"delete_{i}"):
            tasks.pop(i)
            save_tasks(tasks)
            st.rerun()


