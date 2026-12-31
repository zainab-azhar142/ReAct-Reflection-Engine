import logging
import streamlit as st
from agent.react_loop import run_agent


logger = logging.getLogger(__name__)
MAX_QUERY_LENGTH = 500

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Custom ReAct & Reflection Engine",
    page_icon="🤖",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
    .main-title {
        font-size: 38px;
        font-weight: 750;
        color: #6C63FF;
        text-align: center;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: gray;
        font-size: 16px;
        margin-bottom: 25px;
    }

    .section-title {
        font-size: 22px;
        font-weight: 650;
        margin-top: 15px;
        margin-bottom: 12px;
    }

    .step-heading {
        font-size: 18px;
        font-weight: 650;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">🤖 Custom ReAct & Reflection Engine</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Reasoning • Tool Execution • Observation • Reflection • Error Recovery'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("🤖 About the Agent")

    st.write(
        "A custom Python-based ReAct agent that analyzes "
        "user queries, selects appropriate tools, executes "
        "actions and reflects on errors."
    )

    st.divider()

    st.subheader("Available Tools")

    st.write("🧮 Calculator")
    st.write("🌤️ Weather API")

    st.divider()

    st.subheader("Agent Capabilities")

    st.write("🧠 Query Reasoning")
    st.write("⚙️ Tool Selection")
    st.write("👁️ Observation")
    st.write("🔄 Reflection & Retry")
    st.write("🛑 Maximum Step Limit")

    st.info(
        "Built using pure Python without LangChain or CrewAI."
    )

# --------------------------------------------------
# USER INPUT
# --------------------------------------------------

st.subheader("💬 Ask Your Agent")

user_query = st.text_input(
    "Enter your question:",
    placeholder="Example: What is 250 + 350?"
)

run_button = st.button(
    "🚀 Run Agent",
    type="primary",
    use_container_width=False
)

# --------------------------------------------------
# EXECUTE AGENT
# --------------------------------------------------

if run_button:
    clean_query = user_query.strip()

    if not clean_query:
        st.warning("Please enter a question first.")

    elif len(clean_query) > MAX_QUERY_LENGTH:
        st.warning(
            f"Question is too long. Please enter a maximum "
            f"of {MAX_QUERY_LENGTH} characters."
        )

    else:
        with st.spinner("Agent is analyzing your query..."):
            try:
                result = run_agent(clean_query)

                st.divider()

                # RESULT STATUS
                st.subheader("📊 Execution Result")

                if result["success"]:
                    st.success("Agent completed successfully!")
                else:
                    st.error("Agent could not complete the request.")

                # FINAL ANSWER
                st.subheader("💡 Final Answer")

                st.info(result["answer"])

                # EXECUTION SUMMARY
                history = result.get("history", [])

                st.subheader("📈 Execution Summary")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Total Steps",
                        len(history)
                    )

                with col2:
                    successful_steps = sum(
                        1 for step in history if step["success"]
                    )

                    st.metric(
                        "Successful Steps",
                        successful_steps
                    )

                with col3:
                    failed_steps = sum(
                        1 for step in history if not step["success"]
                    )

                    st.metric(
                        "Failed Steps",
                        failed_steps
                    )

                # EXECUTION HISTORY
                st.divider()

                st.subheader("🔍 ReAct Execution History")

                if not history:

                    st.warning(
                        "No tool execution steps were recorded."
                    )

                for step in history:

                    step_number = step["step"]

                    with st.expander(
                        f"Step {step_number} — {step['tool'].title()}",
                        expanded=True
                    ):

                        # THOUGHT
                        st.markdown("### 🧠 Thought")

                        st.write(step["thought"])

                        # ACTION
                        st.markdown("### ⚙️ Action")

                        st.write(
                            f"**Selected Tool:** {step['tool']}"
                        )

                        st.write(
                            f"**Selected Action:** {step['action']}"
                        )

                        st.code(str(step["input"]))

                        # OBSERVATION
                        st.markdown("### 👁️ Observation")

                        if step["success"]:

                            st.success("Tool executed successfully.")

                            st.write(step["observation"])

                        else:

                            st.error("Tool execution failed.")

                            st.write(step["observation"])

                        # REFLECTION
                        if step.get("reflection"):

                            st.markdown("### 🔄 Reflection")

                            reflection = step["reflection"]

                            st.write(reflection["reason"])

                            if reflection["retry"]:

                                st.success(
                                    "Correction identified. Agent will retry."
                                )

                            else:

                                st.warning(
                                    "No automatic retry was performed."
                                )

                st.divider()

                st.caption(
                    "Execution completed by the Custom ReAct & Reflection Engine."
                )

            except Exception as e:
                logger.exception("Unexpected error while running the agent.")
                st.error("Something went wrong while running the agent. Please try again.")
