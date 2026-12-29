/* Load the YouTube player only when the visitor asks for it. */
document.addEventListener('click', function (event) {
  var button = event.target.closest('.video-facade');
  if (!button) return;
  var id = button.getAttribute('data-video-id');
  if (!id) return;
  var frame = document.createElement('iframe');
  frame.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) +
    '?autoplay=1&rel=0&modestbranding=1&playsinline=1';
  frame.title = button.getAttribute('data-video-title') || 'Video';
  frame.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
  frame.allowFullscreen = true;
  button.replaceWith(frame);
});
