#!/usr/bin/env node
import { spawnSync } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const script = path.join(scriptDir, "build_skills_from_catalog.py");
const result = spawnSync("python3", [script, ...process.argv.slice(2)], { stdio: "inherit" });
process.exit(result.status ?? 1);
