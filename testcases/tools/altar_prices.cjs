// Exercise the exact calculator embedded in the interview, without submitting a vote.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict')
const page=fs.readFileSync(process.argv[2]||path.resolve(__dirname,'../../interviews/altar-power.html'),'utf8')
const source=page.match(/function prices\(.*?\n\}/s)[0]
const prices=vm.runInNewContext('('+source+')')
for (const [i,p,s,expected] of [
 [50,0,1,[0,0,0]], [1000,0,1,[0,0,0]], [50,0,500,[0,0,0]], [1000,0,500,[0,0,0]],
 [413,6100,125,[1563]], [533,6100,5,[63]], [300,6100,125,[2033,1031,678]],
 [400,6100,125,[1605,703,422]], [300,6100,10,[235,31,9]],
 [50,6100,1,[6100,6100,6100]], [49,6100,1,[6100,6100,6100]], [1000,1,1,[1,1,1]]
]) assert.deepEqual(Array.from(prices(i,p,s)).slice(0,expected.length),expected)
assert.equal(prices(63,200,7)[2],25)
let count=0
for(const p of [1,200,6100,9999999]) for(let s=1;s<=500;s++){
 let prev=[p,p,p]
 for(let i=50;i<=1000;i++){
   const x=prices(i,p,s),d=BigInt(s+i-50),a=BigInt(s),base=BigInt(p)
   const rounded=(n,m)=>Math.max(1,Number(n/m+(2n*(n%m)>=m?1n:0n)))
   assert.equal(x[0],rounded(base*a,d))
   assert.equal(x[2],rounded(base*a*a,d*d))
   assert.ok(x[0]>=x[1] && x[1]>=x[2] && Number.isInteger(x[1]))
   for(let j=0;j<3;j++)assert.ok(x[j]<=prev[j])
   prev=x
   count++
 }
}
console.log(count,'input combinations, rounding boundaries, minimum and monotonicity passed')
