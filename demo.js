const ACTION_LABELS = Object.freeze({
  draft_for_review: "Draft for review",
  escalate: "Escalate",
  review: "Human review",
  route_to_accounts: "Accounts",
  route_to_business: "Business",
});

const ACTION_ORDER = [
  "draft_for_review",
  "escalate",
  "review",
  "route_to_accounts",
  "route_to_business",
];

const elements = {
  summary: document.querySelector("#summary-cards"),
  runButton: document.querySelector("#run-demo"),
  runStatus: document.querySelector("#run-status"),
  steps: [...document.querySelectorAll("[data-step]")],
  search: document.querySelector("#search"),
  filter: document.querySelector("#action-filter"),
  visibleCount: document.querySelector("#visible-count"),
  queueSection: document.querySelector("#queue-section"),
  queueBody: document.querySelector("#queue-body"),
  emptyState: document.querySelector("#empty-state"),
  errorState: document.querySelector("#error-state"),
  loadStatus: document.querySelector("#load-status"),
  detailPanel: document.querySelector("#detail-panel"),
  detailHeading: document.querySelector("#detail-heading"),
  detailMeta: document.querySelector("#detail-meta"),
  detailReason: document.querySelector("#detail-reason"),
  detailEvidence: document.querySelector("#detail-evidence"),
  draftReview: document.querySelector("#draft-review"),
  detailDraft: document.querySelector("#detail-draft"),
  approveDraft: document.querySelector("#approve-draft"),
  closeDetail: document.querySelector("#close-detail"),
};

let queue = null;
let selectedRow = null;
const approvedDrafts = new Set();

function labelFor(action) {
  return ACTION_LABELS[action] || action.replaceAll("_", " ");
}

function makeElement(tag, className, text) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (text !== undefined) element.textContent = text;
  return element;
}

function sleep(milliseconds) {
  return new Promise((resolve) => window.setTimeout(resolve, milliseconds));
}

function setStepState(stepName, state) {
  const step = elements.steps.find((item) => item.dataset.step === stepName);
  if (step) step.dataset.state = state;
}

function resetSteps() {
  for (const step of elements.steps) step.dataset.state = "pending";
}

function renderSummary(data) {
  elements.summary.replaceChildren();

  const cards = [
    { label: "Messages reviewed", value: data.message_count, action: "total" },
    ...ACTION_ORDER.map((action) => ({
      label: labelFor(action),
      value: data.action_counts[action] || 0,
      action,
    })),
  ];

  for (const card of cards) {
    const article = makeElement("article", "summary-card");
    article.dataset.action = card.action;
    article.append(
      makeElement("p", "summary-label", card.label),
      makeElement("p", "summary-value", String(card.value)),
    );
    elements.summary.append(article);
  }
}

function searchableText(row) {
  return [
    row.message_id,
    row.category,
    row.risk,
    row.action,
    row.matched_ticket || "",
    row.reason,
    ...(row.source_evidence || []),
  ].join(" ").toLowerCase();
}

function makeActionPill(action) {
  const pill = makeElement("span", "action-pill", labelFor(action));
  pill.dataset.action = action;
  return pill;
}

function updateApprovalLabel() {
  if (!selectedRow || !selectedRow.reply_draft) return;
  const approved = approvedDrafts.has(selectedRow.message_id);
  elements.approveDraft.textContent = approved
    ? "Approved locally — no email sent"
    : "Approve locally";
  elements.approveDraft.classList.toggle("is-approved", approved);
}

function openDetail(row) {
  selectedRow = row;
  elements.detailHeading.textContent = `${row.message_id} · ${labelFor(row.action)}`;
  elements.detailMeta.textContent = [
    row.category.replaceAll("_", " "),
    `${row.risk} risk`,
    row.matched_ticket ? `matched ${row.matched_ticket}` : "no ticket match",
  ].join(" · ");
  elements.detailReason.textContent = row.reason;
  elements.detailEvidence.replaceChildren();

  for (const evidence of row.source_evidence || []) {
    elements.detailEvidence.append(makeElement("li", "", evidence));
  }

  const hasDraft = Boolean(row.reply_draft);
  elements.draftReview.hidden = !hasDraft;
  if (hasDraft) {
    elements.detailDraft.textContent = row.reply_draft;
    updateApprovalLabel();
  }

  elements.detailPanel.hidden = false;
  elements.detailPanel.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

function closeDetail() {
  elements.detailPanel.hidden = true;
  selectedRow = null;
}

function renderRows() {
  if (!queue) return;

  const query = elements.search.value.trim().toLowerCase();
  const action = elements.filter.value;
  const rows = queue.rows.filter((row) => {
    const matchesAction = action === "all" || row.action === action;
    const matchesSearch = !query || searchableText(row).includes(query);
    return matchesAction && matchesSearch;
  });

  elements.queueBody.replaceChildren();
  elements.emptyState.hidden = rows.length !== 0;
  elements.visibleCount.textContent = `${rows.length} of ${queue.rows.length} messages`;

  for (const row of rows) {
    const tableRow = document.createElement("tr");
    tableRow.className = "clickable-row";
    tableRow.tabIndex = 0;
    tableRow.setAttribute("role", "button");
    tableRow.setAttribute("aria-label", `Inspect ${row.message_id}`);
    tableRow.addEventListener("click", () => openDetail(row));
    tableRow.addEventListener("keydown", (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        openDetail(row);
      }
    });

    const idCell = document.createElement("td");
    idCell.append(makeElement("span", "message-id", row.message_id));

    const classificationCell = document.createElement("td");
    classificationCell.append(
      makeElement("span", "category", row.category.replaceAll("_", " ")),
      makeElement("span", "risk", `${row.risk} risk`),
    );

    const actionCell = document.createElement("td");
    actionCell.append(makeActionPill(row.action));

    const ticketCell = document.createElement("td");
    ticketCell.append(
      row.matched_ticket
        ? makeElement("span", "ticket-id", row.matched_ticket)
        : makeElement("span", "muted-cell", "—"),
    );

    const reasonCell = document.createElement("td");
    reasonCell.textContent = row.reason;

    tableRow.append(idCell, classificationCell, actionCell, ticketCell, reasonCell);
    elements.queueBody.append(tableRow);
  }
}

async function playDemo() {
  elements.runButton.disabled = true;
  elements.runButton.textContent = "Playing sample review…";
  elements.runStatus.textContent = "Replaying the committed sample run…";
  elements.loadStatus.textContent = "Loading…";
  elements.queueSection.hidden = true;
  elements.errorState.hidden = true;
  closeDetail();
  approvedDrafts.clear();
  elements.summary.replaceChildren(
    makeElement("div", "summary-placeholder", "Preparing the sample review…"),
  );
  resetSteps();

  try {
    setStepState("snapshot", "active");
    const response = await fetch("output/review-queue.json", { cache: "no-store" });
    if (!response.ok) throw new Error(`Queue request failed: ${response.status}`);
    const nextQueue = await response.json();
    setStepState("snapshot", "complete");

    setStepState("evidence", "active");
    elements.runStatus.textContent = "Checking ticket matches and safety evidence…";
    await sleep(450);
    setStepState("evidence", "complete");

    setStepState("decisions", "active");
    elements.runStatus.textContent = "Reviewing all 24 message decisions…";
    await sleep(550);
    setStepState("decisions", "complete");

    setStepState("queue", "active");
    elements.runStatus.textContent = "Opening the human-review queue…";
    await sleep(350);
    queue = nextQueue;
    renderSummary(queue);
    renderRows();
    elements.queueSection.hidden = false;
    setStepState("queue", "complete");
    elements.loadStatus.textContent = "Queue ready";
    elements.runStatus.textContent = "Sample review complete — inspect any row below.";
  } catch (error) {
    console.error(error);
    setStepState("snapshot", "error");
    elements.loadStatus.textContent = "Load failed";
    elements.runStatus.textContent = "The sample review could not load. Try again.";
    elements.queueSection.hidden = false;
    elements.errorState.hidden = false;
  } finally {
    elements.runButton.disabled = false;
    elements.runButton.textContent = "Replay sample review";
  }
}

elements.runButton.addEventListener("click", playDemo);
elements.search.addEventListener("input", renderRows);
elements.filter.addEventListener("change", renderRows);
elements.closeDetail.addEventListener("click", closeDetail);
elements.approveDraft.addEventListener("click", () => {
  if (!selectedRow || !selectedRow.reply_draft) return;
  const messageId = selectedRow.message_id;
  if (approvedDrafts.has(messageId)) approvedDrafts.delete(messageId);
  else approvedDrafts.add(messageId);
  updateApprovalLabel();
});
