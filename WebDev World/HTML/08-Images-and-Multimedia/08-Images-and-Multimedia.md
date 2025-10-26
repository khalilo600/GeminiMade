# 08 - Images and Multimedia

Images and multimedia (audio, video) are crucial for creating engaging and informative web pages. HTML provides specific tags to embed these types of content.

## Images (`<img>`):

The `<img>` tag is used to embed an image in an HTML page. It is a self-closing tag.

```html
<img src="path/to/image.jpg" alt="Description of the image" width="500" height="300">
```

- `src`: Specifies the path to the image.
- `alt`: Provides alternative text for the image, important for accessibility and when the image cannot be displayed.
- `width` and `height`: Specifies the dimensions of the image.

## Audio (`<audio>`):

The `<audio>` tag is used to embed sound content in documents.

```html
<audio controls>
  <source src="path/to/audio.mp3" type="audio/mpeg">
  Your browser does not support the audio element.
</audio>
```

- `controls`: Adds audio controls (play, pause, volume).
- `<source>`: Allows you to specify alternative audio files which the browser can choose from.

## Video (`<video>`):

The `<video>` tag is used to embed video content in documents.

```html
<video width="320" height="240" controls>
  <source src="path/to/movie.mp4" type="video/mp4">
  Your browser does not support the video tag.
</video>
```

- `controls`: Adds video controls (play, pause, volume, fullscreen).
- `width` and `height`: Specifies the dimensions of the video.
- `<source>`: Allows you to specify alternative video files.

## What you will learn:

- How to embed images using the `<img>` tag.
- The importance of the `alt` attribute for images.
- How to embed audio using the `<audio>` tag.
- How to embed video using the `<video>` tag.
- Basic attributes for controlling multimedia playback.

## Further Reading:

- [MDN Web Docs: <img> The Image Embed element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/img)
- [MDN Web Docs: <audio> The Embed Audio element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/audio)
- [MDN Web Docs: <video> The Video Embed element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/video)