import streamlit as st

from app.agent import DecisionAgent

st.set_page_config(
    page_title="IntelLens",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 IntelLens")
st.caption(
"""
AI Decision Intelligence Platform

Powered by Anakin Wire + Agentic Search
"""
)
#st.subheader("AI Decision Intelligence Platform")

#st.markdown(
#"""
#Compare products, companies and technologies using
#live intelligence collected from multiple sources.
#"""
#)

entity_a = st.text_input(
    "Company / Product A",
    placeholder="iPhone 16"
)

entity_b = st.text_input(
    "Company / Product B",
    placeholder="Samsung Galaxy S25"
)

if st.button("Analyze", type="primary"):

    if not entity_a:

        st.warning("Please enter Product A")

    else:

        with st.spinner("Decision Agent is collecting evidence..."):

            agent = DecisionAgent()

            context = agent.analyze(
                entity_a,
                entity_b
            )

        st.success("Analysis Complete")

        agentic = None
        amazon = None

        for evidence in context.evidence:

            if evidence.source == "Agentic Search":
                agentic = evidence.data

            if evidence.source == "Amazon":
                amazon = evidence.data


        if agentic:

            st.header("📋 Executive Summary")

            st.info(agentic["summary"])


            st.header("🏆 Comparison")

#            st.json(agentic["structured_data"])
            comparison = agentic["structured_data"]

            for device, info in comparison.items():

                st.subheader(device)


                for key, value in info.items():

                    if isinstance(value, dict):
                        st.write(f"### {key.title()}")
                        st.json(value)

                    elif isinstance(value, list):
                        st.write(f"### {key.title()}")
                        st.write(value)

                    else:
                        st.write(f"### {key.title()}")
                        st.write(value)

        st.header("🛒 Amazon Results")

        if amazon:

            items = amazon["data"]["items"][:5]

            for item in items:

                with st.expander(item["title"]):

                    st.write("Price:", item.get("price"))

                    st.write("Rating:", item.get("rating"))

                    st.write(item["url"])