
import {
  createOllamaChatProvider,
  OmegaRuntime,
  ProviderRegistry,
  SkillRegistry,
  ToolRegistry,
  AgentWorkflowRunner,
  parseAgentWorkflow,
  type AgentSpec
} from "@future-agi/omega-core";

import agentJson from "./omega.agent.json" with { type: "json" };
import workflowJson from "./omega.workflow.json" with { type: "json" };
import { scaffoldTools } from "./tools.js";
import { scaffoldSkills } from "./skills.js";

const agent = agentJson as AgentSpec;

const providers = new ProviderRegistry().register(
  createOllamaChatProvider({
    id: "ollama:qwen2.5:3b",
    model: "qwen2.5:3b",
    baseUrl: "http://localhost:11434",
    numCtx: 4096,
    keepAlive: "10m"
  })
);

const tools = new ToolRegistry();
for (const tool of scaffoldTools) {
  tools.register(tool);
}

const skills = new SkillRegistry();
for (const skill of scaffoldSkills) {
  skills.register(skill);
}

const runtime = new OmegaRuntime({ providers, tools, skills });

const workflow = parseAgentWorkflow(workflowJson);

const runner = new AgentWorkflowRunner({
  runtime,
  agents: [agent],
  breakpoints: { before: ["duplicate-agent"] }
});

const runInput = {
  input: "Title: Login button is not working. Description: Users cannot click the login button.",
  sessionId: "triage-session",
  userId: "local-user",
  workspaceId: "local-workspace"
};

console.log("Starting workflow with recovery checkpoint...");

const paused = await runner.run(workflow, runInput);

console.log("Paused status:", paused.status);
console.log(
  "Completed nodes:",
  paused.checkpoints.at(-1)?.completedNodeIds
);

if (paused.status === "waiting") {
  const checkpoint = paused.checkpoints.at(-1);

  if (!checkpoint) {
    throw new Error("Recovery checkpoint was not found.");
  }

  console.log("Resuming workflow from saved checkpoint...");

  const resumed = await runner.resume(workflow, runInput, {
    checkpoint,
    previousSteps: paused.steps,
    previousCheckpoints: paused.checkpoints,
    runId: paused.id
  });

  console.log("Recovery status:", resumed.status);
  console.log("Recovery result:", resumed.output);
} else {
  console.log("Workflow did not pause. Recovery test needs investigation.");
}
