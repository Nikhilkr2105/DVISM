console.log("JS Loaded ✅");

let alertAudio = new Audio("/alert.mp3");

// unlock audio
document.addEventListener("click", () => {
    alertAudio.play().then(() => {
        alertAudio.pause();
        alertAudio.currentTime = 0;
    }).catch(() => {});
}, { once: true });


async function setMode(mode) {
    await fetch(`/set_mode/${mode}`);
    location.reload();
}


// STATUS
async function updateStatus() {
    try {
        const res = await fetch("/status");
        const data = await res.json();

        const box = document.getElementById("statusBox");
        const alertMsg = document.getElementById("alertMsg");

        if (data.status === "SAFE") {
            box.innerText = "SAFE";
            box.className = "safe";
            alertMsg.innerText = "All safety protocols followed ✅";
        } else {
            box.innerText = "UNSAFE";
            box.className = "unsafe";
            alertMsg.innerText = "⚠️ Helmet missing!";

            alertAudio.currentTime = 0;
            alertAudio.play().catch(() => {});
        }

    } catch {}
}


// COUNTS
async function updateCounts() {
    try {
        const res = await fetch("/counts");
        const data = await res.json();

        document.getElementById("worker").innerText =
            `Total: ${data.total} | Unsafe: ${data.unsafe}`;

    } catch {}
}


// HISTORY
async function updateHistory() {
    try {
        const res = await fetch("/history");
        const data = await res.json();

        const list = document.getElementById("historyList");
        list.innerHTML = "";

        data.history.forEach(item => {
            const li = document.createElement("li");
            li.innerText = item;
            list.appendChild(li);
        });

    } catch {}
}


// AUTO UPDATE
setInterval(updateStatus, 2000);
setInterval(updateCounts, 2000);
setInterval(updateHistory, 2000);