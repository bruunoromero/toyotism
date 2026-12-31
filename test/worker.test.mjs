import {test} from "node:test";
import assert from "node:assert/strict";
import worker,{plan} from "../src/worker.ts";
const post = body => worker.fetch(new Request("https://example.org/plan",{method:"POST",body}));
test("draft only",async()=>{
 const response=await post('{"topic":"Airport lounges"}');
 const p=await response.json();
 assert.equal(p.outputs.length,4);
 assert.equal(p.requiresReview,true);
 assert.equal(p.targetCostBRL,31);
});
test("invalid input",async()=>{
 for(const input of ["{","null",'{"topic":" "}','{"topic":"x","shorts":6}']) assert.equal((await post(input)).status,400);
});
test("cost targets",()=>{for(let n=0;n<=5;n++)assert.equal(plan("x",n).targetCostBRL,25+n*2)});
test("health",async()=>assert.equal((await worker.fetch(new Request("https://example.org/health"))).status,200));
