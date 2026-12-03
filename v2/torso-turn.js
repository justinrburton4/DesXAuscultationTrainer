// Rasterize the production artwork in the same coordinates as the rotating surface.
function readTorsoArt(svg, width, height) {
  const layer = document.createElement('canvas');
  layer.width = width;
  layer.height = height;
  const ctx = layer.getContext('2d', { willReadFrequently: true });
  if (!ctx) return null;
  const box = svg.viewBox.baseVal;
  const scaleX = width / box.width, scaleY = height / box.height;

  function drawPath(path) {
    let matrix = new DOMMatrix([scaleX, 0, 0, scaleY, -box.x * scaleX, -box.y * scaleY]);
    const transforms = [];
    for (let node = path; node !== svg; node = node.parentElement) {
      transforms.push(node.transform.baseVal);
    }
    for (const list of transforms.reverse()) {
      for (let i = 0; i < list.numberOfItems; i++) matrix = matrix.multiply(list.getItem(i).matrix);
    }
    ctx.setTransform(matrix);
    ctx.globalAlpha = Number(getComputedStyle(path.closest('.feat') || path).opacity);
    ctx.fill(new Path2D(path.getAttribute('d')), path.getAttribute('fill-rule') || 'nonzero');
  }

  const pixels = () => ctx.getImageData(0, 0, width, height).data;
  svg.querySelectorAll('path.torso').forEach(drawPath);
  const outline = pixels();
  const bounds = new Array(height);
  for (let y = 0; y < height; y++) {
    const offset = y * width * 4 + 3;
    const alphaAt = x => outline[offset + x * 4] / 255;
    const spans = [];
    let x = 0;
    while (x < width) {
      if (alphaAt(x) <= 0.45) {
        x++;
        continue;
      }
      const first = x;
      while (x < width && alphaAt(x) > 0.45) x++;
      const last = x - 1;
      // Place the edges within the partially covered SVG pixels.
      const left = first + (1 - alphaAt(first)) / (first === last ? 2 : 1);
      const right = x - (1 - alphaAt(last)) / (first === last ? 2 : 1);
      spans.push([left, right]);
    }
    if (!spans.length) continue;
    const halfPixels = Math.max(width / 2 - spans[0][0], spans[spans.length - 1][1] - width / 2);
    bounds[y] = { halfPixels, spans };
  }

  function clearLayer() {
    ctx.resetTransform();
    ctx.clearRect(0, 0, width, height);
  }

  function detail(side) {
    clearLayer();
    const group = svg.querySelector(side);
    group.querySelectorAll('.feat path, path.feat').forEach(drawPath);
    return pixels();
  }

  const front = detail('.vf'), back = detail('.vb');
  clearLayer();
  const sternum = svg.querySelector('.vf .sternum');
  if (sternum) {
    const style = getComputedStyle(sternum);
    ctx.setTransform(scaleX, 0, 0, scaleY, -box.x * scaleX, -box.y * scaleY);
    ctx.globalAlpha = Number(style.opacity);
    ctx.lineWidth = parseFloat(style.strokeWidth);
    ctx.lineCap = style.strokeLinecap;
    ctx.setLineDash(style.strokeDasharray.split(/[, ]+/).map(parseFloat));
    ctx.beginPath();
    ctx.moveTo(sternum.x1.baseVal.value, sternum.y1.baseVal.value);
    ctx.lineTo(sternum.x2.baseVal.value, sternum.y2.baseVal.value);
    ctx.stroke();
  }
  return { outline, bounds, front, back, sternum: pixels() };
}

// Paint the current SVG site styles once per state, using the same coordinates as the anatomy.
function createSiteTextureReader(svg, width, height) {
  const box = svg.viewBox.baseVal;
  const sites = Array.from(svg.querySelectorAll('#sites .site'));
  const map = svg.closest('.map');
  const scaleX = width / box.width, scaleY = height / box.height;
  const layer = document.createElement('canvas');
  layer.width = width;
  layer.height = height;
  const ctx = layer.getContext('2d', { willReadFrequently: true });
  const groupLayer = layer.cloneNode();
  const groupCtx = groupLayer.getContext('2d');
  if (!ctx || !groupCtx) return null;
  for (const target of [ctx, groupCtx]) {
    target.setTransform(scaleX, 0, 0, scaleY, -box.x * scaleX, -box.y * scaleY);
    target.textAlign = 'center';
  }

  function drawSite(target, site) {
    for (const circle of site.querySelectorAll('.ring, .dot, .pickring')) {
      const style = getComputedStyle(circle);
      const opacity = Number(style.opacity);
      const strokeWidth = parseFloat(style.strokeWidth);
      if (!opacity || (style.fill === 'none' && style.stroke === 'none')) continue;
      const x = circle.cx.baseVal.value, y = circle.cy.baseVal.value;
      target.save();
      if (style.transform !== 'none') {
        const { a, b, c, d, e, f } = new DOMMatrix(style.transform);
        target.translate(x, y);
        target.transform(a, b, c, d, e, f);
        target.translate(-x, -y);
      }
      target.globalAlpha = opacity;
      target.beginPath();
      target.arc(x, y, circle.r.baseVal.value, 0, 2 * Math.PI);
      if (style.fill !== 'none') {
        target.fillStyle = style.fill;
        target.fill();
      }
      if (style.stroke !== 'none' && strokeWidth > 0) {
        target.strokeStyle = style.stroke;
        target.lineWidth = strokeWidth;
        target.setLineDash(style.strokeDasharray === 'none' ? [] : style.strokeDasharray.split(/[, ]+/).map(parseFloat));
        target.stroke();
      }
      target.restore();
    }
    const text = site.querySelector('text');
    const style = getComputedStyle(text);
    target.font = `${style.fontWeight} ${style.fontSize} ${style.fontFamily}`;
    target.fillStyle = style.fill;
    target.globalAlpha = Number(style.opacity);
    target.fillText(text.textContent, text.x.baseVal.getItem(0).value, text.y.baseVal.getItem(0).value);
  }

  function paint(side) {
    ctx.clearRect(box.x, box.y, box.width, box.height);
    for (const site of sites) {
      if (!site.classList.contains(side)) continue;
      const opacity = Number(getComputedStyle(site).opacity);
      if (opacity === 1) {
        drawSite(ctx, site);
      } else if (opacity > 0) {
        groupCtx.clearRect(box.x, box.y, box.width, box.height);
        drawSite(groupCtx, site);
        ctx.save();
        ctx.resetTransform();
        ctx.globalAlpha = opacity;
        ctx.drawImage(groupLayer, 0, 0);
        ctx.restore();
      }
    }
    return ctx.getImageData(0, 0, width, height).data;
  }

  let previousState, textures;
  return function readSites(refresh) {
    const state = [map?.className, ...sites.map(site => site.getAttribute('class'))].join('|');
    const pulsing = sites.some(site => site.matches('.active:not(.loud)'));
    if (refresh || state !== previousState || pulsing) {
      textures = { front: paint('vf'), back: paint('vb') };
      previousState = state;
    }
    return textures;
  };
}

// Render horizontal cross-sections of the manikin during a turn.
function createTorsoRenderer(svg, canvas, { turnNodesWithTorso = true } = {}) {
  const context = canvas.getContext('2d');
  if (!context || typeof Path2D !== 'function' || typeof DOMMatrix !== 'function') return null;

  const { width, height } = canvas;
  const box = svg.viewBox.baseVal;
  const unitsPerRow = box.height / height;
  const pixelsPerUnit = width / box.width;
  const art = readTorsoArt(svg, width, height);
  if (!art) return null;
  const readSites = turnNodesWithTorso ? createSiteTextureReader(svg, width, height) : null;
  if (turnNodesWithTorso && !readSites) return null;
  const slices = 128;
  // Opposite sides of the same orbit. The offsets come from the front labels' SVG anchors.
  const labels = Array.from(svg.querySelectorAll('.vf .side'), node => ({
    text: node.textContent,
    x: node.x.baseVal.getItem(0).value - (box.x + box.width / 2),
    y: node.y.baseVal.getItem(0).value - box.y,
    anchor: node.getAttribute('text-anchor') === 'end' ? -1 : 1
  }));

  // Sagittal sections in the SVG's coordinate system: height, front depth, back
  // depth. The skull is deepest above the ears; the nape comes in above the jaw.
  // The chest and abdomen sit forward of the recessed throat and lumbar curve.
  const profile = [
    [22, -4, 4], [24, 6, 15], [30, 15.5, 25], [39, 20.8, 30],
    [48, 22.3, 31.5], [53, 22.7, 31.6], [57.5, 20.5, 31.2],
    [66, 19.6, 30.3], [72, 19, 27.7], [77, 20.4, 24],
    [82, 20, 20.1], [88, 19, 17.5], [93, 16.8, 15.6],
    [96, 13.5, 15.9], [99.5, 12.2, 17.4], [104, 14.0, 20.4],
    [111, 18.2, 24], [121, 25, 28], [135, 31.6, 31.2],
    [144, 32.3, 31.8], [154, 29.2, 31], [166, 26.2, 28.8],
    [180, 26.8, 25.8], [193, 29.3, 24.7], [202, 30, 25],
    [212, 30, 25]
  ];
  // The underlying width follows the skull (excluding the ears), jaw, neck
  // and shoulder caps. Register its projection to the vector edge at rest.
  const widths = [
    [22, 0.4], [24, 8.2], [30, 16.2], [40, 21.4], [49, 22.8],
    [59, 22.2], [68, 21.4], [75, 19.9], [81, 18.3], [86, 16.4],
    [93, 14.7], [97, 15.2], [101, 23.8], [106, 39], [112, 59],
    [120, 69.4], [129, 73.4], [140, 74.7], [153, 74.7], [158, 74],
    [161.5, 71], [162.8, 62], [163.5, 44.0], [167, 43.7], [180, 43],
    [193, 43.2], [202.3, 43.6], [205, 40.8], [208, 33.8], [210, 24.3],
    [211.3, 13.5], [211.9, 0.4], [212, 0.1]
  ];
  // Midline relief and lateral spread. Soft, rounded manikin proportions so the
  // face turns smoothly without harsh creases or gaunt shadows.
  const faceProfile = [
    [46, 0, 7.5], [53, 1.2, 7.2], [57, 1.4, 5.2], [60, 2.6, 5.0],
    [65, 5.2, 5.0], [69.4, 7.6, 5.2], [71, 7.8, 5.4],
    [72.8, 6.2, 5.6], [74.5, 3.4, 5.6], [76, 3.2, 6.0],
    [78.7, 4.2, 7.0], [79.8, 3.7, 7.2], [81.7, 4.4, 7.5],
    [84.4, 3.2, 7.8], [88.6, 4.6, 8.8], [91.8, 4.8, 9.0],
    [94, 3.8, 8.6], [96, 1.5, 8.0], [98.5, 0, 7.5]
  ];
  const bell = (x, center, spread) => Math.exp(-(((x - center) / spread) ** 2));
  function smooth(t) {
    t = Math.max(0, Math.min(1, t));
    return t * t * (3 - 2 * t);
  }
  function sectionSize(sections, section, axis, y) {
    const before = sections[Math.max(0, section - 1)];
    const top = sections[section], bottom = sections[section + 1];
    const after = sections[Math.min(sections.length - 1, section + 2)];
    const span = bottom[0] - top[0];
    const t = (y - top[0]) / span;
    const slope = (bottom[axis] - top[axis]) / span;
    // A monotone tangent keeps the abrupt ends of the arm caps from making
    // the rib cage pinch inward on the next, much longer section.
    const tangent = other => slope * other > 0 ? 2 * slope * other / (slope + other) : 0;
    const startSlope = before === top ? slope : tangent((top[axis] - before[axis]) / (top[0] - before[0]));
    const endSlope = after === bottom ? slope : tangent((after[axis] - bottom[axis]) / (after[0] - bottom[0]));
    // Match the slope of neighboring sections so the lighting flows across them.
    const blend = t * t * (3 - 2 * t);
    return top[axis] + blend * (bottom[axis] - top[axis])
      + span * t * (1 - t) * ((1 - t) * startSlope - t * endSlope);
  }
  const registration = new Float32Array(height);
  const vertices = new Float32Array(height * slices * 2);
  const normals = new Float32Array(height * slices * 3);
  const azimuth = Array.from({ length: slices }, (_, i) => {
    const theta = i * 2 * Math.PI / slices;
    return [Math.sin(theta), Math.cos(theta)];
  });

  let section = 0, faceSection = 0, widthSection = 0;
  for (let row = 0; row < height; row++) {
    const bounds = art.bounds[row];
    if (!bounds) continue;
    const y = Math.max(profile[0][0], Math.min(profile[profile.length - 1][0],
      box.y + (row + 0.5) * unitsPerRow));
    while (section < profile.length - 2 && y > profile[section + 1][0]) section++;
    while (widthSection < widths.length - 2 && y > widths[widthSection + 1][0]) widthSection++;
    const halfWidth = sectionSize(widths, widthSection, 1, y);
    const front = sectionSize(profile, section, 1, y);
    const back = sectionSize(profile, section, 2, y);
    const faceY = Math.max(faceProfile[0][0], Math.min(faceProfile[faceProfile.length - 1][0], y));
    while (faceSection < faceProfile.length - 2 && faceY > faceProfile[faceSection + 1][0]) faceSection++;
    const faceDepth = sectionSize(faceProfile, faceSection, 1, faceY);
    const faceSpread = sectionSize(faceProfile, faceSection, 2, faceY);
    const brow = 1.4 * bell(y, 53.4, 3.4);
    const socket = 1.2 * bell(y, 58.7, 3.8);
    const cheek = 2.6 * bell(y, 68.5, 7.0);
    const noseWing = 1.3 * bell(y, 71.4, 2.4);
    const neck = bell(y, 97, 11);
    const chest = bell(y, 138, 11);
    const scapula = bell(y, 131, 16.5);
    const spine = bell(y, 154, 38);
    const shoulder = smooth((y - 103) / 19);
    const ribWidth = 43.1 + 5.7 * bell(y, 135, 22);
    const chestRadius = Math.min(halfWidth, ribWidth);
    const armWidth = Math.max(0, halfWidth - chestRadius);
    const armpit = smooth((y - 154) / 7);
    const armRadius = (halfWidth - chestRadius) / 2 + 6 - 4.5 * armpit;
    const armCenter = halfWidth - armRadius;
    const baseScale = y > 202.3 ? Math.min(1, halfWidth / 43.5) : 1;
    const centerZ = (front - back) / 2;
    const depthRadius = (front + back) / 2;
    let widest = 0;

    for (let col = 0; col < slices; col++) {
      const [across, facing] = azimuth[col];
      // Keep samples on the rib cage in place as the arm stumps end; otherwise
      // their abrupt change in width tilts the normals all the way to the sternum.
      const lateral = smooth((Math.abs(across) - 0.68) / 0.32);
      let x = chestRadius * across + Math.sign(across) * lateral * (halfWidth - chestRadius);
      const a = Math.abs(x);
      let z = centerZ + depthRadius * facing * baseScale;

      if (y < 102) {
        if (facing > 0) {
          z += facing * (faceDepth * bell(a, 0, faceSpread) + noseWing * bell(a, 4.6, 2.4)
            + (brow - socket) * bell(a, 10.3, 6.2) + cheek * bell(a, 13.7, 7.2));
        }
        // Subtle ear contour on the side wall so it reads cleanly in profile.
        const earY = (y - 64.6) / 8.6;
        const earZ = (z + 5.3 - 2.2 * earY) / 4.7;
        const earRadius = Math.hypot(earZ, earY);
        const ear = 1.2 * bell(earRadius, 0.75, 0.35) + 1.1 * bell(earRadius, 0, 1.0);
        const jawY = 92 - 15 * (1 - Math.max(0, facing)) ** 1.3;
        const mandible = 0.8 * bell(y, jawY, 4.5);
        x += across * (ear + mandible * bell(facing, 0.35, 0.55));
      } else if (halfWidth > chestRadius) {
        // Across a shoulder the section consists of a rib cage and two upper
        // arms. Join their curved surfaces while retaining the SVG's arm gaps.
        const rib = depthRadius * Math.sqrt(Math.max(0, 1 - (a / chestRadius) ** 2));
        const arm = smooth((halfWidth - chestRadius) / 14) * (12.8 + 5 * bell(y, 133, 14)) *
          Math.sqrt(Math.max(0, 1 - ((a - armCenter) / armRadius) ** 2));
        const envelope = (rib ** 6 + arm ** 6) ** (1 / 6);
        const outer = depthRadius * Math.sqrt(Math.max(0, 1 - (a / halfWidth) ** 2));
        z = centerZ + Math.sign(facing) * (outer + shoulder * (envelope - outer));
      }
      if (facing > 0) {
        const collarY = 112.7 - 0.13 * a + 0.0017 * a * a;
        const collar = (1.3 * bell(y, collarY, 1.9) - 1.1 * bell(y, collarY - 2.5, 3.2))
          * bell(a, 21, 15);
        const neckMuscle = 1.8 * neck * bell(a, 12 - 0.36 * (y - 92), 3.1);
        z += facing * (collar + neckMuscle + chest * 3.4 * bell(a, 23, 16)
          - 1.0 * bell(y, 111.5, 5) * bell(a, 0, 5) - 1.1 * bell(y, 194, 4) * bell(a, 0, 3.5));
      } else {
        z += facing * (scapula * 3.7 * bell(a, 25 - 0.17 * (y - 130), 12)
          - spine * 1.8 * bell(a, 0, 5.5));
      }
      const i = (row * slices + col) * 2;
      vertices[i] = x;
      vertices[i + 1] = z;
      widest = Math.max(widest, Math.abs(x));
    }
    registration[row] = bounds.halfPixels / (pixelsPerUnit * widest);
  }

  // The normal is perpendicular to both the ring and the surface running down the torso.
  for (let row = 0; row < height; row++) {
    if (!art.bounds[row]) continue;
    const above = art.bounds[row - 1] ? row - 1 : row;
    const below = art.bounds[row + 1] ? row + 1 : row;
    for (let col = 0; col < slices; col++) {
      const cur = (row * slices + col) * 2;
      const left = (row * slices + (col + slices - 1) % slices) * 2;
      const right = (row * slices + (col + 1) % slices) * 2;
      let upRow = above, downRow = below;
      if (Math.abs(vertices[(upRow * slices + col) * 2] - vertices[cur]) > 2.5) upRow = row;
      if (Math.abs(vertices[(downRow * slices + col) * 2] - vertices[cur]) > 2.5) downRow = row;
      const up = (upRow * slices + col) * 2;
      const down = (downRow * slices + col) * 2;
      const dx = vertices[right] - vertices[left];
      const dz = vertices[right + 1] - vertices[left + 1];
      const dy = (Math.max(1, downRow - upRow)) * unitsPerRow;
      const nx = -dz * dy;
      const ny = dz * (vertices[down] - vertices[up]) - dx * (vertices[down + 1] - vertices[up + 1]);
      const nz = dx * dy;
      const length = Math.hypot(nx, ny, nz) || 1;
      const n = (row * slices + col) * 3;
      normals[n] = nx / length;
      normals[n + 1] = ny / length;
      normals[n + 2] = nz / length;
    }
  }

  const image = context.createImageData(width, height);
  const depth = new Float32Array(width);
  const screenX = new Float32Array(slices);
  const screenZ = new Float32Array(slices);
  const lighting = new Float32Array(slices);
  const coverage = new Float32Array(width);

  function coverSpans(spans, row) {
    // Clip the body cross-section to each solid SVG span before taking its screen bounds.
    // Overlapping projections hide one another as the upper arms pass in front of the torso.
    const projected = spans.map(([left, right]) => {
      let min = Infinity, max = -Infinity;
      for (let col = 0; col < slices; col++) {
        const next = (col + 1) % slices;
        const a = width / 2 + registration[row] * pixelsPerUnit * vertices[(row * slices + col) * 2];
        const b = width / 2 + registration[row] * pixelsPerUnit * vertices[(row * slices + next) * 2];
        const clippedLeft = Math.max(left, Math.min(a, b));
        const clippedRight = Math.min(right, Math.max(a, b));
        if (clippedRight < clippedLeft) continue;
        const start = a === b ? 0 : (clippedLeft - a) / (b - a);
        const end = a === b ? 1 : (clippedRight - a) / (b - a);
        const delta = screenX[next] - screenX[col];
        const first = screenX[col] + start * delta;
        const last = screenX[col] + end * delta;
        min = Math.min(min, first, last);
        max = Math.max(max, first, last);
      }
      return [min, max];
    }).sort((a, b) => a[0] - b[0]);

    coverage.fill(0);
    let covered = 0;
    for (const [left, right] of projected) {
      const start = Math.max(left, covered);
      if (right <= start) continue;
      for (let x = Math.floor(start); x < Math.min(width, right); x++) {
        coverage[x] += Math.min(right, x + 1) - Math.max(start, x);
      }
      covered = Math.max(covered, right);
    }
  }

  function drawLabels(sin, cos, style) {
    context.save();
    context.scale(pixelsPerUnit, 1 / unitsPerRow);
    context.font = `${style.fontWeight} ${style.fontSize} ${style.fontFamily}`;
    context.fillStyle = style.fill;
    context.textAlign = 'center';
    for (const { text, x, y, anchor } of labels) {
      const center = x + anchor * context.measureText(text).width / 2;
      const distance = -Math.sign(center) * sin;
      const scale = 1 + 0.14 * distance;
      context.save();
      // The far label can pass behind the body. Turn each glyph edge-on, then show its readable face.
      context.globalCompositeOperation = distance < 0 ? 'destination-over' : 'source-over';
      context.globalAlpha = 1 + 0.31 * Math.min(0, distance);
      context.translate(box.width / 2 + center * cos, y + 9 * distance);
      context.scale(scale * (0.13 + 0.87 * Math.abs(cos)), scale);
      context.fillText(text, 0, 0);
      context.restore();
    }
    context.restore();
  }

  let shadeCanvas, restVolume = 0;

  function renderSurface(angle, [red, green, blue], { shadeOnly = false, siteOpacity = 1 } = {}) {
    const sin = Math.sin(angle), cos = Math.cos(angle);
    const volume = restVolume + (1 - restVolume) * (sin * sin);
    // Fade the face and back lines out faster as their side turns away from front-on.
    const facing = Math.max(0, (Math.abs(cos) - 0.42) / 0.58);
    const lineOpacity = facing * facing * (3 - 2 * facing);
    const frontInkScale = cos > 0 ? lineOpacity : 0;
    const backInkScale = cos < 0 ? lineOpacity : 0;
    const darkFill = red < 100 ? 4 : 0;
    const avgColor = (red + green + blue) / 3;
    const sites = !shadeOnly && siteOpacity > 0 ? readSites?.(canvas.hidden) : null;
    const pixels = image.data;
    pixels.fill(0);
    for (let row = 0; row < height; row++) {
      const bounds = art.bounds[row];
      if (!bounds) continue;
      depth.fill(-Infinity);
      const { spans } = bounds;
      const hasCutout = spans.length > 1;
      const fittedWidth = 1 + (registration[row] - 1) * cos * cos;
      let left = Infinity, right = -Infinity;
      for (let col = 0; col < slices; col++) {
        const v = row * slices + col;
        const n = v * 3;
        const x = vertices[v * 2] * fittedWidth, z = vertices[v * 2 + 1];
        screenX[col] = width / 2 + (x * cos + z * sin) * pixelsPerUnit;
        left = Math.min(left, screenX[col]);
        right = Math.max(right, screenX[col]);
        screenZ[col] = z * cos - x * sin;
        const nx = normals[n] * cos + normals[n + 2] * sin;
        const nz = normals[n + 2] * cos - normals[n] * sin;
        lighting[col] = Math.max(0, (0.28 - 0.52 * nx - 0.42 * normals[n + 1] + 0.74 * nz) / 1.28);
      }

      if (right <= left) continue;
      if (hasCutout) coverSpans(spans, row);
      const rowOffset = row * width * 4;
      // Rasterize the visible spans left to right, keeping the nearest surface at each pixel.
      for (let col = 0; col < slices; col++) {
        const next = (col + 1) % slices;
        const start = screenX[col], end = screenX[next];
        if (end <= start) continue;
        const first = Math.max(0, Math.floor(start));
        const last = Math.min(width - 1, Math.ceil(end) - 1);
        const front = azimuth[col][1] + azimuth[next][1] >= 0;
        const detail = front ? art.front : art.back;
        const marks = front ? sites?.front : sites?.back;
        // Fade face and back linework cleanly to zero as each side turns edge-on.
        const inkScale = front ? frontInkScale : backInkScale;
        const sternum = front ? art.sternum : null;
        const textureScale = registration[row] * (front ? pixelsPerUnit : -pixelsPerUnit);
        const vx = vertices[(row * slices + col) * 2];
        const texStart = width / 2 - 0.5 + vx * textureScale;
        const texStep = (vertices[(row * slices + next) * 2] - vx) * textureScale;
        for (let x = first; x <= last; x++) {
          if (hasCutout && !coverage[x]) continue;
          const sample = Math.max(left, Math.min(right, x + 0.5));
          if (sample < start || sample > end) continue;
          const t = (sample - start) / (end - start);
          const z = screenZ[col] + t * (screenZ[next] - screenZ[col]);
          if (z < depth[x]) continue;
          depth[x] = z;
          const light = lighting[col] + t * (lighting[next] - lighting[col]);
          const p = rowOffset + x * 4;
          if (shadeOnly) {
            const mask = Math.min(
              hasCutout ? coverage[x] : Math.min(right, x + 1) - Math.max(left, x),
              art.outline[p + 3] / 255
            );
            if (mask <= 0) continue;
            const delta = volume * (-0.15 + 0.22 * light);
            const fill = volume * darkFill * light;
            const diff = avgColor * delta + fill;
            if (diff < 0) {
              pixels[p] = 0;
              pixels[p + 1] = 0;
              pixels[p + 2] = 0;
              pixels[p + 3] = Math.round(255 * mask * Math.min(1, -diff / Math.max(1, avgColor)));
            } else {
              pixels[p] = 255;
              pixels[p + 1] = 255;
              pixels[p + 2] = 255;
              pixels[p + 3] = Math.round(255 * mask * Math.min(1, diff / Math.max(1, 255 - avgColor)));
            }
            continue;
          }
          const u = Math.max(0, Math.min(width - 2, texStart + t * texStep));
          const tex = (row * width + Math.floor(u)) * 4 + 3;
          const fraction = u % 1;
          const lineInk = (detail[tex] + fraction * (detail[tex + 4] - detail[tex])) / 255 * inkScale;
          const sternumInk = sternum ? (sternum[tex] + fraction * (sternum[tex + 4] - sternum[tex])) / 255 * inkScale : 0;
          const ink = lineInk + (1 - lineInk) * sternumInk;
          const shade = 1 + volume * (-0.14 + 0.175 * light);
          const fill = volume * darkFill * light;
          pixels[p] = (red * shade + fill) * (1 - ink);
          pixels[p + 1] = (green * shade + fill) * (1 - ink);
          pixels[p + 2] = (blue * shade + fill) * (1 - ink);
          // Sample the marks in the same depth-tested surface pass as the anatomy.
          if (marks && (marks[tex] || marks[tex + 4])) {
            const firstAlpha = siteOpacity * (1 - fraction) * marks[tex] / 255 * (art.outline[tex] > 0);
            const nextAlpha = siteOpacity * fraction * marks[tex + 4] / 255 * (art.outline[tex + 4] > 0);
            const body = 1 - firstAlpha - nextAlpha;
            for (let channel = 0; channel < 3; channel++) {
              const mark = marks[tex - 3 + channel] * firstAlpha + marks[tex + 1 + channel] * nextAlpha;
              pixels[p + channel] = pixels[p + channel] * body + shade * mark;
            }
          }
          const opacity = hasCutout ? coverage[x] : Math.min(right, x + 1) - Math.max(left, x);
          pixels[p + 3] = Math.round(255 * opacity);
        }
      }
    }
  }

  function draw(angle, rgb, labelStyle, siteOpacity = 1) {
    renderSurface(angle, rgb, { siteOpacity });
    context.putImageData(image, 0, 0);
    drawLabels(Math.sin(angle), Math.cos(angle), labelStyle);
  }

  draw.setRestVolume = function (value) {
    restVolume = value;
  };

  draw.shadeDataUrl = function (angle, rgb) {
    if (!shadeCanvas) {
      shadeCanvas = document.createElement('canvas');
      shadeCanvas.width = width;
      shadeCanvas.height = height;
    }
    const shadeCtx = shadeCanvas.getContext('2d');
    if (!shadeCtx) return '';
    renderSurface(angle, rgb, { shadeOnly: true });
    shadeCtx.putImageData(image, 0, 0);
    return shadeCanvas.toDataURL();
  };

  return draw;
}
