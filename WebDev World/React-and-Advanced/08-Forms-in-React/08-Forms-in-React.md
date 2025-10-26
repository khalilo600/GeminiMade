# 08 - Forms in React

Handling forms in React involves managing the state of form inputs and controlling their behavior. React uses a concept called "controlled components" to manage form data, where form elements' values are controlled by React state.

## Controlled Components:

In HTML, form elements like `<input>`, `<textarea>`, and `<select>` typically maintain their own state and update it based on user input. In React, a "controlled component" is an input form element whose value is controlled by React state. This means React state is the "single source of truth" for the input's value.

### How it Works:

1.  The input's value is set by the component's state.
2.  An `onChange` event handler updates the component's state whenever the input value changes.

```jsx
import React, { useState } from 'react';

function NameForm() {
  const [name, setName] = useState('');

  const handleChange = (event) => {
    setName(event.target.value); // Update state with new input value
  };

  const handleSubmit = (event) => {
    event.preventDefault(); // Prevent default form submission behavior
    alert('A name was submitted: ' + name);
    setName(''); // Clear the input after submission
  };

  return (
    <form onSubmit={handleSubmit}>
      <label>
        Name:
        <input type="text" value={name} onChange={handleChange} />
      </label>
      <button type="submit">Submit</button>
    </form>
  );
}
```

## Handling Multiple Inputs:

When you have multiple controlled input elements, you can handle them with a single event handler by adding a `name` attribute to each input and using `event.target.name` and `event.target.value`.

```jsx
import React, { useState } from 'react';

function ReservationForm() {
  const [reservation, setReservation] = useState({
    isGoing: true,
    numberOfGuests: 2
  });

  const handleInputChange = (event) => {
    const target = event.target;
    const value = target.type === 'checkbox' ? target.checked : target.value;
    const name = target.name;

    setReservation({
      ...reservation, // Copy existing state
      [name]: value   // Update the specific field
    });
  };

  return (
    <form>
      <label>
        Is going:
        <input
          name="isGoing"
          type="checkbox"
          checked={reservation.isGoing}
          onChange={handleInputChange} />
      </label>
      <br />
      <label>
        Number of guests:
        <input
          name="numberOfGuests"
          type="number"
          value={reservation.numberOfGuests}
          onChange={handleInputChange} />
      </label>
      <p>Is going: {reservation.isGoing ? 'Yes' : 'No'}</p>
      <p>Number of guests: {reservation.numberOfGuests}</p>
    </form>
  );
}
```

## The `<textarea>` Tag:

In HTML, `<textarea>`'s value is typically set by its children. In React, it's a controlled component, and its value is set by the `value` prop.

```jsx
function EssayForm() {
  const [value, setValue] = useState('Please write an essay about your favorite DOM element.');

  const handleChange = (event) => {
    setValue(event.target.value);
  };

  return (
    <form>
      <label>
        Essay:
        <textarea value={value} onChange={handleChange} />
      </label>
      <p>You typed: {value}</p>
    </form>
  );
}
```

## The `<select>` Tag:

In HTML, `<select>` creates a dropdown list. In React, it's also a controlled component, and the selected option is set by the `value` prop on the `select` tag.

```jsx
function FlavorForm() {
  const [value, setValue] = useState('coconut');

  const handleChange = (event) => {
    setValue(event.target.value);
  };

  return (
    <form>
      <label>
        Pick your favorite flavor:
        <select value={value} onChange={handleChange}>
          <option value="grapefruit">Grapefruit</option>
          <option value="lime">Lime</option>
          <option value="coconut">Coconut</option>
          <option value="mango">Mango</option>
        </select>
      </label>
      <p>Selected flavor: {value}</p>
    </form>
  );
}
```

## Uncontrolled Components (Briefly):

While controlled components are the recommended way, you can also use "uncontrolled components" where form data is handled by the DOM itself. This typically involves using a `ref` to get form values directly from the DOM. This approach is generally less React-idiomatic and harder to manage for complex forms.

## What you will learn:

- The concept of controlled components in React forms.
- How to manage input values using component state and `onChange` handlers.
- Handling multiple input fields efficiently with a single handler.
- Working with `<textarea>` and `<select>` elements as controlled components.
- The basics of form submission in React.

## Further Reading:

- [React Official Docs: Forms](https://react.dev/learn/managing-state#forms)
- [W3Schools: React Forms](https://www.w3schools.com/react/react_forms.asp)