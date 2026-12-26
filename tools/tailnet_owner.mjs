import { execFileSync } from 'node:child_process';

// Optional owner review over Tailscale Serve. Only trust its identity on loopback.
// Read the device owner once, never log it or store it with the decisions.
export function tailnetOwner(port){
 // Tailscale numeric IDs can exceed Number.MAX_SAFE_INTEGER. Match the exact digits of the User map key.
 const status=JSON.parse(execFileSync('tailscale',['status','--json'],{encoding:'utf8',windowsHide:true}),
  (k,v,ctx)=>k==='UserID'&&typeof v==='number'?ctx.source:v);
 const login=status.User?.[status.Self.UserID]?.LoginName;
 const host=status.Self.DNSName?.replace(/\.$/,'');
 if(!login||!host||!status.Self.Online)throw Error('Missing Tailscale owner or host');
 return {login,host:host+':'+port}
}
