const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const Fa = require('react-icons/fa');

async function iconPng(name, colorHex, size = 256) {
  const Icon = Fa[name];
  if (!Icon) throw new Error('Unknown icon ' + name);
  const svg = ReactDOMServer.renderToStaticMarkup(
    React.createElement(Icon, { color: '#' + colorHex, size, style: { display: 'block' } })
  );
  const svgFull = `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 512 512">${svg.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '')}</svg>`;
  const buf = await sharp(Buffer.from(svgFull)).resize(size, size).png().toBuffer();
  return 'image/png;base64,' + buf.toString('base64');
}

module.exports = { iconPng };
