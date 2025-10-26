# 07 - Lists and Keys

Rendering lists of items is a common task in React applications. Whether it's a list of products, users, or comments, React provides an efficient way to render collections of data. The concept of `keys` is crucial when rendering lists to help React identify which items have changed, are added, or are removed.

## Rendering Multiple Components:

You can build collections of elements and include them in JSX using curly braces `{}`. The most common way to render lists is by using the JavaScript `map()` array method.

```jsx
function NumberList(props) {
  const numbers = props.numbers;
  const listItems = numbers.map((number) =>
    <li>{number}</li>
  );
  return (
    <ul>{listItems}</ul>
  );
}

const numbers = [1, 2, 3, 4, 5];
// ReactDOM.createRoot(document.getElementById('root')).render(
//   <NumberList numbers={numbers} />
// );
```

## Keys:

`Keys` are special string attributes you need to include when creating lists of elements. They help React identify which items have changed, are added, or are removed. Keys should be given to the elements inside the array to give the elements a stable identity.

### Why Keys are Important:

-   **Performance:** React uses keys to efficiently update the UI. Without keys, React might re-render the entire list, which is inefficient. With keys, React can determine exactly which items need to be re-rendered, added, or removed.
-   **State Preservation:** Keys help React preserve the state of components. If a component has internal state (e.g., an input field's value), and the list reorders, React can correctly associate the state with the correct item.

### Rules for Keys:

1.  **Keys must be unique among siblings:** Keys only need to be unique among elements in the same array. They don't need to be globally unique.
2.  **Keys should be stable:** Don't use `Math.random()` or array index as keys if the list items can be reordered, added, or removed. A stable ID from your data is the best choice.

### Correct Usage of Keys:

```jsx
function ListItem(props) {
  // Correct! There is no need to specify the key here:
  return <li>{props.value}</li>;
}

function NumberListWithKeys(props) {
  const numbers = props.numbers;
  const listItems = numbers.map((number) =>
    // Correct! Key should be specified on the element directly inside map()
    <ListItem key={number.toString()} value={number} />
  );
  return (
    <ul>{listItems}</ul>
  );
}

// Example with unique IDs from data
const todos = [
  { id: 1, text: 'Learn React' },
  { id: 2, text: 'Build a project' },
  { id: 3, text: 'Deploy app' }
];

function TodoList(props) {
  const todos = props.todos;
  return (
    <ul>
      {todos.map(todo => (
        <li key={todo.id}>
          {todo.text}
        </li>
      ))}
    </ul>
  );
}
```

### When to Avoid Using Index as Key:

Using an item's index as a key is generally discouraged if:

-   The list items have an order that might change.
-   The list items can be added or removed.

If the list is static and will never change, using the index as a key is acceptable, but it's a good habit to use stable, unique IDs.

## What you will learn:

- How to render lists of items in React using the `map()` array method.
- The importance of `keys` when rendering lists.
- The rules for choosing and using `keys` effectively.
- The potential issues of using array index as a key in dynamic lists.

## Further Reading:

- [React Official Docs: Rendering Lists](https://react.dev/learn/rendering-lists)
- [W3Schools: React Lists](https://www.w3schools.com/react/react_lists.asp)