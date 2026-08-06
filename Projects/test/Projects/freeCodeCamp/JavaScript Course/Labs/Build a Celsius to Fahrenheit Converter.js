function convertCtoF(temperatureC){
  let temeratureF = temperatureC * (9/5) + 32;
  return temeratureF;
}

const temperature1 = 0;
const temperature2 = -30;
const temperature3 = -10;
const temperature4 = 20;
const temperature5 = 30;

console.log(convertCtoF(temperature1));
console.log(convertCtoF(temperature2));
console.log(convertCtoF(temperature3));
console.log(convertCtoF(temperature4));
console.log(convertCtoF(temperature5));