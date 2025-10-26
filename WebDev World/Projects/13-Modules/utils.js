// utils.js

export function greet(name) {
    return `Hello, ${name} from utils.js!`;
}

export function capitalize(str) {
    if (!str) return '';
    return str.charAt(0).toUpperCase() + str.slice(1).toLowerCase();
}