document.addEventListener('DOMContentLoaded', () => {
    const noteText = document.getElementById('noteText');
    const saveNoteBtn = document.getElementById('saveNoteBtn');
    const notesList = document.getElementById('notesList');

    let notes = JSON.parse(localStorage.getItem('notes')) || [];

    function saveNotes() {
        localStorage.setItem('notes', JSON.stringify(notes));
    }

    function renderNotes() {
        notesList.innerHTML = '';
        notes.forEach((note, index) => {
            const noteCard = document.createElement('div');
            noteCard.classList.add('note-card');
            noteCard.innerHTML = `
                <p>${note}</p>
                <div class="note-actions">
                    <button class="edit-btn" data-index="${index}">Edit</button>
                    <button class="delete-btn" data-index="${index}">Delete</button>
                </div>
            `;
            notesList.appendChild(noteCard);
        });
    }

    saveNoteBtn.addEventListener('click', () => {
        const newNote = noteText.value.trim();
        if (newNote) {
            notes.push(newNote);
            noteText.value = '';
            saveNotes();
            renderNotes();
        }
    });

    notesList.addEventListener('click', (e) => {
        if (e.target.classList.contains('delete-btn')) {
            const index = e.target.dataset.index;
            notes.splice(index, 1);
            saveNotes();
            renderNotes();
        } else if (e.target.classList.contains('edit-btn')) {
            const index = e.target.dataset.index;
            const updatedNote = prompt('Edit your note:', notes[index]);
            if (updatedNote !== null && updatedNote.trim() !== '') {
                notes[index] = updatedNote.trim();
                saveNotes();
                renderNotes();
            }
        }
    });

    renderNotes();
});