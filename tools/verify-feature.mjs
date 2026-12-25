// Standalone caller-side runner. Distributed unchanged to project scripts/verify-feature.mjs.
// It runs repository-owned commands only when explicitly invoked in that checkout.
import { createHash } from "node:crypto";
import { execFileSync, spawn } from "node:child_process";
import { mkdir, readFile, writeFile, open, rm } from "node:fs/promises";
import { resolve, join, isAbsolute } from "node:path";
import { pathToFileURL } from "node:url";

const hash = text => createHash("sha256").update(text).digest("hex");
const git = (root, args) => execFileSync("git", args, {cwd:root,encoding:"utf8",stdio:["pipe","pipe","pipe"]}).trim();
const sorted = object => Object.fromEntries(Object.entries(object).sort(([a],[b]) => a.localeCompare(b,"en")));
const isPlainObject = value => value !== null && typeof value === "object" && !Array.isArray(value);
const validPropertyStatuses = new Set(["passed","failed","incomplete"]);
const SKIP_PATTERN = /(?:#|ℹ)\s*(?:skipped|todo|cancelled)\s+[1-9]\d*|# tests 0\b|ℹ tests 0\b|test result: ok\.\s+0 passed\b|test result: ok\.\s+\d+ passed;\s+0 failed;\s+[1-9]\d* ignored\b|Ran 0 tests\b|OK \(skipped=[1-9]/;
const stripAnsi = text => text.replace(/\x1b\[[0-?]*[ -/]*[@-~]/g, "");

function validatePropertyEvidence(check) {
  const evidence = check.propertyEvidence;
  if (!isPlainObject(evidence)) throw Error("Invalid property evidence");
  const expected = [...check.properties].sort().join("\u0000");
  if (Object.keys(evidence).sort().join("\u0000") !== expected) throw Error("Invalid property evidence");
  for (const spec of Object.values(evidence)) {
    if (!isPlainObject(spec)) throw Error("Invalid property evidence");
    const keys = Object.keys(spec);
    if (keys.length !== 1) throw Error("Invalid property evidence");
    if (keys[0] === "rustTests") {
      if (!Array.isArray(spec.rustTests) || !spec.rustTests.length ||
        !spec.rustTests.every(name => typeof name === "string" && /^[A-Za-z0-9_.-]+$/.test(name)) ||
        new Set(spec.rustTests).size !== spec.rustTests.length) throw Error("Invalid property evidence");
    } else if (keys[0] === "pythonUnittest") {
      if (spec.pythonUnittest !== true) throw Error("Invalid property evidence");
    } else if (keys[0] === "reported") {
      if (spec.reported !== true) throw Error("Invalid property evidence");
    } else throw Error("Invalid property evidence");
  }
}

function parseRustSuites(text) {
  const suites = new Map();
  let current = null;
  for (const line of text.split(/\r?\n/)) {
    const running = line.match(/^\s*Running\s+tests[\\/]([^\s()]+)\s+\(/);
    if (running) {
      current = running[1].replace(/\\/g,"/").replace(/\.rs$/,"");
      continue;
    }
    const result = line.match(/^\s*test result:\s+(ok|FAILED)\.\s+(\d+) passed;\s+(\d+) failed;\s+(\d+) ignored\b/);
    if (result && current !== null) {
      const next = {ok:result[1] === "ok",passed:Number(result[2]),failed:Number(result[3]),ignored:Number(result[4])};
      const prior = suites.get(current);
      if (prior) {
        prior.ok = prior.ok && next.ok;
        prior.passed += next.passed;
        prior.failed += next.failed;
        prior.ignored += next.ignored;
      } else suites.set(current,next);
      current = null;
    }
  }
  return suites;
}

function evaluateLogProperty(text, spec) {
  const clean = stripAnsi(text);
  if (Array.isArray(spec.rustTests)) {
    const suites = parseRustSuites(clean);
    const missing = spec.rustTests.filter(name => !suites.has(name));
    if (missing.length) return {status:"incomplete",evidence:`missing Rust test target(s): ${missing.join(", ")}`};
    const entries = spec.rustTests.map(name => [name,suites.get(name)]);
    const detail = entries.map(([name,result]) =>
      `${name}: ${result.passed} passed, ${result.failed} failed, ${result.ignored} ignored`).join("; ");
    if (entries.some(([,result]) => !result.ok || result.failed > 0)) return {status:"failed",evidence:detail};
    if (entries.some(([,result]) => result.passed === 0 || result.ignored > 0)) return {status:"incomplete",evidence:detail};
    return {status:"passed",evidence:detail};
  }
  if (spec.pythonUnittest === true) {
    const ran = clean.match(/^Ran (\d+) tests? in /m);
    if (!ran) return {status:"incomplete",evidence:"missing Python unittest summary"};
    const count = Number(ran[1]);
    if (count === 0) return {status:"incomplete",evidence:"Ran 0 tests"};
    if (/^FAILED\b/m.test(clean)) return {status:"failed",evidence:`Ran ${count} tests; FAILED`};
    if (/^OK \(skipped=[1-9]\d*\)/m.test(clean)) return {status:"incomplete",evidence:`Ran ${count} tests; skipped tests`};
    if (/^OK$/m.test(clean)) return {status:"passed",evidence:`Ran ${count} tests; OK`};
    return {status:"incomplete",evidence:"unittest summary not OK"};
  }
  return {status:"incomplete",evidence:"missing property result"};
}

async function readReportedProperties(file) {
  let text;
  try {
    text = await readFile(file,"utf8");
  } catch (error) {
    if (error.code === "ENOENT") return {present:false,values:{}};
    throw error;
  }
  let parsed;
  try {
    parsed = JSON.parse(text);
  } catch {
    return {present:true,values:{},error:"invalid property result JSON"};
  }
  if (!isPlainObject(parsed)) return {present:true,values:{},error:"property results must be a JSON object"};
  return {present:true,values:parsed};
}

function evaluateReportedProperty(reported, property) {
  if (!reported.present) return {status:"incomplete",evidence:"missing reported property result"};
  if (reported.error) return {status:"incomplete",evidence:reported.error};
  if (!Object.hasOwn(reported.values,property)) return {status:"incomplete",evidence:"missing reported property result"};
  const entry = reported.values[property];
  if (!isPlainObject(entry) || !validPropertyStatuses.has(entry.status) ||
    (entry.evidence !== undefined && typeof entry.evidence !== "string")) {
    return {status:"incomplete",evidence:"invalid reported property result"};
  }
  return {status:entry.status,evidence:entry.evidence ?? ""};
}

export async function verifyProject(args = process.argv.slice(2), root = process.cwd()) {
  const features = [], components = {}, inputVersions = {};
  let output, planOnly = false, baseRevision;
  for (let index = 0; index < args.length; index++) {
    const arg = args[index];
    if (arg === "--plan") { planOnly = true; continue; }
    if (arg === "--output") { output = resolve(args[++index]); continue; }
    if (arg === "--base") { baseRevision = args[++index]; if (!/^[a-f0-9]{40}$/.test(baseRevision ?? "")) throw Error("Use a full base commit"); continue; }
    if (arg === "--component" || arg === "--input") {
      const value = args[++index], at = value?.indexOf("=");
      if (!(at > 0)) throw Error("Use name=value for components and input versions");
      const key = value.slice(0,at), content = value.slice(at+1);
      if (!/^[a-z][a-z0-9_.-]{0,99}$/.test(key) || !content) throw Error("Invalid component or input version");
      const target = arg === "--component" ? components : inputVersions;
      if (Object.hasOwn(target,key)) throw Error("Duplicate component or input");
      target[key] = content;
      continue;
    }
    if (arg.startsWith("--")) throw Error(`Unknown option: ${arg}`);
    features.push(arg);
  }
  const raw = await readFile(join(root,"governance.json"),"utf8"), manifest = JSON.parse(raw);
  if (manifest.outputDirectory !== undefined && (typeof manifest.outputDirectory !== "string" ||
    !/^[\w./-]{1,200}$/.test(manifest.outputDirectory) || manifest.outputDirectory.startsWith("/") ||
    manifest.outputDirectory.split("/").some(part => ["..",".git",""].includes(part)))) throw Error("Use a repository-relative output directory");
  output ??= resolve(root,manifest.outputDirectory ?? ".verification/feature");
  if (manifest.version !== 1 || !Array.isArray(manifest.features) || !Array.isArray(manifest.checks)) throw Error("Expected governance.json version 1");
  if (new Set(features).size !== features.length || features.some(id => !manifest.features.some(feature => feature.id === id))) throw Error("Unknown or duplicate feature");
  if (Object.keys(components).some(name => !Object.hasOwn(manifest.components ?? {},name))) throw Error("Unknown component");
  const selected = (features.length ? features : manifest.features.map(feature => feature.id)).sort();
  const chosen = manifest.features.filter(feature => selected.includes(feature.id));
  const checks = manifest.checks.filter(check => chosen.some(feature => feature.checks.includes(check.id)));
  if (!checks.length) throw Error("The feature has no checks");
  const targets = {}, workspaces = {target:root}, issues = [];
  const capture = (name, directory, expectedRepository) => {
    const origin = git(directory,["remote","get-url","origin"]);
    const match = origin.match(/(?:github\.com[:/])([^/]+\/[^/]+?)(?:\.git)?$/);
    if (!match) throw Error("Expected a GitHub origin");
    const repository = match[1];
    if (expectedRepository && repository.toLowerCase() !== expectedRepository.toLowerCase()) throw Error(`Wrong repository for ${name}`);
    targets[name] = {repository,revision:git(directory,["rev-parse","HEAD"])};
    if (git(directory,["status","--porcelain","--untracked-files=normal"])) issues.push(`Uncommitted ${name} workspace; commit before claiming coverage of a remote revision`);
  };
  capture("target",root);
  if (baseRevision) targets.target.baseRevision = baseRevision;
  for (const [name, declaration] of Object.entries(manifest.components ?? {})) {
    if (!components[name] || !isAbsolute(components[name])) {
      issues.push(`Missing --component ${name}=absolute-checkout-path`);
      continue;
    }
    workspaces[name] = components[name];
    capture(name,components[name],declaration.repository);
  }
  for (const name of manifest.inputs ?? []) if (!inputVersions[name]) issues.push(`Missing --input ${name}=version`);
  const identity = {manifestSha256:hash(raw),targets:sorted(targets),features:selected,inputVersions:sorted(inputVersions)};
  const plan = {...identity,identity:hash(JSON.stringify(identity)),checks,issues};
  if (planOnly) return {plan};
  await mkdir(output,{recursive:true});
  const results = [];
  const environment = `platform=${process.platform}/${process.arch}; node=${process.version}; runner=${hash(await readFile(new URL(import.meta.url)))}; inputs=${JSON.stringify(sorted(inputVersions))}`;
  // Secrets are inherited by the child, never serialized or printed by this runner.
  const env = {...process.env};
  if (targets.target?.revision) env.GOVERNANCE_TARGET_REVISION = targets.target.revision;
  if (workspaces.web) env.TEST_WEB_DIRECTORY = workspaces.web;
  if (workspaces.api) env.TEST_API_DIRECTORY = workspaces.api;
  for (const check of checks) {
    if (!/^[a-z][a-z0-9_.-]{0,99}$/.test(check.id) || !Array.isArray(check.command) || !check.command.length ||
      !check.command.every(value => typeof value === "string" && value.length > 0) || !Array.isArray(check.properties) || !check.properties.length ||
      !Number.isInteger(check.timeoutSeconds) || check.timeoutSeconds < 1 || check.timeoutSeconds > 7200) throw Error("Invalid check definition");
    validatePropertyEvidence(check);
    const missing = (check.requires ?? []).filter(key => !env[key]);
    const platformUnavailable = check.platforms && !check.platforms.includes(process.platform);
    const log = join(output,`${check.id}.log`);
    const propertyFile = join(output,`${check.id}.properties.json`);
    const artifacts = [log];
    let exitCode = null, failureType, status = "incomplete", assertions;
    if (issues.length || missing.length || platformUnavailable) {
      failureType = "environment";
      await writeFile(log,[...issues,...missing.map(name => `Missing environment ${name}`),
        ...(platformUnavailable ? [`Required platforms: ${check.platforms.join(",")}; actual: ${process.platform}`] : [])].join("\n")+"\n");
    } else {
      await rm(propertyFile,{force:true});
      const file = await open(log,"w");
      const [program,...commandArgs] = check.command;
      const executable = program === "node" ? process.execPath : program === "python3" ? env.PYTHON ?? program : program;
      const result = await new Promise(resolveResult => {
        const child = spawn(executable,commandArgs,{cwd:root,env:{...env,GOVERNANCE_PROPERTY_RESULTS:propertyFile},stdio:["ignore",file.fd,file.fd],windowsHide:true,timeout:check.timeoutSeconds*1000,killSignal:"SIGKILL"});
        child.once("error",error => resolveResult({error}));
        child.once("close",(code,signal) => resolveResult({code,signal}));
      });
      await file.close();
      if (result.error || result.signal) {
        failureType = "environment";
        await writeFile(log,`\nExecution unavailable: ${result.error?.code ?? result.signal}\n`,{flag:"a"});
      } else {
        exitCode = result.code;
        const text = await readFile(log,"utf8");
        const cleanText = stripAnsi(text);
        // Zero tests, explicit skips, neutral and missing environments do not discharge obligations.
        const skipped = SKIP_PATTERN.test(cleanText);
        if (exitCode === 78) {
          status = "incomplete";
          failureType = "environment";
        } else if (exitCode !== 0) {
          status = "failed";
          failureType = "product";
        } else if (skipped) {
          status = "incomplete";
          failureType = "not_run";
        } else {
          const reported = await readReportedProperties(propertyFile);
          if (reported.present) artifacts.push(propertyFile);
          const evaluated = check.properties.map(property =>
            check.propertyEvidence[property].reported === true
              ? {property,...evaluateReportedProperty(reported,property)}
              : {property,...evaluateLogProperty(cleanText,check.propertyEvidence[property])});
          if (evaluated.every(item => item.status === "passed")) status = "passed";
          else if (evaluated.some(item => item.status === "failed")) { status = "failed"; failureType = "product"; }
          else { status = "incomplete"; failureType = "not_run"; }
          assertions = evaluated.map(item => ({property:item.property,status:item.status,evidence:[log],
            ...(item.evidence ? {detail:item.evidence} : {})}));
        }
      }
    }
    if (!assertions) assertions = check.properties.map(property => ({property,status,evidence:[log]}));
    results.push({check:check.id,status,source:"caller_reported",command:check.command,environment,exitCode,
      ...(failureType ? {failureType} : {}),assertions,artifacts});
    process.stdout.write(`${check.id}: ${status}\n`);
  }
  // Changes during execution invalidate every result, including companion updates.
  if (results.some(result => result.exitCode !== null)) {
    for (const [name,directory] of Object.entries(workspaces)) {
      if (git(directory,["rev-parse","HEAD"]) !== targets[name]?.revision || git(directory,["status","--porcelain","--untracked-files=normal"])) {
        for (const result of results) { result.status = "incomplete"; result.failureType = "environment"; for (const assertion of result.assertions) assertion.status = "incomplete"; }
        issues.push(`${name} changed while checks ran`);
      }
    }
  }
  const report = {summary:"Project verification execution; read individual checks and logs.",execution:{identity:plan.identity,checks:results}};
  const artifact = {plan,report,executionFile:join(output,"execution.json"),status:results.every(result => result.status === "passed") ? "passed" : results.some(result => result.status === "failed") ? "failed" : "incomplete"};
  await writeFile(join(output,"execution.json"),JSON.stringify(artifact,null,2)+"\n");
  return artifact;
}

if (process.argv[1] && pathToFileURL(resolve(process.argv[1])).href === import.meta.url) {
  verifyProject().then(result => {
    if (result.plan && !result.report) process.stdout.write(JSON.stringify(result,null,2)+"\n");
    else process.stdout.write(`Evidence: ${result.executionFile} (${result.status})\n`);
    if (result.status && result.status !== "passed") process.exitCode = 1;
  }).catch(error => { console.error(error.message); process.exitCode = 1; });
}
