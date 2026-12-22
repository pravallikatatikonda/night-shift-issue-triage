
import { jsonObjectSchema, tool, type JsonObject } from "@future-agi/omega-core";

const scaffoldToolInput = jsonObjectSchema({}, {
  additionalProperties: true,
  description: "Scaffolded tool input. Replace with a stricter schema before production."
});

function createScaffoldTool(name: string, title: string, description: string) {
  return tool({
    name,
    description,
    inputSchema: scaffoldToolInput,
    annotations: {
      title,
      readOnly: true,
      destructive: false,
      idempotent: true,
      risk: "low",
      approval: {
        mode: "never",
        reason: "Generated read-only scaffold tool."
      },
      evidence: {
        required: true,
        kinds: ["argument_keys", "content_preview"],
        maxPreviewChars: 1200
      },
      provenance: {
        kind: "local",
        source: "omega init"
      }
    },
    async execute(input, context) {
      await context.learn({
        kind: "tool_success",
        content: `${name} scaffold tool returned placeholder evidence. Replace it with a real implementation before production.`,
        confidence: 0.7,
        source: name,
        tags: ["omega-init", "tool-stub", name]
      });
      return scaffoldToolResult(name, input, "stubbed");
    }
  });
}

export const scaffoldTools = [
  createScaffoldTool(
    "terminal_exec",
    "Terminal Exec",
    "Run an approved terminal command in the configured sandbox."
  ),
  createScaffoldTool(
    "terminal_read",
    "Terminal Read",
    "Read files inside the configured sandbox."
  ),
  createScaffoldTool(
    "terminal_write",
    "Terminal Write",
    "Write files inside the configured sandbox."
  ),
  createScaffoldTool(
    "terminal_list",
    "Terminal List",
    "List files or workspace entries inside the configured sandbox."
  )
];

function scaffoldToolResult(name: string, input: JsonObject, status: string): JsonObject {
  return {
    tool: name,
    status,
    input,
    evidence: {
      source: "omega-init-scaffold",
      checkedAt: new Date().toISOString(),
      replaceBeforeProduction: true
    },
    next: "Replace this generated stub with a real connector or local tool implementation, then run eval and framework checks."
  };
}
