using System;
using System.Runtime.InteropServices;
using System.Runtime.CompilerServices;
internal static class Program {
 [DllImport("P2Bridge", CallingConvention=CallingConvention.Cdecl)] private static extern IntPtr p2_create();
 [DllImport("P2Bridge", CallingConvention=CallingConvention.Cdecl)] private static extern int p2_result(IntPtr h);
 [DllImport("P2Bridge", CallingConvention=CallingConvention.Cdecl)] private static extern void p2_cancel(IntPtr h);
 [DllImport("P2Bridge", CallingConvention=CallingConvention.Cdecl)] private static extern void p2_release(IntPtr h);
 [DllImport("P2Bridge", EntryPoint="$s8P2Bridge14swiftIncrementys5Int32VADF")]
 [UnmanagedCallConv(CallConvs=new[]{typeof(CallConvSwift)})] private static extern int SwiftIncrement(int value);
 static int Main(){
  NativeLibrary.SetDllImportResolver(typeof(Program).Assembly, (name,assembly,path)=> NativeLibrary.Load(Environment.GetEnvironmentVariable("P2_BRIDGE")!));
  var h = p2_create();
  try { if(p2_result(h)!=42) return 1; p2_cancel(h); if(p2_result(h)!=-1) return 2; }
  finally { p2_release(h); }
  Console.WriteLine("PASS .NET 10 C ABI PInvoke ownership and cancellation");
  if(SwiftIncrement(41)!=42) return 3;
  Console.WriteLine("PASS .NET 10 Swift ABI primitive call");
  return 0;
 }
}
