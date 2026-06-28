from anakin import run_wire_action

result = run_wire_action(
    "act_amzn_in_search_results_ssr",
    {
        "search_query": "iPhone 16"
    }
)

print(result)