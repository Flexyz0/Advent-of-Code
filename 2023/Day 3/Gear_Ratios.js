const fs = require('fs');
const input = fs.readFileSync('input.txt', 'utf-8').split('\n');

const adjacent = {};
const part2adjacent = {};
let nmbr = 0;

for(let k = 0; k < input.length; k++) {
    line = input[k];
    for(let i = 0; i < line.length;) {
        if(!isNaN(line[i])) {
            if(!isNaN(line[i+1])) {
                if(!isNaN(line[i+2])) {
                    nmbr += 1;
                    if(i===137) {
                        if(k===0) adjacent[nmbr] = [(line[i] + line[i+1] + line[i+2]),[input[k][i-1],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2]]].toString()
                        else if(k===139) adjacent[nmbr] = [(line[i] + line[i+1] + line[i+2]),[input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k][i-1]]].toString()
                        else adjacent[nmbr] = [(line[i] + line[i+1] + line[i+2]),[input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k][i-1],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2]]].toString()
                    } else if(i===0) {
                        if(k===0) adjacent[nmbr] = [(line[i] + line[i+1] + line[i+2]),[input[k][i+3],input[k+1][i],input[k+1][i+1],input[k+1][i+2],input[k+1][i+3]]].toString()
                        else if(k===139) adjacent[nmbr] = [(line[i] + line[i+1] + line[i+2]),[input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k-1][i+3],input[k][i+3]]].toString()
                        else adjacent[nmbr] = [(line[i] + line[i+1] + line[i+2]),[input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k-1][i+3],input[k][i+3],input[k+1][i],input[k+1][i+1],input[k+1][i+2],input[k+1][i+3]]].toString()
                    } else {
                        if(k===0) adjacent[nmbr] = [(line[i] + line[i+1] + line[i+2]),[input[k][i-1],input[k][i+3],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2],input[k+1][i+3]]].toString()
                        else if(k===139) adjacent[nmbr] = [(line[i] + line[i+1] + line[i+2]),[input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k-1][i+3],input[k][i-1],input[k][i+3]]].toString()
                        else adjacent[nmbr] = [(line[i] + line[i+1] + line[i+2]),[input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k-1][i+3],input[k][i-1],input[k][i+3],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2],input[k+1][i+3]]].toString()
                    }
                    i = i+3;
                } else {
                    nmbr += 1;
                    if(k === 0) {
                        adjacent[nmbr] = [(line[i] + line[i+1]),[input[k][i-1],input[k][i+2],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2]]].toString()
                    } else {
                        adjacent[nmbr] = [(line[i] + line[i+1]),[input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k][i-1],input[k][i+2],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2]]].toString()
                    }
                    i = i+2;
                }
            } else {
                nmbr += 1;
                adjacent[nmbr] = [line[i],[input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k][i-1],input[k][i+1],input[k+1][i-1],input[k+1][i],input[k+1][i+1]]].toString()
                i = i+1;
            }
        } else {
            i = i+1;
        }
    }
}
//console.log(adjacent)

/////////////////////////////////////////////////////////////////////////////////////

let sum = 0;
for(let i = 1; i < 1209;i++) {
    //console.log('be sure')
    a = adjacent[i]
    splitted = a.split(',')
    //console.log(splitted)
    for(let j = 1; j<splitted.length;j++) {
        if(splitted[j] !== '.') {
            //console.log(splitted[0]);
            sum = sum + parseInt(splitted[0])
        }
    }
}
console.log(sum)

// Part Two

for(let i = 0; i < 1209; i++) {
    a = adjacent[i]
    //splitted = a.split(',')

}

for(let k = 0; k < input.length; k++) {
    line = input[k];
    for(let i = 0; i < line.length;) {
        if(!isNaN(line[i])) {
            if(!isNaN(line[i+1])) {
                if(!isNaN(line[i+2])) {
                    nmbr += 1;
                    number = [k, (line[i] + line[i+1] + line[i+2]), i]
                    if(i===137) {
                        if(k===0) part2adjacent[number] = [input[k][i-1],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2]].toString()
                        else if(k===139) part2adjacent[number] = [input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k][i-1]].toString()
                        else part2adjacent[number] = [input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k][i-1],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2]].toString()
                    } else if(i===0) {
                        if(k===0) part2adjacent[number] = [input[k][i+3],input[k+1][i],input[k+1][i+1],input[k+1][i+2],input[k+1][i+3]].toString()
                        else if(k===139) {
                            if([input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k-1][i+3],input[k][i+3]].toString().includes('*')) adjacent[nmbr] = [k,i,line[i]]
                        }
                        else part2adjacent[number] = [input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k-1][i+3],input[k][i+3],input[k+1][i],input[k+1][i+1],input[k+1][i+2],input[k+1][i+3]].toString()
                    } else {
                        if(k===0) part2adjacent[number] = [input[k][i-1],input[k][i+3],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2],input[k+1][i+3]].toString()
                        else if(k===139) part2adjacent[number] = [input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k-1][i+3],input[k][i-1],input[k][i+3]].toString()
                        else part2adjacent[number] = [input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k-1][i+3],input[k][i-1],input[k][i+3],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2],input[k+1][i+3]].toString()
                    }
                    i = i+3;
                } else {
                    nmbr += 1;
                    number = [k, (line[i] + line[i+1]), i]
                    if(k === 0) {
                        part2adjacent[number] = [input[k][i-1],input[k][i+2],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2]].toString()
                    } else {
                        part2adjacent[number] = [input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k-1][i+2],input[k][i-1],input[k][i+2],input[k+1][i-1],input[k+1][i],input[k+1][i+1],input[k+1][i+2]].toString()
                    }
                    i = i+2;
                }
            } else {
                nmbr += 1;
                number = [k, (line[i]), i]
                if([input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k][i-1],input[k][i+1],input[k+1][i-1],input[k+1][i],input[k+1][i+1]].toString().includes('*')) {
                    part2adjacent[nmbr] = [k,i,line[i]]
                }
                //part2adjacent[number] = [input[k-1][i-1],input[k-1][i],input[k-1][i+1],input[k][i-1],input[k][i+1],input[k+1][i-1],input[k+1][i],input[k+1][i+1]].toString()
                i = i+1;
            }
        } else {
            i = i+1;
        }
    }
}
console.log(part2adjacent)

//for()