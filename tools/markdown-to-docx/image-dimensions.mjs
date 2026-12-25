import sharp from 'sharp';
const {width, height} = await sharp(process.argv[2]).metadata();
if (!(width > 0 && height > 0)) throw new Error('Image dimensions must be positive');
console.log(JSON.stringify({width, height}));
