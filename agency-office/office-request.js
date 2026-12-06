// Bound both response headers and body consumption. Never retry a mutation.
export async function officeRequest(url,options={},milliseconds=15000){
 const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),milliseconds);
 try{
  const response=await fetch(url,{...options,signal:controller.signal});
  const data=await response.json();
  return {ok:response.ok,status:response.status,data};
 }finally{clearTimeout(timer)}
}
