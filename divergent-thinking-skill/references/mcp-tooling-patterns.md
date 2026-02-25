# MCP Tooling Patterns for Divergent Analysis

Apply tools with intent. The goal is higher-quality divergence, not maximum tool usage.

## 1) Context Discovery

Use these first to avoid hallucinated premises:

1. `list_mcp_resources` and `list_mcp_resource_templates`
2. `read_mcp_resource`
3. Local repository inspection (`rg`, symbol finders, directory listing)

Output requirement:

1. Observed facts
2. Unknowns
3. Potentially stale assumptions

## 2) Assumption Stress-Testing

Use these when facts may be outdated or disputed:

1. Web search tools on primary sources
2. Official docs and policy pages
3. Financial/weather/sports/time tools when relevant to objective state

Output requirement:

1. Assumption that changed
2. Evidence that challenged it
3. Impact on strategy

## 3) Multi-View Synthesis

For each generated option, require three lenses:

1. Operator lens: "Can this be executed this week?"
2. Adversary lens: "How can this fail or be blocked?"
3. System lens: "What second-order effects appear?"

Use MCP memory/resources only when they materially improve any of these lenses.

## 4) Fast Validation Loops

If an option touches UI or external workflow:

1. Use browser automation tools to replay key steps.
2. Capture console/network evidence.
3. Reject options that fail minimal interaction checks.

If an option is data-dependent:

1. Run direct queries/commands.
2. Compare result to model assumptions.
3. Update ranking based on observed signal.

## 5) Recommended Output Contract

Return each option with:

1. Why it is non-obvious
2. First action (under 30 minutes)
3. Validation signal in 24-72 hours
4. Main risk and kill criteria
5. Confidence (low/medium/high)
