import streamlit as st
from rest.service import Chat, client
import httpx

temperature_mapping = {"Accurate": 0, "Balanced": 0.7, "Creative": 1}


st.set_page_config(page_title="JuniaGPT", page_icon="🚀")

st.title("JuniaGPT")


temperature_choice = st.sidebar.radio(
    label="Model Behavior",
    options=temperature_mapping.keys(),
    index=1,
)

temperature = temperature_mapping.get(temperature_choice)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What is your question ?", key="user_prompt"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        chat = Chat(
            model="phi3", temperature=temperature, messages=st.session_state.messages
        )

        response = client.post(chat=chat)

        if response.status_code == httpx.codes.OK:
            message = response.json()["message"]["content"]
            st.markdown(message)

            st.session_state.messages.append(
                {"role": "assistant", "content": message},
            )
        else:
            st.write("It seems that something broke !")
            st.write(response.status_code)
