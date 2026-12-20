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
  search: document.querySelector("#search"),
  filter: document.querySelector("#action-filter"),
  visibleCount: document.querySelector("#visible-count"),
  queueBody: document.querySelector("#queue-body"),
  emptyState: document.querySelector("#empty-state"),
  errorState: document.querySelector("#error-state"),
  loadStatus: document.querySelector("#load-status"),
};

let queue = null;

function labelFor(action) {
  return ACTION_LABELS[action] || action.replaceAll("_", " ");
}

function makeElement(tag, className, text) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (text !== undefined) element.textContent = text;
  return element;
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
  ].join(" ").toLowerCase();
}

function makeActionPill(action) {
  const pill = makeElement("span", "action-pill", labelFor(action));
  pill.dataset.action = action;
  return pill;
}

function renderRows() {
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

async function loadQueue() {
  try {
    const response = await fetch("output/review-queue.json", { cache: "no-store" });
    if (!response.ok) throw new Error(`Queue request failed: ${response.status}`);
    queue = await response.json();
    renderSummary(queue);
    renderRows();
    elements.loadStatus.textContent = "Queue loaded";
  } catch (error) {
    console.error(error);
    elements.loadStatus.textContent = "Load failed";
    elements.errorState.hidden = false;
  }
}

elements.search.addEventListener("input", renderRows);
elements.filter.addEventListener("change", renderRows);
loadQueue();
