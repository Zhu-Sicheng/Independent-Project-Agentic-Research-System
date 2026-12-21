"use strict";

const byId = (id) => document.getElementById(id);
const agentNames = ["", "数据理解", "研究假设", "因子表达式", "回测评审", "研究反馈", "轮次管理"];
const statuses = {queued: "准备运行", running: "研究进行中", completed: "运行完成", failed: "运行失败", partial: "部分完成", interrupted: "运行中断"};
const decisions = {continue: "继续探索", stop: "结束探索", accept: "接受", optimize: "待优化", abandon: "放弃", invalid_backtest: "回测无效"};
const libraryLabels = {project: "项目因子", report: "研报因子"};
const importLabels = {added: "已添加", replaced: "已替换相似因子", kept_existing: "保留已有",
  superseded: "已被本批次更优因子替换", pruned: "未纳入精选库"};
const ideaStatuses = {research_ready: "可进入公式构造", needs_metadata: "字段待确认", needs_operators: "算子待补齐"};
const activeStates = new Set(["queued", "running"]);
const memoryEvents = new Set(["feedback_saved"]);
const resultEvents = new Set(["stage_finished", "display_ready", "run_finished"]);
const sharpeOrder = record => Number.isFinite(oosSharpe(record)) ? oosSharpe(record) : -Infinity;

const view = {
  runId: null, state: null, cursor: 0, events: [], ideas: [], records: [], generation: 0, fetching: false,
  timer: null, busy: false, memoryCursor: null, memoryVersion: 0, selectedFactor: null, reportReady: false,
};

function element(tag, text, className) {
  const item = document.createElement(tag);
  if (text !== undefined && text !== null) item.textContent = String(text);
  if (className) item.className = className;
  return item;
}

async function api(path, options) {
  const response = await fetch(path, options);
  const result = await response.json();
  if (!response.ok) throw new Error(result.error || "本机请求失败");
  return result;
}

function timeLabel(value, includeDate = false) {
  const time = new Date(value);
  return Number.isNaN(time.valueOf()) ? "" : new Intl.DateTimeFormat("zh-CN", {
    ...(includeDate ? {month: "2-digit", day: "2-digit"} : {}),
    hour: "2-digit", minute: "2-digit", second: "2-digit", hourCycle: "h23",
  }).format(time);
}

function number(value, digits = 2) {
  return Number.isFinite(value) ? value.toFixed(digits) : "—";
}

function percentage(value) {
  return Number.isFinite(value) ? (100 * value).toFixed(2) + "%" : "—";
}

function detail(payload) {
  const box = element("details");
  box.append(element("summary", "展开详情"), element("pre", JSON.stringify(payload, null, 2)));
  return box;
}

function card({badge, className, meta, title, body, payload}) {
  const article = element("article", null, "entry");
  const line = element("div", null, "entry-meta");
  line.append(element("span", badge, "tag " + (className || "")), element("span", meta));
  article.append(line, element("h3", title));
  if (body) article.append(element("p", body));
  if (payload) article.append(detail(payload));
  return article;
}

function eventText(item) {
  const p = item.payload;
  switch (item.event) {
    case "stage_started": return [p.title, "", null];
    case "stage_finished":
      if (p.status === "budget_reached") return ["达到上限，开始汇总", p.reason, p];
      return [p.verified_data_only ? "数据检查完成 · 模型解读未完成" : p.status === "partial" ? "阶段仅部分完成" : p.status === "failed" ? "阶段失败" : "阶段完成", [
      p.count !== undefined ? "产物 " + p.count + " 条" : "",
      p.evaluated !== undefined ? "评估 " + p.evaluated + " 条，跳过 " + p.skipped + " 条" : "",
      p.written !== undefined ? "写入反馈 " + p.written + " 条" : "",
      p.displays !== undefined ? "输出 " + p.displays + " 张回测图" : "",
      p.action ? decisions[p.action] : "",
      p.llm_status === "connection_failed" ? "已保存 EDA，模型连接重试后仍未恢复。" : "",
      p.verified_data_only ? "使用已核查的 EDA 证据和字段契约继续下一阶段。" : "",
    ].filter(Boolean).join(" · "), p];
    case "data_discovered": return ["数据已发现", "识别 " + p.datasets.length + " 个数据集。", p.datasets];
    case "analysis_started": return ["执行 " + p.analysis_id, p.spec.rationale, p.spec];
    case "analysis_completed": return ["完成 " + p.analysis_id, p.status === "completed" ? "EDA 证据已保存。" : p.status, p.scope];
    case "analysis_failed": return ["EDA 失败", p.error, p];
    case "model_request": return ["模型请求 · 第 " + p.turn + " 次调用",
      (p.context_bytes / 1000).toFixed(1) + " KB 输入内容" + (p.omitted_turns ? " · 已省略 " + p.omitted_turns + " 次较早工具交互" : "") +
      (p.remaining_budget ? " · 剩余 " + p.remaining_budget.turns + " 轮 / " + p.remaining_budget.tool_calls + " 次工具调用" : ""), p];
    case "model_retry": return ["模型请求重试 · 第 " + (p.retry + 1) + " / " + (p.max_retries + 1) + " 次尝试",
      p.reason + "，" + p.delay_seconds + " 秒后重试。", p];
    case "model_summary_recovery": return ["用已完成的 EDA 重新提交总结", p.reason, null];
    case "model_response": {
      const calls = (p.message.tool_calls || []).map((call) => call.tool).filter(Boolean);
      const output = item.agent === 2 ? {...p.message, tool_calls: (p.message.tool_calls || []).map((call) =>
        call.tool === "submit_idea" ? {tool: call.tool} : call)} : p.message;
      return ["模型输出 · 第 " + p.turn + " 次调用", p.message.content || (calls.length ? calls.join("、") : "模型返回空内容"), output];
    }
    case "tool_result":
      if (p.name === "submit_idea" && p.result.ok) return ["猜想已通过校验", "已更新到 Agent 2 因子猜想。", null];
      return ["工具返回 · " + p.name, p.result.ok === false ? p.result.error || "工具返回异常" : "", p.result];
    case "research_brief_received": return ["收到研究任务" + (p.brief.prior_round ? " · 来自第 " + p.brief.prior_round + " 轮" : ""),
      (p.brief.next_objectives || []).join("\n"), p.brief];
    case "expression_accepted": return ["公式通过数值检查", p.candidate.expression, p.candidate];
    case "expression_rejected": return ["公式未通过", p.attempt.reason || p.attempt.expression, p.attempt];
    case "idea_budget_finalized": return [p.budget + "达到上限后收尾", p.accepted + " 条已验证假设进入公式构造。", p];
    case "expression_batch_started": return ["公式构造 · 第 " + p.batch + " / " + p.total + " 批", "本批包含 " + p.ideas + " 条假设。", p];
    case "expression_budget_finalized": return [p.budget + "达到上限后收尾",
      p.accepted + " 条公式通过验证并进入下一阶段，" + p.deferred + " 条待处理假设已标记为延后。", p];
    case "idea_deferred": return ["假设延后实现", p.reason, p];
    case "panel_loaded": return ["样本内行情面板已对齐", p.dataset + " · " + p.securities + " 只 · " + p.days + " 日", p];
    case "backtest_started": return ["开始样本内网格", p.expression, p];
    case "backtest_evaluated": return ["评审 · " + (decisions[p.record.decision] || p.record.decision), p.record.reasoning, p.record];
    case "backtest_failed": return ["候选无法评估", p.record.error, p.record];
    case "duplicate_candidate": return ["跳过重复公式", p.expression, p];
    case "feedback_saved": return ["已追加回测反馈", p.expression_id + " · IS Sharpe " + number(p.metrics.sharpe), p];
    case "manager_decision": return [decisions[p.action] + " · Agent 6", p.reason + "\n" + p.batch_summary, p];
    case "display_ready": return ["回测展示已保存", p.plots + " 张图表" + (p.warnings.length ? " · " + p.warnings.join("、") : ""), p];
    case "run_finished": return [statuses[p.status] || "运行结束", p.reason, null];
    case "run_error": return ["运行出错", p.error, null];
    default: return [item.event, "", p];
  }
}

function eventNode(item) {
  const [title, body, payload] = eventText(item);
  return card({
    badge: item.agent ? "Agent " + item.agent : "运行",
    className: "agent" + item.agent,
    meta: [item.round ? "第 " + item.round + " 轮" : "", timeLabel(item.time)].filter(Boolean).join(" · "),
    title, body, payload,
  });
}

function eventMatches(item) {
  const filter = byId("agent-filter").value;
  return !filter || String(item.agent) === filter;
}

function renderEvents() {
  const list = byId("events");
  const filtered = view.events.filter(eventMatches).reverse();
  list.replaceChildren(...filtered.map(eventNode));
  if (!filtered.length) list.append(element("p", view.runId ? "当前筛选下暂无输出。" : "开始研究后，这里会实时显示每个 Agent 的输出。", "empty"));
  byId("event-count").textContent = view.events.length ? view.events.length + " 条运行事件" : "模型输出、工具调用与评估决定";
}

function appendEvents(items) {
  if (!items.length) return;
  const guesses = items.filter((item) => item.event === "idea_accepted");
  if (guesses.length) {
    view.ideas.push(...guesses);
    renderIdeas();
  }
  const activity = items.filter((item) => item.event !== "idea_accepted");
  view.events.push(...activity);
  const list = byId("events");
  const matched = activity.filter(eventMatches).reverse();
  if (matched.length) {
    list.querySelector(".empty")?.remove();
    const oldHeight = list.scrollHeight;
    const oldTop = list.scrollTop;
    list.prepend(...matched.map(eventNode));
    if (oldTop > 16) list.scrollTop = oldTop + list.scrollHeight - oldHeight;
  }
  byId("event-count").textContent = view.events.length + " 条运行事件";
}

function ideaCard(item, expanded) {
  const idea = item.payload.idea;
  const card = element("article", null, "idea-card");
  const heading = element("div", null, "idea-heading");
  heading.append(element("h4", idea.title));
  if (ideaStatuses[idea.status]) heading.append(element("span", ideaStatuses[idea.status], "idea-status"));
  card.append(heading, element("p", idea.signal_concept, "idea-signal"), element("p", idea.mechanism, "idea-mechanism"));

  const facts = element("dl", null, "idea-facts");
  for (const [label, value] of [
    ["预期收益关系", {positive: "正向", negative: "负向"}[idea.expected_return_direction]],
    ["预测期", Number.isFinite(idea.forecast_horizon_days) ? idea.forecast_horizon_days + " 个交易观察日" : null],
  ]) {
    if (!value) continue;
    const fact = element("div");
    fact.append(element("dt", label), element("dd", value));
    facts.append(fact);
  }
  if (idea.required_fields?.length) {
    const fields = element("div", null, "idea-fields");
    const values = element("dd");
    values.append(...idea.required_fields.map((field) => element("code", field)));
    fields.append(element("dt", "必要字段"), values);
    facts.append(fields);
  }
  card.append(facts);

  const info = element("details", null, "idea-details");
  info.dataset.idea = item.round + ":" + idea.idea_id;
  info.open = expanded.has(info.dataset.idea);
  info.append(element("summary", "适用条件、失效条件与证据"));
  for (const [label, entries] of [["适用条件", idea.applicability], ["失效条件", idea.failure_modes]]) {
    if (!entries?.length) continue;
    const list = element("ul");
    list.append(...entries.map((entry) => element("li", entry)));
    info.append(element("p", label, "idea-detail-label"), list);
  }
  if (idea.evidence_ids?.length) {
    info.append(element("p", "证据引用", "idea-detail-label"),
      element("p", idea.evidence_ids.join(" · "), "idea-evidence"));
  }
  card.append(info);
  return card;
}

function renderIdeas() {
  const section = byId("ideas");
  const roundPicker = byId("idea-round");
  const selected = roundPicker.value;
  const grouped = new Map();
  for (const item of view.ideas) {
    if (!grouped.has(item.round)) grouped.set(item.round, []);
    grouped.get(item.round).push(item);
  }
  const rounds = [...grouped.keys()].sort((a, b) => b - a);
  roundPicker.replaceChildren(new Option("最新轮次", "latest"), new Option("全部轮次", "all"),
    ...rounds.map((round) => new Option("第 " + round + " 轮", String(round))));
  roundPicker.value = ["all", ...rounds.map(String)].includes(selected) ? selected : "latest";
  roundPicker.hidden = rounds.length < 2;
  byId("idea-count").textContent = rounds.length
    ? view.ideas.length + " 条已通过校验的猜想 · " + rounds.length + " 轮"
    : "开始研究后，已提交的猜想会在这里更新。";

  const expanded = new Set([...section.querySelectorAll("details[open]")].map((node) => node.dataset.idea));
  section.replaceChildren();
  if (!rounds.length) {
    section.append(element("p", "暂无因子猜想。", "empty"));
    return;
  }
  const visible = roundPicker.value === "all" ? rounds : [roundPicker.value === "latest" ? rounds[0] : Number(roundPicker.value)];
  for (const round of visible) {
    const group = element("section", null, "idea-round");
    const grid = element("div", null, "idea-grid");
    grid.append(...grouped.get(round).map((item) => ideaCard(item, expanded)));
    group.append(element("h3", "第 " + round + " 轮"), grid);
    section.append(group);
  }
}

function updateProgress() {
  const state = view.state;
  const status = state?.status;
  const live = activeStates.has(status);
  const round = state?.round || 0;
  const stages = {};
  for (const item of view.events) {
    if (item.agent !== 1 && item.round !== round) continue;
    if (item.event === "stage_started") stages[item.agent] = "running";
    if (item.event === "stage_finished") stages[item.agent] = ["partial", "failed"].includes(item.payload.status) ? "error" : "done";
    if (item.event === "run_error") stages[item.agent] = "error";
  }
  for (let i = 1; i <= 6; i++) {
    const node = byId("stage-" + i);
    let phase = stages[i] || "wait";
    if (phase === "running" && !live) phase = status === "completed" ? "done" : "error";
    node.className = "stage " + phase;
    node.querySelector(".stage-state").textContent = {running: "正在运行", done: "完成", wait: "等待", error: "中断"}[phase];
  }
  const runStatus = byId("run-status");
  runStatus.className = "run-status " + (status || "");
  runStatus.lastElementChild.textContent = statuses[status] || "等待运行";
  byId("round-label").textContent = round ? "第 " + round + " / " + state.options.max_rounds + " 轮" : "等待开始";
  const summary = byId("summary-link");
  summary.hidden = status !== "completed" || !state?.options?.panel_mode;
  if (!summary.hidden) summary.href = "/api/runs/" + view.runId + "/summary.csv";
  if (state?.stop_reason && !live) formMessage(state.stop_reason, status !== "completed");
  renderLaunch();
}

function readOptions() {
  const form = byId("task-form");
  const values = Object.fromEntries(new FormData(form));
  for (const name of ["max_rounds", "max_symbols", "ideas_per_round", "grid_evals", "cost_bps",
    "api_max_attempts", "api_retry_wait_seconds", "delay", "min_names", "max_flat_days", "min_active_pct"]) {
    values[name] = Number(values[name]);
  }
  values.holdout_start = values.holdout_start || null;
  values.allow_research_candidates = form.elements.allow_research_candidates.checked;
  return values;
}

function formMessage(text, isError = false) {
  const node = byId("form-message");
  node.textContent = text || "";
  node.classList.toggle("error", isError);
}

function renderLaunch() {
  const button = byId("launch");
  const running = view.busy || activeStates.has(view.state?.status);
  button.disabled = running || view.fetching;
  button.textContent = running ? "研究进行中" : "开始研究";
}

async function loadHistory() {
  const {runs} = await api("/api/runs");
  const select = byId("history");
  select.replaceChildren(new Option("历史运行", ""));
  for (const run of runs) {
    select.add(new Option(timeLabel(run.started_at, true) + " · " + statuses[run.status] + " · " + run.options.objective.slice(0, 24), run.run_id));
  }
  select.value = view.runId || "";
  view.busy = runs.some((run) => activeStates.has(run.status));
  renderLaunch();
  return runs;
}

async function poll(generation) {
  if (generation !== view.generation || !view.runId) return;
  try {
    const prefix = "/api/runs/" + view.runId;
    const [state, data] = await Promise.all([api(prefix + "/state"), api(prefix + "/events?cursor=" + view.cursor)]);
    if (generation !== view.generation) return;
    const wasActive = activeStates.has(view.state?.status);
    view.state = state;
    view.cursor = data.cursor;
    appendEvents(data.events);
    updateProgress();
    if (data.events.some((item) => memoryEvents.has(item.event)) || !activeStates.has(state.status)) {
      loadMemory().catch((error) => { byId("memory-count").textContent = error.message; });
    }
    if (data.events.some((item) => item.agent === 4 && resultEvents.has(item.event)) || !activeStates.has(state.status)) {
      await loadResults(generation).catch((error) => {
        if (generation === view.generation) byId("result-count").textContent = error.message;
      });
      if (generation !== view.generation) return;
    }
    if (data.more || activeStates.has(state.status)) {
      view.timer = setTimeout(() => poll(generation), data.more ? 0 : 700);
    } else if (wasActive || view.busy) {
      await loadHistory();
    }
  } catch (error) {
    if (generation !== view.generation) return;
    formMessage(error.message, true);
    view.timer = setTimeout(() => poll(generation), 1800);
  }
}

function selectRun(runId) {
  clearTimeout(view.timer);
  view.generation++;
  view.runId = runId || null;
  view.state = null;
  view.cursor = 0;
  view.events = [];
  view.ideas = [];
  view.records = [];
  view.selectedFactor = null;
  byId("history").value = runId || "";
  byId("idea-round").value = "latest";
  formMessage("");
  renderEvents();
  renderIdeas();
  renderResults();
  updateProgress();
  if (runId) poll(view.generation);
}

function memoryNode(item) {
  const source = item.source || {};
  const meta = [item.family, source.filename || source.report_title,
    source.pages?.length ? "第 " + source.pages.join("、") + " 页" : "", item.manual ? "手动添加" : ""].filter(Boolean);
  const node = card({badge: libraryLabels[item.origin], className: item.origin, meta: meta.join(" · "),
    title: item.title, body: item.description, payload: null});
  if (source.research_idea) node.append(element("p", "研究思路 · " + source.research_idea));
  if (item.expression) node.append(element("code", item.expression, "library-formula"));
  if (item.metrics.length) {
    const labels = {sharpe: "Sharpe", rank_ic: "Rank IC", ann_return: "年化收益", max_drawdown: "最大回撤", turnover: "换手"};
    const lines = item.metrics.slice(0, 8).map((metric) => {
      const suffix = metric.scope ? "（" + metric.scope + "）" : "";
      return (labels[metric.name] || metric.name) + " " + number(metric.value, 4) + (metric.unit || "") + suffix;
    });
    node.append(element("p", lines.join(" · ")));
  }
  node.append(detail(item));
  const remove = element("button", "删除", "secondary library-remove");
  remove.type = "button";
  remove.setAttribute("aria-label", "删除 " + item.title);
  remove.addEventListener("click", async () => {
    if (!window.confirm("删除「" + item.title + "」？")) return;
    remove.disabled = true;
    try {
      await api("/api/knowledge/" + encodeURIComponent(item.card_id), {method: "DELETE"});
      await loadMemory();
    } catch (error) {
      byId("memory-count").textContent = error.message;
      remove.disabled = false;
    }
  });
  node.append(remove);
  return node;
}

async function loadMemory(older = false) {
  const version = ++view.memoryVersion;
  const origin = byId("memory-filter").value;
  const query = new URLSearchParams({origin});
  if (older && view.memoryCursor) query.set("before", view.memoryCursor);
  const result = await api("/api/knowledge?" + query);
  if (version !== view.memoryVersion) return;
  byId("memory-count").textContent = "项目 " + (result.counts.project || 0) + " · 研报 " + (result.counts.report || 0);
  const list = byId("memory");
  if (!older) list.replaceChildren();
  list.append(...result.cards.map(memoryNode));
  if (!list.firstElementChild) list.append(element("p", "当前分区暂无因子。", "empty"));
  view.memoryCursor = result.next_cursor;
  byId("older-memory").hidden = !view.memoryCursor;
}

function knowledgeMessage(id, message, failed = false) {
  const node = byId(id);
  node.textContent = message;
  node.classList.toggle("error", failed);
}

async function uploadReport(event) {
  event.preventDefault();
  const file = byId("report-file").files[0];
  if (!file) return;
  const button = byId("report-submit");
  const results = byId("report-results");
  button.disabled = true;
  results.hidden = true;
  knowledgeMessage("report-status", "正在读取并解析 " + file.name + "…");
  try {
    const query = new URLSearchParams({filename: file.name});
    const data = await api("/api/reports?" + query, {method: "POST", headers: {"Content-Type": "application/pdf"}, body: file});
    const missing = data.pages_without_text ? "，另有 " + data.pages_without_text + " 页无可提取文本" : "";
    knowledgeMessage("report-status", "已读取 " + data.pages_read + " 页，抽取 " + data.extracted + " 张因子卡" + missing + "。");
    results.replaceChildren(...data.results.map((item) => element("li",
      (importLabels[item.status] || item.status) + " · " + item.title + (item.reason ? " · " + item.reason : ""))));
    results.hidden = !data.results.length;
    event.target.reset();
    byId("memory-filter").value = "report";
    await loadMemory();
  } catch (error) {
    knowledgeMessage("report-status", error.message, true);
  } finally {
    button.disabled = !view.reportReady;
  }
}

function readMetrics(value) {
  return value.split(/\r?\n/).map((line) => line.trim()).filter(Boolean).map((line) => {
    const parts = line.match(/^(.+?)\s*=\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?)\s*(%|bps?|ratio)?(?:\s*\|\s*(.+))?$/i);
    if (!parts) throw new Error("指标格式应为「名称 = 数值」，可补充单位和口径。");
    return {name: parts[1].trim(), value: Number(parts[2]), unit: parts[3] || "", scope: parts[4] || ""};
  });
}

async function addKnowledge(event) {
  event.preventDefault();
  const form = event.target;
  const button = form.querySelector("button[type=submit]");
  button.disabled = true;
  try {
    const values = Object.fromEntries(new FormData(form));
    const {origin, title, family, description, expression, reference, published_on} = values;
    const scope = {universe: values.universe, start: values.start, end: values.end, evaluation: values.evaluation,
      holding_days: values.holding_days ? Number(values.holding_days) : null,
      cost_bps: values.cost_bps ? Number(values.cost_bps) : null};
    const result = await api("/api/knowledge", {method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify({origin, title, family, description, expression, reference, published_on, scope, metrics: readMetrics(values.metrics)})});
    knowledgeMessage("knowledge-status", (importLabels[result.status] || result.status) + " · " + (result.reason || result.title));
    if (result.status === "added" || result.status === "replaced") form.reset();
    form.elements.origin.value = origin;
    byId("memory-filter").value = origin;
    await loadMemory();
  } catch (error) {
    knowledgeMessage("knowledge-status", error.message, true);
  } finally {
    button.disabled = false;
  }
}

function oosSharpe(record) {
  return record.display?.segments?.oos?.sharpe;
}

async function loadResults(generation) {
  const records = await api("/api/runs/" + view.runId + "/evaluations");
  if (generation !== view.generation) return;
  view.records = records.filter((record) => record.status === "evaluated");
  renderResults();
}

function coverageWarnings(record) {
  const reports = record.display?.coverage || {is: record.is?.coverage};
  const messages = [];
  for (const [key, label] of [["is", "样本内"], ["oos", "样本外"], ["holdout", "保留集"]]) {
    for (const reason of reports[key]?.warnings || []) messages.push(label + " · " + reason);
    const values = record.display?.segments?.[key];
    if (!reports[key] && values?.ann_vol === 0 && values.turnover === 0) {
      messages.push(label + " · 历史记录显示波动与换手均为零，请检查交易覆盖");
    }
  }
  const full = reports.full;
  const segmentMax = Math.max(...["is", "oos", "holdout"].map(key => reports[key]?.max_flat_days || 0));
  if (full?.max_flat_days > segmentMax && full.max_flat_days > record.is.settings.max_flat_days) {
    messages.push("跨分区 · 连续空仓 " + full.max_flat_days + " 天");
  }
  if (record.is?.grid_warnings) {
    messages.push("样本内网格 · " + record.is.grid_warnings + " / " + record.is.n_evals +
      " 组触发门槛，其中 " + record.is.grid_invalid + " 组未通过覆盖检查");
  }
  return messages;
}

function renderResults() {
  const leaders = [...view.records].sort((a, b) => sharpeOrder(b) - sharpeOrder(a));
  const selected = leaders.find((record) => record.expression_id === view.selectedFactor) || leaders[0];
  view.selectedFactor = selected?.expression_id ?? null;
  const body = byId("factor-ranking-rows");
  body.replaceChildren();
  byId("factor-ranking").hidden = leaders.length === 0;
  byId("result-count").textContent = "全部轮次 · " + (leaders.length
    ? "共 " + leaders.length + " 条 · 按样本外净 Sharpe 排序"
    : "暂无回测记录");
  leaders.forEach((record, index) => {
    const expression = record.selected_expression || record.expression;
    const label = record.hypothesis || expression;
    const row = element("tr");
    const name = element("th");
    name.scope = "row";
    const button = element("button", label, "ranked-factor");
    button.type = "button";
    button.title = record.hypothesis ? label + " · " + expression : label;
    const warnings = coverageWarnings(record);
    if (warnings.length) {
      const badge = element("span", record.decision === "invalid_backtest" ? "回测无效" : "门槛提醒", "coverage-badge");
      button.prepend(badge);
      button.title = warnings.join("\n") + "\n" + button.title;
    }
    button.setAttribute("aria-controls", "results");
    button.setAttribute("aria-pressed", String(record === selected));
    button.addEventListener("click", () => {
      body.querySelector('[aria-pressed="true"]')?.setAttribute("aria-pressed", "false");
      button.setAttribute("aria-pressed", "true");
      view.selectedFactor = record.expression_id;
      renderFactor(record);
    });
    name.append(button);
    row.append(element("td", index + 1), name, element("td", record.round ?? "—"),
      element("td", number(oosSharpe(record), 3)));
    body.append(row);
  });
  renderFactor(selected);
}

function renderFactor(record) {
  const result = byId("results");
  result.replaceChildren();
  if (!record) {
    const finished = view.state && !activeStates.has(view.state.status);
    const message = finished ? "当前运行暂无可排名的样本外回测结果。" : "样本外回测完成后显示排名。";
    result.append(element("p", message, "empty"));
    return;
  }
  if (record.hypothesis) result.append(element("h3", record.hypothesis, "factor-detail-title"));
  const meta = element("div", null, "factor-summary");
  meta.append(element("code", record.selected_expression || record.expression), element("span", (decisions[record.decision] || "") +
    " · " + (record.portfolio === "single_asset" ? "单资产策略" : "横截面策略"), "tag"));
  result.append(meta, element("p", record.reasoning, "quiet"));
  const warnings = coverageWarnings(record);
  if (warnings.length) {
    const alerts = element("div", null, "coverage-alerts");
    alerts.append(element("span", "门槛提醒", "coverage-badge"));
    for (const message of warnings) alerts.append(element("p", message));
    result.append(alerts);
  }
  if (record.debate) result.append(element("p", "逻辑评审 · " + record.debate.reason));
  if (record.parent_expression_id) result.append(element("p", "重研自 " + record.parent_expression_id, "quiet"));
  if (Object.keys(record.field_blockers || {}).length) result.append(element("p", "研究候选 · 部分字段元数据仍待确认", "attention"));
  const metrics = element("div", null, "metrics");
  const segments = record.display?.segments || {is: record.is.metrics};
  for (const [key, label] of [["is", "样本内"], ["oos", "样本外"], ["holdout", "保留集"]]) {
    const values = segments[key];
    const box = element("div", null, "metric");
    box.append(element("span", label + " Sharpe", "quiet"), element("strong", number(values?.sharpe), "value"));
    const coverage = record.display?.coverage?.[key] || (key === "is" ? record.is.coverage : null);
    if (coverage?.days) {
      box.append(element("p", "有效交易日 " + percentage(coverage.active_ratio) + " · 最长空仓 " + coverage.max_flat_days + " 天"));
    }
    if (values) {
      if (values.ann_vol === 0 && !Number.isFinite(values.sharpe)) {
        box.append(element("p", "收益波动为零，无法计算 Sharpe。", "quiet"));
        if (record.portfolio === "cross_sectional" && values.n_names < record.is.settings?.min_names) {
          box.append(element("p", "日均有效证券 " + number(values.n_names, 1) + " 只，建仓门槛 " + record.is.settings.min_names + " 只。", "attention"));
        }
      }
      box.append(element("p", "年化收益 " + percentage(values.ann_return) + " · 最大回撤 " + percentage(values.max_drawdown)));
      if (record.portfolio !== "single_asset") {
        box.append(element("p", "1 日 IC " + number(values.pearson_ic, 4) + " · Rank IC " + number(values.rank_ic, 4)));
      }
    }
    metrics.append(box);
  }
  result.append(metrics);
  if (record.display?.ic_decay) result.append(renderICDecay(record.display.ic_decay));
  if (record.display_error) result.append(element("p", "分段展示：" + record.display_error, "attention"));
  if (record.display?.figure) {
    const image = element("img", null, "backtest-plot");
    image.src = "/api/runs/" + view.runId + "/plot/" + encodeURIComponent(record.expression_id);
    image.alt = "按冻结配置生成的累计收益和换手曲线";
    image.loading = "lazy";
    result.append(image);
  }
  result.append(detail({settings: record.is.settings, selected_parameters: record.is.config,
    stability: record.stability_is, data_split: record.display?.split}));
}

function renderICDecay(report) {
  const section = element("section", null, "ic-decay");
  const single = report.method === "time_series";
  section.append(element("h3", single ? "IC decay · 单资产时序相关" : "IC decay · 横截面预测相关"));
  section.append(element("p", "持有期按实际入场后计算。每个分区只计入完整持有期。", "quiet"));
  for (const [key, title] of [["is", "样本内"], ["oos", "样本外"], ["holdout", "保留集"]]) {
    const values = report.segments[key];
    if (!values?.length) continue;
    const wrapper = element("div", null, "ic-table-scroll");
    const table = element("table", null, "ic-table");
    table.append(element("caption", title));
    const head = element("tr");
    const headers = ["持有期", "Pearson IC", "Rank IC", ...(single ? [] : ["Rank ICIR", "正 Rank IC 占比"]), "有效日"];
    for (const label of headers) {
      const cell = element("th", label);
      cell.scope = "col";
      head.append(cell);
    }
    const header = element("thead");
    header.append(head);
    table.append(header);
    const body = element("tbody");
    for (const row of values) {
      const line = element("tr");
      const horizon = element("th", row.horizon + " 日" + (row.horizon === report.forecast_horizon ? " · 假设期限" : ""));
      horizon.scope = "row";
      line.append(horizon, element("td", number(row.pearson_ic, 4)), element("td", number(row.rank_ic, 4)));
      if (!single) line.append(element("td", number(row.rank_ic_ir, 3)), element("td", percentage(row.rank_ic_positive_ratio)));
      line.append(element("td", single ? row.n_days : row.rank_ic_days));
      body.append(line);
    }
    table.append(body);
    wrapper.append(table);
    section.append(wrapper);
  }
  return section;
}

function initializeStages() {
  for (let i = 1; i <= 6; i++) {
    const button = element("button", null, "stage wait");
    button.id = "stage-" + i;
    button.type = "button";
    button.setAttribute("aria-pressed", "false");
    const meta = element("span", null, "stage-meta");
    meta.append(element("span", "Agent " + i), element("span", "等待", "stage-state"));
    button.append(meta, element("span", agentNames[i], "stage-name"));
    button.addEventListener("click", () => {
      byId("agent-filter").value = byId("agent-filter").value === String(i) ? "" : String(i);
      applyAgentFilter();
    });
    byId("stages").append(button);
    byId("agent-filter").add(new Option("Agent " + i + " · " + agentNames[i], i));
  }
}

function applyAgentFilter() {
  renderEvents();
  for (let i = 1; i <= 6; i++) byId("stage-" + i).setAttribute("aria-pressed", String(byId("agent-filter").value === String(i)));
}

function listen() {
  byId("history").addEventListener("change", (event) => selectRun(event.target.value));
  byId("idea-round").addEventListener("change", renderIdeas);
  byId("agent-filter").addEventListener("change", applyAgentFilter);
  byId("memory-filter").addEventListener("change", (event) => {
    byId("knowledge-form").elements.origin.value = event.target.value;
    loadMemory().catch((error) => { byId("memory-count").textContent = error.message; });
  });
  byId("older-memory").addEventListener("click", async (event) => {
    event.target.disabled = true;
    try { await loadMemory(true); }
    catch (error) { byId("memory-count").textContent = error.message; }
    finally { event.target.disabled = false; }
  });
  byId("report-form").addEventListener("submit", uploadReport);
  byId("knowledge-form").addEventListener("submit", addKnowledge);
  byId("task-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    view.fetching = true;
    renderLaunch();
    formMessage("正在创建本机运行…");
    try {
      const data = await api("/api/runs", {method: "POST", headers: {"Content-Type": "application/json"},
        body: JSON.stringify(readOptions())});
      view.busy = true;
      selectRun(data.run_id);
      await loadHistory();
    } catch (error) {
      formMessage(error.message, true);
    } finally {
      view.fetching = false;
      renderLaunch();
    }
  });
  byId("mode").addEventListener("change", (event) => {
    formMessage(event.target.value === "llm" ? "LLM 模式会将分析证据和研究任务发送到本机配置的模型网关。" : "");
  });
}

async function boot() {
  initializeStages();
  listen();
  view.fetching = true;
  try {
    const options = await api("/api/options");
    for (const [key, value] of Object.entries(options.defaults)) {
      const input = byId("task-form").elements.namedItem(key);
      if (!input) continue;
      if (input.type === "checkbox") input.checked = Boolean(value);
      else input.value = value ?? "";
    }
    byId("gateway-status").textContent = options.llm_configured ? "已检测到模型配置" : "可用离线模式";
    byId("mode").querySelector('[value="llm"]').disabled = !options.llm_configured;
    view.reportReady = options.report_configured;
    byId("report-submit").disabled = !view.reportReady;
    if (!view.reportReady) knowledgeMessage("report-status", "设置模型网关后可导入研报。");
    const runs = await loadHistory();
    const newest = runs.find((run) => activeStates.has(run.status)) || runs[0];
    if (newest) selectRun(newest.run_id);
    await loadMemory();
  } catch (error) {
    formMessage(error.message, true);
  } finally {
    view.fetching = false;
    renderLaunch();
  }
}

boot();
