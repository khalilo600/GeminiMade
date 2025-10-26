# 17 - Introduction to Redux

Redux is an open-source JavaScript library for managing and centralizing application state. It is most commonly used with libraries like React or Angular for building user interfaces. Redux helps you write applications that behave consistently, run in different environments (client, server, and native), and are easy to test.

## Why Use Redux?

As applications grow, managing state across many components can become complex. Data might need to be passed down through many levels of components (prop drilling), or sibling components might need to communicate. Redux provides a predictable state container that helps solve these problems by centralizing the application's state.

## Core Concepts of Redux:

Redux follows three fundamental principles:

1.  **Single Source of Truth:** The state of your whole application is stored in an object tree within a single *store*.
2.  **State is Read-Only:** The only way to change the state is to emit an *action*, an object describing what happened.
3.  **Changes are Made with Pure Functions:** To specify how the state tree is transformed by actions, you write pure *reducers*.

## Redux Flow:

1.  **UI Dispatches an Action:** A user interaction (e.g., clicking a button) or an asynchronous event triggers an *action*.
2.  **Action is Sent to Reducer:** The action is dispatched to the Redux *store*.
3.  **Reducer Computes New State:** The *reducer* (a pure function) receives the current state and the action, and returns a *new state*.
4.  **Store Updates State:** The store saves the new state.
5.  **UI Updates:** Components subscribed to the store receive the new state and re-render.

## Key Redux Elements:

1.  **Store:**
    - Holds the application state.
    - Allows access to state via `getState()`.
    - Allows state to be updated via `dispatch(action)`.
    - Registers listeners via `subscribe(listener)`.

2.  **Actions:**
    - Plain JavaScript objects that describe *what happened*.
    - They must have a `type` property, which is typically a string constant.
    - They can optionally have a `payload` property with data.

    ```javascript
    const ADD_TODO = 'ADD_TODO';
    const TOGGLE_TODO = 'TOGGLE_TODO';

    function addTodo(text) {
      return {
        type: ADD_TODO,
        payload: { id: Date.now(), text, completed: false }
      };
    }

    function toggleTodo(id) {
      return {
        type: TOGGLE_TODO,
        payload: { id }
      };
    }
    ```

3.  **Reducers:**
    - Pure functions that take the current `state` and an `action` as arguments, and return a *new state*.
    - They must not mutate the original state directly.
    - They should not perform side effects (e.g., API calls, DOM manipulation).

    ```javascript
    const initialState = {
      todos: []
    };

    function todoReducer(state = initialState, action) {
      switch (action.type) {
        case ADD_TODO:
          return {
            ...state,
            todos: [...state.todos, action.payload]
          };
        case TOGGLE_TODO:
          return {
            ...state,
            todos: state.todos.map(todo =>
              todo.id === action.payload.id ? { ...todo, completed: !todo.completed } : todo
            )
          };
        default:
          return state;
      }
    }
    ```

## Basic Redux Setup:

```javascript
import { createStore } from 'redux';

// 1. Define Actions (as above)
// 2. Define Reducers (as above)

// 3. Create the Store
const store = createStore(todoReducer);

// 4. Subscribe to state changes (optional, for logging or direct UI updates)
store.subscribe(() => console.log(store.getState()));

// 5. Dispatch Actions
store.dispatch(addTodo("Learn Redux"));
store.dispatch(addTodo("Build a React app"));
store.dispatch(toggleTodo(store.getState().todos[0].id));
```

## Redux with React (React-Redux):

To connect Redux to React, you typically use the `react-redux` library, which provides:

-   **`Provider` component:** Makes the Redux store available to any nested components that need to access the Redux store.
-   **`useSelector` Hook:** Extracts data from the Redux store state.
-   **`useDispatch` Hook:** Dispatches actions to the Redux store.

## What you will learn:

- The problem that Redux solves in state management.
- The three core principles of Redux.
- The unidirectional data flow in Redux.
- The roles of the Store, Actions, and Reducers.
- How to set up a basic Redux store.
- An introduction to connecting Redux with React using `react-redux` (conceptually).

## Further Reading:

- [Redux Official Documentation](https://redux.js.org/)
- [W3Schools: React Redux](https://www.w3schools.com/react/react_redux_intro.asp)
- [Redux Toolkit](https://redux-toolkit.js.org/) (Recommended for modern Redux development)