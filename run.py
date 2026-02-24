import streamlit as st
from dotenv import load_dotenv
load_dotenv()
from src.agent import ivan_torres, IvanTorresOutput
from pydantic_ai.messages import (
    ModelMessage,
    ModelRequest,
    ModelResponse,
    UserPromptPart,
    TextPart,
    ToolCallPart,
    ToolReturnPart,
    FinalResultEvent
)
from pydantic_ai.agent import AgentRunResult

if "message_history" not in st.session_state:
    st.session_state.message_history = []

def mostrar_mensajes():
    for message in st.session_state.message_history:
        parts = message.parts
        if isinstance(message, ModelRequest):
            with st.chat_message("user"):
                for part in parts:
                    if isinstance(part, UserPromptPart):
                        st.write(part.content)

        elif isinstance(message, ModelResponse):
            with st.chat_message("assistant"):
                for part in parts:
                    if part.tool_name == "final_result":
                        st.write(part.args['title'])
                        st.write(part.args['description'])

def main():
    st.title("IAvan Torres del tiempo")
    consulta = st.text_input("Quieres saber el tiempo de alguna ciudad?", value="", key="consulta")

    if "consulta" in st.session_state:
        consulta = st.session_state.consulta
    else:
        consulta = ""

    if consulta:
        with st.spinner("Procesando tu consulta..."):
            respuesta: AgentRunResult[IvanTorresOutput] = ivan_torres.run_sync(
                consulta,
                message_history=st.session_state.message_history
            )
            st.session_state.message_history = respuesta.all_messages()

            mostrar_mensajes()

if __name__ == "__main__":
    main()