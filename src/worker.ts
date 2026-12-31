export function plan(topic: string, shorts = 3) {
  if (typeof topic !== "string" || !topic.trim() || topic.length > 160) throw new Error("Invalid topic");
  if (!Number.isInteger(shorts) || shorts < 0 || shorts > 5) throw new Error("Invalid short count");
  return {topic:topic.trim(), status:"draft", language:"en", requiresReview:true,
    outputs:[{aspect:"16:9",seconds:600},...Array.from({length:shorts},()=>({aspect:"9:16",seconds:70}))],
    targetCostBRL:25+shorts*2};
}
export default {
  async fetch(request: Request) {
    const path = new URL(request.url).pathname;
    if (path === "/health" && request.method === "GET") return Response.json({ok:true});
    if (path !== "/plan") return new Response(null,{status:404});
    if (request.method !== "POST") return new Response(null,{status:405,headers:{Allow:"POST"}});
    try {
      const {topic,shorts} = await request.json() as {topic:string,shorts?:number};
      return Response.json(plan(topic,shorts));
    } catch { return Response.json({error:"Provide a topic (1-160 characters) and 0-5 shorts"},{status:400}); }
  }
};
