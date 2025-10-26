# 10 - Transitions and Animations

CSS transitions and animations allow you to create dynamic and engaging user interfaces by smoothly changing property values over time. Transitions are simpler, typically involving a single state change, while animations offer more complex, multi-step sequences.

## CSS Transitions:

Transitions provide a way to control the speed of animation when changing CSS properties. Instead of an abrupt change, the change happens smoothly over a specified duration.

- **`transition-property`:** Specifies the CSS property to which the transition should be applied (e.g., `width`, `background-color`, `all`).
- **`transition-duration`:** Specifies how long the transition will take to complete (e.g., `0.5s`, `200ms`).
- **`transition-timing-function`:** Specifies the speed curve of the transition (e.g., `ease`, `linear`, `ease-in`, `ease-out`, `ease-in-out`).
- **`transition-delay`:** Specifies a delay before the transition starts.

```css
.box {
  width: 100px;
  height: 100px;
  background-color: blue;
  transition-property: width, background-color;
  transition-duration: 1s, 0.5s;
  transition-timing-function: ease-in-out;
  transition-delay: 0.2s;
}

.box:hover {
  width: 200px;
  background-color: red;
}
```

- **`transition` shorthand:** `transition: [property] [duration] [timing-function] [delay];`

  ```css
  .box {
    transition: all 1s ease-in-out;
  }
  ```

## CSS Animations:

Animations allow you to create more complex, multi-step transitions using keyframes. You can define different styles at different stages of the animation.

1.  **Define Keyframes (`@keyframes` rule):** Create a set of styles for different stages of the animation.

    ```css
    @keyframes slidein {
      from {
        transform: translateX(0%);
      }
      50% {
        transform: translateX(50%);
        background-color: yellow;
      }
      to {
        transform: translateX(100%);
      }
    }
    ```

2.  **Apply Animation to an Element:** Use animation properties to link the keyframes to an element.

    - **`animation-name`:** Specifies the name of the `@keyframes` rule to use.
    - **`animation-duration`:** Specifies how long the animation should take to complete.
    - **`animation-timing-function`:** Specifies the speed curve of the animation.
    - **`animation-delay`:** Specifies a delay before the animation starts.
    - **`animation-iteration-count`:** Specifies how many times an animation should play (`infinite` for continuous).
    - **`animation-direction`:** Specifies whether an animation should play forwards, backwards, or alternate between the two.
    - **`animation-fill-mode`:** Specifies a style for the element when the animation is not playing (before it starts, after it ends, or both).
    - **`animation-play-state`:** Specifies whether the animation is running or paused.

    ```css
    .animated-box {
      width: 100px;
      height: 100px;
      background-color: blue;
      animation-name: slidein;
      animation-duration: 3s;
      animation-iteration-count: infinite;
      animation-direction: alternate;
    }
    ```

- **`animation` shorthand:** `animation: [name] [duration] [timing-function] [delay] [iteration-count] [direction] [fill-mode] [play-state];`

  ```css
  .animated-box {
    animation: slidein 3s ease-in-out infinite alternate;
  }
  ```

## What you will learn:

- How to create smooth state changes using CSS transitions.
- Defining multi-step animations with `@keyframes`.
- Applying various animation properties to control timing, iteration, and direction.
- Enhancing user experience with subtle and engaging visual effects.

## Further Reading:

- [MDN Web Docs: CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Transitions)
- [MDN Web Docs: CSS animations](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Animations)
- [W3Schools: CSS Animations](https://www.w3schools.com/css/css3_animations.asp)