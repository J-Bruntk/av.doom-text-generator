const $ = (id) => document.getElementById(id);
const canvas = $('canvas');
const ctx = canvas.getContext('2d');
let customFontFamily = null;
let objectUrl = null;

function draw() {
  const [width, height] = $('resolution').value.split(',').map(Number);
  canvas.width = width;
  canvas.height = height;
  ctx.fillStyle = '#000';
  ctx.fillRect(0, 0, width, height);

  const text = $('phrase').value.trim() || ' ';
  const fontSize = Number($('size').value);
  const spacing = Number($('spacing').value);
  const glow = Number($('glow').value);
  const opacity = Number($('opacity').value);
  const family = customFontFamily ? `"${customFontFamily}"` : 'Arial, Helvetica, sans-serif';
  const font = `${fontSize}px ${family}`;
  ctx.font = font;
  ctx.textBaseline = 'middle';
  ctx.textAlign = 'left';

  const chars = [...text];
  const charWidths = chars.map(char => ctx.measureText(char).width);
  const fullWidth = charWidths.reduce((sum, value) => sum + value, 0)
    + Math.max(0, chars.length - 1) * spacing;
  const scale = Math.min(1, width * 0.9 / Math.max(1, fullWidth));
  let x = -fullWidth / 2;

  ctx.save();
  ctx.translate(width / 2, height / 2);
  ctx.scale(scale, 1);
  ctx.shadowColor = `rgba(255,255,255,${Math.min(0.85, glow / 35)})`;
  ctx.shadowBlur = glow;
  ctx.fillStyle = `rgba(245,245,245,${opacity / 255})`;

  chars.forEach((char, index) => {
    ctx.fillText(char, x, 0);
    x += charWidths[index] + spacing;
  });
  ctx.restore();

  $('sizeVal').textContent = `${fontSize} px`;
  $('spacingVal').textContent = `${spacing} px`;
  $('glowVal').textContent = glow;
  $('opacityVal').textContent = opacity;
  $('resolutionLabel').textContent = `${width} × ${height}`;
}

['phrase', 'size', 'spacing', 'glow', 'opacity', 'resolution'].forEach(id => {
  $(id).addEventListener('input', draw);
});

$('fontFile').addEventListener('change', async (event) => {
  const file = event.target.files[0];
  if (!file) return;
  if (objectUrl) URL.revokeObjectURL(objectUrl);
  objectUrl = URL.createObjectURL(file);
  const family = `UploadedFont${Date.now()}`;
  const font = new FontFace(family, `url(${objectUrl})`);
  try {
    await font.load();
    document.fonts.add(font);
    customFontFamily = family;
    draw();
  } catch (error) {
    alert('Não foi possível carregar a fonte. Confira se o arquivo é .TTF ou .OTF.');
  }
});

$('download').addEventListener('click', () => {
  const link = document.createElement('a');
  link.download = 'doomsday-text.png';
  link.href = canvas.toDataURL('image/png');
  link.click();
});

$('reset').addEventListener('click', () => {
  $('phrase').value = 'AS ARTES DE BRAWL STARS VOLTAM EM 2027';
  $('size').value = 42;
  $('spacing').value = 8;
  $('glow').value = 8;
  $('opacity').value = 230;
  $('resolution').value = '1920,1080';
  $('fontFile').value = '';
  customFontFamily = null;
  draw();
});

draw();
