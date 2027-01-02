---
layout: archive
permalink: /extrac/
title: "Extra Curricular"
author_profile: true
redirect_from: 
  - /extrac
---

<h2 class="news-heading">Music</h2>

Apart from academics, I am passionate about music and painting. I did my elementary training of Hindustani Classical Music and Rabindra-sangeet, from a very young age, and continued until my high school days. I also got several opportunities to perform live on stage, in front of local audiences, however not all of them could get video recorded. Below are a few links to my performances during my undergraduate studies at Jadavpur University!

<u><a href="https://www.youtube.com/watch?v=_fJtOZqibq4" rel="permalink"> Youtube: Aaoge Jab Tum performance</a></u>  
<u><a href="https://www.youtube.com/watch?v=rgapQ-iJ04I" rel="permalink"> Youtube: Shree Ganeshay Dheemahi performance</a></u>  

These days I am also learning to play the piano.

<h2 class="news-heading">Table Tennis</h2>

I also like to play Table Tennis! (Timo Boll is my favorite player). If you happen to be around Chicago and want to play a game or two, definitely let me know!

<h2 class="news-heading">Sketching</h2>

Some of my pencil sketches are here below!!!!!

<div class="sketch-carousel" aria-label="Pencil sketches">
  <div class="sketch-track">
    <figure class="sketch-slide"><img src="/paintings/Durga%20Thakur.jpg" alt="Pencil sketch: Durga Thakur" loading="lazy"><figcaption>Durga Thakur</figcaption></figure>
    <figure class="sketch-slide"><img src="/paintings/Emma%20Watson.jpg" alt="Pencil sketch: Emma Watson" loading="lazy"><figcaption>Emma Watson</figcaption></figure>
    <figure class="sketch-slide"><img src="/paintings/Goku.jpeg" alt="Pencil sketch: Goku" loading="lazy"><figcaption>Goku</figcaption></figure>
    <figure class="sketch-slide"><img src="/paintings/Water%20Droplets%20on%20Leaf.jpg" alt="Pencil sketch: Water Droplets on Leaf" loading="lazy"><figcaption>Water Droplets on Leaf</figcaption></figure>
    <figure class="sketch-slide"><img src="/paintings/Priyanka%20Chopra.jpg" alt="Pencil sketch: Priyanka Chopra" loading="lazy"><figcaption>Priyanka Chopra</figcaption></figure>
    <figure class="sketch-slide"><img src="/paintings/Minion.jpg" alt="Pencil sketch: Minion" loading="lazy"><figcaption>Minion</figcaption></figure>
  </div>
  <button type="button" class="sketch-btn prev" aria-label="Previous sketch">&#10094;</button>
  <button type="button" class="sketch-btn next" aria-label="Next sketch">&#10095;</button>
</div>
<div class="sketch-dots"></div>

<div class="instagram-row"><a class="instagram-link" href="https://instagram.com/ankan.creations" target="_blank" rel="noopener noreferrer"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm5 6.5A4.5 4.5 0 1 0 16.5 13 4.5 4.5 0 0 0 12 8.5zM18.7 6.2a1.1 1.1 0 1 0 1.1 1.1 1.1 1.1 0 0 0-1.1-1.1z"/></svg> More sketches on Instagram &rarr;</a></div>

<h2 class="news-heading">Gardening</h2>

At home, I have recently started some basic gardening with houseplants.

<h2 class="news-heading">Photography</h2>

I also enjoy photography, and I share my favourite shots on Instagram at <strong>@ankan.behind.the.lens</strong>. Come take a look!

<div class="instagram-row"><a class="instagram-link" href="https://www.instagram.com/ankan.behind.the.lens/" target="_blank" rel="noopener noreferrer"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm5 6.5A4.5 4.5 0 1 0 16.5 13 4.5 4.5 0 0 0 12 8.5zM18.7 6.2a1.1 1.1 0 1 0 1.1 1.1 1.1 1.1 0 0 0-1.1-1.1z"/></svg> More photos on Instagram &rarr;</a></div>

<script>
(function () {
  var track = document.querySelector('.sketch-track');
  if (!track) return;
  var slides = track.querySelectorAll('.sketch-slide');
  var dotsBox = document.querySelector('.sketch-dots');
  var dots = [];
  function current() { return Math.round(track.scrollLeft / track.clientWidth); }
  function go(i) {
    var n = slides.length;
    i = (i + n) % n;
    track.scrollTo({ left: i * track.clientWidth, behavior: 'smooth' });
  }
  slides.forEach(function (_, i) {
    var d = document.createElement('button');
    d.type = 'button';
    d.setAttribute('aria-label', 'Show sketch ' + (i + 1));
    d.addEventListener('click', function () { go(i); });
    dotsBox.appendChild(d);
    dots.push(d);
  });
  function mark() {
    var c = current();
    dots.forEach(function (d, i) { d.classList.toggle('active', i === c); });
  }
  track.addEventListener('scroll', function () { window.requestAnimationFrame(mark); });
  document.querySelector('.sketch-btn.prev').addEventListener('click', function () { go(current() - 1); });
  document.querySelector('.sketch-btn.next').addEventListener('click', function () { go(current() + 1); });
  mark();
})();
</script>
