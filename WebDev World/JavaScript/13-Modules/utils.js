// utils.js: Contains a default export for a utility function.
const capitalize = (str) => {
  if (!str) return '';
  return str.charAt(0).toUpperCase() + str.slice(1);
};

export default capitalize;