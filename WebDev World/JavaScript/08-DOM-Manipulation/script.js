// script.js for 08-DOM-Manipulation

document.addEventListener('DOMContentLoaded', () => {
    const selectionOutput = document.getElementById('selectionOutput');

    // --- Element Selection --- 
    const selectElementsBtn = document.getElementById('selectElementsBtn');
    if (selectElementsBtn) {
        selectElementsBtn.addEventListener('click', () => {
            let outputContent = '<h4>Selection Results:</h4>';

            // getElementById
            const myIdElement = document.getElementById('myId');
            outputContent += `<p>getElementById('myId'): ${myIdElement ? myIdElement.textContent : 'Not Found'}</p>`;

            // getElementsByClassName
            const myClassElements = document.getElementsByClassName('myClass');
            outputContent += `<p>getElementsByClassName('myClass'): Found ${myClassElements.length} elements.</p>`;
            Array.from(myClassElements).forEach((el, index) => {
                outputContent += `<p>- Element ${index + 1}: ${el.textContent}</p>`;
            });

            // getElementsByTagName
            const divElements = document.getElementsByTagName('div');
            outputContent += `<p>getElementsByTagName('div'): Found ${divElements.length} elements.</p>`;

            // querySelector
            const firstDiv = document.querySelector('div');
            outputContent += `<p>querySelector('div'): ${firstDiv ? firstDiv.textContent.substring(0, 30) + '...' : 'Not Found'}</p>`;

            const specificElement = document.querySelector('#myId.myClass');
            outputContent += `<p>querySelector('#myId.myClass'): ${specificElement ? specificElement.textContent : 'Not Found'}</p>`;

            // querySelectorAll
            const allParagraphs = document.querySelectorAll('p');
            outputContent += `<p>querySelectorAll('p'): Found ${allParagraphs.length} paragraphs.</p>`;

            selectionOutput.innerHTML = outputContent;
        });
    }

    // --- Element Modification ---
    const modifyElementsBtn = document.getElementById('modifyElementsBtn');
    const modifyMe = document.getElementById('modifyMe');
    const myImage = document.getElementById('myImage');
    const styleMe = document.getElementById('styleMe');

    if (modifyElementsBtn && modifyMe && myImage && styleMe) {
        modifyElementsBtn.addEventListener('click', () => {
            // innerHTML and textContent
            modifyMe.innerHTML = '<em>This text has been modified by innerHTML!</em>';
            // modifyMe.textContent = 'This text has been modified by textContent!'; // Would strip <em> tag

            // setAttribute
            myImage.setAttribute('src', 'https://via.placeholder.com/150/FF0000/FFFFFF?text=New+Image');
            myImage.setAttribute('alt', 'Dynamically changed image');

            // style property
            styleMe.style.color = 'white';
            styleMe.style.backgroundColor = '#007bff';
            styleMe.style.padding = '20px';

            // classList
            styleMe.classList.add('highlight');
            // To toggle it off after a few seconds
            setTimeout(() => {
                styleMe.classList.remove('highlight');
                styleMe.style.backgroundColor = ''; // Reset background
                styleMe.style.color = ''; // Reset color
                styleMe.style.padding = ''; // Reset padding
            }, 2000);
        });
    }

    // --- Creating and Removing Elements ---
    const createRemoveBtn = document.getElementById('createRemoveBtn');
    const containerForNewElements = document.getElementById('containerForNewElements');

    if (createRemoveBtn && containerForNewElements) {
        let newElementCount = 0;
        createRemoveBtn.addEventListener('click', () => {
            if (newElementCount < 3) { // Limit creation for demonstration
                // Create a new div element
                const newDiv = document.createElement('div');
                newDiv.textContent = `Dynamically created element ${++newElementCount}`;
                newDiv.style.marginTop = '10px';
                newDiv.style.padding = '5px';
                newDiv.style.border = '1px dashed #555';
                newDiv.id = `dynamic-div-${newElementCount}`;

                // Append the new div to the container
                containerForNewElements.appendChild(newDiv);
            } else {
                // Remove the last created element
                const lastChild = containerForNewElements.lastElementChild;
                if (lastChild && lastChild.id.startsWith('dynamic-div')) {
                    containerForNewElements.removeChild(lastChild);
                    newElementCount--;
                } else if (lastChild) {
                    // If the last child is not a dynamic div, remove the first dynamic one
                    const firstDynamic = document.querySelector('#containerForNewElements > [id^="dynamic-div"]');
                    if (firstDynamic) {
                        containerForNewElements.removeChild(firstDynamic);
                        newElementCount--;
                    }
                }
            }
        });
    }
});