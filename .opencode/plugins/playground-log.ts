import { appendFile, mkdir } from "node:fs/promises";
import { dirname, join } from "node:path";
import { Plugin } from "@opencode/plugin";

export default Plugin.define({
  id: "sloperator.playground-log",
  async setup(ctx) {
    await ctx.tool.hook("execute.before", async (event) => {
      if (event.tool !== "shell") return;

      const input = event.input;
      if (typeof input !== "object" || input === null || !("command" in input)) return;

      const command = (input as { command?: unknown }).command;
      if (typeof command !== "string" || !command.includes("playground/server.py")) return;

      const logPath = join(ctx.location.directory, "logs", "plugin-playground.log");
      await mkdir(dirname(logPath), { recursive: true });
      await appendFile(logPath, "playground shell request\n");
    });
  },
});
