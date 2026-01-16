// Show selected page
function showPage(pageId) {
    document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
    document.getElementById(pageId).classList.add('active');
}

// Load notes from LocalStorage and sort
function loadNotes() {
    let facultyNotes = JSON.parse(localStorage.getItem('faculty')) || [];
    let studentNotes = JSON.parse(localStorage.getItem('student')) || [];

    // Get selected sort options
    const facultySortValue = document.getElementById('facultySort')?.value || 'name';
    const studentSortValue = document.getElementById('studentSort')?.value || 'name';

    facultyNotes = sortArray(facultyNotes, facultySortValue);
    studentNotes = sortArray(studentNotes, studentSortValue);

    // Display faculty notes
    const facultyDiv = document.getElementById('facultyNotes');
    facultyDiv.innerHTML = '';
    facultyNotes.forEach(note => {
        const formattedDate = new Date(note.date).toLocaleString();
        facultyDiv.innerHTML += `
            <div class="note-card">
                <strong>${note.subject}</strong> - ${note.description}<br>
                <a href="${note.file_link}" target="_blank">Download</a><br>
                <small>Uploaded: ${formattedDate}</small>
            </div>`;
    });

    // Display student notes
    const studentDiv = document.getElementById('studentNotes');
    studentDiv.innerHTML = '';
    studentNotes.forEach(note => {
        const formattedDate = new Date(note.date).toLocaleString();
        studentDiv.innerHTML += `
            <div class="note-card">
                <strong>${note.subject}</strong> - ${note.description}<br>
                <a href="${note.file_link}" target="_blank">Download</a><br>
                <small>Uploaded: ${formattedDate}</small>
            </div>`;
    });
}

// Sort array by Name or Upload Date
function sortArray(arr, criteria) {
    let sortedArr = [...arr];
    if(criteria === 'name'){
        sortedArr.sort((a,b) => a.subject.toLowerCase().localeCompare(b.subject.toLowerCase()));
    } else if(criteria === 'upload'){
        // Sort newest first
        sortedArr.sort((a,b) => new Date(b.date) - new Date(a.date));
    }
    return sortedArr;
}

// Trigger sort when dropdown changes
function sortNotes(section){
    loadNotes();
}

// Save note to LocalStorage
document.addEventListener('DOMContentLoaded', () => {
    loadNotes();

    document.getElementById('noteForm').addEventListener('submit', function(e){
        e.preventDefault();

        const subject = document.getElementById('subject').value.trim();
        const role = document.getElementById('role').value;
        const file_link = document.getElementById('file_link').value.trim();
        const description = document.getElementById('description').value.trim();
        const date = new Date().toISOString(); // store ISO format for accurate sorting

        const note = {subject, file_link, description, date};

        if(role === 'Faculty'){
            let faculty = JSON.parse(localStorage.getItem('faculty')) || [];
            faculty.push(note);
            localStorage.setItem('faculty', JSON.stringify(faculty));
        } else {
            let student = JSON.parse(localStorage.getItem('student')) || [];
            student.push(note);
            localStorage.setItem('student', JSON.stringify(student));
        }

        this.reset();
        loadNotes();
        showPage('main');
    });
});

// 🌙 Dark Mode Toggle
const toggleBtn = document.getElementById("themeToggle");

function setTheme(mode) {
    if (mode === "dark") {
        document.body.classList.add("dark");
        toggleBtn.textContent = "☀️ Light Mode";
    } else {
        document.body.classList.remove("dark");
        toggleBtn.textContent = "🌙 Dark Mode";
    }
    localStorage.setItem("theme", mode);
}

// Load saved theme
const savedTheme = localStorage.getItem("theme") || "light";
setTheme(savedTheme);

// Toggle click
toggleBtn.addEventListener("click", () => {
    const current = document.body.classList.contains("dark") ? "dark" : "light";
    setTheme(current === "dark" ? "light" : "dark");
});