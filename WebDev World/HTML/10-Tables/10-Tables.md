# 10 - Tables

HTML tables are used to display tabular data, which means data presented in rows and columns. While tables were once used for page layout, their primary purpose now is to structure data.

## Basic Table Structure:

A basic HTML table consists of the `<table>` element, `<tr>` for table rows, `<th>` for table headers, and `<td>` for table data.

```html
<table>
  <tr>
    <th>Company</th>
    <th>Contact</th>
    <th>Country</th>
  </tr>
  <tr>
    <td>Alfreds Futterkiste</td>
    <td>Maria Anders</td>
    <td>Germany</td>
  </tr>
  <tr>
    <td>Centro comercial Moctezuma</td>
    <td>Francisco Chang</td>
    <td>Mexico</td>
  </tr>
</table>
```

## Table Elements:

- `<table>`: Defines the entire table.
- `<thead>`: Groups the header content in a table.
- `<tbody>`: Groups the body content in a table.
- `<tfoot>`: Groups the footer content in a table.
- `<tr>`: Defines a table row.
- `<th>`: Defines a header cell in a table.
- `<td>`: Defines a standard data cell in a table.
- `<caption>`: Defines a table caption.
- `colspan`: An attribute for `<th>` or `<td>` that specifies the number of columns a cell should span.
- `rowspan`: An attribute for `<th>` or `<td>` that specifies the number of rows a cell should span.

## What you will learn:

- How to create basic HTML tables.
- Structuring tables with `<thead>`, `<tbody>`, and `<tfoot>`.
- Using `<th>` for table headers and `<td>` for data cells.
- Spanning rows and columns with `rowspan` and `colspan` attributes.
- Adding captions to tables.

## Further Reading:

- [MDN Web Docs: HTML tables](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/table)