document.addEventListener('DOMContentLoaded', () => {
    const toolbar = document.querySelector('.toolbar');
    const editor = document.getElementById('editor');

    toolbar.addEventListener('click', (e) => {
        const button = e.target.closest('.tool-btn');
        if (button) {
            const command = button.dataset.command;
            if (command === 'createLink') {
                const url = prompt("Enter the URL:", "http://");
                if (url) {
                    document.execCommand(command, false, url);
                }
            } else {
                document.execCommand(command, false, null);
            }
            editor.focus();
        }
    });

    toolbar.addEventListener('change', (e) => {
        const select = e.target.closest('.tool-select');
        const colorInput = e.target.closest('.tool-color');

        if (select) {
            const command = select.dataset.command;
            document.execCommand(command, false, select.value);
            editor.focus();
        } else if (colorInput) {
            const command = colorInput.dataset.command;
            document.execCommand(command, false, colorInput.value);
            editor.focus();
        }
    });

    console.log("WYSIWYG Editor loaded!");
});