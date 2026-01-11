import streamlit as st

st.title("📝 Todo Web Application")

# Initialize todos
if "todos" not in st.session_state:
    st.session_state.todos = []

# Add new task
task = st.text_input("Add a new task:")
if st.button("Add Task"):
    if task.strip() != "":
        st.session_state.todos.append({"task": task, "done": False})
        st.success(f"Task '{task}' added!")
    else:
        st.warning("Please enter a task.")

# Display tasks with checkbox and delete button
st.subheader("Your Tasks:")
for i, todo in enumerate(st.session_state.todos.copy()):
    col1, col2 = st.columns([4,1])
    
    # Checkbox to mark done
    done = col1.checkbox(todo["task"], value=todo["done"], key=i)
    st.session_state.todos[i]["done"] = done

    # Delete button
    if col2.button("❌", key=f"del{i}"):
        st.session_state.todos.pop(i)
        st.experimental_rerun()  # Rerun safely to update list
        st.success(f"Task '{todo['task']}' deleted!")