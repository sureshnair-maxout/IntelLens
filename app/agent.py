from app.models import DecisionContext, Evidence

from app.report import generate_report

from app.llm import summarize

from app.anakin import run_wire_action

from app.anakin import run_agentic_search


class DecisionAgent:

    def analyze(self, entity_a, entity_b):

        context = DecisionContext(
            entity_a=entity_a,
            entity_b=entity_b
        )

        # ---------- Amazon Wire ----------
        wire = run_wire_action(
            "act_amzn_in_search_results_ssr",
            {
                "search_query": entity_a
            }
        )

        context.evidence.append(
            Evidence(
                source="Amazon",
                data=wire["data"]      # or wire["data"]["data"] if you prefer
            )
        )

        # ---------- Agentic Search ----------
        prompt = f"""
        Compare {entity_a} and {entity_b}.

        Compare:
        - Pricing
        - Strengths
        - Weaknesses
        - Recommendation

        Return a structured comparison.
        """

        agentic = run_agentic_search(prompt)

        context.evidence.append(
            Evidence(
                source="Agentic Search",
                data=agentic["generatedJson"]
            )
        )

        # ---------- Report ----------
        context.report = generate_report(context)

        context.report["summary"] = "Generated from Anakin Agentic Search"

        return context

    def collect_wire(self, context):

        wire = run_wire_action(

            "act_amzn_in_search_results_ssr",

            {

                "search_query": context.entity_a

            }

        )

        context.evidence.append(

            Evidence(

                source="Amazon Search",

                data=wire

            )

        )