// What is really in the picture: every solid thing, every person, the camera, in metres. room.js, people.js and places.js write it down by themselves while they draw. guard.js reads it.
export const WORLD={on:0,solids:[],people:[],room:null,cam:null,place:null,cur:null,part:'place',ok:null,notes:[]};
export const wReset=()=>{Object.assign(WORLD,{solids:[],people:[],room:null,cam:null,place:null,cur:null,part:'place',ok:null,notes:[],order:0,lights:[],amb:'#46536E'})};
// a place tells its name and states (lamp, rain, door …)
export const wPlace=(name,o)=>{if(!WORLD.on)return;const s={};for(const k in o)if(typeof o[k]!='function'&&k!='t')s[k]=o[k];WORLD.place={name,states:s}};
export const wNote=s=>{WORLD.on&&WORLD.notes.push(s)};
