const fs = require('fs');
const input = fs.readFileSync('input.txt', 'utf-8').split('\n\n');
const seeds = [];
for (let i = 1; i < input[0].split(': ')[1].split(' ').length; i+= 2) {
    for(let j = 0; j < parseInt(input[0].split(': ')[1].split(' ')[i]); j++) {
        seeds.push((parseInt(input[0].split(': ')[1].split(' ')[i-1]) + j));
    }
}
//let notation = {};
let maps = {
    'seeds': {},
    'seed-to-soil map': {},
    'soil-to-fertilizer map': {},
    'fertilizer-to-water map': {},
    'water-to-light map': {},
    'light-to-temperature map': {},
    'temperature-to-humidity map': {},
    'humidity-to-location map': {}
};


/*function seedChecker(start, k, seed) {
    if(seed === start) return ;
    if(start < seed && seed <= (start + k/2)) {
        return seedChecker((start + k/2), (k/2 + 1), seed);
    } else if ((start + k/2) < seed && seed < (start + k)) {
        return seedChecker((start + k/2), k/2, seed);
    }
    return seedChecker();
}*/





for(seed of seeds) {
    for(let i = 0; i<input.length; i++) {
        maps[input[i].split('\n')[0].split(':')[0]][parseInt(seed)] = parseInt(seed);
    }
    //maps[input[0].split('\n')[0].split(':')[0]][parseInt(seed)] = parseInt(seed);
} //console.log(maps['seeds'][13])
for(let i = 1;i<input.length;i++) {
    oldMap = input[i-1].split('\n')[0].split(':')[0]
    newMap = input[i].split('\n')[0].split(':')[0]
    if(newMap !== 'humidity-to-location map') nextMap = input[i+1].split('\n')[0].split(':')[0]
    for(let j = 1;j<input[i].split('\n').length;j++) {
        indexes = input[i].split('\n')[j].split(' ');
        
        
        //ranges = [parseInt(indexes[0]),(parseInt(indexes[0])+parseInt(indexes[2]))]
        ranges = [parseInt(indexes[1]), (parseInt(indexes[1]) + parseInt(indexes[2]))]
        //console.log(notation[14])
        for (seed of seeds) {
            if(ranges[0] <= maps[oldMap][parseInt(seed)] && maps[oldMap][parseInt(seed)] < ranges[1]) {
                let k = maps[oldMap][parseInt(seed)] - ranges[0];
                maps[newMap][seed] = (parseInt(indexes[0]) + k)
                /*for (let k = 0; k<parseInt(indexes[2]);) {
                    if(seed === parseInt(indexes[1])+k) {
                        notation[parseInt(indexes[1])+k] = parseInt(indexes[0]) + k;
                        return;
                    } else k++;
                }*/
            }
        }
    }
    for(seed of seeds) {
        maps[nextMap][parseInt(seed)] = maps[newMap][parseInt(seed)];
    }
}
console.log(maps)
let min = 10000000000;
for (seed of seeds) {
    if(min > maps['humidity-to-location map'][parseInt(seed)]) min = maps['humidity-to-location map'][parseInt(seed)];
}
console.log(min)