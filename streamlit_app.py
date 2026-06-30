import streamlit as st
import pandas as pd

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

#            st.json(agentic["structured_data"])comparison = agentic["structured_data"]
            comparison = agentic["structured_data"]
            # ---------- Normalize ----------
            if isinstance(comparison, dict):

                # New schema
                if "comparison" in comparison:
                    comparison = comparison["comparison"]

                    left_name = comparison["models"][0]
                    right_name = comparison["models"][1]

                    left_key = left_name.replace(" ", "_")
                    right_key = right_name.replace(" ", "_")

                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader(left_name)
                        st.write("### Pricing")
                        st.write(comparison["pricing"].get(left_key))

                        st.write("### Strengths")
                        for s in comparison["strengths"].get(left_key, []):
                            st.write("•", s)

                        st.write("### Weaknesses")
                        for w in comparison["weaknesses"].get(left_key, []):
                            st.write("•", w)

                    with col2:
                        st.subheader(right_name)
                        st.write("### Pricing")
                        st.write(comparison["pricing"].get(right_key))

                        st.write("### Strengths")
                        for s in comparison["strengths"].get(right_key, []):
                            st.write("•", s)

                        st.write("### Weaknesses")
                        for w in comparison["weaknesses"].get(right_key, []):
                            st.write("•", w)

                    st.success(comparison["recommendation"])

                # Old schema (product names as keys)
                else:

                    devices = list(comparison.values())

                    left = devices[0]
                    right = devices[1]

                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader(left["name"])

                        for k, v in left.items():
                            if k == "name":
                                continue
                            st.write(f"### {k}")
                            st.write(v)

                    with col2:
                        st.subheader(right["name"])

                        for k, v in right.items():
                            if k == "name":
                                continue
                            st.write(f"### {k}")
                            st.write(v)
        st.header("🛒 Amazon Results")

        if amazon:

            items = amazon["data"]["items"][:5]

            for item in items:

                with st.expander(item["title"]):

                    st.write("Price:", item.get("price"))

                    st.write("Rating:", item.get("rating"))

                    st.write(item["url"])