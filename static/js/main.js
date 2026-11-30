const folderPathInput = document.getElementById("folder-path");
const previewButton = document.getElementById("preview-button");
const previewResults = document.getElementById("preview-results");
const organizeButton = document.getElementById("organize-button");

let currentFolderPath = null;


previewButton.addEventListener("click", async () => {
    const folderPath = folderPathInput.value.trim();

    currentFolderPath = null;
    organizeButton.disabled = true;

    if (!folderPath) {
        previewResults.textContent = "Please enter a folder path.";
        return;
    }

    previewResults.textContent = "Scanning folder...";

    try {
        const response = await fetch("/api/preview", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                folder_path: folderPath,
            }),
        });

        const result = await response.json();

        if (!response.ok) {
            previewResults.textContent = result.detail;
            return;
        }

        displayPreview(result);
        currentFolderPath = result.folder_path;
        organizeButton.disabled = false;

    } catch (error) {
        previewResults.textContent =
            "An error occurred while connecting to the server.";

        console.error(error);
    }
});



function displayPreview(result) {
    previewResults.replaceChildren();

    // Folder information
    const folderInfo = document.createElement("p");
    folderInfo.className = "text-muted";

    folderInfo.textContent =
        `Folder: ${result.folder_path} | Files found: ${result.total_files}`;

    previewResults.appendChild(folderInfo);

    // Empty folder message
    if (result.total_files === 0) {
        const emptyMessage = document.createElement("p");
        emptyMessage.className = "text-center text-muted py-3";
        emptyMessage.textContent = "No files found in this folder.";

        previewResults.appendChild(emptyMessage);
        return;
    }

    // Group files by category
    const groupedFiles = {};

    result.files.forEach((file) => {
        if (!groupedFiles[file.category]) {
            groupedFiles[file.category] = [];
        }

        groupedFiles[file.category].push(file);
    });

    // Display each category
    Object.entries(groupedFiles).forEach(([category, files]) => {
        const section = document.createElement("section");
        section.className = "mb-4";

        const heading = document.createElement("h3");
        heading.className = "h5 mb-3";
        heading.textContent = `${category} (${files.length})`;

        section.appendChild(heading);

        const table = document.createElement("table");
        table.className = "table table-striped table-hover";

        const thead = document.createElement("thead");
        const headerRow = document.createElement("tr");

        ["File name", "Extension"].forEach((headerText) => {
            const th = document.createElement("th");
            th.scope = "col";
            th.textContent = headerText;
            headerRow.appendChild(th);
        });

        thead.appendChild(headerRow);
        table.appendChild(thead);

        const tbody = document.createElement("tbody");

        files.forEach((file) => {
            const row = document.createElement("tr");

            const nameCell = document.createElement("td");
            nameCell.textContent = file.name;

            const extensionCell = document.createElement("td");
            extensionCell.textContent = file.extension || "—";

            row.append(nameCell, extensionCell);
            tbody.appendChild(row);
        });

        table.appendChild(tbody);
        section.appendChild(table);

        previewResults.appendChild(section);
    });
}


organizeButton.addEventListener("click", async () => {
    if (!currentFolderPath) {
        return;
    }

    const confirmed = confirm(
        `Are you sure you want to organize files in:\n${currentFolderPath}?`
    );

    if (!confirmed) {
        return;
    }

    organizeButton.disabled = true;
    organizeButton.textContent = "Organizing...";

    try {
        const response = await fetch("/api/organize", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                folder_path: currentFolderPath,
            }),
        });

        const result = await response.json();

        if (!response.ok) {
            previewResults.textContent = result.detail;
            return;
        }

        displayOrganizeReport(result);

    } catch (error) {
        previewResults.textContent =
            "An error occurred while connecting to the server.";

        console.error(error);

    } finally {
    organizeButton.disabled = !currentFolderPath;
    organizeButton.textContent = "Organize files";
    }
});


function displayOrganizeReport(result) {
    previewResults.replaceChildren();

    // Report heading
    const heading = document.createElement("h3");
    heading.className = "h4 mb-3";
    heading.textContent = "Organization completed";

    previewResults.appendChild(heading);

    // Summary
    const summary = document.createElement("div");
    summary.className = "row g-3 mb-4";

    const statistics = [
        {
            label: "Moved",
            count: result.moved.length,
            color: "success",
        },
        {
            label: "Skipped",
            count: result.skipped.length,
            color: "warning",
        },
        {
            label: "Errors",
            count: result.errors.length,
            color: "danger",
        },
    ];

    statistics.forEach((stat) => {
        const column = document.createElement("div");
        column.className = "col-md-4";

        const card = document.createElement("div");
        card.className = `card border-${stat.color}`;

        const cardBody = document.createElement("div");
        cardBody.className = "card-body text-center";

        const count = document.createElement("h4");
        count.className = `text-${stat.color}`;
        count.textContent = stat.count;

        const label = document.createElement("p");
        label.className = "mb-0";
        label.textContent = stat.label;

        cardBody.append(count, label);
        card.appendChild(cardBody);
        column.appendChild(card);
        summary.appendChild(column);
    });

    previewResults.appendChild(summary);

    // Details
    const sections = [
        {
            title: "Moved files",
            files: result.moved,
            getDescription: (file) => `${file.name} → ${file.category}`,
        },
        {
            title: "Skipped files",
            files: result.skipped,
            getDescription: (file) => `${file.name}: ${file.reason}`,
        },
        {
            title: "Errors",
            files: result.errors,
            getDescription: (file) => `${file.name}: ${file.reason}`,
        },
    ];

    sections.forEach((section) => {
        if (section.files.length === 0) {
            return;
        }

        const sectionHeading = document.createElement("h4");
        sectionHeading.className = "h5 mt-4";
        sectionHeading.textContent = section.title;

        previewResults.appendChild(sectionHeading);

        const list = document.createElement("ul");
        list.className = "list-group";

        section.files.forEach((file) => {
            const item = document.createElement("li");
            item.className = "list-group-item";
            item.textContent = section.getDescription(file);

            list.appendChild(item);
        });

        previewResults.appendChild(list);
    });

    // Update folder path state
    currentFolderPath = null;
}
