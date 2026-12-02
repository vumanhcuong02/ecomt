const sharp = require('sharp');
const fs = require('fs');
const path = require('path');

const inputDir = 'assets/img';
const outputDir = 'assets/img/optimized';

if (!fs.existsSync(outputDir)) fs.mkdirSync(outputDir, { recursive: true });

fs.readdirSync(inputDir).forEach(file => {
  const ext = path.extname(file).toLowerCase();
  if (!['.jpg', '.jpeg', '.png'].includes(ext)) return;
  
  const input = path.join(inputDir, file);
  const baseName = path.basename(file, ext);
  
  // WebP (quality 80)
  sharp(input)
    .webp({ quality: 80 })
    .toFile(path.join(outputDir, baseName + '.webp'))
    .then(() => console.log('WebP:', file))
    .catch(err => console.error('WebP error:', file, err));
  
  // AVIF (quality 50 - smaller)
  sharp(input)
    .avif({ quality: 50 })
    .toFile(path.join(outputDir, baseName + '.avif'))
    .then(() => console.log('AVIF:', file))
    .catch(err => console.error('AVIF error:', file, err));
  
  // Responsive widths: 400, 800, 1200w
  [400, 800, 1200].forEach(w => {
    sharp(input)
      .resize({ width: w, withoutEnlargement: true })
      .webp({ quality: 80 })
      .toFile(path.join(outputDir, `${baseName}-${w}w.webp`))
      .then(() => console.log(`Responsive ${w}w:`, file))
      .catch(err => console.error(`Responsive ${w}w error:`, file, err));
  });
});
