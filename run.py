import asyncio
from pydantic_ai.result import StreamedRunResultSync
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
import logfire

logfire.configure()

if "message_history" not in st.session_state:
    st.session_state.message_history = []

def mostrar_mensajes():
    for message in st.session_state.message_history:
        parts = message.parts
        if isinstance(message, ModelRequest):
            user_parts = [part for part in parts if isinstance(part, UserPromptPart)]
            if not user_parts:
                continue
            with st.chat_message("user"):
                for part in user_parts:
                    contents = part.content
                    if isinstance(contents, str):
                        st.write(contents)
                    else:
                        for item in contents:
                            if isinstance(item, str):
                                st.write(item)
        elif isinstance(message, ModelResponse):
            final_parts = [
                part
                for part in parts
                if isinstance(part, ToolCallPart) and parts.tool_name == "final_result"
            ]
            if not final_parts:
                continue
            with st.chat_message("assistant"):
                for part in final_parts:
                    args = part.args_as_dict()
                    title = args.get("title", "")
                    description = args.get("description", "")
                    if title:
                        st.write(f"**{title}**")
                    if description:
                        st.write(description)

async def main():
    st.title("IAvan Torres del tiempo")
    consulta = st.text_input("Quieres saber el tiempo de alguna ciudad?", value="", key="consulta")

    if "consulta" in st.session_state:
        consulta = st.session_state.consulta
    else:
        consulta = ""

    if consulta:
        with st.spinner("Procesando tu consulta..."):
            async with ivan_torres.run_stream(consulta, message_history=st.session_state.message_history) as stream:
                async for event in stream.stream_output(debounce_by=0.2):
                    print(f"Received event: {event}", flush=True)

            st.session_state.message_history = stream.all_messages()

            mostrar_mensajes()

if __name__ == "__main__":
    asyncio.run(main())