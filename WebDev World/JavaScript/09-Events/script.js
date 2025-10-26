// script.js for 09-Events

document.addEventListener('DOMContentLoaded', () => {
    const clickOutput = document.getElementById('clickOutput');
    const kbOutput = document.getElementById('keyboardOutput');
    const formOutput = document.getElementById('formOutput');
    const eventObjectOutput = document.getElementById('eventObjectOutput');
    const propagationOutput = document.getElementById('propagationOutput');
    const stopPropStatus = document.getElementById('stopPropStatus');

    // --- addEventListener() --- 
    const myButton = document.getElementById('myButton');
    let clickCount = 0;
    if (myButton) {
        myButton.addEventListener('click', () => {
            clickCount++;
            clickOutput.textContent = `Button clicked ${clickCount} time(s)!`;
        });

        myButton.addEventListener('click', () => {
            myButton.style.backgroundColor = '#6c757d';
            setTimeout(() => {
                myButton.style.backgroundColor = '';
            }, 200);
        });
    }

    // --- Mouse Events --- 
    const hoverBox = document.getElementById('hoverBox');
    if (hoverBox) {
        hoverBox.addEventListener('mouseover', () => {
            document.getElementById('mouseOutput').textContent = 'Mouse entered the box!';
        });
        hoverBox.addEventListener('mouseout', () => {
            document.getElementById('mouseOutput').textContent = 'Mouse left the box!';
        });
    }

    // --- Keyboard Events --- 
    const myInput = document.getElementById('myInput');
    if (myInput) {
        myInput.addEventListener('keydown', (event) => {
            kbOutput.textContent = `Key Down: ${event.key} (Code: ${event.code})`;
        });
        myInput.addEventListener('keyup', (event) => {
            // kbOutput.textContent += ` | Key Up: ${event.key}`;
        });
    }

    // --- Form Events --- 
    const myForm = document.getElementById('myForm');
    const nameInput = document.getElementById('nameInput');
    if (myForm && nameInput) {
        myForm.addEventListener('submit', (event) => {
            event.preventDefault(); // Prevent default form submission
            formOutput.textContent = `Form submitted! Name: ${nameInput.value}. (Default prevented)`;
            nameInput.value = ''; // Clear input
        });

        nameInput.addEventListener('change', () => {
            formOutput.textContent = `Name input changed to: ${nameInput.value}`; 
        });
    }

    // --- The Event Object --- 
    const eventObjectButton = document.getElementById('eventObjectButton');
    if (eventObjectButton) {
        eventObjectButton.addEventListener('click', (event) => {
            let objOutput = `
Event Type: ${event.type}
Target Element: ${event.target.tagName} (${event.target.id || event.target.className})
Mouse X, Y: (${event.clientX}, ${event.clientY})
Shift Key Pressed: ${event.shiftKey}
            `;
            eventObjectOutput.textContent = objOutput;
        });
    }

    // --- Event Propagation --- 
    const grandparent = document.getElementById('grandparent');
    const parent = document.getElementById('parent');
    const child = document.getElementById('child');

    let stopPropagationEnabled = false;
    const stopPropButton = document.getElementById('stopPropButton');
    if(stopPropButton) {
        stopPropButton.addEventListener('click', () => {
            stopPropagationEnabled = !stopPropagationEnabled;
            stopPropStatus.textContent = stopPropagationEnabled ? 'ON' : 'OFF';
            propagationOutput.innerHTML = ''; // Clear previous output
        });
    }

    const logEvent = (elementName, eventType, event) => {
        let message = `Event: ${eventType} on ${elementName}`; 
        if(stopPropagationEnabled && elementName === 'child' && eventType === 'click') {
            event.stopPropagation();
            message += ' (Propagation Stopped!) '
        }
        propagationOutput.innerHTML += `<p>${message}</p>`;
    };

    if (grandparent && parent && child) {
        // Bubbling Phase (default behavior of addEventListener)
        grandparent.addEventListener('click', (event) => logEvent('Grandparent', 'click (bubble)', event));
        parent.addEventListener('click', (event) => logEvent('Parent', 'click (bubble)', event));
        child.addEventListener('click', (event) => logEvent('Child', 'click (bubble)', event));

        // Capturing Phase (third argument = true)
        grandparent.addEventListener('click', (event) => logEvent('Grandparent', 'click (capture)', event), true);
        parent.addEventListener('click', (event) => logEvent('Parent', 'click (capture)', event), true);
        child.addEventListener('click', (event) => logEvent('Child', 'click (capture)', event), true);
    }
});