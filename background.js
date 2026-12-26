// Moving background: slow cipher characters that follow the mouse
(function () {
  const canvas = document.createElement('canvas');
  const ctx = canvas.getContext('2d');
  canvas.setAttribute('aria-hidden', 'true');
  canvas.style.cssText = 'position:fixed;top:0;left:0;width:100%;height:100%;z-index:-1;pointer-events:none';
  document.body.prepend(canvas);

  const chars = 'ABCDEF0123456789#%&=+?';
  const colors = ['120,216,232', '120,216,232', '233,189,112'];
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const pick = () => chars[Math.floor(Math.random() * chars.length)];
  const mouse = { x: 0, y: 0, active: false };
  let w, h, items = [], glowX = 0, glowY = 0, shiftX = 0, shiftY = 0;

  function resize() {
    const ratio = Math.min(window.devicePixelRatio || 1, 2);
    w = window.innerWidth;
    h = window.innerHeight;
    canvas.width = w * ratio;
    canvas.height = h * ratio;
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    const count = Math.min(60, Math.round(w * h / 24000));
    items = Array.from({ length: count }, () => ({
      x: Math.random() * w,
      y: Math.random() * h,
      depth: 0.3 + Math.random() * 0.7,
      drift: (Math.random() - 0.5) * 0.15,
      char: pick(),
      color: colors[Math.floor(Math.random() * colors.length)]
    }));
    draw();
  }

  function draw() {
    ctx.clearRect(0, 0, w, h);

    // soft light under the mouse
    if (mouse.active) {
      const glow = ctx.createRadialGradient(glowX, glowY, 0, glowX, glowY, 220);
      glow.addColorStop(0, 'rgba(120,216,232,0.035)');
      glow.addColorStop(1, 'rgba(120,216,232,0)');
      ctx.fillStyle = glow;
      ctx.fillRect(glowX - 220, glowY - 220, 440, 440);
    }

    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    for (const p of items) {
      // nearer characters move more with the mouse
      const x = p.x + shiftX * p.depth;
      const y = p.y + shiftY * p.depth;
      const near = mouse.active ? Math.max(0, 1 - Math.hypot(x - glowX, y - glowY) / 180) : 0;

      if (near > 0) {
        ctx.strokeStyle = `rgba(${p.color},${near * 0.07})`;
        ctx.beginPath();
        ctx.moveTo(glowX, glowY);
        ctx.lineTo(x, y);
        ctx.stroke();
        if (!still && Math.random() < near * 0.004) p.char = pick();
      }

      ctx.fillStyle = `rgba(${p.color},${0.10 + p.depth * 0.14 + near * 0.2})`;
      ctx.font = `${10 + p.depth * 10}px Consolas, monospace`;
      ctx.fillText(p.char, x, y);
    }
  }

  function frame() {
    for (const p of items) {
      p.y -= 0.08 + p.depth * 0.18;
      p.x += p.drift;
      if (p.y < -40) { p.y = h + 40; p.x = Math.random() * w; }
      if (p.x < -40) p.x = w + 40;
      if (p.x > w + 40) p.x = -40;
    }
    glowX += (mouse.x - glowX) * 0.08;
    glowY += (mouse.y - glowY) * 0.08;
    const targetX = mouse.active ? (mouse.x - w / 2) * 0.05 : 0;
    const targetY = mouse.active ? (mouse.y - h / 2) * 0.05 : 0;
    shiftX += (targetX - shiftX) * 0.05;
    shiftY += (targetY - shiftY) * 0.05;
    draw();
    requestAnimationFrame(frame);
  }

  window.addEventListener('resize', resize);
  window.addEventListener('pointermove', e => {
    if (still) return;
    if (!mouse.active) { glowX = e.clientX; glowY = e.clientY; }
    mouse.x = e.clientX;
    mouse.y = e.clientY;
    mouse.active = true;
  });
  document.documentElement.addEventListener('pointerleave', () => { mouse.active = false; });

  resize();
  if (!still) requestAnimationFrame(frame);
})();
