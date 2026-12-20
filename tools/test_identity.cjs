const fs=require("fs"),assert=require("node:assert/strict")
const src=fs.readFileSync("ui.qml","utf8")
const [pack,unpack]=Function(src.slice(src.indexOf("function packIdentity"),src.indexOf("function saveAllSettings"))+";return [packIdentity,unpackIdentity]")()
const versions=["1.8.7","1.1.4","0.0.0","7.0.0"]
for(const sn of ["","ABC12345678901","g30ld123456789"]){
 const words=pack(sn,versions)
 assert.deepEqual(words.slice(7),[0x187,0x114,0,0x700])
 assert.deepEqual(unpack(words.map(String)),[sn.toUpperCase(),...versions])
}
assert.equal(pack("bad",versions),null)
assert.equal(pack("",["1.23.4",...versions]),null)
console.log("ID round trips and validation OK")
