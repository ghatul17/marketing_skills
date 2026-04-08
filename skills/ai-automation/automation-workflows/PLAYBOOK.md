# PLAYBOOK: AUTOMATION WORKFLOWS

## Step 1 — Map Current Process
- Document every step in the manual workflow
- Identify who does what, when, and with what tool
- Note decision points and exceptions

## Step 2 — Identify Automation Points
- Which steps are rule-based (no judgment needed)?
- Which steps connect two tools?
- Which steps are time-triggered?
- What's the ROI of automating each step?

## Step 3 — Design the Workflow
- Define trigger (event, schedule, or webhook)
- Map each automated step: action + tool + data
- Add conditional logic (if/then branches)
- Include error handling at each step

## Step 4 — Choose Platform
- Simple integrations: Zapier
- Complex multi-step: Make (Integromat)
- Developer-friendly: n8n, Pipedream
- Enterprise: HubSpot workflows, Salesforce Flow

## Step 5 — Build, Test, Launch
- Build in staging/test mode first
- Test with real data (edge cases!)
- Monitor first 50 runs manually
- Document the workflow for the team
- Set up alerts for failures
