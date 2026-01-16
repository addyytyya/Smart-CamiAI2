function check() {
    const day = document.getElementById("day").value;
    let time = document.getElementById("time").value.trim();
    const result = document.getElementById("result");

    result.innerHTML = "";

    if (!day || !time) {
        result.innerHTML = "<p style='color:red'>Please select day and time</p>";
        return;
    }

    // ✅ Fix dash issue (– → -)
    time = time.replace("–", "-").replace(" ", "");

    // Updated to port 8001
    fetch(`http://127.0.0.1:8001/empty-classes?day=${day}&time=${time}`)
        .then(res => res.json())
        .then(data => {

            const classes = data.empty_classes;

            if (!classes || classes.length === 0 || classes[0] === "") {
                result.innerHTML = "<p>No empty classrooms available</p>";
                return;
            }

            let html = "<h3>Available Classrooms</h3><ul>";

            classes.forEach(cls => {
                html += `<li>${cls}</li>`;
            });

            html += "</ul>";
            result.innerHTML = html;
        })
        .catch(() => {
            result.innerHTML = "<p style='color:red'>Server not reachable</p>";
        });
}

/* ===== THEME TOGGLE (your UI already supports it) ===== */
function toggleTheme() {
    document.body.classList.toggle("dark");

    localStorage.setItem(
        "theme",
        document.body.classList.contains("dark") ? "dark" : "light"
    );
}

// Load saved theme
if (localStorage.getItem("theme") === "dark") {
    document.body.classList.add("dark");
}