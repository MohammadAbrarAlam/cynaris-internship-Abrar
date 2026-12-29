"use strict";

// ==========================================
// 1. DOM ELEMENTS
// ==========================================

document.addEventListener("DOMContentLoaded", function() {

    const questionForm = document.getElementById("questionForm");
    const questionInput = document.getElementById("question");

    const loadingMessage = document.getElementById("loadingMessage");
    const answerBox = document.getElementById("answerBox");
    const answerElement = document.getElementById("answer");

    const errorBox = document.getElementById("errorBox");
    const submitButton = document.getElementById("submitBtn");


    // ==========================================
    // 2. CHECK IF QUESTION FORM EXISTS
    // ==========================================

    if (!questionForm) {
        return;
    }


    // ==========================================
    // 3. DISPLAY LOADING STATE
    // ==========================================

    function showLoading() {
        if (loadingMessage) {
            loadingMessage.hidden = false;
        }

        if (submitButton) {
            submitButton.disabled = true;
            submitButton.textContent = "Generating SQL...";
        }

        if (answerBox) {
            answerBox.hidden = true;
        }

        if (errorBox) {
            errorBox.hidden = true;
        }
    }


    // ==========================================
    // 4. HIDE LOADING STATE
    // ==========================================

    function hideLoading() {
        if (loadingMessage) {
            loadingMessage.hidden = true;
        }

        if (submitButton) {
            submitButton.disabled = false;
            submitButton.textContent = "Generate SQL";
        }
    }


    // ==========================================
    // 5. DISPLAY AI RESPONSE
    // ==========================================

    function displayAnswer(data) {
        if (!answerElement || !answerBox) {
            return;
        }

        const result = data.result ?? data.message ?? data;
        answerElement.replaceChildren();

        if (Array.isArray(result)) {
            let hasRenderedContent = false;

            result.forEach((component) => {
                const componentData = component?.data;
                if (
                    component?.type === "dataframe" &&
                    Array.isArray(componentData?.columns) &&
                    Array.isArray(componentData?.data)
                ) {
                    renderDataFrame(componentData);
                    hasRenderedContent = true;
                    return;
                }

                const text = componentData?.markdown ?? componentData?.content;
                if (typeof text === "string" && text.trim()) {
                    const summary = document.createElement("p");
                    summary.className = "ai-answer-summary";
                    summary.textContent = text;
                    answerElement.appendChild(summary);
                    hasRenderedContent = true;
                    return;
                }

                if (typeof componentData?.description === "string") {
                    const description = document.createElement("p");
                    description.className = "text-secondary";
                    description.textContent = componentData.description;
                    answerElement.appendChild(description);
                    hasRenderedContent = true;
                }
            });

            if (!hasRenderedContent) {
                answerElement.textContent = "The query returned no displayable results.";
            }
        } else {
            const summary = document.createElement("p");
            summary.className = "ai-answer-summary";
            summary.textContent =
                typeof result === "string" ? result : JSON.stringify(result, null, 2);
            answerElement.appendChild(summary);
        }

        answerBox.hidden = false;
    }

    function renderDataFrame(componentData) {
        const columns = componentData.columns.map((column, index) =>
            typeof column === "string" ?
                column :
                column.name ?? column.label ?? `Column ${index + 1}`
        );
        const rows = componentData.data;
        const valuesForRow = (row) =>
            Array.isArray(row) ? row : columns.map((column) => row?.[column]);

        if (columns.length === 1 && rows.length === 1) {
            const metric = document.createElement("div");
            metric.className = "ai-result-metric";

            const label = document.createElement("span");
            label.className = "ai-result-metric-label";
            label.textContent = columns[0];

            const value = document.createElement("strong");
            value.className = "ai-result-metric-value";
            value.textContent = formatCell(valuesForRow(rows[0])[0]);

            metric.append(label, value);
            answerElement.appendChild(metric);
            return;
        }

        const section = document.createElement("section");
        section.className = "ai-result-table";

        const heading = document.createElement("h6");
        heading.className = "fw-semibold mb-2";
        heading.textContent = componentData.title || "Query results";
        section.appendChild(heading);

        const wrapper = document.createElement("div");
        wrapper.className = "table-responsive";
        const table = document.createElement("table");
        table.className = "table table-sm table-striped table-bordered mb-0";

        const thead = document.createElement("thead");
        const headerRow = document.createElement("tr");
        columns.forEach((column) => {
            const header = document.createElement("th");
            header.scope = "col";
            header.textContent = column;
            headerRow.appendChild(header);
        });
        thead.appendChild(headerRow);
        table.appendChild(thead);

        const tbody = document.createElement("tbody");
        rows.slice(0, 20).forEach((row) => {
            const tableRow = document.createElement("tr");
            valuesForRow(row).forEach((value) => {
                const cell = document.createElement("td");
                cell.textContent = formatCell(value);
                tableRow.appendChild(cell);
            });
            tbody.appendChild(tableRow);
        });
        table.appendChild(tbody);
        wrapper.appendChild(table);
        section.appendChild(wrapper);
        answerElement.appendChild(section);
    }

    function formatCell(value) {
        if (value == null) {
            return "—";
        }
        return typeof value === "object" ? JSON.stringify(value) : String(value);
    }


    // ==========================================
    // 6. DISPLAY ERROR MESSAGE
    // ==========================================

    function displayError(message) {
        if (!errorBox) {
            return;
        }

        errorBox.textContent = message;
        errorBox.hidden = false;
    }


    // ==========================================
    // 7. SEND QUESTION TO FLASK API
    // ==========================================

    async function generateSQL(question) {

        const response = await fetch("/cia/sql-analyst", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })
        });

        const contentType = response.headers.get("content-type") || "";
        if (!contentType.includes("application/json")) {
            throw new Error(
                `Server returned a non-JSON response (HTTP ${response.status}).`
            );
        }

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.error || data.message || "Unable to generate SQL."
            );
        }

        return data;
    }


    // ==========================================
    // 8. FORM SUBMISSION
    // ==========================================

    questionForm.addEventListener("submit", async function(event) {

        event.preventDefault();

        const question = questionInput.value.trim();

        if (!question) {
            displayError("Please enter a question.");
            return;
        }

        showLoading();

        try {

            const data = await generateSQL(question);

            displayAnswer(data);

            console.log("AI Response:", data);

        } catch (error) {

            console.error("SQL Generation Error:", error);

            displayError(error.message);

        } finally {

            hideLoading();

        }

    });

});