import {plan} from "./worker.ts";
console.log(JSON.stringify(plan(process.argv[2] ?? "How Airport Lounges Actually Make Money"),null,2));
