const membersContainer = document.getElementById("membersContainer");
const availableCount = document.getElementById("availableCount");
const errorMessage = document.getElementById("errorMessage");

let members = [];

async function loadMembers() {
    try {
        const response = await fetch("/members");

        if (!response.ok) {
            throw new Error("Unable to load team members");
        }

        members = await response.json();

        renderMembers();

    } catch (error) {
        membersContainer.textContent = "Unable to load team members.";
        errorMessage.textContent = error.message;
    }
}

function renderMembers() {
    membersContainer.innerHTML = "";

    const available = members.filter(
        member => Boolean(member.available)
    ).length;

    availableCount.textContent = `${available} / ${members.length}`;

    members.forEach(member => {
        const isAvailable = Boolean(member.available);

        const card = document.createElement("div");

        card.className = `member-card ${
            isAvailable ? "available" : "unavailable"
        }`;

        card.innerHTML = `
            <h3>${member.name}</h3>
            <p>${member.role}</p>

            <div class="status-row">
                <span class="status-text">
                    ${isAvailable ? "Available" : "Unavailable"}
                </span>

                <label class="switch">
                    <input
                        type="checkbox"
                        ${isAvailable ? "checked" : ""}
                        aria-label="Change availability for ${member.name}"
                    >
                    <span class="slider"></span>
                </label>
            </div>
        `;

        const toggle = card.querySelector("input");

        toggle.addEventListener("change", () => {
            updateAvailability(member, toggle);
        });

        membersContainer.appendChild(card);
    });
}

async function updateAvailability(member, toggle) {
    const previousStatus = Boolean(member.available);
    const newStatus = toggle.checked;

    toggle.disabled = true;
    errorMessage.textContent = "";

    try {
        const response = await fetch(`/members/${member.id}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                available: newStatus
            })
        });

        if (!response.ok) {
            throw new Error("Failed to update availability");
        }

        const result = await response.json();

        if (result.available !== newStatus) {
            throw new Error("Server confirmation mismatch");
        }

        member.available = result.available;

        renderMembers();

    } catch (error) {
        toggle.checked = previousStatus;
        toggle.disabled = false;

        errorMessage.textContent =
            "Unable to update availability. Please try again.";
    }
}

loadMembers();
